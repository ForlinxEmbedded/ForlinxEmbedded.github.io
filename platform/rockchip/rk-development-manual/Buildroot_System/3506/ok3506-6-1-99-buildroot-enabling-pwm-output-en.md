# OK3506 6.1.99 Buildroot Enabling PWM Output

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/02/2026 | V1.0 | Initial release |

## 1. Introduction

This document describes how to bring out a PWM signal required by a user to connect their own device. It uses multiplexing `VO_LCDC_D2` (GPIO1_D1) as `pwm0_4ch_1` (PWM0_CH1) to drive a PWM buzzer as an example.

## 2. Modification Method

### 2.1 Using PWM for a Buzzer

#### 2.1.1 Check the Pin Configuration

```text
forlinx@Ubuntu:~/work/OK3506-linux-source$ vi kernel/arch/arm/boot/dts/rk3506-pinctrl-rmio.dtsi
...
rm_io29_pwm0_ch1: rm-io29-pwm0-ch1 {
                        rockchip,pins =
                                <1 RK_PD1 46 &pcfg_pull_none_drv_level_1>;
                };
...
```

#### 2.1.2 Modify the Device Tree

```text
diff --git a/arch/arm/boot/dts/OK3506-S-common.dtsi b/arch/arm/boot/dts/OK3506-S-common.dtsi
index 4c6f947ee..381e7603a 100644
--- a/arch/arm/boot/dts/OK3506-S-common.dtsi
+++ b/arch/arm/boot/dts/OK3506-S-common.dtsi
@@ -206,6 +206,14 @@ panel_in_rgb: endpoint {
                };
        };
 
+       beeper {
+               compatible = "pwm-beeper";
+               pwms = <&pwm0_4ch_1 0 25000 0>;
+               brightness-levels = <0 10 20 30 40 50 60 100 200 255>;
+               default-brightness-level = <2>;
+                status = "okay";
+       };
+
        backlight: backlight {
                compatible = "pwm-backlight";
                pwms = <&pwm0_4ch_2 0 25000 0>;
@@ -452,6 +460,12 @@ &pwm0_4ch_2 {
        status = "okay";
 };
 
+&pwm0_4ch_1 {
+        pinctrl-names = "active";
+        pinctrl-0 = <&rm_io29_pwm0_ch1>;
+        status = "okay";
+};
+
 &rga2 {
        status = "okay";
 };
@@ -648,7 +662,7 @@ rgb_pins: rgb-pins {
                                /* vo_lcdc_d1 */
                                <1 RK_PD2 1 &pcfg_pull_none>,
                                /* vo_lcdc_d2 */
-                               <1 RK_PD1 1 &pcfg_pull_none>,
+//                             <1 RK_PD1 1 &pcfg_pull_none>,
                                /* vo_lcdc_d3 */
                                <1 RK_PD0 1 &pcfg_pull_none>,
                                /* vo_lcdc_d4 */
```

#### 2.1.3 Configure the Driver

```text
forlinx@Ubuntu:~/work/3506/git/OK3506-linux-source$ ./build.sh kconfig
> Device Drivers > Input device support > Miscellaneous devices
Select: PWM beeper support
```

![PWM beeper support in kernel config](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-enabling-pwm-output-en/1770600109922_badcd084_d293_49cc_9211_72acae621644.png)

Save and exit after configuration, then build with `./build.sh`.

### 2.2 Bringing Out PWM Only

In step 2 of section 2.1, add only `&pwm0_4ch_1`; do not add the `beeper` node and do not perform step 3 (driver configuration). The PWM is then available on its own without being assigned a specific function.

## 3. Verification on the Development Board

1. Check the current PWM node mapping:

```text
root@ok3506-buildroot:/# cat /sys/kernel/debug/pwm
platform/ff932000.pwm, 1 PWM device
 pwm-0   (backlight           ): requested enabled period: 25000 ns duty: 19607 ns polarity: normal

platform/ff931000.pwm, 1 PWM device
 pwm-0   (beeper              ): requested period: 25000 ns duty: 0 ns polarity: normal		// beeper means it is claimed by the beeper driver

platform/ff930000.pwm, 1 PWM device
 pwm-0   (vdd-cpu             ): requested enabled period: 5000 ns duty: 2550 ns polarity: inverse
root@ok3506-buildroot:/# ls /sys/class/pwm/
pwmchip0  pwmchip1  pwmchip2
root@ok3506-buildroot:/# ls -la /sys/class/pwm/pwmchip0/
total 0
drwxr-xr-x 3 root root    0 Nov  1 18:30 .
drwxr-xr-x 3 root root    0 Nov  1 18:30 ..
lrwxrwxrwx 1 root root    0 Nov  1 18:33 device -> ../../../ff930000.pwm
--w------- 1 root root 4096 Nov  1 18:33 export
-r--r--r-- 1 root root 4096 Nov  1 18:33 npwm
drwxr-xr-x 2 root root    0 Nov  1 18:33 power
lrwxrwxrwx 1 root root    0 Nov  1 18:33 subsystem -> ../../../../../class/pwm
-rw-r--r-- 1 root root 4096 Nov  1 18:30 uevent
--w------- 1 root root 4096 Nov  1 18:33 unexport
root@ok3506-buildroot:/# ls -la /sys/class/pwm/pwmchip1/
total 0
drwxr-xr-x 3 root root    0 Nov  1 18:30 .
drwxr-xr-x 3 root root    0 Nov  1 18:30 ..
lrwxrwxrwx 1 root root    0 Nov  1 18:33 device -> ../../../ff931000.pwm
--w------- 1 root root 4096 Nov  1 18:33 export
-r--r--r-- 1 root root 4096 Nov  1 18:33 npwm
drwxr-xr-x 2 root root    0 Nov  1 18:33 power
lrwxrwxrwx 1 root root    0 Nov  1 18:33 subsystem -> ../../../../../class/pwm
-rw-r--r-- 1 root root 4096 Nov  1 18:30 uevent
--w------- 1 root root 4096 Nov  1 18:33 unexport
root@ok3506-buildroot:/# ls -la /sys/class/pwm/pwmchip2/
total 0
drwxr-xr-x 3 root root    0 Nov  1 18:30 .
drwxr-xr-x 3 root root    0 Nov  1 18:30 ..
lrwxrwxrwx 1 root root    0 Nov  1 18:33 device -> ../../../ff932000.pwm
--w------- 1 root root 4096 Nov  1 18:33 export
-r--r--r-- 1 root root 4096 Nov  1 18:33 npwm
drwxr-xr-x 2 root root    0 Nov  1 18:33 power
lrwxrwxrwx 1 root root    0 Nov  1 18:33 subsystem -> ../../../../../class/pwm
-rw-r--r-- 1 root root 4096 Nov  1 18:30 uevent
--w------- 1 root root 4096 Nov  1 18:33 unexport 
```

