# OK3588 6.1.99 Android 14 Adapting the 9211 MIPI-to-LVDS Module

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/11/2025 | V1.0 | Initial release |

## Overview

OK3588 6.1.99 Android 14: adapting the 9211 MIPI-to-LVDS module.

## 1. Adding the Driver

Copy `lt9211.c` to the `kernel-6.1/drivers/gpu/drm/bridge` directory and modify the `Makefile` in that directory by adding `obj-y += lt9211.o` as the last line.

![Adding the lt9211 driver to the Makefile](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-6-1-99-android14-adapt-9211-mipi-to-lvds-module-en/1763967657500_55b754e4_917c_474f_ba91_187af715fb9d.png)

The following command shows that the OK3588 Android 14 kernel configuration file is composed of `rockchip_defconfig`, `android-14.config`, and `OK3588-C-Android.config`, which serve as chip-level configuration, operating system configuration, and board configuration respectively.

![Kernel configuration file composition](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-6-1-99-android14-adapt-9211-mipi-to-lvds-module-en/1764122847551_cd13a4ce_3ae3_4381_9714_7f272258a069.png)

Modify `kernel-6.1/kernel/configs/OK3588-C-Android.config` by adding the following code: `CONFIG_TOUCHSCREEN_GOODIX=y`.

![Adding the touchscreen configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-6-1-99-android14-adapt-9211-mipi-to-lvds-module-en/1763967881639_96dbb6f0_939c_4485_812f_fb8badeeaab1.png)

## 2. Modifying the Device Tree File

Modify the device tree file: `kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-C-Common.dtsi`.

Taking mipi0 as an example:

Comment out the original node and add the reset and IRQ node definitions:

![Commenting out the original node and adding reset and IRQ nodes](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-6-1-99-android14-adapt-9211-mipi-to-lvds-module-en/1763972011429_e9991765_59db_47dc_873a_dfe36f25058c.png)

![Modified device tree node](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-6-1-99-android14-adapt-9211-mipi-to-lvds-module-en/1763972037560_e1eef0ee_2b4d_46b8_8444_d057af6b2b03.png)

```bash
gt911_dsi1_gpio:gt911-dsi0-gpio {
			rockchip,pins = <3 RK_PB7 RK_FUNC_GPIO &pcfg_pull_none>,
							<3 RK_PC0 RK_FUNC_GPIO &pcfg_pull_none>;
		};
```

Add the following code under the `i2c2` node:

```bash
lt9211: lt9211@2d {
		compatible = "lontium,lt9211";
		reg = <0x2d>;
		//reset-gpios = <&gpio3 RK_PB7 GPIO_ACTIVE_HIGH>;
		status = "okay";
	};

	gt911_14: gt911_14_ts@14 {
		compatible = "goodix,gt911";
		reg = <0x14>;
		pinctrl-names = "default";
		pinctrl-0 = <&gt911_dsi1_gpio>;
		interrupt-parent = <&gpio3>;
		interrupts = <RK_PC0 IRQ_TYPE_EDGE_FALLING>;
		irq-gpio = <&gpio3 RK_PC0 GPIO_ACTIVE_HIGH>;//
		reset-gpio = <&gpio3 RK_PB7 GPIO_ACTIVE_HIGH>;
		touchscreen-size-x = <1280>;
		touchscreen-size-y = <800>;
		// touchscreen-inverted-x;
		// touchscreen-inverted-y;
		touchscreen-swapped-x-y;
		status = "okay";
	};
```

Modify the DSI node according to the LVDS panel parameters.

![Modifying the DSI node for LVDS panel parameters](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-6-1-99-android14-adapt-9211-mipi-to-lvds-module-en/1763971787841_514d78e9_2c28_47c7_a006_76d015a2439d.png)

```bash
disp_timings0: display-timings {
			native-mode = <&dsi0_timing0>;
			dsi0_timing0: timing0 {
				hback-porch     = <10>;
                hfront-porch    = <100>;
                hactive                 = <1280>;
                hsync-len               = <10>;
                vback-porch     = <1>;
                vfront-porch    = <2>;
                vactive         = <800>;
                vsync-len       = <20>;
                clock-frequency = <74250000>;
                vsync-active    = <0>;
                hsync-active    = <0>;
                de-active       = <0>;
                pixelclk-active = <0>;
			};
		};
```

