# OK3562 Linux 5.10.198 PWM Capture Test

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 17/03/2026 | V1.0 | Initial release |

## Overview

This article primarily tests the PWM capture function of systems running kernel version 5.10.198. Intended Use This article is based on the OK3562-C_Linux5.10.198_User Information_R2 version test, and other systems with 5.10.198 kernels can refer to it.

# PWM Capture Usage
## 1. Kernel and Device Tree Modifications
### DTS Modification
Device Tree Path: kernel/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi

<font style="color:rgb(38, 38, 38);"> Here, the PWM5 that has already been configured by default in the device tree is used for testing. It is necessary to prevent other devices from occupying it. Here, the backlight occupancy can be directly commented out. You can refer to the following patch for modification: </font>

```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi
index 0fa2a014d..f658e2aba 100644
--- a/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi
@@ -245,7 +245,7 @@
        panel {
         compatible = "simple-panel";
         status = "disabled";
-        backlight = <&backlight>;
+       // backlight = <&backlight>;
                //power-supply = <&vcc3v3_lcd_n>;
         enable-delay-ms = <20>;
         prepare-delay-ms = <20>;
@@ -320,7 +320,7 @@
         };
     };

-       backlight: backlight {
+/*     backlight: backlight {
         compatible = "pwm-backlight";
         pwms = <&pwm5 0 20000 0>;
         brightness-levels = <
@@ -359,7 +359,7 @@
                        >;
         default-brightness-level = <200>;
                is-forlinx;
-    };
+    };*/

        pdm_codec: dummy-codec {
         status = "disabled";
@@ -467,7 +467,7 @@
         status = "okay";
         compatible = "simple-panel-dsi";
         reg = <0>;
-        backlight = <&backlight>;
+       // backlight = <&backlight>;
         reset-delay-ms = <60>;
         enable-delay-ms = <60>;
         prepare-delay-ms = <60>;
(END)
```

### Kernel Modifications
Since the PWM driver in Linux 5.10.198 is not configured with the capture function by default, you need to extract the following pwm.zip package to the kernel-5.10 path and recompile the kernel.

[pwm.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/22794272/1773725351529-c8c53af6-a562-438d-b916-0c3be0508cda.zip)

```plain
unzip pwm.zip -d kernel-5.10/
```

Execute ./build.sh kconfig and select the CONFIG_PWM_ROCKCHIP_ONESHOT option.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pwm/ok3562-linux-5-10-198-pwm-capture-test-en/1773884870846_aa2467c0_cdbb_4467_830c_e75b895e5e87.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pwm/ok3562-linux-5-10-198-pwm-capture-test-en/1773884881506_61aa3f1d_bb4a_4067_8942_45a2cc4de8f8.png)

Save the configuration, execute ./build.sh kernel to recompile the kernel, and update the generated boot.img.

## 2. PWM Capture Test
Here, we use the OK3568 and OK3562 development boards for testing. We short-circuit the PWMs used by the two boards, and make sure they share a common ground.

OK3568 outputs a 1K square wave:

```plain
root@OK3568-buildroot:~# cd /sys/class/pwm/pwmchip2
root@OK3568-buildroot:/sys/class/pwm/pwmchip2# echo 0 > export
root@OK3568-buildroot:/sys/class/pwm/pwmchip2# cd pwm0
root@OK3568-buildroot:/sys/class/pwm/pwmchip2/pwm0# echo 1000000 > period
root@OK3568-buildroot:/sys/class/pwm/pwmchip2/pwm0# echo 500000 > duty_cycle
root@OK3568-buildroot:/sys/class/pwm/pwmchip2/pwm0# echo 1 > enable
```

OK3562 as a capture:

```plain
root@ok3562:/# cd sys/class/pwm/pwmchip1/
root@ok3562:/sys/class/pwm/pwmchip1# echo 0 > export
root@ok3562:/sys/class/pwm/pwmchip1# cd pwm0/
root@ok3562:/sys/class/pwm/pwmchip1/pwm0# cat capture
1000010 500010
```
