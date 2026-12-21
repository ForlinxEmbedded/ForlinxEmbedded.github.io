# RK Series Development Boards Display and Touch Rotation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 17/10/2022 | V1.0 | Initial release |

## Overview

This manual describes how to rotate the display and touch input on Forlinx RK series products running different systems.

## Requirements Background

Because of screen mounting techniques and the unpredictable orientation of self-selected screens, the default display direction may not match your requirements. This manual explains how to rotate the display on each system.

## Display Rotation Principles

As described in the self-selected screen adaptation manual, the connector-layer controller in the RK display subsystem interfaces directly with the screen and is responsible only for the panel parameters (the panel being the terminal node, i.e. the screen), not for the display content. To change the display direction, you must modify the setting at the upper software layer: Weston for Buildroot, Xserver for Forlinx Desktop, the launcher for Android, or the display application itself for Qt/LVGL.

### Buildroot

#### Rotating the Display with the Weston Configuration File

Weston is used as the default display framework. To rotate the display, edit `/etc/xdg/weston/weston.ini` and add the following:

```text
[output]
name=DSI-1
# Find the name with: ls /sys/class/drm
# Nodes such as card0-DSI-1 appear; use the part after "card0-".
transform=90
# 0/90/180/270 indicates the rotation angle.
# For SDKs based on Linux 5.10 or later, use the following parameters instead:
# transform=rotate-90 / rotate-180 / rotate-270
# Do not add spaces on either side of "=", or the rotation angle will not be recognized.
```

#### Rotating the Display with the DRM Framework

Add a `rotation` property to the panel timing node in the device tree:

```text
--- a/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
@@ -1628,7 +1628,7 @@
         panel-height-mm = <121>;
         backlight = <&dsi1_backlight>;
                enable-gpios = <&gpio0 RK_PB0 GPIO_ACTIVE_HIGH>;
-
+       rotation = <90>;
         display-timings {
                        native-mode = <&panel7_1024x600>;
             panel7_1024x600: timings
```

The DRM framework reads this property and applies the rotation.

![Panel rotation property in the device tree](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/rk-series-development-boards-display-and-touch-rotation-en/1762568204443_077bf9be_ac70_460d_bb10_f97e9dc21235.png)

#### Rotating the Display in Qt

See OK3506 6.1.99 Buildroot Qt Display Rotation - [Forlinx documentation](https://forlinx-book.yuque.com/rh74yu/rkword/hmfws0osq41kvs3s).

### Forlinx Desktop

Use the `xrandr` command provided by the Xserver service:

```text
xrandr --output DSI-1 --rotate left
# Find the name after --output with: ls /sys/class/drm
# Nodes such as card0-DSI-1 appear.
```

See OK3588 5.10.209 Forlinx Desktop 22.04 Screen Rotation - [Forlinx documentation](https://forlinx-book.yuque.com/rh74yu/rkword/loalu9darwo3wlo7).

### Android

Display rotation is implemented by modifying the system source code. See OK3568 4.19.193 Android11 Setting the Default Display/Touch Rotation Angle (not applicable to multiple screens) - [Forlinx documentation](https://forlinx-book.yuque.com/rh74yu/rkword/rr4gix1tglmsgnbl).

### System Logo Rotation

Logo rotation can only be achieved by changing the orientation of the original BMP file.

## Touch Rotation

### Buildroot and Android

#### Rotating Touch Input by Adding Device Tree Properties

Add the `touchscreen-swapped-x-y` property to the touch chip node in the device tree:

![Touch rotation properties in the device tree](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/rk-series-development-boards-display-and-touch-rotation-en/1762742106449_d19098f5_39d6_4e68_b06e_225fea9e63a6.png)

The properties are parsed by `drivers/input/touchscreen/of_touchscreen.c`.

![Touchscreen property parsing in of_touchscreen.c](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/rk-series-development-boards-display-and-touch-rotation-en/1762580395717_efbbfc72_173f_430c_96d9_715b87b6b70c.png)

- `touchscreen-swapped-x-y;` swaps the X and Y axes.
- `touchscreen-inverted-y;` inverts the Y axis.
- `touchscreen-inverted-x;` inverts the X axis.

These properties can be combined to rotate touch events.

#### Rotating Touch Input Through the Touch Chip Driver

The most common touch chip is the GT9xx series. Its driver, `kernel/drivers/input/touchscreen/gt9xx/gt9xx.c`, contains properties similar to those in `of_touchscreen.c`.

![Touch properties in the gt9xx driver](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/rk-series-development-boards-display-and-touch-rotation-en/1762580838032_d523e61a_53c3_49f0_83e8_849bd2152b6b.png)

Change the corresponding property to TRUE or FALSE to rotate the touch input. Check whether the device tree passes a `tp-size` property.

![Device tree tp-size property](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/rk-series-development-boards-display-and-touch-rotation-en/1762746370968_792dd861_376a_4bc3_bb05_06e73da73970.png)

After the gt9xx driver reads the `tp-size` value, it overwrites the initial properties.

![tp-size handling in gt9xx.c](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/rk-series-development-boards-display-and-touch-rotation-en/1762746409012_56060e4a_50f5_4ca0_9f1f_fbd8c14a4139.png)

### Forlinx Desktop

#### Rotating Touch Input with the Xserver Configuration File

Xserver supports touch rotation through `/usr/share/X11/xorg.conf.d/40-libinput.conf`. Open the file, find the "libinput touchscreen catchall" section, and add the following content:

![Touch rotation entry in 40-libinput.conf](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/rk-series-development-boards-display-and-touch-rotation-en/1718802486543_576a8626_e82c_436b_a784_dd9494050460.webp)

Find the event number of the touch chip with `evtest`:

![Finding the touch event number with evtest](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/rk-series-development-boards-display-and-touch-rotation-en/1718802492569_6cd30241_1c0c_4f0c_9e6e_a9743156638d.webp)

Enter the event number of the corresponding touch chip in the configuration file. The nine numbers in the statement form a 3x3 matrix.

![3x3 touch coordinate transformation matrix](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/rk-series-development-boards-display-and-touch-rotation-en/1718802502585_46c15a6f_972d_4475_a8fc_7dbf049c073c.webp)

Write the appropriate matrix as a row vector into the configuration file for the rotation angle you need.

## Common Issues

### Issue: How Do I Make the Display Rotate by Default on Forlinx Desktop?

Display rotation in Buildroot and Android can be implemented by modifying the source code. On Ubuntu-based Forlinx Desktop, rotation is performed by Xserver, so you can add the rotation command to a startup service to apply it automatically at boot.

For startup script configuration, see FCU2601 4.19.206 Forlinx Desktop 20.04 Creating a Startup Script - [Forlinx documentation](https://forlinx-book.yuque.com/rh74yu/rkword/mxffp6vdy4e41tfg).
