# OK3506 6.1.99 Buildroot PWM Capture Test

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/05/2025 | V1.0 | Initial release |

## Overview

Based on OK3506J-S Linux 6.1.99 + Qt 5.15.11 User Materials R2, this document uses registers to test PWM capture. The main reference is [Rockchip_Developer_Guide_Linux_PWM_CN.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2025/pdf/27181473/1748222668365-2d1f54f1-2aa1-49ae-92df-ecd8bb190ffd.pdf).

The Linux 6.1.99 system is configured by default; the sysfs interface can be called directly to read the period and duty cycle of the input PWM signal.

## PWM Capture Usage

### 1. Kernel and Device Tree Modification

Device tree file: `OK3506_Linux_Source_emmc/kernel-6.1/arch/arm/boot/dts/OK3506-S-common.dtsi`

![PWM device tree configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-pwm-capture-test-en/1748223044962_e8330352_f879_4b30_bbee_f092a1c317d0.png)

The test uses `pwm0_4ch_2`, which is already configured in the device tree by default. Other devices must be prevented from claiming it; here the backlight claim can simply be commented out. Refer to the patch below:

```text
diff --git a/arch/arm/boot/dts/OK3506-S-common.dtsi b/arch/arm/boot/dts/OK3506-S-common.dtsi
index 2f1243dc0..0ed7d26c5 100644
--- a/arch/arm/boot/dts/OK3506-S-common.dtsi
+++ b/arch/arm/boot/dts/OK3506-S-common.dtsi
@@ -171,7 +171,7 @@ regulator-state-mem {
        rgb_panel: panel {
                compatible = "simple-panel";
                bus-format = <MEDIA_BUS_FMT_RGB888_1X24>;
-               backlight = <&backlight>;
+               //backlight = <&backlight>;
                status = "disabled";
 
                display-timings {
@@ -201,7 +201,7 @@ panel_in_rgb: endpoint {
                };
        };
 
-       backlight: backlight {
+       /*backlight: backlight {
                compatible = "pwm-backlight";
                pwms = <&pwm0_4ch_2 0 25000 0>;
                brightness-levels = <
@@ -240,7 +240,7 @@ backlight: backlight {
                >;
                default-brightness-level = <200>;
                status = "okay";
-       };
+       };*/
 };
 
 &wdt0{
@@ -465,7 +465,7 @@ &display_subsystem {
        dsi_panel: panel@0 {
                compatible = "simple-panel-dsi";
                reg = <0>;
-               backlight = <&backlight>;
+               //backlight = <&backlight>;
                prepare-delay-ms = <60>;
                reset-delay-ms = <60>;
                init-delay-ms = <60>;
(END)
```

### 2. PWM Capture Test

For the test, short the PWM and GND lines of the peer device to the RK3506.

#### Test with a 1 kHz Square Wave

Configure the PWM square-wave output on the peer device:

![1 kHz square wave configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-pwm-capture-test-en/1748419362830_0731037f_0830_4cde_af77_6a2663e2042e.png)

Oscilloscope view:

![1 kHz square wave on the oscilloscope](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-pwm-capture-test-en/1748419377331_6d0caf91_703a_4dce_bf52_379358e56f4d.png)

RK3506 capture side:

```text
root@ok3506-buildroot:/# cd /sys/class/pwm/pwmchip0/
root@ok3506-buildroot:/sys/class/pwm/pwmchip1# echo 0 > export
root@ok3506-buildroot:/sys/class/pwm/pwmchip0#cd pwm0
root@ok3506-buildroot:/sys/class/pwm/pwmchip0/pwm0# cat capture
```

![1 kHz capture result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-pwm-capture-test-en/1748419388066_f3a60407_3457_4a6e_8923_0235689508a3.png)

#### Test with a 100 kHz Square Wave

Configure the PWM square-wave output on the peer device:

![100 kHz square wave configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-pwm-capture-test-en/1748419409075_3ce5e289_8b6d_4d84_bc03_27d2eeab51fb.png)

Oscilloscope view:

![100 kHz square wave on the oscilloscope](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-pwm-capture-test-en/1748419428080_f07021a9_2399_44c2_a88c_f0de159bf2e0.png)

RK3506 capture side:

![100 kHz capture result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-pwm-capture-test-en/1748419451412_632b3c63_f493_4d80_8416_fa91f1e53eb1.png)
