# OK3562 Linux 5.10.198 Using PCAL6524 Interrupts and Export Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/07/2025 | V1.0 | Initial release |

## Background

When the available IOs are insufficient, an IO expander chip is needed. The default device tree configuration only supports output control. This document adds the interrupt function of the IO expander so it can be configured as an input.

Based on OK3562-C Linux 5.10.198 + Qt 5.15.10 User Materials R1, it explains how to use interrupts as inputs on top of the existing device tree, and how to export and control output levels through sysfs.

## Implementation

### 1. Add a Configuration Option to OK3562_Linux_defconfig

```text
diff --git a/arch/arm64/configs/OK3562_Linux_defconfig b/arch/arm64/configs/OK3562_Linux_defconfig
index f978daea4..4e0570d29 100644
--- a/arch/arm64/configs/OK3562_Linux_defconfig
+++ b/arch/arm64/configs/OK3562_Linux_defconfig
@@ -285,6 +285,7 @@ CONFIG_GPIO_SYSFS=y
 CONFIG_GPIO_GENERIC_PLATFORM=y
 CONFIG_GPIO_SYSCON=y
 CONFIG_GPIO_PCA953X=y                         // Existing configuration
+CONFIG_GPIO_PCA953X_IRQ=y                     // Newly added configuration
 CONFIG_POWER_RESET_GPIO=y
 CONFIG_POWER_RESET_GPIO_RESTART=y
 CONFIG_SYSCON_REBOOT_MODE=y
```

### 2. Add the Interrupt Pin in the Device Tree

Configure the pin according to the actual hardware:

```text
@@ -676,9 +677,9 @@
         extio: pcal6524@22 {
         compatible = "nxp,pcal6524";
         reg = <0x22>;
         interrupt-parent = <&gpio0>;
         interrupts = <RK_PC5 IRQ_TYPE_EDGE_FALLING>;
         gpio-controller;
-        pinctrl-0 = <&extio_int_gpio>;
+        pinctrl-0 = <&extio_int_gpio &extio_rst_gpio>;
         pinctrl-names = "default";
         #gpio-cells = <2>;
         status = "okay";
@@ -939,13 +940,18 @@
 
        extio {
         extio_int_gpio: extio-int-gpio {
                      rockchip,pins = <0 RK_PC5 RK_FUNC_GPIO &pcfg_pull_up>;
         };
 
                extio_rst_gpio: extio-rst-gpio {
-                     rockchip,pins = <0 RK_PC4 RK_FUNC_GPIO &pcfg_pull_none>;
+                     rockchip,pins = <0 RK_PC4 RK_FUNC_GPIO &pcfg_output_high_pull_up>;
                };
     };
```

### 3. Configure Pins Using the IO Expander in the Device Tree

Output configuration for LEDs:

```text
leds: leds {
        compatible = "gpio-leds";
        pinctrl-names = "default";
        pinctrl-0 =<&work_led_gpio>;
        work_led1: work {
            gpios = <&gpio0 RK_PA0 GPIO_ACTIVE_HIGH>;
            linux,default-trigger = "heartbeat";
        };
		work_led2: kernel-work {
            gpios = <&extio EXTIO_GPIO_P15 GPIO_ACTIVE_LOW>;
            linux,default-trigger = "heartbeat";
        };
		net: network {
            gpios = <&extio EXTIO_GPIO_P16 GPIO_ACTIVE_LOW>;
			 default-state = "off";
            linux,default-trigger = "none";
        };
		app: appwork {
            gpios = <&extio EXTIO_GPIO_P17 GPIO_ACTIVE_LOW>;
			default-state = "off";
            linux,default-trigger = "none";
        };
```

Input configuration for keys:

```text
keys:keys {
		 compatible = "gpio-keys";
		 pinctrl-names = "default";
		 pinctrl-0 =<&net_key_gpio>;
			net_key:net_key  {
				label = "NET";
				linux,code = <1>;
 				gpios = <&gpio0 RK_PB0 GPIO_ACTIVE_LOW>;
 				//gpio-key,wakeup;
 				};
			DI1: DI1 {
				label = "DI1";
				linux,code = <2>;
 				gpios = <&extio EXTIO_GPIO_P00 GPIO_ACTIVE_LOW>;
 				};
			DI2: DI2 {
				label = "DI2";
				linux,code = <3>;
 				gpios = <&extio EXTIO_GPIO_P01 GPIO_ACTIVE_LOW>;
 				};
			DI3: DI3 {
				label = "DI3";
				linux,code = <4>;
 				gpios = <&extio EXTIO_GPIO_P02 GPIO_ACTIVE_LOW>;
 				};
```

Compile the image and flash it to the board.

### 4. Check Whether the Interrupt Was Created

```text
root@ok3562:/# cat proc/interrupts
```

![Interrupt list showing pcal6524](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-linux-5-10-198-using-pcal6524-interrupts-and-export-configuration-en/1753840357037_63e0bc19_bddd_4e53_9d31_bab9dc7a6431.png)

The interrupt for `pcal6524` on `i2c1` has been generated, so the interrupt configuration is complete.

### 5. Export and Control IO Through sysfs

After `pcal6524` loads normally, its control nodes appear in sysfs:

```text
root@ok3562:/# cd /sys/class/gpio/
root@ok3562:/sys/class/gpio# ls
export     gpiochip128  gpiochip487  gpiochip64  unexport
gpiochip0  gpiochip32   gpiochip511  gpiochip96
```

Here `gpiochip487` is the node for `pcal6524`.

First open `kernel-5.10/include/dt-bindings/pinctrl/rockchip.h`:

![IO pin header definitions](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-linux-5-10-198-using-pcal6524-interrupts-and-export-configuration-en/1753840639597_6467dba8_2861_4d6b_be42_85d77f0f1ee2.png)

This section defines the IO pins in the header file. Here we want to export P04; pins already claimed by the device tree cannot be exported.

```text
root@ok3562:/sys/class/gpio# export 491 > export
sh: export: `491': not a valid identifier
root@ok3562:/sys/class/gpio# echo 491 > export
root@ok3562:/sys/class/gpio# ls
export   gpiochip0    gpiochip32   gpiochip511  gpiochip96
gpio491  gpiochip128  gpiochip487  gpiochip64   unexport
root@ok3562:/sys/class/gpio# cd gpio491
root@ok3562:/sys/class/gpio/gpio491# ls
active_low  device  direction  edge  power  subsystem  uevent  value
root@ok3562:/sys/class/gpio/gpio491# cat value
0
root@ok3562:/sys/class/gpio/gpio491#
```
