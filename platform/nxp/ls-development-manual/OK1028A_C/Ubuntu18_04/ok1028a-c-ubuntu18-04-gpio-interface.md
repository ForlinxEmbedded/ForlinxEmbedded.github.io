# OK1028A-C Ubuntu 18.04 GPIO Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx OK1028A-C Ubuntu 18.04 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/04/2022 | V1.0 | Initial Version |
| 28/02/2023 | V1.1 | 1. Added notes on XSPI pin multiplexing; <br/>2. Added the description that XSPI1_A_CS0_B cannot be multiplexed as GPIO. |

## 1. GPIO Multiplexing

LS1028 GPIO multiplexing is implemented through the RCW (Reset Configuration Word). The following uses multiplexing SPI as GPIO as an example.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-gpio-interface/1722045194863_2ccdb028_6411_418e_9d5c_02bbc08e76c9.png)

## 1.1 Checking Vendor Documentation for Multiplexing Relationships

In `LS1028A.pdf`, you can find that on the 1028 base board, SPI_SIN can be multiplexed as GPIO_DAT13, SPI3_SCK as GPIO3_DAT14, and SPI3_SOUT as GPIO3_DAT16.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-gpio-interface/1722045252709_bc728fb8_fe69_4dae_966d_8b33c6936242.png)

In `LS1028ARM.pdf`, the corresponding RCW field is `SPI3_PMUX`. When this field is `01` (binary `0b01`), the pin function is GPIO. Convert the value to decimal for the RCW file: `SPI3_PMUX=1`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-gpio-interface/1722045276484_fa1360b8_9356_4edb_9d01_58c5b899e1d4.png)

As shown in the figure, when `SPI3_PMUX=1`, the pins are configured as GPIO3_DAT[16:13]. After modifying the RCW, rebuild, replace, and reflash the firmware.

## 1.2 Modifying the RCW

RCW path:

OK1028-linux-fs/packages/firmware/rcw/ls1028ardb/R_SQPP_0x85bb/rcw_1500_gpu600.rcw

Modify as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-gpio-interface/1722045303701_70d2a864_c2b5_4378_b9ad_7e24f3bd4e5b.png)

## 1.3 Verification on the Development Board

Verification on the development board:

```text

root@forlinx:~# ls /sys/class/gpio
export  gpiochip416  gpiochip448  gpiochip480  unexport

```

After entering the commands above, three gpiochip instances appear; the usual mapping is:

gpiochip480 corresponds to gpio1[];

gpiochip448 corresponds to gpio2[];

gpiochip416 corresponds to gpio3[];

To verify an individual pin, add its index: `GPIO3_DATx = gpiochip416 + x`

Taking GPIO3_DAT14 as an example:

```text

root@forlinx:~# echo 430 > /sys/class/gpio/export                            //export the GPIO
root@forlinx:~# echo out > /sys/class/gpio/gpio430/direction             //set the GPIO direction to output
root@forlinx:~# echo 1 > /sys/class/gpio/gpio430/value                      //set the GPIO high
root@forlinx:~# cat  /sys/class/gpio/gpio430/value                      //check the current GPIO level
1
root@forlinx:~# echo 0 > /sys/class/gpio/gpio430/value                     //set the GPIO low
root@forlinx:~# cat  /sys/class/gpio/gpio430/value                      //check the current GPIO level
0

```

## 2. GPIO Keys

LS1028 has no reference example for GPIO keys. The purpose of this section is to add a GPIO key on the 1028: first multiplex the intended pin as GPIO, then register the device node in the device tree.

This section uses GPIO3_13 and GPIO3_16 as examples; by default, the development board uses them as SPI_SIN and SPI_SOUT. The SPI schematic is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-gpio-interface/1722045448873_15e058eb_2a9b_4dc6_a540_62b1cb5c5a38.png)

According to the CPU manual, the multiplexing of SPI_SIN and SPI_SOUT is controlled by the `SPI3_PMUX` field; when `SPI3_PMUX` is 1, they are used as GPIO.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-gpio-interface/1722045491501_3a4f0977_c7c0_4d93_9c72_85c3e17eef0b.png)

