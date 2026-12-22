# OK3568 4.19.206 Controlling GPIO in U-Boot 

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/02/2025 | V1.0 | Initial release |

## Overview

Method for Controlling GPIO in U-Boot

## Controlling GPIO in the U-Boot Stage
Sample code

```shell
#include <asm/gpio.h>
gpio_request(19,"enable");
gpio_direction_output(19,0);
gpio_free(19);
```

Here 19 is the calculated GPIO number, computed as follows:

> Taking GPIO4C6 as an example:
>
> A-D correspond to 1-4: A=1, B=2, C=3, D=4.
>
> GPIOn_xy =n × 32 + (x - 1) × 8 + y
>
> GPIO4_C6=4 × 32 + (3 - 1) × 8 + 6 =150
>

Its control sequence is related to the U-Boot loading sequence.

The degree of U-Boot source openness varies across our platforms; generally, control is achieved in a
OK3568 4.19.206：u-boot/board/rockchip/ok3568/ok3568.c    
OK3568 5.10.160：u-boot/board/forlinx/ok3568/ok3568.c    
similar source file location, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/uboot/ok3568-4-19-206-uboot-controlling-gpio-en/1739000775120_8cb2a492_6d34_42ce_a435_49618d337b5f.png)

If the platform you are using does not have the corresponding .c file, please contact our sales & technical support engineers to obtain a modified uboot.img for testing.


Note: Before U-Boot, there is a boot0 stage defined by Rockchip; U-Boot is the earliest software-controllable stage. Typically, users want to control GPIO in U-Boot so that the pin is at the required high/low level when the hardware powers on. However, in most cases U-Boot-stage control cannot fully achieve this goal either. The GPIO level during boot0 cannot be controlled. If a pin must be high or low at power-on by default, check the pin reset state in the Forlinx-provided Pin Function Reference Table during hardware design and select pins whose default level meets your requirement.
