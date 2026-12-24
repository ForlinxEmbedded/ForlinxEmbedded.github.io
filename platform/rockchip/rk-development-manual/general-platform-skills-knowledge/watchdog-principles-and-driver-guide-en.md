# Watchdog Principles and Driver Guide

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## 1. Overview

Using OK3568-C with Linux 5.10.160 as an example, this manual explains the watchdog operating principle, kernel software architecture, driver source implementation, and debugging methods. Other Rockchip platforms can use this manual as a reference.

## 2. Basic Principles

### 2.1 Role of the Watchdog

For an unattended device running over a long period, the two most common failure classes are:

- Hang: the process is still alive, but the main loop is stuck or deadlocked.
- Death: the process crashes and exits or is killed.

Software-level exception handling and process supervision cannot handle a complete system stall, because the recovery logic would have to run on the very software that has failed. A watchdog assigns the judgment of system health to an independent hardware circuit: software must feed the watchdog periodically. Once a hang, crash, or kernel stall leaves no one to feed it, the hardware counter overflows and directly asserts a reset to the SoC.

Hardware relationship between the CPU and the watchdog: the WDT is an independent block inside the chip, running in parallel with the CPU. Only two unidirectional signal lines connect them — the watchdog feed input and the reset output — and the counting clock is supplied independently.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796800967793_5f13128c_086d_4f03_97fa_3a80ff575725.png)

### 2.2 Operating Principle

Every watchdog is built on the same core model, shown in the following flowchart:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796800976267_94dbdf81_d807_4a54_b11c_05dbae5c3242.png)

Crash dump data is stored at `/sys/fs/pstore/`.

The feed interval should be significantly shorter than the timeout (no more than one third of the timeout), leaving margin for scheduling jitter.

### 2.3 Hardware Watchdog vs. Software Watchdog

There are two types of watchdog. Their external interfaces are identical and there is no difference in application-level usage; the difference lies in the implementation and the reset capability.

#### 2.3.1 Hardware Watchdog

A hardware watchdog is an independent timer circuit inside the SoC with its own counting clock, operating completely in parallel with the CPU. Software feeds it periodically; when the counter overflows, hardware directly asserts a reset signal, resetting the entire SoC including the DDR controller and U-Boot, so the serial log restarts from DDR initialization.

Characteristics:

- The counting clock is independent of the CPU, so it continues counting and resets the system even when the kernel is stuck or all applications are hung — something a software watchdog cannot do.
- The reset is hardware-level and provides the most thorough recovery.
- Only a fixed set of timeout steps is available, so precision is limited.
- Once enabled, it generally cannot truly be stopped by software.

Use cases:

- Final reset safeguard for unattended devices (outdoor surveillance, industrial gateways, power acquisition terminals, etc.).
- Protection in mass-produced products against kernel panic handling failures, application deadlocks, or resource leaks that make the whole system unresponsive.
- Projects with strict availability requirements.

#### 2.3.2 Software Watchdog

A software watchdog has no corresponding hardware circuit. It is emulated by the kernel driver `drivers/watchdog/softdog.c` using a kernel timer: the timer is reset each time the application feeds it; when the application stops feeding, the timer expires and the kernel calls `emergency_restart()` to reboot.

Characteristics:

- The timeout can be set arbitrarily and is not restricted to hardware steps.
- The timer callback runs on the CPU. When the entire system truly stalls (interrupts disabled for a long time, CPU deadlocked in kernel mode), the timer cannot fire either, so it cannot serve as the ultimate fallback.
- Reboot follows a software path, providing less complete recovery than a full hardware reset.

Use cases:

- Machines without a hardware watchdog.
- Validating watchdog application logic during development without repeatedly performing real hardware resets.
- First stage of a two-level watchdog scheme: the application feeds only the software watchdog (short timeout, arbitrary precision); when the software watchdog expires, the kernel decides whether to feed the hardware watchdog or trigger a reboot directly, while the hardware layer always retains the final reset capability.

#### 2.3.3 Comparison and Selection

