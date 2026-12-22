# OK1126B-S 6.1.141 Buildroot OV13855 Output at 2112x1568 60 fps

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 16/10/2026 | V1.0 | Initial release |

## Overview

This article mainly provides a method for modifying the driver for the OV13855 camera to output 2112x1568_60fps.

1. Introduction
Hardware Environment: OK1126B-S, OV13855

Software Environment: Linux 6.1.141

Driver Path: /kernel-6.1/driver/media/i2c/ov13855.c

# 2. Modification Method
## 2.1 Register Analysis
Refer to Section 4.2 of the OV13855 Official Manual (see attachment for the manual)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok1126b-s-6-1-141-buildroot-ov13855-output-at-2112x1568-60-fps-en/1792115082858_b6eb9cc1_65cb_4ccc_bd00_d72ad1920370.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok1126b-s-6-1-141-buildroot-ov13855-output-at-2112x1568-60-fps-en/1792115116016_9c535e91_8e71_447b_b8bb_59ee61106477.png)

HTS: Horizontal Total Timing VTS: Vertical Total Timing

TIMING_HTS (default) = 0x0462 = 1122

TIMING_VTS (default) = 0x0c8e = 3214

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok1126b-s-6-1-141-buildroot-ov13855-output-at-2112x1568-60-fps-en/019bc6166c681b43a6a9948070df7be1.svg)

<font style="color:rgb(15, 17, 21);"> At 24MHz input clock, PCLK defaults to output 135MHz pixel clock</font>

<font style="color:rgb(15, 17, 21);">fps = 135000000/(1122 x 3214) = 37.4fps</font>

<font style="color:rgb(15, 17, 21);"> The final output is 30fps.</font>

<font style="color:rgb(15, 17, 21);"></font>

<font style="color:rgb(15, 17, 21);"> After changing VTS to 0x0644 = 1604, </font>

<font style="color:rgb(15, 17, 21);">fps = 135000000/(1122 x 1604) = 75fps</font>

<font style="color:rgb(15, 17, 21);"> Due to the 2112x1568 2x2 binning mode, the actual number of effective rows is reduced, and the final output can be 60 fps.</font>

## 2.2 Driver Analysis
Driver Path: /kernel-6.1/driver/media/i2c/ov13855.c

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok1126b-s-6-1-141-buildroot-ov13855-output-at-2112x1568-60-fps-en/1792116414079_38bdb89c_31f6_42f0_bd1a_b532371c0956.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok1126b-s-6-1-141-buildroot-ov13855-output-at-2112x1568-60-fps-en/1792116420291_38ab03c1_f94c_40bc_a300_58f05a2320b3.png)

The 4224x3136 30fps register is compiled by default in the driver, and 2112x1568_60fps is included under debug.

The debug statement needs to be commented out so that the register configuration can be used by default.

In addition, it is necessary to comment out the configuration of resolution registers other than global and 60fps to avoid any impact.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok1126b-s-6-1-141-buildroot-ov13855-output-at-2112x1568-60-fps-en/1792116971515_3bc125e6_4a52_4e7a_b9c6_5ced5587e6f6.png)

The supported_modes array also needs to be modified simultaneously.

