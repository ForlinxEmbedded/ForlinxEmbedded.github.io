# OK3568 4.19.193 Android 11 Video Stuttering During Heavy CAN Data Communication

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/10/2025 | V1.0 | Initial release |

## Overview

This guide provides a solution for video stuttering when the CAN bus handles heavy data communication.

## 1. Scenario

The customer's device plays videos smoothly under normal conditions. However, once a charging gun is plugged in, video playback becomes severely choppy, and it recovers immediately when the charging gun is unplugged.

![Scenario screenshot](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-video-stuttering-during-heavy-can-communication-en/1760510528842_ff18ce5a_669e_47f0_b474_b9d7928e2e32.png)

```shell
console:/ # cat /proc/interrupts |grep can
 53:          0          0          0      27918     GICv3  33 Level     can0
 54:          0          0          0          0     GICv3  34 Level     can1
 55:          0          0          0          0     GICv3  35 Level     can2
```

We therefore consider isolating CPU3. For example, suppose there are two tasks: A (Android system operation) and B (CAN interrupt reception). In the original firmware, all four cores handle both tasks A and B, which overloads CPU3 and causes task A to stutter. We therefore prevent CPU3 from handling task A and let it handle only task B. In this way, CPU3 will not be overloaded and will not affect the execution of task A.

## 3. Related Patches

```diff
diff --git a/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-android.dts b/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-android.dts
index f878e354d7..4efd1df7cf 100644
--- a/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-android.dts
+++ b/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-android.dts
@@ -9,7 +9,8 @@

 / {
         chosen: chosen {
-                bootargs = "earlycon=uart8250,mmio32,0xfe660000 console=ttyFIQ0";
+                // bootargs = "earlycon=uart8250,mmio32,0xfe660000 console=ttyFIQ0";
+                bootargs = "earlycon=uart8250,mmio32,0xfe660000 isolcpus=3 nohz_full=3 console=ttyFIQ0";
         };

         aliases {

```

## 4. Related Commands

### 4.1 Checking Which Core a Process Is Currently Running On

```shell
 #The number identifies the CPU core currently bound
 ok3568_r:/ # ps -eo pid,psr,comm |grep -w '3'
     3   0 [rcu_gp]
    26   3 [cpuhp/3]
    27   3 [migration/3]
    28   3 [ksoftirqd/3]
    29   3 [kworker/3:0-mm_percpu_wq]
    30   3 [kworker/3:0H]
    87   3 [kworker/3:1-events]
   266   2 android.hardware.drm@1.3-service.clearkey
   267   0 android.hardware.drm@1.3-service.widevine
   303   3 [kworker/3:1H-events_highpri]
 17865   1 [kworker/1:3-events_power_efficient]
 18100   1 [kworker/u8:3-events_unbound]
 19380   1 [kworker/u9:3]
```