| Item | Hardware Watchdog | Software Watchdog (softdog) |
| --- | --- | --- |
| Implementation | Independent timer circuit inside the SoC with its own clock | Kernel driver `drivers/watchdog/softdog.c`, emulated with kernel timers |
| Kernel config | `CONFIG_DW_WATCHDOG=y` | `CONFIG_SOFT_WATCHDOG`, not enabled on this platform |
| Reset method | Hardware asserts reset; entire SoC resets (DDR / U-Boot start over) | Timer expiry calls `emergency_restart()` or `panic()`, a software reboot |
| When the kernel is stuck | Continues counting and resets — clock is independent of the CPU | Timer executes on the CPU; no code path can trigger a reboot when the system stalls, so no reset protection |
| Timeout precision | 16 power-of-two steps only | Any number of seconds |
| Typical use | Final reset safeguard for unattended products | Machines without a hardware watchdog, debugging (avoid real resets), first stage of a two-level watchdog scheme |

### 2.4 Watchdog IP: DesignWare WDT

The watchdog built into the RK3568 is directly supported by the generic kernel driver `dw_wdt.c`.

For comparison, a window watchdog such as the STM32 WWDG:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796801002408_12666a02_1ad3_4b5e_a94e_08ce06628ea5.png)

### 2.5 Register Description

Registers can be read and written directly on the board using `devmem`. Note that the WDT base address on RK3568 is `0xfe600000`; other platforms may use a different address.

| Offset | Register | Full Name | Function |
| --- | --- | --- | --- |
| 0x00 | CR | Control Register | bit0 = WDT_EN enable; bit1 = RMOD (0 reset mode / 1 interrupt mode) |
| 0x04 | TORR | Timeout Range Register | Timeout range index (0–15) |
| 0x08 | CCVR | Current Counter Value Register | Current counter value, continuously decrementing while running |
| 0x0C | CRR | Counter Restart Register | Feed register: writing the magic value `0x76` reloads the counter |

To use interrupt mode, enable the corresponding kernel configuration and have the application call `WDIOC_SETPRETIMEOUT`.

In short: CR controls enable, TORR sets the timeout step, CCVR shows the heartbeat, and CRR is the feed register.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796879844974_d349ebd9_a1ba_44e2_9425_785c25ea2c7a.png)

## 3. Software Architecture

### 3.1 Device Tree Configuration

`kernel/arch/arm64/boot/dts/rockchip/rk3568.dtsi`:

```text
wdt: watchdog@fe600000 {
    compatible = "snps,dw-wdt";
    reg = <0x0 0xfe600000 0x0 0x100>;
    clocks = <&cru TCLK_WDT_NS>, <&cru PCLK_WDT_NS>;
    clock-names = "tclk", "pclk";
    interrupts = <GIC_SPI 149 IRQ_TYPE_LEVEL_HIGH>;
    status = "okay";
};
```text
### 3.2 Kernel Configuration

```text
CONFIG_WATCHDOG=y                    # watchdog subsystem
CONFIG_WATCHDOG_CORE=y               # core layer (policy + character device)
CONFIG_DW_WATCHDOG=y                 # DesignWare driver, built-in (=y, cannot rmmod)
# CONFIG_WATCHDOG_NOWAYOUT is not set   # allow magic close (important)
CONFIG_WATCHDOG_HANDLE_BOOT_ENABLED=y   # take over feeding if bootloader enabled WDT
CONFIG_WATCHDOG_OPEN_TIMEOUT=0          # wait indefinitely for userspace open
# CONFIG_WATCHDOG_SYSFS is not set      # sysfs interface disabled (important for debugging)
# CONFIG_WATCHDOG_PRETIMEOUT_GOV is not set   # pretimeout interrupt not enabled
```text
## 4. Driver Layer Source: `dw_wdt.c`

File: `kernel/drivers/watchdog/dw_wdt.c`

### 4.1 Key Macros and Data Structures

