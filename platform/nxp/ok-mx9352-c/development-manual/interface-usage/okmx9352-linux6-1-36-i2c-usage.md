# OKMX9352 Linux 6.1.36 I2C Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2023 | V1.0 | Initial Version |

## Overview

This document describes how to use the I2C interfaces on the OKMX93xx series development board.

> **Note:** Please refer to [Kernel and Device Tree Modification](../kernel-device-tree/okmx9352-linux6-1-36-kernel-and-device-tree-modification.md) to confirm which device tree you are using.

## 1. Multiplexing I2C

The OKMX93 carrier board exposes the LCD interface via a pin header. When the LCD display is not needed, the LCD pins can be multiplexed for other functions. The following describes how to multiplex LCD pins as I2C.

1. Check the pin multiplexing table.

   Open `FET-MX93xx-C Pin Multiplexing Reference` in the hardware materials. In the first column, find GPIO under the function category; the first few columns show the functions on the development board, while the Alt0–Alt7 columns show the functions that each pin can be multiplexed to. Taking I2C4 as an example, the table shows that `GPIO_IO02` and `GPIO_IO03` can be used as I2C4:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-i2c-usage/1718871393454_c37b19e1_f61d_4cad_80a2_694ae52faa90.png)

2. Check the macro definitions.

   Enter the kernel source directory:

```plain
forlinx@ubuntu:~$ cd /home/forlinx/ok-mx93/OKMX93-linux-sdk
forlinx@ubuntu:~/ok-mx93/OKMX93-linux-sdk$ vi OKMX93-linux-kernel/arch/arm64/boot/dts/freescale/imx93-pinfunc.h
```

   Find `MX93_PAD_GPIO_IO02` to see the macro definitions for the I2C function:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-i2c-usage/1718871393807_8b157aeb_264e_4a31_918e_bf308d7083f3.png)

   To multiplex as I2C4, the following macro definitions are required:

```plain
#define MX93_PAD_GPIO_IO02__LPI2C4_SDA            0x0018 0x01C8  0x0000 0x11 0x0
#define MX93_PAD_GPIO_IO03__LPI2C4_SCL            0x001C 0x01CC  0x0000 0x11 0x0
```

3. Modify the device tree.

   Open the device tree in use; the factory default is:

```plain
forlinx@ubuntu:~/ok-mx93/OKMX93-linux-sdk$ vi OKMX93-linux-kernel/arch/arm64/boot/dts/freescale/OK-MX93-C.dts
```

   Configure the `lpi2c4` node as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-i2c-usage/1718871394000_36ff0be3_18ee_4749_bd6b_da801ce0f9a2.png)

```plain
&lpi2c4 {
        #address-cells = <1>;
        #size-cells = <0>;
        clock-frequency = <400000>;
        pinctrl-names = "default", "sleep";
        pinctrl-0 = <&pinctrl_lpi2c4>;
        pinctrl-1 = <&pinctrl_lpi2c4>;
        status = "okay";
};
```

> **Note:** `i2c4` is an empty node with no actual device added. Users can add I2C devices under this node by referring to the devices under `i2c1`–`i2c3`.

   Configure pin multiplexing by creating the `pinctrl_i2c4` node under `&iomuxc`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-i2c-usage/1718871394225_48993cf6_9379_4b71_92d3_41d250d5e171.png)

```plain
pinctrl_lpi2c4: lpi2c4grp {
                fsl,pins = <
                        MX93_PAD_GPIO_IO02__LPI2C4_SDA          0x40000b9e
                        MX93_PAD_GPIO_IO03__LPI2C4_SCL          0x40000b9e
                >;
        };
```

   Because LCD pins are used, disable the LCD node and comment out the conflicting pin multiplexing sections:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-i2c-usage/1718871394484_914a3869_273e_4a1f_a566_92cbfdf4205e.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-i2c-usage/1718871394751_0978d02e_3bef_40da_9bca_c11e9cf66af8.png)

   Turn off the RGB-LCD node:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-i2c-usage/1718871394959_a2ff544e_7adf_48ed_9650_9888c9749904.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-i2c-usage/1718871395167_ebac97a6_13c0_4213_adca_425167bd75a9.png)

4. Rebuild the device tree:

```plain
forlinx@ubuntu:~/ok-mx93/OKMX93-linux-sdk$ ./build.sh kernel
```

> **Note:** Set up the environment variables before compiling.

5. Update the device tree separately.

   Copy `/home/forlinx/ok-mx93/OKMX93-linux-sdk/images/OK-MX93-C.dtb` to `/run/media/Boot-mmcblk0p1` on the board, then reboot the board.

6. Check the device node.

   An `i2c-3` node is generated under `/dev`, corresponding to `i2c4` in the device tree:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-i2c-usage/1718871395361_c2769ca4_0d07_440c_a600_a8955834cf28.png)
