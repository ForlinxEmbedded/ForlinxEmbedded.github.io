# OKT153-S Suspend and Resume (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ok153 platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Document Created |

## Overview

This document applies to the OKT153-S platform and describes how to debug and troubleshoot the I2C interface.

## 1. Overview

The T153 board can suspend the A-core Linux, but it must be woken up by the RISC-V core.

Moreover, the default image cannot perform normal wake-up; some configuration changes are required.

The super standby of T153 is handled by the E907 (SCP), with the following chain:

```text
kernel enable_irq_wake(RTC IRQ 200)
  → wakeupgen irq_set_wake
  → SMC SET_WAKEUP_SRC
  → OP-TEE
  → hwmsgbox
  → E907 PM client(record super_standby_wakeup_mask)
PSCI SYSTEM_SUSPEND
  → OP-TEE send ARISC_CPU_OP_REQ
  → E907 pm_e907_enter()
  → pm_enter_baremetal_firmware() execute t153_e907_sram_lp.bin
  → actually enter low-power mode
```

## 2. Suspend

On the OKT153-S development board, you can put the device into suspend directly using commands. Two commonly used commands are:

```text
echo mem > /sys/power/state
echo freeze > /sys/power/state
```

`freeze` (suspend-to-idle): the kernel freezes user-space processes and stops scheduling, and the CPU enters an idle state (WFI), but power, clocks, and DRAM are not turned off and the main hardware resources remain powered. Any interrupt wakes the system immediately, giving the fastest wake-up but higher power consumption than other suspend modes.

`mem` (suspend-to-RAM): the system saves the current running state in memory, then powers down the CPU, peripherals, and most clocks and power domains, while DRAM enters self-refresh to retain data, resulting in very low overall power consumption. On wake-up, the context is restored from memory back to the pre-suspend state, with relatively fast recovery. On T153, this step is actually performed by the E907 baremetal PM firmware, and only devices configured as wake-up sources (such as an RTC alarm) can wake the system.

## 3. Wake-Up

This example uses the RTC as the wake-up source on a NAND development board; the internal RTC must be enabled as a wake-up source.

File: `device/config/chips/t153/configs/okt153_nand/linux-5.10-origin/OKT153-S-Linux.dts`

```text
 &rtc {
-	status = "disabled";
+	status = "okay";
 };
```

Explanation:

The `rtc@7090000` node in `sun8iw22p1.dtsi` already includes `wakeup-source` and `interrupts = <GIC_SPI 200 ...>`, and the driver `bsp/drivers/rtc/rtc-sunxi.c` already implements alarm and `dev_pm_set_wake_irq()`, so no driver code changes are needed.

Also note that this RTC is the `rtc0` node; an external RTC chip will be registered as `rtc1`. Keep this in mind during use.

Testing directly at this point will not achieve wake-up.

```text
root@OKT153:/# echo +30 > /sys/class/rtc/rtc0/wakealarm
root@OKT153:/# echo mem > /sys/power/state
```

After 30 seconds the system does not wake up; you need to enable RISC-V to allow wake-up.

```text
root@OKT153:/# ubiupdatevol /dev/ubi0_5 /lib/firmware/amp_rv0.bin 
root@OKT153:/# echo amp_rv0.bin > /sys/class/remoteproc/remoteproc0/firmware
root@OKT153:/# echo start > /sys/class/remoteproc/remoteproc0/state
[   64.080447] failed to open /dev/ubiblock0_5
[   64.085141] remoteproc remoteproc0: failed to load fw from partition riscv0
[   64.093271] remoteproc remoteproc0: failed to load fw from partition riscv0-r
root@OKT153:/# 
root@OKT153:/# echo +30 > /sys/class/rtc/rtc0/wakealarm
root@OKT153:/# echo mem > /sys/power/state
[   85.104233] sunxi: ohci_sunxi:[ERR]: ERR: hcd is null
[   85.104251] sunxi: ehci_sunxi:[ERR]: ERR: hcd is null
[   85.481501] PM: dpm_run_callback(): pm_generic_resume+0x0/0x30 returns -1
[   85.481509] PM: Device mmc1: 0001: 1 failed to resume async: error -1
[   86.609313] dwmac-sunxi 4500000.ethernet: Failed to reset the dma
[   86.609320] dwmac-sunxi 4500000.ethernet eth0: stmmac_hw_setup: DMA engine initialization failed
[   86.609364] dwmac-sunxi 4500000.ethernet eth0: Timeout accessing MAC_VLAN_Tag_Filter
[   86.734298] sunxi: ehci_sunxi:[ERR]: ERR: hcd is null
[   86.734305] sunxi: ohci_sunxi:[ERR]: ERR: hcd is null
root@OKT153:/#
```

However, testing shows that although the system wakes up, the time is not 30 seconds but less than 3 seconds. This is due to an RTOS configuration issue; the relevant configuration must be added.

File: `rtos/lichee/rtos/projects/t153_e907/okt153/defconfig`

Add the following after `CONFIG_COMPONENTS_PM=y`:

```text
 CONFIG_COMPONENTS_PM=y
+CONFIG_COMPONENTS_PM_BAREMETAL_FIRMWARE=y
+CONFIG_PM_BAREMETAL_START=0x00041000
+CONFIG_PM_BAREMETAL_LENTH=0x00026fff
```

Test suspend and wake-up again. The log is the same as above, but the timer now counts the normal 30 seconds and does not wake up within 3 seconds.