## **2.1 Modifying the RCW**

RCW path: `firmware/rcw/ls1028ardb/R_SQPP_0x85bb/rcw_1500_gpu600.rcw`

```text

--- a/packages/firmware/rcw/ls1028ardb/R_SQPP_0x85bb/rcw_1500_gpu600.rcw
+++ b/packages/firmware/rcw/ls1028ardb/R_SQPP_0x85bb/rcw_1500_gpu600.rcw
@@ -28,7 +28,7 @@ IIC3_PMUX=2
IIC4_PMUX=2
IIC5_PMUX=1
IIC6_PMUX=0
-SPI3_PMUX=0
+SPI3_PMUX=1
CLK_OUT_PMUX=2
EC1_SAI4_5_PMUX=2
EC1_SAI3_6_PMUX=1

```

## **2.2 Modifying the Device Tree**

Device tree path: `OK1028-linux-fs/packages/linux/linux/arch/arm64/boot/dts/freescale/OK1028A-C.dts`

```text

--- a/packages/linux/OK1028-linux-kernel/arch/arm64/boot/dts/freescale/OK1028A-C.dts
+++ b/packages/linux/OK1028-linux-kernel/arch/arm64/boot/dts/freescale/OK1028A-C.dts
@@ -131,7 +131,23 @@
default-brightness-level = <200>;
status = "okay";
};
-
+       
+       gpio-keys {
+            compatible = "gpio-keys";
+            autorepeat;
+
+                        down {
+                                label = "GPIO Key DOWN";
+                                linux,code = <108>;
+                                gpios = <&gpio3 13 0>;
+                        };
+                        up{
+                                label = "GPIO Key UP";
+                                linux,code = <103>;
+                                gpios = <&gpio3 16 1>;
+                        };
+     
+       }；
};

```

Configuration file:

Key driver path: `OK1028-linux-kernel/drivers/input/keyboard/gpio_keys.c`

Key code definition file: `OK1028-linux-kernel/include/uapi/linux/input-event-codes.h`

Reference file for the gpio-keys device node:

OK1028-linux-fs/packages/linux/linux/Documentation/devicetree/bindings/input/gpio-keys.txt

## 3. Initializing a GPIO to High Level

This example initializes GPIO3_DAT14 to a high level. It is used as SPI3_SCK by default, so it must first be multiplexed as GPIO.

Modify the RCW to multiplex it as GPIO.

RCW path: `firmware/rcw/ls1028ardb/R_SQPP_0x85bb/rcw_1500_gpu600.rcw`

```text

SPI3_PMUX=1

```

Initialize it in the U-Boot source code. File path:

packages/firmware/OK1028-linux-uboot/board/freescale/ls1028a/ls1028a.c

Define a constant

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-gpio-interface/1722045650511_8c517ae9_932c_4cdd_b432_0ee316c106a3.png)

Assign it in the `board_gpio_init()` initialization function: configure GPIO3_DAT14 as an output with value 1 (high level).

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-gpio-interface/1722045668019_ad66a094_0b0f_4d11_ba76_ffeedc21546c.png)

Verification:

Compile the firmware separately and flash it. Measure the pin with a multimeter right after power-on; the pin should be at a high level (1.8 V).

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-gpio-interface/1722045698263_9d054e20_1a71_497d_9d03_bdca23dabd75.png)

## 4. GPIO Multiplexing Precautions

## **4.1 Notes on XSPI-Related Pin Multiplexing**

After the XSPI pins are multiplexed, the development board cannot boot from QSPI flash; subsequent system flashing can only be performed from a TF card. During multiplexing, after modifying the RCW control word, you must also pull the `QSPI_DISABLE` pin low in hardware, as shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-gpio-interface/1722045796340_da69c40a_6025_4e70_9f94_7d9d89b72f53.png)

Also note that the `XSPI_CS0_B` pin must not be multiplexed as GPIO. Doing so will cause the OK1028 development board to boot abnormally and affect subsequent testing and use.
