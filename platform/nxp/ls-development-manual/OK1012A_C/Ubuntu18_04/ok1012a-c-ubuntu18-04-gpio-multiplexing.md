# OK1012A-C Ubuntu 18.04 GPIO Multiplexing

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx LS1012 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/03/2024 | V1.0 | Initial Version |

## **1.1 LS1012 GPIO Overview**

### 1.1.1 GPIO Overview

LS1012 has two GPIO banks:

| Module Name | Module Base Address | Supported Pins | Number of Ports |
| --- | --- | --- | --- |
| GPIO1 | 0x230_0000 | 0:31 | 32 |
| GPIO2 | 0x231_0000 | 0:7   9:17 | 17 |

GPIO functions are usually multiplexed with other functions. In this context, "supported" means that any pin multiplexing configuration can select the GPIO function. For details on signal multiplexing, refer to the signal chapter.

Of the 32 GPIO1 pins and 17 GPIO2 pins, some implementations may restrict certain pins to input-only, output-only, or reserved.

+ Output-only pins: GPIO1 [0], GPIO1 [4], GPIO1 [5], GPIO1 [11], GPIO1 [12], GPIO1 [20], GPIO1 [23], GPIO1 [29], GPIO1 [31], GPIO2 [0], and GPIO2 [15]
+ Input-only pins: GPIO2 [17]
+ Reserved pins: GPIO2 [8]

If a pin is configured as an input, it can optionally generate an interrupt when a change is detected. If a pin is configured as an output, it can be individually configured as open-drain or fully active output.

The GPIO unit includes the following features:

+ Supports 32 general-purpose input/output ports
+ All signals are high-impedance during reset
+ Open-drain capability on all ports
+ All ports can optionally generate an interrupt on a state change
+ Ports can be multiplexed with other functional signals

### 1.1.2 Register Description

GPIO memory map

GPIO1 base address: 230_0000h

GPIO2 base address: 231_0000h

| Offset | Register Name | Bit Width | Access | Reset Value |
| --- | --- | --- | --- | --- |
| 0h | GPIO direction register (GPDIR) | 32 | RW | 0000_0000h |
| 4h | GPIO open drain register (GPODR) | 32 | RW | 0000_0000h |
| 8h | GPIO data register (GPDAT) | 32 | RW | 0000_0000h |
| Ch | GPIO interrupt event register (GPIER) | 32 | W1C | See description |
| 10h | GPIO interrupt event register (GPIER) | 32 | RW | 0000_0000h |
| 14h | GPIO interrupt control register (GPICR) | 32 | RW | 0000_0000h |

## **1.2 GPIO Multiplexing**

This section uses multiplexing the TDO and TCK pins of JTAG as GPIO as an example. Due to the special nature of these pins, hardware modifications are required; other GPIO pins can be configured directly without hardware changes. Always refer to the pin description in the chip manual as the final authority.

The base board schematic is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1012A_C/Ubuntu18_04/ok1012a-c-ubuntu18-04-gpio-multiplexing/1721983153301_75f19ea4_71f7_4da8_b827_22b1ceedd70b.png)

### 1.2.1 RCW Configuration

LS1012 RCW file path:

OK10xx-linux-fs/flexbuild/packages/firmware/rcw/ls1012ardb/R_SPNH_3508/rcw_1000_default.rcw

Search for the RCW fields corresponding to TDO and TCK in the CPU reference manual, *QorIQ LS1012A Reference Manual*, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1012A_C/Ubuntu18_04/ok1012a-c-ubuntu18-04-gpio-multiplexing/1721983200796_002f53fa_a8da_4614_991b_6365e2f922b9.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1012A_C/Ubuntu18_04/ok1012a-c-ubuntu18-04-gpio-multiplexing/1721983216206_4b2c2cc9_5d7d_4a99_9320_426704714a3e.png)

Below the table there is a note stating that if the JTAG enable pin is high, this pin cannot be used as GPIO; you need to pull this pin low in hardware, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1012A_C/Ubuntu18_04/ok1012a-c-ubuntu18-04-gpio-multiplexing/1721983260920_c3074af1_d180_4d5f_b342_76bb29d2e222.png)

According to the CPU manual, when the RCW field `UART2_BASE_DATA` is 0, the TDO and TCK signals are multiplexed as GPIO1[8] and GPIO1[6].

```text

UART2_BASE_DATA=0

```

After the modification, compile the firmware separately, replace the image, and reflash.

### 1.2.2 Verification on the Development Board

```text

root@localhost:~# ls /sys/class/gpio
export    gpiochip448  gpiochip480  unexport

```

After running the commands above, two gpiochip instances appear; the usual mapping is:

gpiochip480 corresponds to gpio1[]

gpiochip448 corresponds to gpio2[]

To verify an individual pin, simply add its index, i.e. `gpio1[x] = gpiochip480 + x`

The gpiochip numbers of the two pins to be tested are:

| Pin | Pin Name | GPIO1[] | gpiochipx |
| --- | --- | --- | --- |
| 4 | PROC TCK | GPIO1[6] | gpiochip486 |
| 6 | PROC TDO | GPIO1[8] | gpiochip488 |

GPIO Test

```text

root@localhost:~# echo 486 > /sys/class/gpio/export  //export the GPIO
root@localhost:~# echo 488 > /sys/class/gpio/export
root@localhost:~# echo out > /sys/class/gpio/gpio486/direction
root@localhost:~# echo out > /sys/class/gpio/gpio488/direction
root@localhost:~# ls /sys/class/gpio
export  gpio486  gpio488  gpiochip448  gpiochip480  unexport
root@localhost:~# echo 1 > /sys/class/gpio/gpio486/value
root@localhost:~# cat /sys/class/gpio/gpio486/value
1
root@localhost:~# echo 0 > /sys/class/gpio/gpio486/value
root@localhost:~# cat /sys/class/gpio/gpio486/value
0
root@localhost:~# echo 1 > /sys/class/gpio/gpio488/value
root@localhost:~# cat /sys/class/gpio/gpio488/value
1
root@localhost:~# echo 0 > /sys/class/gpio/gpio488/value
root@localhost:~# cat /sys/class/gpio/gpio488/value
0

```
