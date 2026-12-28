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

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552638838-726f495d-6fa0-459d-8503-6bc7a43acc73.png)

Because we use custom mode, modify the data in the structure shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552639071-00d44b85-a0bf-4406-bd66-618c398370bb.png)

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552639248-3d06fa59-3cf0-481d-b525-215fcaf90ea9.png)

The calculation method for the data shown is defined as follows:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552639459-20429314-b5dd-4b28-9b10-ab35e993a248.png)

The additions in the parameters above are: `back`

`lens+back`

`front+back+lens`

Modified panel parameters:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552639664-7ca3260d-812b-4e77-8176-483d5ec435e0.png)

2. Make the following modification in `lt8912.h`:

```plain
forlinx@ubuntu:~/imx8mm/OK8MM-android-source$ vi vendor/nxp-opensource/kernel_imx/drivers/gpu/drm/bridge/lt8912.h
```

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552639873-526cbcd8-b7e6-413c-9200-9dbef36c59af.png)

Add the command shown in the red box.

3. Modify the device tree:

```plain
forlinx@ubuntu:~/imx8mm/OK8MM-android-source$ vi vendor/nxp-opensource/kernel_imx/arch/arm64/boot/dts/freescale/ok8mm-evk.dts
```

Under `i2c4` there is a node as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552640093-f3acaf21-9368-4303-9543-2e2907df2ad5.png)

Modify all panel parameters here according to the newly ported LVDS panel.

If the device tree does not contain the section shown above, add it to the original `lt8912_bridge`, replace the original configuration, and change the `panel` in the `mipi_dsi` node as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552640320-7daa6380-24cd-464d-b316-56ed4a808c7f.png)

## 1.3 Modifying the DSI Driver in the Kernel

First modify the driver file:

`OK8MM-android-source/vendor/nxp-opensource/kernel_imx/drivers/gpu/drm/bridge/sec-dsim.c`

Make the following changes to `sec-dsim.c`:

+ **Note: These changes are provided as a patch: [sec.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2024/patch/43555360/1727062266852-ce30554d-b829-4c13-a578-386e25c0e73e.patch).**

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552640582-5ce9c334-018f-407d-a3be-5a1a0e0e8f56.png)

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552640764-670c3fe1-d10d-45af-812c-cea69d77874c.png)

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552641006-63efaa4f-93d8-4422-9212-ca8405ed4ccf.png)

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552641243-dd5f4551-add7-473d-9998-91579261fef2.png)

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

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552641451-e14bcd0a-5a4c-4f23-a395-56e703a00b54.png)

## 1.5 Adding Hpar

The file modified in this step is still `OK8MM-android-source/vendor/nxp-opensource/kernel_imx/drivers/gpu/drm/bridge/sec-dsim.c`.

Add the parameters you calculated at the location shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552641651-44e47a62-de36-4df4-a1cc-26333dacbe0f.png)

+ **Note: The meanings of the values filled in above can be found below:**

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552641862-46732b66-8e1e-469f-af9a-67b7035a1fb1.png)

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

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719552642065-084f7662-b7ec-43c7-990c-54847ed91138.png)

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
