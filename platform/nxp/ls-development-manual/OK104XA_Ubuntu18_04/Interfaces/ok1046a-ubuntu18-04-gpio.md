# OK1046A Ubuntu 18.04 GPIO

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the OK1046A-C3 platform running Ubuntu 18.04. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/05/2022 | V1.0 | Initial Version |

## 1. RCW Overview

Since the LS104x series development boards use the Reset Configuration Word (RCW) configuration method, customers can conveniently define pin functions, i.e., implement pin multiplexing (PinMUX). The RCW file to modify is located in the `OK10xx-linux-fs` source tree. RCW path for the OK1046A-C3 platform:

OK10xx-linux-fs/flexbuild/packages/firmware/rcw/ls1046ardb/FORLINX/rcw_1800_qspiboot_1040_5506.rcw

RCW path for the OK1046A-C2 platform:

OK10xx-linux-

fs/flexbuild/packages/firmware/rcw/ls1046ardb/FORLINX/rcw_1800_qspiboot_1133_5a59.rcw

Suppose we want to change the EVDD IO domain voltage of LS1046A. According to *QorIQ LS1046A Reference Manual*, page 295 contains the following:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1046a-ubuntu18-04-gpio/1721976941861_608ef49f_1e1e_4933_a9d7_8b14cd2943cc.png)

We need to modify bits 439–440 of the RCW; the field is named `EVDD_VSEL` and configures the voltage of the EVDD IO domain.

Open the source file:

OK10xx-linux-fs/flexbuild/packages/firmware/rcw/ls1046ardb/FORLINX/rcw_1800_qspiboot_1040_5506.rcw (C3)

OK10xx-linux-fs/flexbuild/packages/firmware/rcw/ls1046ardb/FORLINX/rcw_1800_qspiboot_1133_5a59.rcw (C2)

Line 94 contains `EVDD_VSEL=0`

Thus `EVDD_VSEL` in our source RCW is set to binary `00`, i.e., the EVDD IO domain voltage is 1.8 V.

Can we also read the RCW settings of the SoM from the development board boot log? Yes! When the LS1046A development board powers on, the initial serial output is as follows:

```text

U-Boot 2018.03 (Oct 14 2021 - 08:51:24 +0800)

SoC:  LS1046AE Rev1.0 (0x87070010)
Clock Configuration:
CPU0(A72):1800 MHz  CPU1(A72):1800 MHz  CPU2(A72):1800 MHz
CPU3(A72):1800 MHz
Bus:      700  MHz  DDR:      2100 MT/s  FMAN:     800  MHz
Reset Configuration Word (RCW):
00000000: 0e150012 10000000 00000000 00000000//addresses 0-15
00000010: 10405506 40004012 40025000 c1000000//16-31
00000020: 00000000 00000000 00000000 002389be//32-47
00000030: 20044500 00001002 00000096 00000001//48-63
Model: OK1046-C

```

```text

U-Boot 2018.03 (Dec 08 2021 - 15:49:46 +0800)

SoC:  LS1046AE Rev1.0 (0x87070010)
Clock Configuration:
       CPU0(A72):1800 MHz  CPU1(A72):1800 MHz  CPU2(A72):1800 MHz  
       CPU3(A72):1800 MHz  
       Bus:      700  MHz  DDR:      2100 MT/s  FMAN:     800  MHz
Reset Configuration Word (RCW):
       00000000: 0e150012 10000000 00000000 00000000  //0-15
       00000010: 11335a59 40005012 40025000 c1000000  //16-31
       00000020: 00000000 00000000 00000000 00238996  //32-47
       00000030: 20044500 00001002 00000096 00000001  //48-63
Model: OK1046-C

```

We can also read the value of the `EVDD_VSEL` RCW field here.

From above we know that `EVDD_VSEL` is at bits 439–440 of the RCW. Each line in the figure above is prefixed with an RCW memory address, and each memory address stores 8 bits of data.

So first calculate which RCW memory address contains bits 439–440: 439 / 8 = 54

