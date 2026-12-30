# OKT507 Display Interface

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
| 28/10/2022 | V1.1 | Added Forlinx 10.1-inch panel as the default display and updated LVDS panel tuning parameters. |
| 13/01/2023 | V1.2 | Added methods for screen rotation and touch rotation. |
| 20/06/2023 | V1.3 | Revised issues in the manual. |
| 01/07/2024 | V1.4 | 1. Replaced several images; 2. Corrected the description of fb0_format. |

## Overview

This document introduces the display interface on the OKT507-C development board; users can refer to it for operation.

## I. OKT507 Display Debugging Method

### 1. Display Parameter Description

Generally, display parameters can be modified directly in the device tree. Open the device tree file.

kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

Display parameter adjustment mainly consists of two parts; one is `disp: disp@01000000`, as shown in the figure:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-display-interface/1719815253387_3a25bd2e_ec75_426b_bdca_cd0592d8de61.png)

This part defines the display mode, screen type, and resolution.

- **`disp_mode`: Display Mode**

Values 0 to 5 are available, representing six modes; the commonly used ones are:

0: screen0 standalone; 1: screen1 standalone; 3: screen0 and screen1 dual-screen different display; 5: screen0 and screen1 dual-screen same display;

Their definitions and comments are as follows:

kernel/linux-4.9/include/video/sunxi_display2.h

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-display-interface/1719815253637_411e8629_cde1_4fcb_899f_0ef57673f3a2.png)

Our default setting is 3 (dual-screen different display), with LCD 1024x600 and HDMI 1920x1080p showing different content. Customers can choose according to their needs.

You can configure screen0 and screen1 according to your actual requirements.

```text
screen0_output_type		screen0 panel type, default 1: lcd
screen0_output_mode		screen0 display mode, default 4: 720p50
screen1_output_type		screen1 panel type, default 3: HDMI
screen1_output_mode		screen1 display mode, default 5: 720p60
```

(Note: dual 8-lane LVDS and HDMI dual-screen same display currently has issues: the logo jitters on dual LVDS panels. This will be resolved in a future release.)

- **`output_type`: Output Type**

Different values correspond to different panels; LCD and LVDS use the same value.

kernel/linux-4.9/drivers/video/fbdev/sunxi/disp2/disp/dev_disp.c

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-display-interface/1719815253848_cbae022c_7831_42bf_ac6d_41dacde0bd59.png)

kernel/linux-4.9/include/video/sunxi_display2.h

The enumeration is defined as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-display-interface/1719815254053_f51a840b_2517_41cf_81d3_ae6e46a2fd59.png)

- **`output_mode`: Output Mode**

For HDMI 1080p60, select 10, i.e. `0xa` below.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-display-interface/1719815254231_ff4ef097_f503_4e11_981f_70eb9ace197b.png)

You can select the corresponding value based on your display panel.

A few HDMI-specific parameters are described separately here:

```text
screenx_output_format
screenx_output_bits
screenx_output_eotf
screenx_output_cs
screenx_output_dvi_hdmi
screenx_output_range
screenx_output_scan
screenx_output_aspect_ratio
```

These parameters are specific to HDMI; their functions can be understood directly from the comments above `disp`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-display-interface/1719815254424_fc9ec8df_fc8a_4c81_8afd_96abb7c3cbaa.png)

Controlled by screen0 or screen1 to determine which display they apply to; by default they apply to screen1.

- **Adjusting the Resolution**

`fb0_format` sets the RGB bit width of screen0, for example:

0: ARGB8888 8: RGB888 10: RGB565 12: ARGB4444

14: RGBA4444 16: ARGB1555 18: RGBA5551

Its enumeration is defined in `kernel/linux-4.9/include/video/sunxi_display2.h`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-display-interface/1719815254699_ff696a00_a45b_4397_bfa3_c93596dc771a.png)

```text
fb0_width		width of the screen0 resolution
fb0_height	height of the screen0 resolution
fb1_format	same as above, corresponds to screen1
fb1_width
fb1_height
```

The above parameters are processed in the driver, for example:

kernel/linux-4.9/drivers/video/fbdev/sunxi/disp2/disp/dev_fb.c

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-display-interface/1719815254915_08270f0c_c67b_4abf_89d2_b7172fadf4b9.png)

In addition to `disp: disp@01000000`, display parameters can be adjusted under `lcd0: lcd0@01c0c000`.

This section adjusts LCD or LVDS panel parameters; refer to the comments above it for parameter functions and available values.

`lcd_used` enables or disables the panel; the default is 1 (enabled).

`lcd_if` selects the panel type. As indicated in the comments above, the options are: 0: hv(sync+de); 1: 8080; 2: ttl; 3: lvds; 4: dsi; 5: edp; 6: extend dsi. The default is 0 for an LCD panel; you can also select 3 for an LVDS panel.

`lcd_x` and `lcd_y` are the panel width and height in pixels, respectively.

`lcd_width` and `lcd_height` are the physical width and height of the LCD in mm; these may be left empty.

`lcd_dclk_freq` is the panel clock frequency in MHz.

- **Backlight Parameters**

