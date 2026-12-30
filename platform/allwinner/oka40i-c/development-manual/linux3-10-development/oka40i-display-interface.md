# OKA40i Display Interface Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/03/2021 | V1.0 | Initial Version |
| 31/10/2022 | V1.1 | Added selection of HDMI-supported panel parameters. |
| 07/11/2023 | V1.2 | Added troubleshooting for common panel tuning issues. |

## Overview

This document introduces the display interface on the OKA40i-C development board; users can refer to it for operation.

## I. Display Debugging

1. Display Modification

Forlinx has adapted LCD, LVDS, MIPI, and HDMI displays for the A40i development board: LCD supports 1024x600 and 800x480, LVDS is 1280x800, MIPI is 1024x600, and HDMI is 1920x1080p.

Among these, porting a MIPI panel is the most complex and may involve reset and initialization changes in U-Boot. Part of the HDMI source code is not open-sourced by the original manufacturer, so its resolution can only be chosen from the options configured in the driver and cannot be modified. Therefore, we introduce modification of the most common LCD and LVDS panels.

For both panel types, the parameters to modify are in `[disp]` and `[lcd0]` of the `sys_config*.fex` file. The path of the file to modify is `lichee/tools/pack/chips/sun8iw11p1/configs/OKA40i_C/`; the two LCD configuration files are `sys_config1024x600.fex` and `sys_config800x480.fex`, and the LVDS configuration file is `sys_config1280x800.fex`.

The difference between LCD and LVDS is that on line 32 of the file, LVDS uses one pin to control backlight enable, while LCD does not.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-display-interface/1719795465785_61b381c5_d5d4_46f7_98e9_b9c3122b3e19.png)

The display parameter modifications are described below.

First find `[disp]` in the file. Above `[disp]` there is a short comment explaining the meaning of its parameters; focus on the following parameters.

`screen0_output_type` and `screen0_output_mode` are set to the same values for both LCD and LVDS modes.

screen0_output_type = 1

screen0_output_mode = 4

`fb0_width` and `fb0_height` set the resolution; they are optional and are fixed to the output resolution when set to 0.

fb0_width = 1024

fb0_height = 600

Other parameters can be checked as needed and generally do not need to be changed.

Next, modify the `[lcd0]` parameters; there is also a short comment above `[lcd0]`.

`lcd_if` distinguishes an LCD panel from an LVDS panel.

`lcd_x` and `lcd_y` set the resolution.

`lcd_dclk_freq` sets the clock.

`lcd_hbp`, `lcd_ht`, and `lcd_hspw` are the horizontal panel timing parameters; fill them in according to the panel datasheet.

`lcd_vbp`, `lcd_vt`, and `lcd_vspw` are the vertical panel timing parameters; fill them in according to the panel datasheet.

`lcd_lvds_if`, `lcd_lvds_colordepth`, and `lcd_lvds_mode` are used for LVDS panels and determine dual 8-lane vs. single 8-lane, bit depth, and data mode.

Other parameters are rarely changed and can be modified according to the panel datasheet.

Besides these parameters, there are pin configurations. By default, these pins are already configured for our panels and normally do not need changes. Dual 8-lane LVDS requires a second group of pins, so enable the second pin group; confirm the pins used against the hardware documentation.

2. Common Problems

(1) Black screen

The panel driver failed to load. The PWM channel is not enabled, the backlight value is too low, or the backlight enable pin is not enabled. Also verify the pin configuration against the pins on the baseboard to ensure the pin function definitions match the panel pins.

(2) Image jitter

A possible cause is insufficient drive strength on the clock pin or other data signal pins. Try modifying the clock frequency `lcd_dclk_freq`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-display-interface/1719795511054_b2985606_91a6_4257_b437_e87cf732710b.png)

## II. Screen Rotation

To rotate the screen for portrait display or 180-degree rotation, refer to the method below:

For example, to rotate 90 degrees, enable screen rotation in the `qt5.9.sh` script and set the rotation angle (90, 180, or 270 degrees). Then repackage the root file system, package the image, and flash it to the development board.