Then take the data at addresses 54 and 55:

00000030: 20044500 00001002 00000096 00000001

Since the RCW is displayed in hexadecimal, convert `1002` to binary:

0001 0000 0000 0010

Next we need to determine which two bits above correspond to 439–440.

First confirm which RCW bit corresponds to the first bit of the data above: 54 * 8 = 432

Then the correspondence of the data above is:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1046a-ubuntu18-04-gpio/1721977074194_2009d1bf_2d84_4e48_97ff_5d71826a32e4.png)

As can be seen, bits 439–440 are `00`, matching the setting in the code.

Next, modify `EVDD_VSEL=2` in the LS1046A RCW file in the source tree, then compile the firmware and flash it to the SoM.

Power on the LS1046A development board again; the serial output is as follows:

```text

U-Boot 2018.03 (Oct 14 2021 - 08:51:24 +0800)

SoC:  LS1046AE Rev1.0 (0x87070010)
Clock Configuration:
CPU0(A72):1800 MHz  CPU1(A72):1800 MHz  CPU2(A72):1800 MHz
CPU3(A72):1800 MHz
Bus:      700  MHz  DDR:      2100 MT/s  FMAN:     800  MHz
Reset Configuration Word (RCW):
00000000: 0e150012 10000000 00000000 00000000//addresses 0-15
00000010: 10405506 40004012 40025000 c1000000//16-31
00000020: 00000000 00000000 00000000 002389be//32-47
00000030: 20044500 00001102 00000096 00000001//48-63
Model: OK1046-C

```

```text

U-Boot 2018.03 (Dec 08 2021 - 15:49:05 +0800)

SoC:  LS1046AE Rev1.0 (0x87070010)
Clock Configuration:
       CPU0(A72):1800 MHz  CPU1(A72):1800 MHz  CPU2(A72):1800 MHz  
       CPU3(A72):1800 MHz  
       Bus:      700  MHz  DDR:      2100 MT/s  FMAN:     800  MHz
Reset Configuration Word (RCW):
       00000000: 0e150012 10000000 00000000 00000000  //0-15
       00000010: 11335a59 40005012 40025000 c1000000  //16-31
       00000020: 00000000 00000000 00000000 00238996  //32-47
       00000030: 20044500 00001102 00000096 00000001  //48-63
Model: OK1046-C

```

Read bits 439–440 again using the method above:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1046a-ubuntu18-04-gpio/1721977119952_69edec42_5d5a_42d3_b143_f1820d98c9f4.png)

As can be seen, bits 439–440 are `10`, matching the code setting; the EVDD IO domain voltage has been changed to 3.3 V.

## 2. GPIO Multiplexing

## **2.1 LS1046 GPIO Overview**

### 2.1.1 GPIO Overview

LS1046 has four GPIO banks:

| Module Name | Module Base Address | Supported Pins | Number of Ports |
| --- | --- | --- | --- |
| GPIO1 | 0x230_0000 | 13:31 | 19 |
| GPIO2 | 0x231_0000 | 0:15, 25:27 | 19 |
| GPIO3 | 0x232_0000 | 0:27 | 28 |
| GPIO4 | 0x233_0000 | 0:3,10:13,29:30 | 10 |
| Note: GPIO1[13] can only be used as an output | | | |

The GPIO unit includes the following features:

+ Supports 32 general-purpose input/output ports
+ All signals are high-impedance during reset
+ Open-drain capability on all ports
+ All ports can optionally generate an interrupt on a state change
+ Ports can be multiplexed with other functional signals

### 2.1.2 GPIO Register Description

GPIO memory map

GPIO1 base address: 230_0000h

GPIO2 base address: 231_0000h

GPIO3 base address: 232_0000h

GPIO4 base address: 233_0000h

