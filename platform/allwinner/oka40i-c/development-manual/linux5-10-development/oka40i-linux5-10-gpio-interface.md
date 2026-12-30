# OKA40I GPIO Interface Application Note (Linux 5.10)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 5.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/11/2023 | V1.0 | Initial Version |

## Overview

This document introduces how to use GPIO on the OKA40i-C development board; users can refer to it for operation.

## GPIO Multiplexing Control

The configuration method is to leave the pin unconfigured; by default, the system uses unconfigured pins as GPIOs.

Taking PI18 as an example, first determine where PI18 is configured: searching the device tree shows that `uart2` uses PI18. Remove the `uart2` configuration so PI18 is left unconfigured.

Path: `device/config/chips/a40i_h/configs/OKA40i-C/linux-5.10/board-lvds.dts` (LVDS configuration used as an example here)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-gpio-interface/1719472560654_9a1b80aa_8e71_4497_900a_9a32b698e494.png)

As shown above, disable the original configuration occupying PI18 so it can be used as a GPIO.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-gpio-interface/1719472561097_6e41d78d_0a2f_4b3f_8c8c_03b315169777.png)

As shown above, disable `uart2`; PI18 now has no configuration, so you can package the image directly from the compiled source to test, exporting and controlling this GPIO in the system.

Test:

GPIO pin value = (n - 1) * 32 + x (n is the letter index: A = 1, B = 2, and so on, I = 9; x is the index within the bank). So PI18 corresponds to (9 - 1) x 32 + 18 = 274.

```text
PI18set as output:
# echo 274 > /sys/class/gpio/export
# echo out > /sys/class/gpio/gpio274/direction //set to output mode
# echo 1 > /sys/class/gpio/gpio274/value //measure the voltage of PI18 with a multimeter; it should be high
# echo 0 > /sys/class/gpio/gpio274/value //measure the voltage of PI18 with a multimeter; it should be low
PI18set as input:
# echo 274 > /sys/class/gpio/export
# echo in > /sys/class/gpio/gpio274/direction //set to input mode
unexport from the system
# echo 274 > /sys/class/gpio/unexport
```