```text
#define WDOG_CONTROL_REG_OFFSET         0x00    // CR
#define WDOG_CONTROL_REG_WDT_EN_MASK    0x01    // bit0 enable
#define WDOG_CONTROL_REG_RESP_MODE_MASK 0x02    // bit1 RMOD
#define WDOG_TIMEOUT_RANGE_REG_OFFSET   0x04    // TORR
#define WDOG_CURRENT_COUNT_REG_OFFSET   0x08    // CCVR
#define WDOG_COUNTER_RESTART_REG_OFFSET 0x0c    // CRR
#define WDOG_COUNTER_RESTART_KICK_VALUE 0x76    // feed magic value

#define DW_WDT_NUM_TOPS     16                  // 16 timeout steps
#define DW_WDT_FIX_TOP(_idx) (1U << (16 + _idx)) // reload value of step idx = 2^(16+idx)
#define DW_WDT_DEFAULT_SECONDS  30              // default timeout 30s
```text
Feeding the watchdog means writing `0x76` to CRR:

```text
static int dw_wdt_ping(struct watchdog_device *wdd)
{
    struct dw_wdt *dw_wdt = to_dw_wdt(wdd);

    writel(WDOG_COUNTER_RESTART_KICK_VALUE, dw_wdt->regs +
           WDOG_COUNTER_RESTART_REG_OFFSET);       // write 0x76 to CRR, reload counter
    return 0;
}
```text
`struct watchdog_device` (defined in `include/linux/watchdog.h`) is the interface structure between the core layer and the driver layer. Its fields are:

| Field | Meaning |
| --- | --- |
| `id` | 0 corresponds to `/dev/watchdog0` |
| `info` | Capability flags `WDIOF_KEEPALIVEPING` / `SETTIMEOUT` / `MAGICCLOSE`, returned by `ioctl WDIOC_GETSUPPORT`; declaring `MAGICCLOSE` determines whether `'V'` must be written on close to stop the watchdog |
| `ops` | Function pointers `start`/`ping`/`stop`/`set_timeout`/`get_timeleft`/`restart`; the core layer accesses hardware only through this set |
| `timeout` | Currently effective timeout in seconds; on this platform, the rounded-up step value |
| `min_timeout` / `max_hw_heartbeat_ms` | Hardware capability limits; `max_hw_heartbeat_ms` ≈ 89500 ms is the basis for all core-layer takeover decisions |
| `status` bits | Three key flags: `WDOG_ACTIVE` (application has started it), `WDOG_HW_RUNNING` (hardware is counting), `WDOG_NO_WAY_OUT` (NOWAYOUT) |
| `wd_data` | Points back to the core layer's `watchdog_core_data` (mutex/worker/timer) |

If NOWAYOUT is enabled (`WDOG_NO_WAY_OUT` set), software cannot stop the watchdog once started; it can only keep feeding it, and expiry causes a reset. This is suitable for production environments where accidental stopping of the watchdog must be prevented.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796801055371_1df0eab3_4b5b_475f_aa8e_748e7dc2139f.png)

### 4.2 Probe Flow

`probe` is called by the kernel after parsing the device tree and matching `compatible`.

First, allocate the private structure, map registers, and enable clocks:

```text
static int dw_wdt_drv_probe(struct platform_device *pdev)
{
	struct device *dev = &pdev->dev;
	struct watchdog_device *wdd;
	struct dw_wdt *dw_wdt;
	int ret;

	dw_wdt = devm_kzalloc(dev, sizeof(*dw_wdt), GFP_KERNEL);    // allocate driver private data
	...
	dw_wdt->regs = devm_platform_ioremap_resource(pdev, 0);     // map 0xfe600000

	dw_wdt->clk = devm_clk_get(dev, "tclk");                    // counting clock tclk
	...
	ret = clk_prepare_enable(dw_wdt->clk);                      // enable
	dw_wdt->rate = clk_get_rate(dw_wdt->clk);                   // read frequency = 24MHz
	...
	dw_wdt->pclk = devm_clk_get_optional(dev, "pclk");          // APB clock, powers register interface
	...
}
```text
Here `rate` is determined to be 24 MHz, sourced from the 24 MHz crystal (`xin24m`) on the SoM. The clock-tree binding is in `clk-rk3568.c`:

```text
GATE(TCLK_WDT_NS, "tclk_wdt_ns", "xin24m", 0,
        RK3568_CLKGATE_CON(26), 14, GFLAGS),
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796880276229_edc75365_1766_45ee_a1d6_49e89d636a69.png)

Resource configuration code:

```text
dw_wdt->rst = devm_reset_control_get_optional_shared(&pdev->dev, NULL);
	// DTS on this platform has no resets -> rst = NULL, so the WDT cannot be stopped via reset (see 4.4 stop)

	dw_wdt_update_mode(dw_wdt, DW_WDT_RMOD_RESET);              // default pure reset mode, RMOD=0

	ret = platform_get_irq_optional(pdev, 0);                   // IRQ, used only in interrupt mode
	if (ret > 0) {
		ret = devm_request_irq(dev, ret, dw_wdt_irq,
				       IRQF_SHARED | IRQF_TRIGGER_RISING,
				       pdev->name, dw_wdt);
		...
		dw_wdt->wdd.info = &dw_wdt_pt_ident;                // capability table with pretimeout
	} else {
		dw_wdt->wdd.info = &dw_wdt_ident;                   // this platform takes this path, no pretimeout
	}

	reset_control_deassert(dw_wdt->rst);                        // no-op when rst=NULL

	ret = dw_wdt_init_timeouts(dw_wdt, dev);                    // build the 16-step timeout table
```text
`struct watchdog_device`:

```text
wdd = &dw_wdt->wdd;
	wdd->ops = &dw_wdt_ops;                                     // register start/ping/stop callbacks
	wdd->min_timeout = dw_wdt_get_min_timeout(dw_wdt);          // smallest usable step
	wdd->max_hw_heartbeat_ms = dw_wdt_get_max_timeout_ms(dw_wdt);  // max hardware step ≈ 89500ms
	wdd->parent = dev;

	watchdog_set_drvdata(wdd, dw_wdt);
	watchdog_set_nowayout(wdd, nowayout);                       // NOWAYOUT module parameter
	watchdog_init_timeout(wdd, 0, dev);                         // read DTS timeout-sec

	if (dw_wdt_is_enabled(dw_wdt)) {                            // read CR.bit0, check if bootloader enabled WDT
		wdd->timeout = dw_wdt_get_timeout(dw_wdt);          // keep current hardware step
		set_bit(WDOG_HW_RUNNING, &wdd->status);            
	} else {                                                    
		wdd->timeout = DW_WDT_DEFAULT_SECONDS;              // default 30s
		watchdog_init_timeout(wdd, 0, dev);
	}
```text
`max_hw_heartbeat_ms` is the maximum number of milliseconds supported by the hardware (about 89500 on this platform).

Final registration:

```text
platform_set_drvdata(pdev, dw_wdt);

	watchdog_set_restart_priority(wdd, 128);
	ret = watchdog_register_device(wdd);                        // register with core layer
	if (ret)
		goto out_disable_pclk;

	dw_wdt_dbgfs_init(dw_wdt);                                  // register debugfs register set

	return 0;
```text
The populated `wdd` is passed to the core layer for registration, creating `/dev/watchdog0` and `/dev/watchdog`.

### 4.3 Timeout Step Table Construction

```text
data = readl(dw_wdt->regs + WDOG_COMP_PARAMS_1_REG_OFFSET);   // read IP component parameters
if (data & WDOG_COMP_PARAMS_1_USE_FIX_TOP) {
    tops = dw_wdt_fix_tops;          
}
dw_wdt_handle_tops(dw_wdt, tops);    // convert to seconds/milliseconds and sort ascending into timeouts[]
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796801065068_0721bdea_f189_408c_85f7_082f5fe88645.png)
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796880535089_bdc2ad2e_caf9_4815_9a9c_3c82db1437f1.png)

Formula: timeout (seconds) = (counter value + 1) / watchdog clock frequency

- Step 0: counter value 65535, timeout = 65536 / 24,000,000 ≈ 0.0027 seconds (`tclk` = 24 MHz)
- Step 15: counter value `0x7fffffff`, timeout = 2147483648 / 24,000,000 ≈ 89.5 seconds (`tclk` = 24 MHz)

