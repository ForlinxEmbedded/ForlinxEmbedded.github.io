# OKT507 Kernel Configuration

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
| 13/03/2022 | V1.0 | Initial Version |
| 26/09/2023 | V1.1 | Added the method for trimming the kernel to reduce power consumption. |
| 29/06/2024 | V1.2 | Added explanations to the kernel trimming section. |

## Overview

This document introduces kernel configuration on the OKT507-C development board; users can refer to it for operation.

## I. menuconfig Configuration Method

- Note:

Before configuring, back up the file `OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/configs/sun50iw9p1smp_longan_defconfig` in advance.

To use menuconfig for graphical configuration, follow these steps:

1. First refer to the Build Manual to install the build environment and source code, and perform a full build of the factory source code;

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623763039_622dbe03_74a9_40fa_8ddd_b89c073d3963.png)

2. After the full build succeeds, a hidden `.config` file is generated in `OKT507-linux-sdk/kernel/linux-4.9`; view it with `# ls -a`. (At this point `.config` is generated during compilation by loading the factory kernel configuration file `sun50iw9p1smp_longan_defconfig` from `OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/configs/`.)

3. Next, use menuconfig for graphical configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623763264_f3075a30_978f_4659_a3df_5ad383674855.png)

4. Configuring USB Modem (CDC ACM) support is used as an example:

Select Device Drivers

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623763556_43ffa779_ff1d_4413_b929_9b985f8bb8fb.png)

Press Enter to enter the next directory level.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623763862_cb164dfb_d768_46a5_9766_b0d5269e17b1.png)

Press the spacebar to change the icon in the brackets. Select USB support and press the spacebar / Enter to go to the next directory level.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623764157_c88764d9_f7e1_4661_b053_9896e8d1e95d.png)

Find USB Modem (CDC ACM) support and set the icon in its brackets to `[*]`.

5. Select save to save the file as `.config`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623764437_9bef9f87_a98e_4829_bbbe_830e7e9b06c0.png)

6. Back up `.config` as `sun50iw9p1smp_longan_defconfig`, copy it to `OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/configs/` to replace the original file of the same name. The `sun50iw9p1smp_longan_defconfig` is now your custom configuration file.

## II. Trimming the Kernel to Reduce Power Consumption

The following mainly describes trimming via `make menuconfig ARCH=arm64` in the `linux` directory to open the configuration list. Users can selectively trim the kernel according to their needs and remove unused interface features.

Note: The contents in the brackets `[]` above are toggled with the spacebar: `*` means built into the kernel, `M` means built as a module, and empty means not built. Here it needs to be built into the kernel. After modification, select save to save as `.config`. Once finished, compile the source code according to the manual to generate the image.

1. Deselect CSI & VE

Deselect the CSI-related configuration macros at: Device Drivers -> Multimedia support.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623764661_46b6f1e2_d98c_48ea_99aa_737379072180.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623764923_e596f31d_0325_4b93_b972_d7c2ba917085.png)

Note that UVC, CSI, VE, V4L2, car_reverse and other related macros are involved here; if any of these functions are needed, trim only the specific functions not required.

After successful trimming, no corresponding `video` nodes or `cedar_dev` nodes are generated when running `ls /dev/` on the development board.

1. Deselect DISP

Deselect the disp-related configuration macros at: Device Drivers -> Graphics support -> Frame buffer Devices ---> Support for frame buffer devices.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623765236_7e69f409_0b24_48b2_a3d7_751a0f5033ac.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623765421_796df519_890e_4f4c_ac1d_0cff7f6b681c.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623765607_7868cfd8_dc52_452d_93d6_e5e7e03f061c.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623765951_2e56efc2_dc09_4c01_b461_1414d4522d05.png)

Note that framebuffer, disp, HDMI, TV and other related macros are involved here; if any of these functions are needed, trim only the specific functions not required.

In addition, first trim the touch functionality as described in the following section, otherwise compilation will fail.

After deselecting, compilation reports the following error:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623766190_a005cd9b_59e6_4c96_bc11_fac0d86bbdae.png)

This is mainly because the disp interface is disabled, causing compilation to fail. Remove the corresponding compilation action as follows:

Open `OKT507-linux-sdk/kernel/linux-4.9/drivers/media/platform/Makefile` and directly comment out `obj-y += sunxi_car_reverse/`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623766456_c0b94b7e_d7cb_469e_837f_70faf132659b.png)

1. Deselect GPU

Deselect the GPU-related configuration macros at: Device Drivers -> Graphics support -> GPU support for sunxi -> (mali-g31) The GPU type.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623766669_9733358d_2870_463c_b270_d96c967b4c63.png)

Delete its name and save.

After successful trimming, no corresponding `mali` node is generated by `ls /dev/`.

1. Deselect DI and G2D

Deselect the related configuration macros at: Device Drivers -> Character devices -> allwinnertech DE-Interlace driver, and Device Drivers -> Character devices -> sunxi g2d driver.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623766887_450c8ead_e2db_4806_8f3d_c0d0a103c94a.png)

After successful trimming, no corresponding `g2d` or `deinterlace` nodes are generated by `ls /dev/`.

1. Deselect Sound Card

Deselect the related configuration macros at: Device Drivers -> Sound card support.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623767163_63dba42e_3f41_406e_8c01_3abd362212db.png)

After successful trimming, no corresponding `snd` node is generated by `ls /dev/`.

1. Deselect Touchscreens

Deselect the related configuration macros at: Device Drivers -> Input device support -> Touchscreens.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623767369_fd3b1ce4_73b6_4e03_9334_de7bbd063e20.png)

After successful trimming, the touch driver is not loaded.

1. Deselect Network Functions

Deselect the Network-related configuration macros at: Device Drivers ---> Network device support.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-kernel-configuration/1719623767603_5de807f7_1fff_43a9_ac48_979f356ff76e.png)

After successful trimming, the network driver is not loaded.
