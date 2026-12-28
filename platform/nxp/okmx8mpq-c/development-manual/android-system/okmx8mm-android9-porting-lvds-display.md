# OKMX8MM Android 9 Porting an LVDS Display Panel

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP / OKMX8MM platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2025 | V1.0 | Initial Version |

## Overview

This document describes how to port an LVDS display panel on the OKMX8MM Android 9.0 system.

**Note: A 1024x768 LVDS panel is used as an example throughout this document.**

## 1.1 Setting U-Boot Display Parameters

+ **Note: U-Boot is not open source. If you adjust the U-Boot stage yourself, change the `panel` environment variable to `MIPI2HDMI_CUSTOM` and then modify display parameters such as `xres` through the `custom_video_mode` environment variable.**

First verify that the panel parameters are correct by adding environment variables in U-Boot:

```plain
u-boot=> setenv custom_video_mode 'refresh=60,xres=1024,yres=768,pixclock=15384,left_margin=160,right_margin=24,upper_margin=29,lower_margin=3,hsync_len=136,vsync_len=6'
```

+ **Note: After finding suitable parameters using the method above, contact our sales team for an evaluation if you need to modify the U-Boot source. We can modify U-Boot for you or open-source U-Boot.**

## 1.2 Modifying Display Parameters in the Kernel

After setting `panel` to `MIPI2HDMI_CUSTOM` in U-Boot, the kernel display parameters enabled as described above are `lontium,lt8912-WXGA`, corresponding to the driver file:

`OK8MM-android-source/vendor/nxp-opensource/kernel_imx/drivers/gpu/drm/bridge/lt8912.c`

+ **Note: `lt8912.c` was open-sourced in the 20220406 user materials. If you are using earlier user materials, replace them with the latest source or contact sales for the `lt8912.c` file.**
1. Modify the panel parameters in the driver.

```plain
forlinx@ubuntu:~$ cd /home/forlinx/imx8mm/OK8MM-android-source
forlinx@ubuntu:~/imx8mm/OK8MM-android-source$ vi vendor/nxp-opensource/kernel_imx/drivers/gpu/drm/bridge/lt8912.c
```

Inside the driver, display parameters are distinguished by the matched `data` value. The `data` values corresponding to different `compatible` entries are as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552638838_726f495d_6fa0_459d_8503_6bc7a43acc73.png)

Because we use custom mode, modify the data in the structure shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552639071_00d44b85_a0bf_4406_bd66_618c398370bb.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552639248_3d06fa59_3cf0_481d_b525_215fcaf90ea9.png)

The calculation method for the data shown is defined as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552639459_20429314_b5dd_4b28_9b10_ab35e993a248.png)

The additions in the parameters above are: `back`

`lens+back`

`front+back+lens`

Modified panel parameters:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552639664_7ca3260d_812b_4e77_8176_483d5ec435e0.png)

2. Make the following modification in `lt8912.h`:

```plain
forlinx@ubuntu:~/imx8mm/OK8MM-android-source$ vi vendor/nxp-opensource/kernel_imx/drivers/gpu/drm/bridge/lt8912.h
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552639873_526cbcd8_b7e6_413c_9200_9dbef36c59af.png)

Add the command shown in the red box.

3. Modify the device tree:

```plain
forlinx@ubuntu:~/imx8mm/OK8MM-android-source$ vi vendor/nxp-opensource/kernel_imx/arch/arm64/boot/dts/freescale/ok8mm-evk.dts
```

Under `i2c4` there is a node as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552640093_f3acaf21_9368_4303_9543_2e2907df2ad5.png)

Modify all panel parameters here according to the newly ported LVDS panel.

If the device tree does not contain the section shown above, add it to the original `lt8912_bridge`, replace the original configuration, and change the `panel` in the `mipi_dsi` node as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552640320_7daa6380_24cd_464d_b316_56ed4a808c7f.png)

## 1.3 Modifying the DSI Driver in the Kernel

First modify the driver file:

`OK8MM-android-source/vendor/nxp-opensource/kernel_imx/drivers/gpu/drm/bridge/sec-dsim.c`

Make the following changes to `sec-dsim.c`:

+ **Note: These changes are provided as a patch: [sec.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2024/patch/43555360/1727062266852-ce30554d-b829-4c13-a578-386e25c0e73e.patch).**

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552640582_5ce9c334_018f_407d_a3be_5a1a0e0e8f56.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552640764_670c3fe1_d10d_45af_812c_cea69d77874c.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552641006_63efaa4f_93d8_4422_9212_ca8405ed4ccf.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552641243_dd5f4551_add7_473d_9998_91579261fef2.png)

## 1.4 Adding PMS

+ **Note: Apply the `sec.patch` changes to `sec-dsim.c` before performing the following operations on this file.**

```plain
forlinx@ubuntu:~/imx8mm/OK8MM-android-source$ vi vendor/nxp-opensource/kernel_imx/drivers/gpu/drm/bridge/sec-dsim.c
```

+ **Note: MIPI clock (bit_clk) = frequency × 24 / 4 (if exact equality is not possible, the value after `=` must be greater than the value before it).**

**Because frequency = 65, bit_clk = 65 × 6 = 390 = Fout.**

**Fout = (27 * M) / (P * 2^S); calculate M, P, and S yourself. Typically S = 1, and try values for P and M.**

**Here P = 3, M = 87, S = 1.**

Add the calculated values at the location shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552641451_e14bcd0a_5a4c_4f23_a395_56e703a00b54.png)

## 1.5 Adding Hpar

The file modified in this step is still `OK8MM-android-source/vendor/nxp-opensource/kernel_imx/drivers/gpu/drm/bridge/sec-dsim.c`.

Add the parameters you calculated at the location shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552641651_44e47a62_de36_4df4_a1cc_26333dacbe0f.png)

+ **Note: The meanings of the values filled in above can be found below:**

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552641862_46732b66_8e1e_469f_af9a_67b7035a1fb1.png)

+ **name**: resolution; in this document `name=1024x768`
+ **vrefresh**: refresh rate; here `vf=60`
+ **hfp_wc**: `hfront_porch * 3 / 4 - 6 = 12` in the display mode parameters
+ **hbp_wc**: `hback_porch * 3 / 4 - 6 = 114` in the display mode parameters
+ **hsa_wc**: `hsync_len * 3 / 4 - 6 = 96` in the display mode parameters
+ **lanes**: the last digit `4` means four data lanes

## 1.6 Android Layer Configuration

Modify `vendor/nxp-opensource/imx/display/display/KmsDisplay.cpp`.

Modify the location shown in the figure and add your own panel parameters:

```plain
forlinx@ubuntu:~/imx8mm/OK8MM-android-source$ vi vendor/nxp-opensource/imx/display/display/KmsDisplay.cpp
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mm-android9-porting-lvds-display/1719552642065_084f7662_b7ec_43c7_990c_54847ed91138.png)

Add your panel parameters at the last line of this function and change the value in the red box above to `18`.

## 1.7 Building and Flashing

```plain
forlinx@ubuntu:~$ cd /home/forlinx/imx8mm/OK8MM-android-source
forlinx@ubuntu:~/imx8mm/OK8MM-android-source$ source build/envsetup.sh
forlinx@ubuntu:~/imx8mm/OK8MM-android-source$ lunch evk_8mm-userdebug
forlinx@ubuntu:~/imx8mm/OK8MM-android-source$ make -j8
forlinx@ubuntu:~/imx8mm/OK8MM-android-source$ ./vendor/pack_images.sh
```

A `uuu` folder will be generated under `out/target/product/evk_8mm/` containing all images for UUU flashing. Flash using the generated images.

After flashing, boot the board to verify that the panel parameters have taken effect.