Modify as required.

```text
lcd_pwm_used				whether backlight is used
lcd_pwm_ch
lcd_pwm_freq
lcd_pwm_pol
lcd_pwm_max_limit
```

- **Panel Detail Parameters**

```text
lcd_hbp					horizontal front porch width
lcd_ht					total width, including active resolution plus front and back porches
lcd_hspw				horizontal sync pulse width
```

Similarly, these are timing parameters.

```text
lcd_vbp					vertical back porch height
lcd_vt					total height
lcd_vspw				vertical sync pulse width
```

Followed by the LVDS panel mode parameters.

```text
lcd_lvds_if						dual-link or single-link mode, 0: single link; 1: dual link
lcd_lvds_colordepth		8-bit or 6-bit data  0: 8bit; 1: 6bit
lcd_lvds_mode					data mode0: NS mode; 1: JEIDA mode
lcd_frm								noise reduction: 0 disabled; 1 enable RGB666 dithering; 2 enable RGB656 dithering
lcd_hv_clk_phase			screen rotation parameter, 0: 0 degree;1: 90 degree;2: 180 degree;3: 270 degree
```

- **Less Frequently Used Configurations:**

```text
lcd_hv_sync_polarity		polarity: whether horizontal and vertical signals are active-high or active-low
lcd_gamma_en						whether LCD gamma correction is enabled
lcd_bright_curve_en			LCD brightness curve calibration function
lcd_cmap_en							enable the LCD color mapping function
lcd_fsync_en						enable fsync-related parameters
lcd_fsync_act_time			
lcd_fsync_dis_time			
lcd_fsync_pol				
deu_mode								whether the LCD panel is larger than 10 inches
lcdgamma4iep						backlight parameter
smart_color							softness: 90 for a standard LCD, 65 for a Retina LCD (9.7-inch)  
lcd_pin_power
lcd_power
lcd_bl_en								backlight control pin
pinctrl-0								panel pin configuration, select pins according to the panel; four predefined configurations exist (rgb24, lvds1, lvds0, and dual-link LVDS), or configure your own
pinctrl-1								same as above
```

The parameters above cover display tuning; select parameters according to the panel you actually use.

In addition, there is a `forlinx_control` definition in the device tree; obtaining this parameter currently has issues, so its use is not recommended.

### 2. Display Tuning Method

#### 2.1 Dual 8-Lane LVDS Panel Debugging

Find `disp: disp@01000000` in the device tree.

Set `disp_mode` according to whether you use a single display or dual displays; the following takes single-display mode as an example:

```text
disp_mode	=<0>;						screen0 standalone mode is selected here, all subsequent parameters modify those of screen0
screen0_output_type	=<1>;	LCD and LVDS use the same panel type and pin configuration, select 1: lcd
def_output_dev=<0>;  			U-Boot parameters need to be obtained, used to set the single-display mode
fb0_format	=<0>;					RGB bit width, the default here is 0
fb0_width	=<1920>;				resolution length 1920, set the actual parameters according to your panel
fb0_height	=<1080>;			resolution width 1080
```

Then modify `lcd0: lcd0@01c0c000` (the user must set parameters according to the actual panel).

```text
lcd_if	=<3>;						panel type, select 3: lvds
lcd_x	=<1920>;					resolution along the x-axis, 1920
lcd_y	=<1080>;					resolution along the y-axis, 1080
lcd_dclk_freq	= <149>;	the panel I use is 149 MHz
```

Adjust the blanking and other detail parameters; the example values below must be modified according to the panel datasheet.

```text
lcd_hbp             = <260>;
lcd_ht              = <2200>;
lcd_hspw            = <20>;
lcd_vbp             = <40>;
lcd_vt              = <1125>;
lcd_vspw            = <5>;
```

Adjust the LVDS panel mode.

```text
lcd_lvds_if         = <1>;				dual 8-lane LVDS, select 1: dual link(single 8-lane select 0: single link)
lcd_lvds_colordepth = <0>;  			bit depth and data mode use the defaults: 8-bit and NS mode
lcd_lvds_mode       = <0>;
pinctrl-0 = <&lvds2link_pins_a>;	pin configurationis the pin configuration for dual-link LVDS
pinctrl-1 = <&lvds2link_pins_b>;
```

Following the modifications above, you can build an image with the default dual 8-lane LVDS standalone display.

#### 2.2 HDMI Standalone Display Debugging

Simply modify the parameters in `disp: disp@01000000`.

```text
disp_mode     = <0>; 							likewise select screen0 standalone display
screen0_output_type      = <3>;		panel type HDMI
screen0_output_mode      = <10>;	modeselect 1080P60
// set the HDMI parameters to screen0 instead of the original screen1
screen0_output_format    = <0>;
screen0_output_bits      = <0>;
screen0_output_eotf      = <4>;
screen0_output_cs        = <257>;
screen0_output_dvi_hdmi  = <2>;
screen0_output_range     = <2>;
screen0_output_scan      = <0>;
screen0_output_aspect_ratio = <8>;

dev0_output_type         = <4>;
dev0_output_mode         = <10>;
dev0_screen_id           = <0>;
dev0_do_hpd              = <1>;

dev1_output_type         = <4>;
dev1_output_mode         = <5>;
dev1_screen_id           = <1>;
dev1_do_hpd              = <1>;

def_output_dev           = <0>;
hdmi_mode_check          = <1>;
// Set the resolution; currently 1280x720, 1920x1080, 3840x2160, and 4096x2160 are available
fb0_format               = <0>;
fb0_width                = <1920>;
fb0_height               = <1080>;
```

