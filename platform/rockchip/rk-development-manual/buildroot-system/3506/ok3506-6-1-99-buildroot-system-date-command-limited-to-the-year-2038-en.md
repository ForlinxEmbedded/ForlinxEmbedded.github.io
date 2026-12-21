# OK3506 6.1.99 Buildroot System date Command Limited to the Year 2038

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/06/2026 | V1.0 | Initial release |

**Test version: OK3506 Release Version 4**

## Terminology

### epoch (epoch seconds)

The total number of seconds elapsed from **1970-01-01 00:00:00 UTC** to a given point in time. For example:

- 2030-01-01 00:00:00 UTC -> epoch = **1893456000**
- 2038-01-19 03:14:07 UTC -> epoch = **2147483647** (= 2^31 - 1, maximum value of a 32-bit signed int)
- 2040-01-01 00:00:00 UTC -> epoch = **2208988800**

The system uses epoch internally to represent and compare time; all time conversions are based on this reference.

### hctosys (Hardware Clock TO SYSTEM clock)

The name of a mechanism in the kernel RTC subsystem, short for "Hardware Clock To SYSTEM clock". When `CONFIG_RTC_HCTOSYS=y` and `CONFIG_RTC_HCTOSYS_DEVICE="rtc0"`, the kernel automatically reads the specified RTC device during boot and calls `do_settimeofday64()` to set the system `CLOCK_REALTIME`. The implementation is in `rtc_hctosys()` in `drivers/rtc/class.c`.

## 1. Issue Description

On an RK3506 board (ARM32), set the system time with the `date` command to **a year after 2038** (for example 2039 or 2040), write it to the external hardware RTC chip (RX8010), and reboot the board. The system time is reset to **1970-01-01**.

- Setting a time before 2038 (for example 2028, 2030, or 2037) restores the correct system time after reboot.
- The RTC chip itself keeps the time correctly (`hwclock -r` always shows the correct value); only the system fails to restore from the RTC during boot.

## 2. Hardware Environment

| Item | Description |
| --- | --- |
| SoC | Rockchip RK3506 |
| CPU | ARMv7l (32-bit) |
| External RTC | EPSON RX8010 (I2C address 0x32) |
| RTC supported range | 2000-2099 (`range: [946684800, 4102444799]`) |
| Board model | Forlinx OK3506-S |

## 3. Software Environment

| Item | Description |
| --- | --- |
| Kernel version | Linux 6.1.99+ (Rockchip fork) |
| Toolchain | arm-none-linux-gnueabihf-gcc 10.3.1 |
| User space | Buildroot, BusyBox |
| Kernel configuration | `CONFIG_RTC_HCTOSYS=y` |
|  | `CONFIG_RTC_HCTOSYS_DEVICE="rtc0"` |

## 4. Investigation

### Phase 1: Confirm the Hardware RTC Works

Connect to the board over SSH and run the following commands to check the behavior of the hardware RTC:

```text
# Check the RTC hardware supported range
cat /sys/class/rtc/rtc0/range
# Output: [946684800,4102444799]  -> supports 2000-01-01 to 2099-12-31

# Test writing and reading the year 2040
date -s '2040-01-01 00:00:00'
hwclock -w
hwclock -r
# Output: 2040-01-01 -> the RTC chip correctly stores a time after 2038

# Test restoring the system time from the RTC with hwclock -s
date -s '1970-01-01'           # Simulate a cold-boot state
hwclock -s
date
# Output: 2040-01-01 -> user-space hwclock restores the time correctly
```

**Conclusion: the RX8010 hardware RTC supports up to 2099, and user-space `hwclock -s` restores the time correctly.**

### Phase 2: Analyze Kernel Boot Logs and Locate the hctosys Difference

First boot (RTC = 2030):

```text
[5.779299] rtc-rx8010 2-0032: registered as rtc0
[5.779772] rtc-rx8010 2-0032: setting system clock to 2030-09-12T00:00:21 UTC (1915401621)
```

Second boot (RTC = 2040):

```text
[5.785977] rtc-rx8010 2-0032: registered as rtc0
(No "setting system clock" message)
```

**Key finding: when the RTC time epoch is greater than 2^31-1, the kernel's `rtc_hctosys` silently skips setting the system clock and prints no error message.**

### Phase 3: Rule Out U-Boot

Inspect the U-Boot source (the `u-boot/` directory):