The Qt script path is as follows:

Open `qt5.9.sh` in `lichee/out/sun8iw11p1/linux/common/buildroot/target`.

Uncomment `export QT_QPA_EGLFS_ROTATION=90`. The result is as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-display-interface/1719795548374_9766efc8_51dc_4b07_b9fe_eb818b67a8f2.png)

Package the file system: run the script to package the root file system with `./build.sh -m pack_rootfs`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-display-interface/1719795585843_8c780fda_599b_42fe_aaf0_d610f038621d.png)

Package the image: run the script to package the image with `./build.sh pack`.

Flash the image, and the screen rotates 90 degrees.

## III. HDMI Panel Parameter Selection and Origin

### 1. Supported Panel Parameters

The A40i HDMI display does not currently support custom resolutions, but multiple usable resolutions are configured in the source code.

Open the `sys_config1080p.fex` configuration file; it lists 11 panel parameters. In addition, the driver supports other panel parameters, as listed in the table below.

| Option | Name | Resolution |
| --- | --- | --- |
| 0 | 480i | 720x480 |
| 1 | 576i | 720x576 |
| 2 | 480p | 720x480 |
| 3 | 576p | 720x576 |
| 4 | 720p50 | 1280x720 |
| 5 | 720p60 | 1280x720 |
| 6 | 1080i50 | 1920x1080 |
| 7 | 1080i60 | 1920x1080 |
| 8 | 1080p24 | 1920x1080 |
| 9 | 1080p50 | 1920x1080 |
| 10 | 1080p60 | 1920x1080 |
| 23 | 1080p25 | 1920x2160 |
| 24 | 1080p30 | 1280x1440 |
| 25 | 1080p24_3d_fp | 1280x1440 |
| 26 | 720p50_3d_fp | 1920x1080 |
| 27 | 720p60_3d_fp | 1920x1080 |
| 28 | 3840_2160p30 | 3840x2160 |
| 29 | 3840_2160p25 | 3840x2160 |
| 42 | 720p25 | 1280x720 |
| 43 | 720p30 | 1280x720 |

### 2. Selecting Panel Parameters

Modify the following location in the source code to select the resolution:

tools/pack/chips/sun8iw11p1/configs/OKA40i_C/sys_config1080p.fex

Compared with the first four lines of code in other resolution configuration files, `output_mode` is the HDMI resolution.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-display-interface/1719795629990_2e1e5cdb_c8c1_47a7_a033_1da8dc2905fd.png)

### 3. Origin of Panel Parameters

Where do the panel parameters above come from? In `linux-3.10/include/video/sunxi_display2.h`, all configured resolutions are enumerated; 1080p60 is used as an example:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-display-interface/1719795645330_f69a448f_0873_4b26_97b9_bcdbeaa17e71.png)

In `linux-3.10/drivers/video/sunxi/disp2/hdmi/drv_hdmi.c` you can see the corresponding names of the panel parameter definitions.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-display-interface/1719795738376_36b9e948_0205_4f67_a74f_4d68666b31cc.png)

The panel parameter definitions are declared in `linux-3.10/drivers/video/sunxi/disp2/hdmi/hdmi_core.h`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-display-interface/1719795708993_57ae76e5_6b91_4da4_88a2_aa1ce1beb00c.png)

The specific parameters are in `linux-3.10/drivers/video/sunxi/disp2/hdmi/hdmi_core.c`,

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-display-interface/1719795754304_177aa9bb_0d90_4d46_9532_f816ac6d276c.png)

and `linux-3.10/drivers/video/sunxi/disp2/disp/de/disp_display.c` defines the width and height.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-display-interface/1719795768586_852cdacf_cca1_4c03_9263_aaadf45070ae.png)

From these you can find the panel parameters and corresponding indices for all supported HDMI resolutions. Convert the hexadecimal number in `linux-3.10/include/video/sunxi_display2.h` to decimal to obtain the panel parameter to select in the configuration file.