`app/forlinx/forlinx_cmd/fltest_watchdogrestart/watchdogrestart.c`:

```text
/*
 * Watchdog Driver Test Program
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <fcntl.h>
#include <sys/ioctl.h>
#include <linux/types.h>
#include <linux/watchdog.h>

int main(void)
{

	int fd,flags;
    fd = open("/dev/watchdog", O_WRONLY);

    if (fd == -1) {
	fprintf(stderr, "Watchdog device not enabled.\n");
	fflush(stderr);
	exit(-1);
    }
	flags = 10;
	ioctl(fd,WDIOC_SETTIMEOUT,&flags);
	printf("Restart after 10 seconds\n");

    while(1) {
    }
}
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796801075539_626b83fe_1647_4d3b_98f0_fc1d55042fcc.png)

This corresponds to step 12. The derivation is as follows.

When the driver receives a 10-second request via `WDIOC_SETTIMEOUT`, it selects the first of the 16 fixed steps whose duration is at least 10 seconds. The step-selection function `dw_wdt_find_best_top()` is:

```text
static unsigned int dw_wdt_find_best_top(struct dw_wdt *dw_wdt,
					 unsigned int timeout, u32 *top_val)
{
	int idx;

	/*
	 * Find a TOP with timeout greater or equal to the requested number.
	 * Note we'll select a TOP with maximum timeout if the requested
	 * timeout couldn't be reached.
	 */
	for (idx = 0; idx < DW_WDT_NUM_TOPS; ++idx) {
		if (dw_wdt->timeouts[idx].sec >= timeout)
			break;                                     // first step >= requested value
	}

	if (idx == DW_WDT_NUM_TOPS)
		--idx;                                         // request exceeds max step: use max step

	*top_val = dw_wdt->timeouts[idx].top_val;

	return dw_wdt->timeouts[idx].sec;
}
```text
The `timeouts[]` table used in the loop is computed during `probe` by `dw_wdt_handle_tops()`: the reload value for step `idx` comes from the `dw_wdt_fix_tops` table (macro `DW_WDT_FIX_TOP` is `1U << (16 + idx)`, i.e. counter value `2^(16+idx)`), and the duration is the reload value divided by the counting clock:

```text
static void dw_wdt_handle_tops(struct dw_wdt *dw_wdt, const u32 *tops)
{
	struct dw_wdt_timeout tout, *dst;
	int val, tidx;
	u64 msec;

	for (val = 0; val < DW_WDT_NUM_TOPS; ++val) {
		tout.top_val = val;                            // step index
		tout.sec = tops[val] / dw_wdt->rate;           // duration (sec) = reload / 24MHz
		msec = (u64)tops[val] * MSEC_PER_SEC;
		do_div(msec, dw_wdt->rate);
		tout.msec = msec - ((u64)tout.sec * MSEC_PER_SEC);

		/* Find a suitable place for the current TOP in the timeouts
		 * array so that the list is remained in the ascending order. */
		for (tidx = 0; tidx < val; ++tidx) {
			dst = &dw_wdt->timeouts[tidx];
			if (tout.sec > dst->sec || (tout.sec == dst->sec &&
			    tout.msec >= dst->msec))
				continue;
			else
				swap(*dst, tout);
		}

		dw_wdt->timeouts[val] = tout;
	}
}
```text
The durations of the 16 steps come from dividing reload value `2^(16+idx)` by the 24 MHz counting clock. The steps adjacent to 10 seconds are:

| idx | Reload Value | Duration |
| --- | --- | --- |
| 11 | 2^27 | 5.59 s |
| 12 | 2^28 | 11.18 s |
| 13 | 2^29 | 22.37 s |

The index can be computed directly: idx = ceil(log2(10 × 24000000)) − 16 = 28 − 16 = 12.

### 4.4 Core `ops` Implementation

`set_timeout`:

```text
static int dw_wdt_set_timeout(struct watchdog_device *wdd, unsigned int top_s)
{
    ...
    timeout = dw_wdt_find_best_top(dw_wdt, DIV_ROUND_UP(top_s, dw_wdt->rmod),
                                   &top_val);
    ...
    writel(top_val | top_val << WDOG_TIMEOUT_RANGE_TOPINIT_SHIFT,
           dw_wdt->regs + WDOG_TIMEOUT_RANGE_REG_OFFSET);   // program TORR

    if (watchdog_active(wdd))
        dw_wdt_ping(wdd);                                   // reload counter after step change

    /*
     * In case users set bigger timeout value than HW can support,
     * kernel(watchdog_dev.c) helps to feed watchdog before
     * wdd->max_hw_heartbeat_ms
     */
    if (top_s * 1000 <= wdd->max_hw_heartbeat_ms)
        wdd->timeout = timeout * dw_wdt->rmod;   // within HW limit: record actual step value
    else
        wdd->timeout = top_s;                    // above HW limit: record requested value;
                                                 // core-layer worker assists feeding (see 5.5)
    return 0;
}
```text
`start` / `stop`:

```text
static int dw_wdt_start(struct watchdog_device *wdd)
{
    struct dw_wdt *dw_wdt = to_dw_wdt(wdd);

    dw_wdt_set_timeout(wdd, wdd->timeout);   // 1. program TORR step
    dw_wdt_ping(&dw_wdt->wdd);               // 2. first feed (reload counter)
    dw_wdt_arm_system_reset(dw_wdt);         // 3. set CR.bit0=1, start countdown
    return 0;
}