```text
drivers/rtc/ -> 47 RTC drivers, no RX8010 driver
common/fdt_support.c -> fdt_chosen() writes no time attributes to the FDT
arch/arm/mach-rockchip/rk3506/rk3506.c -> only initializes the timer, no RTC operations
```

**Conclusion: U-Boot does not read the external RX8010 RTC and does not pass wall-clock time to the kernel, so U-Boot is ruled out.**

### Phase 4: Inspect Kernel Source and Find the Root Cause

Check the `rtc_hctosys()` function in `drivers/rtc/class.c`:

```text
static void rtc_hctosys(struct rtc_device *rtc)
{
    ...
    tv64.tv_sec = rtc_tm_to_time64(&tm);

#if BITS_PER_LONG == 32
    if (tv64.tv_sec > INT_MAX) {        <- Hard-coded Y2038 check
        err = -ERANGE;
        goto err_read;                  <- Silently skipped, no printout
    }
#endif

    err = do_settimeofday64(&tv64);
    dev_info(rtc->dev.parent,           <- Printed only after the check passes
        "setting system clock to ...");
    ...
}
```

**Root cause: `drivers/rtc/class.c:76-81`**

- On ARM32, `BITS_PER_LONG == 32`, so this conditional compilation block takes effect.
- When `tv64.tv_sec > INT_MAX` (2,147,483,647, corresponding to 2038-01-19 03:14:07), it returns `-ERANGE` directly.
- `goto err_read` skips the subsequent `dev_info` printout, so nothing appears in dmesg.
- `do_settimeofday64()` actually uses `struct timespec64`, whose `tv_sec` is `s64` (64-bit) and fully capable of handling times after 2038 — **this check is obsolete and unnecessary**.

### Phase 5: Runtime Verification

Dynamically trigger hctosys by unbinding and rebinding the RTC driver, and repeatedly verify boundary values:

| RTC time | epoch | > INT_MAX? | hctosys before fix | hctosys after fix |
| --- | --- | --- | --- | --- |
| 2028-06-15 | 1844683201 | No | Yes | Yes |
| 2030-09-12 | 1915401621 | No | Yes | Yes |
| 2038-01-19 03:14:07 | 2147483647 | Boundary | Yes | Yes |
| 2038-01-20 00:00:00 | 2147529600 | Yes | No, silently skipped | Yes |
| 2040-01-01 | 2208988800 | Yes | No, silently skipped | Yes |
| 2045-06-15 | 2381140832 | Yes | No, silently skipped | Yes |

## 5. Fix

Modify `kernel/drivers/rtc/class.c` and remove the problematic ARM32 check:

```text
  tv64.tv_sec = rtc_tm_to_time64(&tm);

-#if BITS_PER_LONG == 32
-	if (tv64.tv_sec > INT_MAX) {
-		err = -ERANGE;
-		goto err_read;
-	}
-#endif

  err = do_settimeofday64(&tv64);
```

**Rationale:** the `tv_sec` field of the `struct timespec64` parameter of `do_settimeofday64()` is `s64` (64-bit signed), which is equally valid on ARM32. This check was a conservative guard added in early kernels to prevent 32-bit `time_t` overflow and has become an unnecessary restriction in modern kernels (6.1).

## 6. Verification

After modifying and rebuilding the kernel and flashing it, the verification result is:

```text
# Cold boot, RTC time is 2045
dmesg:
[5.538412] rtc-rx8010 2-0032: setting system clock to 2045-06-15T12:00:09 UTC (2381140809)

date:            Thu Jun 15 12:00:32 UTC 2045
hwclock -r:      Thu Jun 15 12:00:32 2045
since_epoch:     2381140832
range:           [946684800, 4102444799]
```

After a cold boot, the system correctly restores the year 2045 from the RTC. The epoch 2381140832 is far greater than INT_MAX, so the 2038 problem is completely resolved.

## 7. Summary

| Layer | Conclusion |
| --- | --- |
| Hardware RTC (RX8010) | Works normally, supports up to 2099, no problem |
| U-Boot | Does not read the RTC or pass time, no problem |
| Kernel hctosys | The `BITS_PER_LONG == 32` check in `drivers/rtc/class.c` is the root cause |
| User space | `hwclock -s` bypasses this limitation and can be used as a temporary workaround |
| Fix | Delete the conditional compilation block; `do_settimeofday64` natively supports 64-bit time |
