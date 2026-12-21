# OK3576 Android 14 Binding CAN Interrupts to a CPU Core

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/09/2025 | V1.0 | Initial release |

## Overview

A customer tested CAN on Android 14 and found frame loss at speeds of 3000 frames/s. Investigation revealed interrupt loss. Using core isolation plus interrupt binding plus process binding can solve this, but core isolation reduces the resources available on the 3588. The specific cause of the customer's problem is that all interrupts are on core 0 by default; the Android system has many interrupts, and high-frequency CAN transmission/reception loses some interrupts. Theoretically, binding only the CAN interrupt to another core also works, and testing is normal, so only the interrupt binding method was used in the end. The following is a summary of the three methods. Used together, these three methods can improve process real-time performance. Although tested on Android, the theory applies to all systems.

## Isolating a Core

Set environment variables with commands during the U-Boot shell phase.

Add `isolcpus=5 nohz_full=5` to the original `bootargs` environment variable.

Here, CPU core 5 is isolated. Check CPU information with `cat /proc/cpuinfo`; you can confirm big/little cores from the `cpu part` field. Core 5 is selected here; `d08` refers to A72, so a big core is isolated.
![CPU info](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-android14-binding-can-interrupts-to-cpu-core-en/1759199934892_f473e941_0ccd_4274_9aa5_bf8e8bbb8fa1.png)

## Binding Interrupt Affinity

Interrupts are bound to core 0 by default. Use `cat /proc/interrupts` to find the interrupt number corresponding to CAN (you can also see that interrupts occur on core 0). Bind the corresponding interrupt to the isolated CPU. You can first check the affinity with `cat /proc/irq/57/smp_affinity`; the default result is `FF`, but after setting the U-Boot environment variable to isolate the core, the result changes to `DF`, binary `1101 1111`, showing that core 5 is no longer used by default. Then run `echo 20 | tee /proc/irq/57/smp_affinity` to modify this attribute so that the CAN interrupt uses core 5 by default (`20` in binary is `0010 0000`).
![Interrupt affinity](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-android14-binding-can-interrupts-to-cpu-core-en/1759199935239_3687a03e_b3a3_4aca_8f72_ba62725c5573.png)

## Binding Process Affinity

Use `ps` to find the PID of the corresponding process, then bind the process to the isolated CPU with `taskset -p 20 8716`. As shown in the figure below, after execution, the process affinity changes from `df` to `20`.
![Process affinity](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-android14-binding-can-interrupts-to-cpu-core-en/1759199935464_2579cfa9_c1c2_4a7f_bd59_e5b66518f902.png)