- `pwmchip0` -> `ff930000.pwm` -> `pwm0_4ch_0`
- `pwmchip1` -> `ff931000.pwm` -> `pwm0_4ch_1` -> newly brought out PWM
- `pwmchip2` -> `ff932000.pwm` -> `pwm0_4ch_2`

2. Test the PWM.

**If only the PWM is brought out, without binding the buzzer function:**

```text
root@ok3506-buildroot:/# cat /sys/kernel/debug/pwm
platform/ff932000.pwm, 1 PWM device
 pwm-0   (backlight           ): requested enabled period: 25000 ns duty: 19607 ns polarity: normal

platform/ff931000.pwm, 1 PWM device
 pwm-0   ((null)              ): period: 0 ns duty: 0 ns polarity: normal		// null means no driver claims it

platform/ff930000.pwm, 1 PWM device
 pwm-0   (vdd-cpu             ): requested enabled period: 5000 ns duty: 1400 ns polarity: inverse
```

The PWM can be controlled directly with commands:

```text
root@ok3506-buildroot:/# echo 0 > /sys/class/pwm/pwmchip1/export
root@ok3506-buildroot:/# ls /sys/class/pwm/pwmchip1/						// pwm0 visible means export succeeded
device  export  npwm  power  pwm0  subsystem  uevent  unexport    
root@ok3506-buildroot:/# echo 20000 > /sys/class/pwm/pwmchip1/pwm0/period
                                                                      // Period 20000 ns = 20 ms
root@ok3506-buildroot:/# echo 10000 > /sys/class/pwm/pwmchip1/pwm0/duty_cycle
                                                                      // Duty cycle 50%
root@ok3506-buildroot:/# echo normal > /sys/class/pwm/pwmchip1/pwm0/polarity	// Normal polarity
root@ok3506-buildroot:/# echo 1 > /sys/class/pwm/pwmchip1/pwm0/enable			// Enable PWM output
root@ok3506-buildroot:/# echo 0 > /sys/class/pwm/pwmchip1/pwm0/enable			// Disable PWM output
```

**If the PWM is used for the buzzer function:**

`pwmchip1` (`ff931000.pwm`) is enabled and bound to the beeper driver. Controlling the PWM directly with commands then returns an error:

```text
root@ok3506-buildroot:/# echo 0 > /sys/class/pwm/pwmchip1/export
sh: echo: write error: Device or resource busy
```

You must first unbind the PWM from the beeper driver:

```text
# 1. Confirm the beeper driver path and the bound device name (record the output device name, usually beeper)
ls /sys/bus/platform/drivers/pwm-beeper/

# 2. Unbind the beeper device (release the PWM channel; if the device name is not beeper, use the output of the previous step)
echo beeper > /sys/bus/platform/drivers/pwm-beeper/unbind
```

Then export and control the PWM channel:

```text
root@ok3506-buildroot:/# echo 0 > /sys/class/pwm/pwmchip1/export
root@ok3506-buildroot:/# ls /sys/class/pwm/pwmchip1/						// pwm0 visible means export succeeded
device  export  npwm  power  pwm0  subsystem  uevent  unexport    
root@ok3506-buildroot:/# echo 20000 > /sys/class/pwm/pwmchip1/pwm0/period
                                                                      // Period 20000 ns = 20 ms
root@ok3506-buildroot:/# echo 10000 > /sys/class/pwm/pwmchip1/pwm0/duty_cycle
                                                                      // Duty cycle 50%
root@ok3506-buildroot:/# echo normal > /sys/class/pwm/pwmchip1/pwm0/polarity	// Normal polarity
root@ok3506-buildroot:/# echo 1 > /sys/class/pwm/pwmchip1/pwm0/enable			// Enable PWM output
root@ok3506-buildroot:/# echo 0 > /sys/class/pwm/pwmchip1/pwm0/enable			// Disable PWM output
```