If the desired resolution is not in the list above, configure it yourself in the HDMI driver: `kernel/linux-4.9/drivers/video/fbdev/sunxi/disp2/hdmi2/`.

#### 2.3 Default Display on Forlinx 10.1-inch Panel at Boot

Enter the following file path:

/OKT507-linux-sdk/device/config/chips/t507/configs/default/env.cfg

Add the following content at the end of the file:

```text
disp_lcd_type=lvds
disp_touch_type=gt928
lcd_resolution=1280x800
uboot_disp_mode=0
```

Note: This method applies only to the Forlinx 10.1-inch single 8-lane LVDS panel.

#### 2.4 Dual-Screen Different Display Settings

1. First configure the display mode in the U-Boot menu as different display.

2. Configure the secondary screen information; here a 1080P HDMI display is used as an example.

3. Boot the system.

4. Stop the Forlinx desktop application: `/etc/init.d/S60Matrix_Browser stop`.

Primary screen application script: `f.sh`

```text
#/bin/sh
export QT_QPA_EGLFS_FB=/dev/fb0
export QT_QPA_EGLFS_HEIGH=480
export QT_QPA_EGLFS_WIDTH=800
export FRAMEBUFFER=/dev/fb0
/usr/bin/fltest_qt_4g&
```

Secondary screen application script: `s.sh`

```text
#/bin/sh
export QT_QPA_EGLFS_FB=/dev/fb1
export QT_QPA_EGLFS_HEIGH=1080
export QT_QPA_EGLFS_WIDTH=1920
export FRAMEBUFFER=/dev/fb1
/usr/bin/fltest_qt_keypad
```

Run `f.sh` and `s.sh` respectively to enable different display.

#### 2.5 Debugging a 4.3-inch Resistive LCD Panel

Modification method:

1. Replace the boot logo at `OKT507-linux-sdk/device/config/chips/t507/boot-resource/boot-resource/bootlogo.bmp`.

2. Change the pressure setting in `OKT507-linux-sdk/platform/framework/auto/rootfs/etc/ts.conf`.

3. Modify the device tree at `OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi`.

4. Modify the clock frequency in `OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-clk.dtsi`.

Attachment:

Notes:

1. The patch contains the relevant modification instructions.

2. To test by direct replacement, copy the files from the source folder to the corresponding locations, package the image, and flash it for testing.

3. Note that the resolution of the default boot logo exceeds 480i, so create a new `bootlogo.bmp` with a resolution of 480x272 to replace it.

### 3. Screen Rotation

On Linux, the desktop is rotated by modifying the boot environment variable as follows:

Open the `env.sh` script file in the SDK source code and add the following variable:

```text
vim platform/framework/auto/rootfs/etc/profile.d/env.sh
export QT_QPA_EGLFS_ROTATION=90
```

Note: `QT_QPA_EGLFS_ROTATION=90` rotates the desktop 90 degrees clockwise; set the angle according to your actual needs. Available angles are: 90°, 180°, 270°, 360° clockwise, and -90°, -180°, -270°, -360° counterclockwise.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-display-interface/1719815255306_021bf20e_edc2_4e1d_aa40_f7e7735c78b2.png)

### 4. Touch Rotation

Some panels have touch functionality; rotating only the screen will invert the touch coordinates. You can also rotate the touch input by modifying the boot environment variable as follows:

Similarly, open the `env.sh` script file in the SDK source code and add the following variable:

```text
vim platform/framework/auto/rootfs/etc/profile.d/env.sh
export QT_QPA_EVDEV_TOUCHSCREEN_PARAMETERS=/dev/input/event1: rotate=90
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-display-interface/1719815255711_bf46d4e6_78be_4084_9048_c3fbb6174273.png)

Note: This touch rotation method applies only to capacitive panels. In `QT_QPA_EVDEV_TOUCHSCREEN_PARAMETERS=/dev/input/event1: rotate=90`, `/dev/input/event1` is the device node of your touch panel; each panel has a different node, which can be checked after the board boots by running `ls` in `/dev/input/`. `rotate=90` rotates the whole touch surface by 90 degrees; set the angle according to your actual needs. Available angles are: 90°, 180°, 270°, 360° clockwise, and -90°, -180°, -270°, -360° counterclockwise. Additional parameters are described below:

QT_QPA_EVDEV_TOUCHSCREEN_PARAMETERS=/dev/input/event1: rotate=180: invertx

The first part of the parameters remains the same as before; in the second part, `rotate=180: invertx` means rotating the x-axis by 180 degrees, and similarly `inverty` means rotating the y-axis by 180 degrees.
