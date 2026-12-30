# OKT507 Chinese Character Display

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Linux 4.9.170. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/04/2024 | V1.0 | Initial Version |

## Overview

This document introduces Chinese character display on the OKT507-C development board; users can refer to it for operation.

## I. Chinese Character Display in the Command Line

### Open the Kernel Configuration File `.config` in the Source Tree

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-chinese-display-interface/1728439183240_a372c2c2_c4b5_492a_b36e_41dabe723824.png)

### Add the Options Highlighted in the Red Box Below

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-chinese-display-interface/1728439183591_a835f1ca_e6e1_4675_9751_18cd004adce9.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-chinese-display-interface/1728439183941_cbeda73f_7447_49c0_a76e_ed97a3d1899f.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-chinese-display-interface/1728439184280_7b72a410_6ed6_4205_b4c7_3a75acd7f501.png)

After saving the configuration, run `saveconfig` as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-chinese-display-interface/1728439184593_6f9c1307_817f_4d03_8246_bd5127b08a8d.png)

The `saveconfig` parameter saves the modified configuration into the environment so it is not overwritten during compilation.

### Copy the Tool Packages Provided in the User Documentation to Their Respective Paths

1) Copy the `i18n` folder to:

`OKT507-linux-sdk/out/t507/okt507/longan/buildroot/target/usr/share`

2) Copy `locale` and `localedef` to:

`OKT507-linux-sdk/out/t507/okt507/longan/buildroot/target/bin`

After copying, grant permissions with `chmod 777`.

3) Copy the `locale-archive` file to:

`OKT507-linux-sdk/out/t507/okt507/longan/buildroot/target/usr/lib/locale`

Note: create the `locale` folder manually.

### Add Language Support to the Environment Variables

Path as follows:

OKT507-linux-sdk/platform/framework/auto/rootfs/etc

Open the `profile` file and add language support.

vim profile

export LANG=zh_CN.utf8

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-chinese-display-interface/1728439184941_d967286e_1c14_476d_8ae0_91ecfff0b509.png)

Then rebuild following the compilation manual and flash the image to the board for testing.

### Testing on the Board

Create a Chinese-named `.txt` file on the board and open it with `vi` to enter some Chinese text for testing.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-chinese-display-interface/1728439185244_f43773e2_3cde_4408_9806_528ef8956443.png)

The device now supports Chinese display. Next, copy the file to a PC via USB flash drive to check whether it displays normally.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-chinese-display-interface/1728439185498_83c6c10a_3dde_4c82_a694_7ff412b6eea7.png)

The file name and text content both display correctly in Chinese on the PC.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-chinese-display-interface/1728439185743_dc07e399_9577_44e6_8f32_f76b385ea6c7.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-chinese-display-interface/1728439185944_09b8b73f_324c_4e3a_ab6f_0573d41205d6.png)

Note that the Chinese text is UTF-8 encoded, so it must also be viewed in UTF-8 format on Windows.

## Attachments