The driver does not adapt to all panel parameters. You need to modify the driver according to the panel datasheet. Except for the panel parameters, all configuration can be changed in the macro definitions at the beginning. The panel parameters are defined in the relevant arrays, and the driver writes them to the 9211 chip through the `LT9211_SetVideoTiming(struct video_timing *video_format)` function at lines 305 and 306. Therefore, modify the parameters of the structure passed there to adapt to different panel parameters.

```c
/******************* Lvds Output Config ********************/
// typedef enum LT9211_LVDSPORT_ENUM
// {
#define     LVDS_1PORT  0					//single-channel
#define     LVDS_2PORT  1					//Dual-channel macro
// }LT9211_LVDSPORT_ENUM;
#define LVDS_PORTNUM 0						//Select single or dual channel: 0 for single, 1 for dual

// typedef enum LT9211_LVDSMODE_ENUM
// {
#define     DE_MODE 0
#define     SYNC_MODE 1
// }LT9211_LVDSMODE_ENUM;
#define LVDS_MODE 0

// typedef enum LT9211_LVDSDATAFORMAT_ENUM
// {
#define     VESA  0
#define     JEIDA 1
// }LT9211_LVDSDATAFORMAT_ENUM;
#define LVDS_DATAFORMAT 0					//Select VESA or JEIDA data format: 0 for VESA, 1 for JEIDA

// typedef enum LT9211_LVDSCOLORDEPTH_ENUM
// {
#define     DEPTH_6BIT  0
#define     DEPTH_8BIT  1
// }LT9211_LVDSCOLORDEPTH_ENUM;
#define LVDS_COLORDEPTH 1					//Select bit depth: 0 for 6-bit, 1 for 8-bit

//#define LVDS_2PORT_SWAP
/******************* Lvds Output Config ********************/


////The current driverprovides examples of panel-parameter structures，you can add your own panel-parameter structure as needed，and modify lines 306 and 307 to pass the desired panel parameters
structure

//hfp, hs, hbp, hact, htotal, vfp, vs, vbp, vact, vtotal, pixclk
// static struct video_timing video_640x480_60Hz     = {8, 96, 40, 640, 800, 33, 2, 10, 480, 525, 25000};
// static struct video_timing video_720x480_60Hz     = {16, 62, 60, 720,   858,  9,  6,  30, 480,   525,  27000};
// static struct video_timing video_1280x720_60Hz    = {110,40, 220,1280,  1650,  5,  5,  20, 720,   750,  74250};
// static struct video_timing video_1280x720_30Hz    = {110,40, 220,1280,  1650,  5,  5,  20, 720,   750,  37125};
// static struct video_timing video_1366x768_60Hz    = {26, 110,110,1366,  1592,  13, 6,  13, 768,   800,  81000};
// static struct video_timing video_1920x720_60Hz    = {148,44, 88, 1920,  2200, 28,  5,  12, 720,   765,  88000};
//static struct video_timing video_1920x1080_30Hz   = {88, 44, 148,1920,  2200,  4,  5,  36, 1080, 1125,  74250};
//static struct video_timing video_1280x1024_60Hz   = {10, 100, 10, 1280,  1400, 1,  2,  20, 800, 823,  72000};
static struct video_timing video_1280x1024_60Hz   = {100, 10, 10, 1280,  1400, 2, 20, 1, 800, 823, 74250000};
//static struct video_timing video_1920x1200_60Hz   = {48, 32,  80,1920,  2080,  3,  6,  26, 1200, 1235, 154000};
//                                                    hfp, hs, hbp, hact, htotal, vfp, vs, vbp, vact, vtotal, pixclk
//static struct video_timing video_1024x600_60Hz     ={40, 48, 48, 1024, 1160, 40, 4, 48, 600, 700, 45000};

306|				pVideo_Format = &video_1280x1024_60Hz;
307|				LT9211_SetVideoTiming(&video_1280x1024_60Hz);
```

## 3. Compiling the Kernel

Use the following command to compile the kernel separately. The `boot.img` generated after compilation is in the `rockdev/Image-ok3588_c/` directory and can be flashed separately.

```bash
forlinx@4d199700bc75:/$ cd /home/forlinx/work/OK3588-android14-source/
forlinx@4d199700bc75:~/OK3588-android14-source/$ source build/envsetup.sh;lunch ok3588_c-userdebug
forlinx@4d199700bc75:~/OK3588-android14-source/$ ./build.sh -Ku
```

Attachment: [lt9211.c](https://forlinx-book.yuque.com/attachments/yuque/0/2026/c/27963280/1776405415713-5a283843-2b80-4394-a7ff-2b5db2e7b3e0.c)