## 2.3 Modification Steps
```powershell
diff --git a/kernel-6.1/drivers/media/i2c/ov13855.c b/kernel-6.1/drivers/media/i2c/ov13855.c
index da53a2757..d8ca03438 100644
--- a/kernel-6.1/drivers/media/i2c/ov13855.c
+++ b/kernel-6.1/drivers/media/i2c/ov13855.c
@@ -249,8 +249,8 @@ static const struct regval ov13855_global_regs[] = {
 	{0x380b, 0x40},
 	{0x380c, 0x04},
 	{0x380d, 0x62},
-	{0x380e, 0x0c},
-	{0x380f, 0x8e},
+	{0x380e, 0x06},
+	{0x380f, 0x44},
 	{0x3811, 0x10},
 	{0x3813, 0x08},
 	{0x3814, 0x01},
@@ -363,7 +363,7 @@ static const struct regval ov13855_global_regs[] = {
 	{REG_NULL, 0x00},
 };
 
-#ifdef DEBUG
+//#ifdef DEBUG
 /*
  * Xclk 24Mhz
  * max_framerate 30fps
@@ -419,8 +419,8 @@ static const struct regval ov13855_2112x1568_60fps_regs[] = {
 	{0x380b, 0x20},
 	{0x380c, 0x04},
 	{0x380d, 0x62},
-	{0x380e, 0x0c},
-	{0x380f, 0x89},
+	{0x380e, 0x06},
+	{0x380f, 0x44},
 	{0x3811, 0x08},
 	{0x3812, 0x00},
 	{0x3813, 0x02},
@@ -479,7 +479,7 @@ static const struct regval ov13855_2112x1568_60fps_regs[] = {
  * max_framerate 15fps
  * mipi_datarate per lane 1080Mbps
  */
-static const struct regval ov13855_4224x3136_15fps_regs[] = {
+/*static const struct regval ov13855_4224x3136_15fps_regs[] = {
 	{0x0300, 0x02},
 	{0x0301, 0x00},
 	{0x0302, 0x5a},
@@ -696,15 +696,15 @@ static const struct regval ov13855_4224x3136_15fps_regs[] = {
 	{0x4837, 0x1c},
 	//{0x0100, 0x01},
 	{REG_NULL, 0x00},
-};
-#endif
+};*/
+//#endif
 
 /*
  * Xclk 24Mhz
  * max_framerate 30fps
  * mipi_datarate per lane 1080Mbps
  */
-static const struct regval ov13855_4224x3136_30fps_regs[] = {
+/*static const struct regval ov13855_4224x3136_30fps_regs[] = {
 	{0x0300, 0x02},
 	{0x0301, 0x00},
 	{0x0302, 0x5a},
@@ -922,9 +922,9 @@ static const struct regval ov13855_4224x3136_30fps_regs[] = {
 	//{0x0100, 0x01},
 	{REG_NULL, 0x00},
 };
-
+*/
 static const struct ov13855_mode supported_modes[] = {
-	{
+/*	{
 		.width = 4224,
 		.height = 3136,
 		.max_fps = {
@@ -937,8 +937,8 @@ static const struct ov13855_mode supported_modes[] = {
 		.bpp = 10,
 		.reg_list = ov13855_4224x3136_30fps_regs,
 		.link_freq_idx = 0,
-	},
-#ifdef DEBUG
+	},*/
+//#ifdef DEBUG
 	{
 		.width = 2112,
 		.height = 1568,
@@ -948,12 +948,12 @@ static const struct ov13855_mode supported_modes[] = {
 		},
 		.exp_def = 0x0400,
 		.hts_def = 0x0462,
-		.vts_def = 0x0c89,
+		.vts_def = 0x0644,
 		.bpp = 10,
 		.reg_list = ov13855_2112x1568_60fps_regs,
 		.link_freq_idx = 1,
 	},
-	{
+/*	{
 		.width = 4224,
 		.height = 3136,
 		.max_fps = {
@@ -966,8 +966,8 @@ static const struct ov13855_mode supported_modes[] = {
 		.bpp = 10,
 		.reg_list = ov13855_4224x3136_15fps_regs,
 		.link_freq_idx = 0,
-	},
-#endif
+	},*/
+//#endif
```

# 3. Verification Method
```powershell
# Connect to the external MIPI CSI interface
v4l2-ctl -d /dev/video23 --set-fmt-video=width=2112,height=1568,pixelformat=NV12 --stream-mmap
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok1126b-s-6-1-141-buildroot-ov13855-output-at-2112x1568-60-fps-en/1792128619333_c97741ea_aea6_49b1_92e2_8c6604e4c061.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok1126b-s-6-1-141-buildroot-ov13855-output-at-2112x1568-60-fps-en/1792128647010_7bc02a17_fdaa_4a98_98ab_a4b8ca4f4ab3.png)

# 4. Additional Notes
**1. OK1126B-S is compatible with OV13850 by default. Manual adaptation for the OV13855 camera is required according to the manual.**

[OK1126B-S 6.1.141 Buildroot Adapting the OV13855](https://forlinx-book.yuque.com/rh74yu/rkword/vr2addqp760l79yq)

**2. Camera frame rate fluctuations****<font style="color:rgb(15, 17, 21);"> are caused by the 3A algorithm (rkaiq_3A_server) dynamically adjusting the frame rate. The specific frame rate depends on the scene brightness.</font>**

5. ANNEX
[2112x1568-60fps.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/67652719/1792128802421-c64a7312-39a5-4c1b-84d6-28b8df9ac382.patch)

[ov13855_datasheet.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2026/pdf/67652719/1792128825096-e4329acb-555a-4bcd-843a-9a075fd61e75.pdf)