| Offset | Register Name | Bit Width | Access | Reset Value |
| --- | --- | --- | --- | --- |
| 0h | GPIO direction register (GPDIR) | 32 | RW | 0000_0000h |
| 4h | GPIO open drain register (GPODR) | 32 | RW | 0000_0000h |
| 8h | GPIO data register (GPDAT) | 32 | RW | 0000_0000h |
| Ch | GPIO interrupt event register (GPIER) | 32 | W1C | See description |
| 10h | GPIO interrupt event register (GPIER) | 32 | RW | 0000_0000h |
| 14h | GPIO interrupt control register (GPICR) | 32 | RW | 0000_0000h |

#### **2.1.2.1 GPIO direction register (GPDIR)**

The direction register (GPDIR) defines the direction of each pin, indicating whether it is used as an input or an output.

`00000000000000000000000000000000b` - the corresponding pin is an input.

`00000000000000000000000000000001b` - the corresponding pin is an output.

#### **2.1.2.2 GPIO open drain register (GPODR)**

The open-drain register (GPODR) defines how each port drives its output.

Open-drain configuration: indicates whether the signal is actively driven as an output or driven by an open-drain driver. This register has no effect on signals programmed as inputs in GPDIR.

`00000000000000000000000000000000b` - the corresponding signal is actively driven as an output.

`00000000000000000000000000000001b` - the corresponding signal is an open-drain driver. As an output, the signal is driven

active low; otherwise it is not driven (high impedance).

#### **2.1.2.3 GPIO data register (GPDAT)**

The GPIO data register (GPDAT) carries the data input/output of each port.

Data: writing to this register latches the data displayed on the external pins, provided the corresponding GPDIR bit is configured as an output.

FET1046A-C, OK1046A-C

When GPDIR is in output mode, reading GPDAT returns the data at the pins.

When GPDIR is in input mode, reading GPDAT returns the state of the port.

#### **2.1.2.4 GPIO interrupt event register (GPIER)**

The GPIO interrupt event register (GPIER) carries information about events that caused an interrupt

.

Each bit in GPIER corresponds to an interrupt source. A GPIER bit is cleared by writing to it; however, writing zero has no effect.

Interrupt event: indicates whether an interrupt event has occurred on the corresponding GPIO signal.

`00000000000000000000000000000000b` - no interrupt event occurred on the corresponding GPIO signal.

`00000000000000000000000000000001b` - an interrupt event occurred on the corresponding GPIO signal.

#### **2.1.2.5 GPIO interrupt mask register (GPIMR)**

The GPIO interrupt mask register (GPIMR) defines the interrupt mask for each port.

When a masked interrupt request occurs, the corresponding GPIER bit is set regardless of the GPIMR state. When one or more unmasked

interrupt events occur, the GPIO module asserts an interrupt to the interrupt controller.

Interrupt mask: indicates whether interrupt events of the corresponding GPIO signal are masked or unmasked.

`00000000000000000000000000000000b` - masks (disables) the input interrupt signal.

`00000000000000000000000000000001b` - unmasks (enables) the input interrupt signal.

#### **2.1.2.6 GPIO interrupt control register (GPICR)**

The GPIO interrupt control register (GPICR) determines whether the corresponding port line asserts an interrupt request

on a high-to-low transition or on any change in signal state.

Edge detection mode: the corresponding port line asserts an interrupt request as follows:

`00000000000000000000000000000000b` - an interrupt request is generated on any change in port state.

`00000000000000000000000000000001b` - an interrupt request is generated on a high-to-low change on the port.

## **2.2 GPIO Multiplexing**

### 2.2.1 RCW Configuration

LS1046 RCW file paths:

OK10xx-linux-fs/flexbuild/packages/firmware/rcw/ls1046ardb/FORLINX/rcw_1800_qspiboot_1040_5506.rcw (C3)

OK10xx-linux-fs/flexbuild/packages/firmware/rcw/ls1046ardb/FORLINX/rcw_1800_qspiboot_1133_5a59.rcw (C2)

Modify the LS1046 RCW file; refer to section 3.4 Signal multiplexing details of *QorIQ LS1046A Reference Manual.pdf*.

