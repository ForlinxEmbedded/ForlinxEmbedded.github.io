# RK Series Development Boards Self-Selected Screen Adaptation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 17/10/2025 | V1.0 | Initial release |

## Overview

This manual describes the methods and principles for adapting screens with the various interfaces available on Forlinx RK series products. It provides considerations and reference methods for adapting a self-selected screen.

## RK Platform Display Subsystem

The RK platform display subsystem (DSS) has the following versions: VOP 1.0 and VOP 2.0. VOP stands for Video Output Processor.

### VOP 1.0

![VOP 1.0 display subsystem diagram](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760666471129_bf3cc013_dc41_4bae_8dab_ea3ff698ec31.png)

### VOP 2.0

![VOP 2.0 display subsystem diagram](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760666487387_b785110d_5c82_4149_a5e7_428cdbe9f53c.png)

The difference between the two VOP generations is whether the VOP or the VP manages an individual panel. Self-selected screen adaptation only involves the outermost layer of the display subsystem (DSS), that is, changing the display parameters of the panel section.

## Display Parameter Modifications

Reference document: `docs/cn/Common/DISPLAY/Rockchip_DRM_Panel_Porting_Guide` in the user documentation source code.

### Display Parameters

![Panel display parameters](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760667560817_0dfa2283_f345_4277_ad4d_cc6b641a398c.png)

### Obtaining and Setting Display Parameters

| Common Description | Device Tree Property | Meaning / Source |
| --- | --- | --- |
| Synchronization signals | hsync / vsync | Display parameters / panel manual |
| Back porch | hback / vback | Display parameters / panel manual |
| Resolution | hactive / vactive | Display parameters / panel manual |
| Front porch | hfront / vfront | Display parameters / panel manual |
| Signal format | bus-format | Display parameters / panel manual |
| Initialization sequence | panel-init-sequence | MIPI screens only / provided by the screen manufacturer |
| Clock | clock-frequency | Pixel clock (PCLK) / panel manual |

Each of these display parameters has a corresponding device tree property. Once you have obtained the parameters from their sources, enter them in the appropriate locations to complete the display setup.

The following sections describe where to enter parameters for each interface and the points to note for each.

### RGB Interface

![RGB interface diagram](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760667420431_5fbb9910_60c9_4db3_ad14_72e49066979b.png)

#### RGB Signal Format Switching

The file `drivers/gpu/drm/rockchip/rockchip_drm_vop2.c` defines the available RGB signal formats: RGB565, RGB666, and RGB888.

![RGB signal format definitions](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760668122283_afe158f4_1af4_4170_a812_ef5656e1f9b5.png)

![RGB signal format selection](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760668125785_737cef29_a4fa_4049_a6fc_aa6b9b66f3e0.png)

#### RGB Pin Connection Mapping

![RGB pin connection mapping](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1762563956496_98512ec7_2861_426c_8424_f57bf0390566.png)

### LVDS Interface

![LVDS interface diagram](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760668179266_25d120d2_e990_4468_bc2c_c5e93d7a304a.png)

#### LVDS Signal Format Switching

![LVDS signal format 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760668235626_26b07741_a7a8_447b_94eb_f7e2b0718051.png)

![LVDS signal format 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760668239702_943cde95_df15_48c6_937e_d93d7844d743.png)

The value `1X7X3` indicates three pairs of data lanes, commonly called Single-Six / Dual-Six signal format screens. The value `1X7X4` indicates four pairs of data lanes, commonly called Single-Eight / Dual-Eight signal format screens.

#### LVDS Single/Dual Channel Switching

![LVDS single/dual channel configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760668510093_21c4a27d_1164_4714_82a2_de32d6278ab3.png)

Configure the output channel mode under the video output controller (the DSS connector-level node; see the display subsystem diagrams above). The default is single channel; add `dual-channel;` to switch to dual channel.

### MIPI Interface

![MIPI interface diagram](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760668687578_db7637cf_1520_4fb9_afd8_8f8683f164b1.png)

#### Obtaining the MIPI Initialization Sequence

Screen manufacturers normally provide an initialization sequence for MIPI screens, similar to the example below.

![MIPI initialization sequence from the screen manufacturer](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760668981866_4fc49c08_5f13_43a8_85cd_f2dd8643a9ce.png)

Convert this sequence into the format reserved by the RK display subsystem.

![MIPI initialization sequence in RK format](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760669245934_18846b76_5dba_4a6a_a327_2f4ef49a0737.png)

#### Initialization Sequence Conversion Rules

Example: `39 00 04 ff 98 81 03`

```text
39  00  04  ff 98 81 03
|   |   |   |  parameters  parameters  parameters
|   |   |   command
|   |   length
|   delay
command type
```

The command type has three possible values:

- `39`: long packet, with more than two parameters.
- `15`: short packet, with two or fewer parameters.
- `05`: DCS command only, with no parameters.

For example, `05 78 01 11` means: issue command 11, wait 0x78 = 120 ms, and then send the next command.

You can use VSCode or Notepad++ to produce the formatting shown in the diagram, using the shortcut `Shift+Alt` with mouse clicks.

![Column selection in an editor](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760670229643_92806468_937e_4e65_abd1_ec487828d373.gif)

#### MIPI Single/Dual Channel Switching

In the device tree, set `dsi,lanes = <4>`. A value greater than 4 enables MIPI dual-channel mode. Change the value to match the number of lanes required by your screen.

**Note:** During actual screen adjustment, the screen documentation provided may not be completely accurate. For example, if the screen shows color distortion or misalignment, the usual approach is to adjust the pixel format and fine-tune the clock. Consider a different approach: at the initial adjustment stage, you may not know the exact screen clock or its valid range, but if the screen displays basically correctly, the clock is likely close to the right value. If the display is abnormal and the usual adjustment produces little improvement, try changing the frame rate, for example from 60 fps to 30 fps. The key idea is to vary the clock over a wider range to isolate the issue.

### HDMI and eDP Interfaces

HDMI and eDP normally read the EDID automatically, so you do not need to modify the display timings manually. A fixed resolution can also be configured.

- Fixed HDMI resolution: see OK3568 4.19.206 Buildroot Fixed HDMI Resolution - [Forlinx documentation](https://forlinx-book.yuque.com/rh74yu/rkword/gv7ion3ukip11bwg).
- Fixed eDP resolution: see page 34 of `rockchip_drm_integration_helper-zh.pdf` - [PDF](https://forlinx-book.yuque.com/attachments/yuque/0/2025/pdf/45387297/1760672645757-29f133fe-3347-4da3-8a77-48991265dc4b.pdf).

Use the `display-timings` structure to write the timings directly into the DTS file. After a fixed resolution has been set successfully through the device tree, the following message appears during U-Boot startup: `using display timing dts`.

![U-Boot message for display timings from the device tree](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1760672621457_1bb9a20f_589a_4032_9697_7e5843c0fb19.png)

### Display Issue Debugging Methods

1. Run `cat /sys/kernel/debug/dri/0/summary` to check the VP status and determine whether it is outputting.
2. Under `/sys/class/drm/`, force the controller to output, or check the connection status and resolution recognized by the controller.

## Touch Adaptation

Touch devices are classified by interface and type. USB touch and I2C touch use different touch chips; resistive touch and capacitive touch differ in accuracy and sensitivity.

USB touch devices are generally driver-free and plug-and-play.

I2C touch follows the standard Linux I2C chip adaptation process:

1. Add a description of the I2C chip to the device tree.

   ![I2C touch chip node in the device tree](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1762585780199_e0c82297_6240_4b9a_93ad_6c2ca95a7837.png)

2. Add the corresponding driver to the kernel and compile it in.

   ![Touch driver configuration in the kernel](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/RK_Series_Development_Boards-Self-Selected_Screen_Adaptation/1762585860921_2d76aa96_9d16_49db_9a01_98407ad8a603.png)

Capacitive touchscreens do not require touch calibration; the touch direction is specified through the driver configuration. Resistive touchscreens require calibration, and the touch direction is set through the calibration configuration.

### Touch Calibration

Only resistive touchscreens require touch calibration. See USB Resistive Touch Calibration - [Forlinx documentation](https://forlinx-book.yuque.com/rh74yu/rkword/pgviackpg2d0g36f).

## Common Issues

### Issue: The MIPI Screen Does Not Light Up At All

1. Confirm that the initialization sequence is delivered correctly. Ask the screen manufacturer for a gamma test sequence. The screen will display as soon as that test sequence is delivered successfully.
2. Confirm that the MIPI signal pin order is correct. The MIPI initialization sequence is delivered only through the DSI0 differential pair. If the lines are connected incorrectly, the sequence cannot be delivered.

### Issue: The MIPI Screen Displays the Logo and Then Goes Blank

1. Check whether the reset pin of the MIPI screen changes level during startup. Issues have occurred where a pin definition conflict pulled the screen reset pin low after the system had delivered the initialization sequence, causing a screen reset. The sequence then needed to be sent again, but the system had already booted, so only the logo was displayed.
2. Check the display timings. Incorrect timings have been reported to cause the image to fade out slowly.

### Issue: The eDP Screen Intermittently Does Not Display

See OK3568 5.10.160 U-Boot eDP Repeated Training - [Forlinx documentation](https://forlinx-book.yuque.com/rh74yu/rkword/bx7bw0z6h6rlnhar).