static int dw_wdt_stop(struct watchdog_device *wdd)
{
    struct dw_wdt *dw_wdt = to_dw_wdt(wdd);

    if (!dw_wdt->rst) {                      // no soft-reset resource:
        set_bit(WDOG_HW_RUNNING, &wdd->status);  // cannot stop; tell core HW is still counting
        return 0;                                // -> core worker keeps feeding, effectively pausing
    }
    reset_control_assert(dw_wdt->rst);       // soft-reset the entire WDT block -> truly stopped
    reset_control_deassert(dw_wdt->rst);
    return 0;
}
```text
Once the watchdog is enabled, it cannot be stopped through its registers; therefore `stop` soft-resets the entire IP block.

## 5. Core Layer Source: `watchdog_dev.c`

`watchdog_dev.c` handles the character device, the feeding worker, and all behavioral policies.

### 5.1 Device Registration

The final step of `probe` is calling `watchdog_register_device()`. Only after registration do `/dev/watchdog` and `/dev/watchdog0` appear in the system.

Registration does three things:
1. Verify that the driver has the required capabilities.
2. Assign an ID to this watchdog.
3. Create the device node.

```text
static struct miscdevice watchdog_miscdev = {
	.minor		= WATCHDOG_MINOR,              // 130, legacy /dev/watchdog
	.name		= "watchdog",
	.fops		= &watchdog_fops,              // same file operations as watchdog0
};

static int watchdog_cdev_register(struct watchdog_device *wdd)
{
	kthread_init_work(&wd_data->work, watchdog_ping_work);              // feeding worker
	hrtimer_init(&wd_data->timer, CLOCK_MONOTONIC, HRTIMER_MODE_REL_HARD);

	if (wdd->id == 0) {                        // only id=0 registers the misc alias
		err = misc_register(&watchdog_miscdev);         // -> /dev/watchdog (10:130)
	}

	cdev_init(&wd_data->cdev, &watchdog_fops);
	err = cdev_device_add(&wd_data->cdev, &wd_data->dev);   // -> /dev/watchdog0 (243:0)
}
```text
The `ls` output on the board matches this dual-node structure:

`/dev/watchdog` is 10:130 (misc major 10)

`/dev/watchdog0` is 243:0 (character device)

Both nodes point to the same `wd_data`; opening either node runs the same logic.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796801166113_5ebf62ab_5c7a_4934_9ea0_cdf4d73e208a.png)

Reason both nodes exist: `/dev/watchdog` is the original Linux watchdog interface, hardcoded in many legacy programs. Later the kernel added support for multiple watchdog devices and introduced the numbered `/dev/watchdog0` interface. To avoid breaking legacy programs, the kernel additionally registers `/dev/watchdog` as an alias for the first watchdog. The two names refer to the same watchdog, so after opening either node the other returns `-EBUSY`. The alias exists only for the first watchdog (`watchdog0`), not for a second watchdog.

### 5.2 `open` Flow

```text
if (imajor(inode) == MISC_MAJOR)
    wd_data = old_wd_data;                           // opened via /dev/watchdog
