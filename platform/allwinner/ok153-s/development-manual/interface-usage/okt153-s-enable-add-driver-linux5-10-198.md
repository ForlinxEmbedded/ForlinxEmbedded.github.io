# OKT153-S Enabling and Adding Drivers (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ok153 platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This chapter applies to the t153-S eMMC version. Other development boards may refer to it. Example: attaching an 8010 device over I2C.

## **1. Enabling the Driver**

For example, to drive an 8563 RTC module, first enable the driver by running the command in the SDK directory to enter the graphical configuration interface.

```text
./build.sh menuconfig
```

Press `/` to search and enter `8010`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-enable-add-driver-linux5-10-198/1781768441359_f4e5dc8c_d360_4a5c_83d2_5d9afd624225.png)

Press Enter to see the location of the driver, then press `1` to jump to it.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-enable-add-driver-linux5-10-198/1781768483498_3dbdc58c_bf8d_4272_9abd_8f4976b76015.png)

Press `y` to build it into the kernel (an `*` appears in brackets on the left), `m` to build it as a module (`m` appears), or `n` to disable it.

Build it into the kernel by pressing `y` so that `*` appears in brackets.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-enable-add-driver-linux5-10-198/1781768506432_c46bf0db_ce4a_45de_b978_5ab7f2677ded.png)

Press the right arrow key to select `<Exit>` and press Enter to exit the graphical configuration interface.

## **2. Adding a Device Tree Node**

Find the I2C or TWI node in the device tree file, for example `twi3`, and attach the 8010 node under the I2C node:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-enable-add-driver-linux5-10-198/1781768654314_9fe88c94_89b2_4739_b3d9_0bb782c10a14.png)

rx8010: rx8010@32 // label: rx8010, node name: rx8010, address: 0x32

compatible = "epson,rx8010"; // matching driver: rtc-rx8010.c

reg = <0x32>; // I2C address: 0x32

status = "okay"; // enable this device

## 3. Building and Testing

Run `./build.sh kernel` in the SDK directory to build the kernel driver, then run `./build.sh pack` to package the image and flash it.

Run the following commands on the development board; you will see the information shown in the figure, indicating that the 8010 driver loaded successfully.

```text
dmesg | grep "8010"
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-enable-add-driver-linux5-10-198/1781769544261_184d191c_d3ae_44d1_a10a_b6b6d6ad8aa2.png)

You can test whether the RTC can be set normally; refer to the command-line functional tests in the T153 User Manual.

## 4. Additional Information

The driver can also be enabled in another way by entering the following file:

```text
vi OK153-linux-sdk/device/config/chips/t153/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux_defconfig
```

Find the 8081 driver as shown in the figure and change it to `CONFIG_RTC_DRV_RX8010=y`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-enable-add-driver-linux5-10-198/1781770099862_d29ee9d6_ae99_40f7_92dc_5f35da927292.png)
