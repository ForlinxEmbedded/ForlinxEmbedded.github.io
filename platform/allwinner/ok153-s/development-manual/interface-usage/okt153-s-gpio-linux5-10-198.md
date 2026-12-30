# OKT153-S GPIO Interface (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT153-S platforms running Linux 5.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This chapter applies to the t153-S eMMC version. Other development boards may refer to it.

## 1. Using a Function Pin as a Regular GPIO

The configuration method is to leave the pin unconfigured; by default, the system uses unconfigured pins as GPIOs.

First select a pin. This example uses PB0. Locate the device tree first:

device/config/chips/t153/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux.dts

![](https://cdn.nlark.com/yuque/0/2026/png/28753519/1784188594002-f7189967-25b0-4eee-a404-e040e397be3e.png)

PB0 is occupied by `spi3`; disable `spi`.

![](https://cdn.nlark.com/yuque/0/2026/png/28753519/1784188918942-a731a99d-5c9a-414a-b18b-94fb787b4623.png)

After making the change, perform a full build and package the image.

## 2. Testing

The GPIO number is calculated as `(n - 1) * 32 + x`, where `n` is the letter index (A = 1, B = 2, etc.; B corresponds to 2) and `x` is the pin number within the group. Therefore, PB0 corresponds to `(2 - 1) x 32 + 0 = 32`.

```text
Set PB0 as output:
echo 32 > /sys/class/gpio/export
echo out > /sys/class/gpio/gpio32/direction  //set to output mode
echo 1 > /sys/class/gpio/gpio32/value  //measure the voltage of PI18 with a multimeter; it should be low
 echo 0 > /sys/class/gpio/gpio32/value     //measure the voltage of PI18 with a multimeter; it should be low
Set PB0 as input:
cho 32 > /sys/class/gpio/export
echo in > /sys/class/gpio/gpio32/direction  //set to input mode
unexport from the system
echo 32 > /sys/class/gpio/unexport
```
