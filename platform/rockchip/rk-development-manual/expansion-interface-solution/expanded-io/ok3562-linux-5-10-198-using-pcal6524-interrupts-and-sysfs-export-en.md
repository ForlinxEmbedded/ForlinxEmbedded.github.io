# OK3562 Linux 5.10.198 Using PCAL6524 Interrupts and sysfs Export

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2025/07/25 | V1.0 | Initial release |

## Overview

Based on the OK3562-C Linux5.10.198 + Qt5.15.10 User Data R1, this document organizes how to use the IO expander chip with interrupts for inputs and how to export pins via sysfs to control output levels, on top of the original device tree.

## 1. Requirements
+ When the available GPIOs are insufficient, an IO expander chip is needed. The default device tree configuration supports only outputs; here we add interrupt support for inputs.

## 2. Implementation
### 1. Modify `OK3562_Linux_defconfig` to Add the Configuration
```c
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

### 2. Modify the Device Tree to Add the Interrupt Pin; configure it according to the actual pin used.
```c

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

### 3. Configure IO Expander Pins in the Device Tree
Output configuration (LED):

```c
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

Input configuration (button):

```c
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

Build the image and flash it to the board.

### 4. Check Whether an Interrupt Is Generated
```c
root@ok3562:/# cat proc/interrupts
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/expanded-io/ok3562-linux-5-10-198-using-pcal6524-interrupts-and-sysfs-export-en/d26_img001.png)

You can see that an interrupt has been generated for `pcal6524` on `i2c1`, completing the interrupt setup.

### 5. Export and Control IO via sysfs
After `pcal6524` loads normally, its control nodes appear in sysfs.

```c
root@ok3562:/# cd /sys/class/gpio/
root@ok3562:/sys/class/gpio# ls
export     gpiochip128  gpiochip487  gpiochip64  unexport
gpiochip0  gpiochip32   gpiochip511  gpiochip96
```

Here `gpiochip487` is the `pcal6524` node.

You can first check `kernel-5.10/include/dt-bindings/pinctrl/rockchip.h`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/expanded-io/ok3562-linux-5-10-198-using-pcal6524-interrupts-and-sysfs-export-en/d26_img002.png)

This is the header defining the IO pin numbers. Here we want to export P04; pins occupied by the device tree cannot be exported.

```c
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