else
    wd_data = container_of(inode->i_cdev, ...);      // opened via /dev/watchdog0

/* the watchdog is single open! */
if (test_and_set_bit(_WDOG_DEV_OPEN, &wd_data->status))
    return -EBUSY;                                   // second open fails with -EBUSY
...
hw_running = watchdog_hw_running(wdd);               // was HW already running? determines start path
...
err = watchdog_start(wdd);                           // open starts the watchdog
```text
### 5.3 `write` Implementation

```text
/* scan to see whether or not we got the magic character */
for (i = 0; i != len; i++) {
    if (get_user(c, data + i))
        return -EFAULT;
    if (c == 'V')
        set_bit(_WDOG_ALLOW_RELEASE, &wd_data->status);  // set allow-release flag
}
...
err = watchdog_ping(wdd);                                // feed regardless of what was written
```text
`'V'` is the magic character of the POSIX watchdog interface: writing `'V'` both feeds the watchdog and sets the allow-release flag, so that a subsequent `close` executes the stop flow.

### 5.4 `ioctl` Commands

| Command | Function |
| --- | --- |
| `WDIOC_KEEPALIVE` | Feed the watchdog |
| `WDIOC_SETTIMEOUT` | Set timeout; also feeds on success |
| `WDIOC_GETTIMEOUT` | Read back the effective timeout |
| `WDIOC_GETTIMELEFT` | Seconds remaining |
| `WDIOC_SETOPTIONS` | Stop/start switch |

### 5.5 Kernel Feeding Worker

Every registered watchdog device gets an automatic feeding mechanism: a high-resolution timer plus a background thread. When the timer fires, the thread checks whether the kernel should feed the watchdog and feeds only if needed.

The decision is made by the two conditions in `watchdog_need_worker()`:

```text
static inline bool watchdog_need_worker(struct watchdog_device *wdd)
{
    unsigned int hm = wdd->max_hw_heartbeat_ms;   // maximum hardware step
    unsigned int t = wdd->timeout * 1000;         // effective timeout
    ...
    return (hm && watchdog_active(wdd) && t > hm) ||      // condition 1: requested timeout > HW limit
        (t && !watchdog_active(wdd) && watchdog_hw_running(wdd));
        // condition 2: no owner, but hardware is counting -> kernel feeds
}
```text
- Condition 1: the requested timeout exceeds hardware capability — for example the application requests 200 seconds while hardware supports at most 89.5 seconds; the kernel feeds at the hardware step to achieve the requested duration.
- Condition 2: no application holds the device (no `open`, or the application wrote `'V'` to release it) while the hardware is still counting; the kernel feeds until an application opens it.

When neither condition holds, the worker does not intervene and feeding is entirely the application's responsibility.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796801188760_ffe4879f_7f1c_4302_8645_80baf86a0458.png)

Four typical scenarios:

| Scenario | Evaluation | Result |
| --- | --- | --- |
| Application holds it open but hangs without feeding | Condition 1 false (11 s < 89 s) | Nobody feeds; hardware counts to 0 and resets |
| Application crashes and closes (without writing `'V'`) | `WDOG_ACTIVE` remains set, neither condition holds | Worker canceled; reset after about 11 s |
| Application writes `'V'` then closes | `ACTIVE` cleared, `HW_RUNNING` still 1, condition 2 holds | Worker feeds indefinitely, i.e. watchdog effectively stopped |
| Never opened but hardware is running (bootloader enabled it) | Condition 2 holds | Kernel feeds until an application opens it |

### 5.6 `release` Implementation

`watchdog_release()` has the densest behavioral semantics; it is the callback invoked automatically when an application closes the device:

```text
if (!watchdog_active(wdd))
    err = 0;                                             // device not running
