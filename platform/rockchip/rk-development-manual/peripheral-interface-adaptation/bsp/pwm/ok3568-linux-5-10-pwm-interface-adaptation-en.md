# OK3568 Linux 5.10 PWM Interface Adaptation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 03/02/2026 | V1.0 | Initial release |

## Overview

This article introduces how to use PWM on the OK3568 series development board. Users can refer to the document for operation. Intended Use This article is mainly applicable to the Linux 5.10 operating system on the Forlinx OK3568 series platform. Other platforms can also refer to it, but there may be differences between different versions of different platforms, and customers need to modify them on their own to suit their own use.

# 1. Use of PWM
## 1.1 Add a new PWM
### 1.1.1 View the Pin Multiplexing Table
You can learn how to view the contents of the table by referring to [Detailed Guide to the Pin Multiplexing Reference Table](https://forlinx-book.yuque.com/rh74yu/rock/el58gkruiqaobnk6). (Click on the blue text to jump)

This section uses the OK3568-C development board as an example. First, you need to check /Hardware Information/1-Manual/1-FET3568-C Pin Multiplexing Reference Table 20250331.xlsx and select the PWM pin you want to use. Here, we use adding PWM12 as an example.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pwm/ok3568-linux-5-10-pwm-interface-adaptation-en/1770086739989_fee64deb_4532_477a_a829_c3c25d6edcc0.png)

From the pin multiplexing table, it can be seen that the device tree pin name corresponding to the pin used by pwm12 is RK_PB7, which is used as the uart3_TX function by default on the development board. Now, to change it to the pwm function, the device tree needs to be modified.

### 1.1.2 Modifying the Device Tree
Device tree file path corresponding to OK3568-C:

**OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/rk3568-pinctrl.dtsi**

**OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi  **

The pin definition for pwm12 can be found in rk3568-pinctrl.dtsi:

```plain
pwm12 {
                /omit-if-no-ref/
                pwm12m0_pins: pwm12m0-pins {
                        rockchip,pins =
                                /* pwm12_m0 */
                                <3 RK_PB7 2 &pcfg_pull_none>;
                };

                /omit-if-no-ref/
                pwm12m1_pins: pwm12m1-pins {
                        rockchip,pins =
                                /* pwm12_m1 */
                                <4 RK_PC5 1 &pcfg_pull_none>;
                };
        };

```

Modify the OK3568-C-common.dtsi device tree to add the &pwm12 node:

```plain
&pwm12 {
        status = "okay";
};
```

Disable other places that use the PWM12 pin:

```plain
&uart3 {
        status = "disabled";
        pinctrl-names = "default";
        pinctrl-0 = <&uart3m1_xfer>;
};
```

After making the changes, save the configuration, recompile the kernel, and flash the newly generated boot.img to the board.

For specific instructions, please refer to the two sections [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](about:blank). (Click on the blue text to go to the link)

### 1.1.3 Development Board Testing
After updating the image, enter the following command in the command line to view PWM usage:

```plain
root@OK3568-buildroot:~# cat /sys/kernel/debug/pwm
platform/fe700020.pwm, 1 PWM device
 pwm-0   (lvds-backlight      ): requested enabled period: 20000 ns duty: 15686 ns polarity: normal

platform/fe700000.pwm, 1 PWM device
 pwm-0   ((null)              ): period: 0 ns duty: 0 ns polarity: normal

platform/fe6e0010.pwm, 1 PWM device
 pwm-0   (dsi1-backlight      ): requested enabled period: 20000 ns duty: 15686 ns polarity: normal

platform/fdd70030.pwm, 1 PWM device
 pwm-0   (edp-backlight       ): requested period: 20000 ns duty: 0 ns polarity: normal
```

fe700000.pwm is the newly added pwm12, which is currently not in use. The pwm output of a 1K square wave can be controlled through the following command:

```plain
root@OK3568-buildroot:~# cd /sys/class/pwm/pwmchip2
root@OK3568-buildroot:/sys/class/pwm/pwmchip2# echo 0 > export
root@OK3568-buildroot:/sys/class/pwm/pwmchip2# cd pwm0
root@OK3568-buildroot:/sys/class/pwm/pwmchip2/pwm0# echo 1000000 > period
root@OK3568-buildroot:/sys/class/pwm/pwmchip2/pwm0# echo 500000 > duty_cycle
root@OK3568-buildroot:/sys/class/pwm/pwmchip2/pwm0# echo 1 > enable
```