Taking multiplexing of UART, GPIO, FTM, and LPUART signals as GPIO1[16] and GPIO1[18:22] as an example, their functions are determined jointly by the `UART_BASE` and `UART_EXT` RCW fields.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1046a-ubuntu18-04-gpio/1721978719272_356f5e61_288c_42ae_bebc_e4dfab36d427.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1046a-ubuntu18-04-gpio/1721978742153_782a5dd7_93e0_4aa2_b6bd_eb29682f4b5b.png)

As shown in the figure, when `UART_EXT` is 0 and `UART_BASE` is `3h`, the pins are configured as the above GPIOs.

In the RCW file, `UART_BASE` is originally `UART_BASE=7`; the value after "=" is hexadecimal, so set `UART_BASE=3` in hexadecimal. (`UART_EXT` must be set to all zeros for `UART_BASE` to take effect.)

```text

UART_BASE=3
UART_EXT=0

```

After the modification, compile the firmware separately, replace the image, and reflash.

**2.2.2 Using IRQ as GPIO**

When using IRQ as GPIO, note that in section 3.4.5 PIC and GPIO1 signal multiplexing of the CPU manual, the IRQ pin functions are controlled by `IRQ_BASE` and `IRQ_EXT`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1046a-ubuntu18-04-gpio/1721978818807_02893cd5_9c89_4022_96dd_1a5e29ac6d24.png)

First, let us look at the description of `IRQ_BASE` in the CPU manual

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1046a-ubuntu18-04-gpio/1721978833639_216e6fb5_0b74_414d_b624_710ba3772a61.png)

As shown above, each pin is configured independently in `IRQ_BASE`: set the corresponding bit to 1 for the pin you want to configure. IRQ3–IRQ11 can be used as GPIO, corresponding to GPIO23–GPIO31. To configure all of them as GPIO, set every bit to 1 (`111111111` for 3–11) and convert to decimal 511, i.e., `IRQ_BASE=511`. To configure only some IRQ pins as GPIO, set only the corresponding bits to 1; for example, to configure IRQ11 as GPIO1[31], the value is `000000001` in binary = 1 in decimal, so `IRQ_BASE=1`, and remember to set `IRQ_EXT=0` in the RCW.

Taking multiplexing of GPIO1_27 as an example:

| IRQ3 | IRQ4 | IRQ5 | IRQ6 | IRQ7 | IRQ8 | IRQ9 | IRQ10 | IRQ11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |

Configure IRQ7 as GPIO[27]: the value `000010000` in binary is 16 in decimal, so `IRQ_BASE=16`, and set `IRQ_EXT=0` in the RCW.

Before modification, `IRQ_BASE=111`. On this basis, to multiplex GPIO1[27] as GPIO, change it to `IRQ_BASE=127` and add the following fields

```text

IRQ_BASE=127
IRQ_EXT=0

```

## **2.3 Verification on the Development Board**

```text

root@localhost:~# ls /sys/class/gpio/
export       gpiochip384/ gpiochip416/ gpiochip448/ gpiochip480/ unexport

```

After entering the commands above, four gpiochip instances appear; the usual mapping is

gpiochip480 corresponds to gpio1[]

gpiochip448 corresponds to gpio2[]

gpiochip416 corresponds to gpio3[]

gpiochip384 corresponds to gpio4[]

To verify an individual pin, simply add its index, i.e. `gpio1[x] = gpiochip480 + x`

Taking GPIO1[16] as an example:

```text

root@localhost:~# echo 496 > /sys/class/gpio/export
root@localhost:~# echo out > /sys/class/gpio/gpio496/direction
root@localhost:~# echo 1 > /sys/class/gpio/gpio496/value
root@localhost:~# cat /sys/class/gpio/gpio496/value
1
root@localhost:~# echo 0 > /sys/class/gpio/gpio496/value
root@localhost:~# cat /sys/class/gpio/gpio496/value
0

```

This pin was previously used as UART2_SOUT. After modifying the RCW, it is multiplexed as GPIO1[16], corresponding to pin 3 of P14 on the base board, where you can measure high/low level changes.