else if (test_and_clear_bit(_WDOG_ALLOW_RELEASE, &wd_data->status) ||
         !(wdd->info->options & WDIOF_MAGICCLOSE))
    err = watchdog_stop(wdd);                            // 'V' written -> attempt to stop

/* If the watchdog was not stopped, send a keepalive ping */
if (err < 0) {
    pr_crit("watchdog%d: watchdog did not stop!\n", wdd->id);
    watchdog_ping(wdd);                                  // feed once more
}

watchdog_update_worker(wdd);                             // decide whether kernel takes over
```text
Watchdog state after the application exits:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796801200626_24845862_1ae7_4c1e_b092_bb0bfeedbf85.png)

`0x00000008` = disabled, `0x00000009` = hardware enabled. `0x9` only indicates enablement, not that anyone is feeding.

## 6. Application-Level Usage

### 6.1 Standard C Example

```text
#include <stdio.h>
#include <fcntl.h>
#include <sys/ioctl.h>
#include <linux/watchdog.h>
#include <unistd.h>

int main(void)
{
    int fd = open("/dev/watchdog", O_WRONLY);
    if (fd < 0) {
        perror("open /dev/watchdog");    /* a second process gets -EBUSY: single open */
        return 1;
    }

    /* 1. Set timeout (optional). Note: hardware rounds up to a power-of-two step */
    int timeout = 10;
    ioctl(fd, WDIOC_SETTIMEOUT, &timeout);

    /* 2. Read back the effective value: requesting 10s on this platform gives about 11.2s */
    ioctl(fd, WDIOC_GETTIMEOUT, &timeout);
    printf("effective timeout: %ds\n", timeout);

    /* 3. Feed periodically in the main loop, interval <= effective timeout / 3 */
    while (1) {
        ioctl(fd, WDIOC_KEEPALIVE, 0);   /* or write(fd, "1", 1), same effect */
        sleep(timeout / 3);
        /* ... application work ... */
    }

    /* To exit normally and stop the watchdog: write 'V' before close */
    write(fd, "V", 1);
    close(fd);                           /* closing without 'V': reset after ~11s (see 5.5, scenario 2) */
    return 0;
}
```text
### 6.2 Command-Line Methods to Stop the Watchdog

#### 6.2.1 Writing `'V'` with `echo`

Prerequisite: `/dev/watchdog` is not held by an application. The shell `echo` command opens the device, writes `'V'`, and closes it in sequence.

```text
echo V > /dev/watchdog
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796801206680_1b82d650_6aa7_4850_b7d6_ae06435f379a.png)

This triggers the stop flow; the kernel worker takes over feeding, and the watchdog no longer resets the system.

Three limitations:

- If the device is held by an application, `-EBUSY` is returned; wait for the application to exit or terminate it first and run the command immediately.
- After an abnormal application exit there is only an approximately 11-second window before the countdown completes and resets the system.
- If NOWAYOUT is enabled in the kernel, this method does not work.

#### 6.2.2 Direct Register Write with `devmem` (Cannot Stop the Watchdog)

The `echo` method only makes the kernel feed the watchdog; the hardware enable bit `CR.bit0` remains 1. Attempting to bypass the driver and clear the enable bit directly with `devmem` has also been proven ineffective:

```text
devmem 0xfe600000 32 0x00000008     # write CR, attempt to clear the enable bit
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/watchdog-principles-and-driver-guide-en/1796801214515_aeb352d0_1ef5_499b_9b91_1d3605f6826a.png)

Reason: once the enable bit of the DesignWare WDT is set to 1, it is locked by hardware and cannot be cleared by a register write.

## 7. Watchdog FAQ

[OK3562 5.10.198 Buildroot Watchdog Issue Summary](https://forlinx-book.yuque.com/rh74yu/rock/qqzaipwx0getco3t#zIx4n)
