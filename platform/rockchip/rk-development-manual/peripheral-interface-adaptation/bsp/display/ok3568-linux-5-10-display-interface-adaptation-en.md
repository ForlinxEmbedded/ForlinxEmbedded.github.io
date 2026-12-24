# OK3568 Linux 5.10 Display Interface Adaptation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 04/02/2026 | V1.0 | Initial release |

## Overview

This article introduces the types of screens supported on the OK3568 series development boards and the methods for adapting screens. Users can refer to the document for instructions. Intended Use This article is mainly applicable to the Linux 5.10 operating system on the Forlinx OK3568 series platform. Other platforms can also refer to it, but there may be differences between different versions of different platforms, and customers need to modify them on their own to suit their own use.

# 1. Screen Selection
This article uses the OK3568-C development board as an example. The OK3568-C development board supports five mainstream display interfaces by default: MIPI, EDP, RGB, LVDS, and HDMI. These five screen types are all adapted by default, and users can switch between them during the U-Boot stage.

At startup, press Ctrl+C to enter the U-Boot command line:

```plain
Hit key to stop autoboot('CTRL+C'):  0
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
---------------------------------------------
```

Enter 2 to access the display type selection interface:

```plain
---------------------------------------------
hdmi==>hdmi mipi_edp==>mipi lvds_rgb=>lvds
Select  display
0:Exit
1:hdmi display hdmi
2:mipi_edp display mipi
3:lvds_rgb display lvds
---------------------------------------------
```

1 corresponds to HDMI screen display, 2 corresponds to MIPI and EDP display, the default display is MIPI, 3 corresponds to LVDS and RGB display, the default display is LVDS. At this point, we can enter a number to switch the screen display. For example, we can enter 2.

```plain
Writing to mmc(0)... done
---------------------------------------------
hdmi==>hdmi mipi_edp==>edp lvds_rgb=>lvds
Select  display
0:Exit
1:hdmi display hdmi
2:mipi_edp display edp
3:lvds_rgb display lvds
---------------------------------------------
```

At this point, the display changes from mipi_edp display mipi to mipi_edp display edp, completing the switch from mipi to edp. If you enter 2 again, you can turn off the display:

```plain
Writing to mmc(0)... done
---------------------------------------------
hdmi==>hdmi mipi_edp==>off lvds_rgb=>lvds
Select  display
0:Exit
1:hdmi display hdmi
2:mipi_edp display off
3:lvds_rgb display lvds
---------------------------------------------
```

The same applies to the HDMI and LVDS_RGB options.

If you want to save the current configuration, you can enter 0 to exit the screen selection interface, and then enter 1 to restart.

```plain
Writing to mmc(0)... done
---------------------------------------------
hdmi==>hdmi mipi_edp==>mipi lvds_rgb=>off
Select  display
0:Exit
1:hdmi display hdmi
2:mipi_edp display mipi
3:lvds_rgb display off                           
---------------------------------------------
/* Enter 0 to exit */
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
---------------------------------------------
/* Enter 1 to restart */
DDR V1.18 f366f69a7d typ 23/07/17-15:48:58
In
LP4/4x derate en, other dram:2x trefi
SRX
ddrconfig:15
DDR4, 324MHz
BW=32 Col=10 Bk=4 BG=2 CS0 Row=16 CS=1 Die BW=16 Size=2048MB
tdqss: cs0 dqs0: 120ps, dqs1: 72ps, dqs2: -48ps, dqs3: -24ps,
```

The configuration takes effect after reboot.

# 2. Modify screen parameters
Reference Document: User Information Source Code/docs/cn/Common/DISPLAY/Rockchip_DRM_Panel_Porting_Guide

## Display parameter content
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/display/ok3568-linux-5-10-display-interface-adaptation-en/1760667560817_0dfa2283_f345_4277_ad4d_cc6b641a398c.png)

## Display Parameter Retrieval and Modification
| Common Description | Device Tree Property | Meaning/Source |
| --- | --- | --- |
| Sync Signal | Hsync/Vsync | Display Parameters/Screen Manual |
| Rear shoulder | hback / vback | Display parameters/Screen manual |
| Resolution | Hactive/Vactive | Display Parameters/Screen Manual |
| Front Shoulder | hfront / vfront | Display Parameters/Screen Manual  |
| Signal Format | Bus Format | Display Parameters/Screen Manual |
| Initialization Sequence | panel-init-sequence | Required only for MIPI screens/Provided by the screen manufacturer |
| Clock | Clock frequency | Pixel clock pclk/Screen manual |


These display parameters have corresponding entries in the device tree framework. After obtaining the parameters based on their source, they can be filled in the corresponding positions to complete the display.

The following describes the parameter entry locations for different interfaces and the precautions to be taken between different interfaces.

## 2.1 RGB Interface
### 2.1.1 Modify Device Tree Screen Parameters
Device tree file path corresponding to OK3568-C:

**OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi  **

Open the device tree file, find the rgb-panel node, and modify the screen parameters according to the corresponding screen manual. The following are the default screen parameters in the source code:

```plain
 rgb-panel {
                compatible = "simple-panel";
                backlight = <&lvds_backlight>;
                power-supply = <&vcc3v3_lcd2_n>;
                bus-format = <MEDIA_BUS_FMT_RGB888_1X7X4_SPWG>;

                display-timings {
                        native-mode = <&timing1>;

                        timing1: timing1 {
                               clock-frequency = <51200000>;
                               hactive = <1024>;
                               vactive = <600>;
                               hfront-porch = <160>;
                               hback-porch = <320>;
                               hsync-len = <1>;
                               vback-porch = <35>;
                               vfront-porch = <12>;
                               vsync-len = <1>;
                               hsync-active = <0>;
                               vsync-active = <0>;
                               de-active = <1>;
                               pixelclk-active = <1>;
                        };
                };
```

After modifying the device tree, save the configuration, recompile the kernel to generate the boot.img image, and flash the image to the board.

For specific instructions, please refer to [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](https://forlinx-book.yuque.com/rh74yu/ok3568/thh9g07lw23i25ke). (Click on the blue text to go to the link)

### 2.1.2 RGB Signal Format Switching
The RGB signal format is defined in the kernel source code file kernel/drivers/gpu/drm/rockchip/rockchip_drm_vop2.c. The optional formats are RGB565, RGB666, and RGB888.

```c
static const struct drm_bus_format_enum_list drm_bus_format_enum_list[] = {
    { DRM_MODE_CONNECTOR_Unknown, "Unknown" },
    { MEDIA_BUS_FMT_RGB565_1X16, "RGB565_1X16" },
    { MEDIA_BUS_FMT_RGB666_1X18, "RGB666_1X18" },
    ......
    { MEDIA_BUS_FMT_RGB888_1X7X4_SPWG, "RGB888_1X7X4_SPWG" },
    { MEDIA_BUS_FMT_RGB888_1X7X4_JEIDA, "RGB888_1X7X4_JEIDA" },
    ......
};
```

The above content shows excerpts of code.

After modifying the source code, save the configuration, recompile the kernel to generate the boot.img image, and flash the image to the board.

For specific instructions, please refer to [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](https://forlinx-book.yuque.com/rh74yu/ok3568/thh9g07lw23i25ke). (Click on the blue text to go to the link)

### 2.1.3 View Screen Parameters
After updating the image, you can execute the following command in the command line to view the screen parameters:

```plain
root@OK3568-buildroot:~# cat /sys/kernel/debug/dri/0/summary
Video Port2: ACTIVE
    Connector: DPI-1
        bus_format[1011]: RGB888_1X7X4_SPWG
        overlay_mode[0] output_mode[0] color_space[0], eotf:0
    Display mode: 1024x600p52
        clk[51200] real_clk[51200] type[48] flag[a]
        H: 1024 1184 1185 1505
        V: 600 612 613 648
    Smart0-win0: ACTIVE
        win_id: 0
        format: XR24 little-endian (0x34325258) SDR[0] color_space[0] glb_alpha[0xff]
        rotate: xmirror: 0 ymirror: 0 rotate_90: 0 rotate_270: 0
        csc: y2r[0] r2y[0] csc mode[0]
        zpos: 0
        src: pos[0, 0] rect[1024 x 600]
        dst: pos[0, 0] rect[1024 x 600]
        buf[0]: addr: 0x000000007e2b8000 pitch: 4096 offset: 0

```

**Connector: DPI-1:** The screen node name is DPI-1;

**bus_format[1011]: RGB888_1X7X4_SPWG:** The RGB format uses RGB888_1X7X4_SPWG;

**Display mode: 1024x600p52:** The screen resolution is 1024x600;

**clk[51200]:** The screen clock is 51.2 MHz;

**H: 1024 1184 1185 1505:**

hdisplay = 1024;hsync_start = 1184;hsync_end = 1185;htotal = 1505

```plain
hfp (horizontal front porch) = hsync_start - hdisplay = 1184 - 1024 = 160
hsync (horizontal sync) = hsync_end - hsync_start = 1185 - 1184 = 1
hbp (horizontal back porch) = htotal - hsync_end = 1505 - 1185 = 320
```

**V: 600 612 613 648:**

vdisplay = 600;vsync_start = 640;vsync_end = 644;vtotal = 684

```plain
vfp (vertical front porch) = vsync_start - vdisplay = 640 - 600 = 40
vsync (vertical sync) = vsync_end - vsync_start = 644 - 640 = 4
vbp (vertical back porch) = vtotal - vsync_end = 684 - 644 = 40
```

### 2.1.4 RGB Wiring
RK3568 Parallel RGB Interface Format List

| Interface  | RGB888 Format | RGB666 Format | RGB565 Format |
| :---: | :---: | :---: | :---: |
| LCDC_CLK | LCDC_CLK | LCDC_CLK | LCDC_CLK |
| LCDC_HSYNC | LCDC_HSYNC | LCDC_HSYNC | LCDC_HSYNC |
| LCDC_VSYNC | LCDC_VSYNC | LCDC_VSYNC | LCDC_VSYNC |
| LCDC_DEN | LCDC_DEN | LCDC_DEN | LCDC_DEN |
| LCDC_D23 | R7 | R5 | R4 |
| LCDC_D22 | R6 | R4 | R3 |
| LCDC_D21 | R5 | R3 | R2 |
| LCDC_D20 | R4 | R2 | R1 |
| LCDC_D19 | R3 | R1 | R0 |
| LCDC_D18 | R2 | R0 |  |
| LCDC_D17 | R1 |  |  |
| LCDC_D16 | R0 |  |  |
| LCDC_D15 | G7 | G5 | G4 |
| LCDC_D14 | G6 | G4 | G3 |
| LCDC_D13 | G5 | G3 | G2 |
| LCDC_D12 | G4 | G2 | G1 |
| LCDC_D11 | G3 | G1 | G0 |
| LCDC_D10 | G2 | G0 |  |
| LCDC_D9 | G1 |  |  |
| LCDC_D8 | G0 |  |  |
| LCDC_D7 | B7 | B5 | B4 |
| LCDC_D6 | B6 | B4 | B3 |
| LCDC_D5 | B5 | B3 | B2 |
| LCDC_D4 | B4 | B2 | B1 |
| LCDC_D3 | B3 | B1 | B0 |
| LCDC_D2 | B2 | B0 |  |
| LCDC_D1 | B1 |  |  |
| LCDC_D0 | B0 |  |  |


## 2.2 LVDS Interface
### 2.1.1 Modify Device Tree Screen Parameters
Device tree file path corresponding to OK3568-C:

**OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi  **

Open the device tree file, find the panel node, and modify the panel parameters according to the corresponding screen manual. The following are the default panel parameters in the source code:

```plain
panel {
                compatible = "simple-panel";
                backlight = <&lvds_backlight>;
                power-supply = <&vcc3v3_lcd2_n>;
                enable-delay-ms = <60>;
                prepare-delay-ms = <60>;
                unprepare-delay-ms = <60>;
                disable-delay-ms = <60>;
                bus-format = <MEDIA_BUS_FMT_RGB888_1X7X4_SPWG>;
                width-mm = <152>;
                height-mm = <91>;

                display-timings {
                        native-mode = <&timing0>;

                        timing0: timing0 {
                                clock-frequency = <71000000>;
                                hactive = <1280>;
                                vactive = <800>;
                                hback-porch = <10>;
                                hfront-porch = <140>;
                                vback-porch = <1>;
                                vfront-porch = <2>;
                                hsync-len = <10>;
                                vsync-len = <20>;
                                hsync-active = <0>;
                                vsync-active = <1>;
                                de-active = <1>;
                                pixelclk-active = <0>;
                        };
                };
```

After modifying the device tree, save the configuration, recompile the kernel to generate the boot.img image, and flash the image to the board.

For specific instructions, please refer to [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](https://forlinx-book.yuque.com/rh74yu/ok3568/thh9g07lw23i25ke). (Click on the blue text to go to the link)

### 2.1.2 LVDS Signal Format Switching
The LVDS signal format is defined in the kernel source code file kernel/drivers/gpu/drm/rockchip/rockchip_drm_vop2.c.

```c
static const struct drm_bus_format_enum_list drm_bus_format_enum_list[] = {
    ......
    { MEDIA_BUS_FMT_RGB666_1X7X3_SPWG, "RGB666_1X7X3_SPWG" },
    ......
    { MEDIA_BUS_FMT_RGB888_1X7X4_SPWG, "RGB888_1X7X4_SPWG" },
    { MEDIA_BUS_FMT_RGB888_1X7X4_JEIDA, "RGB888_1X7X4_JEIDA" },
    ......
    };
```

In the attributes, 1X7X3 indicates three pairs of data lines, generally referred to as screens with single-six/dual-six signal formats;
In the attributes, 1X7X4 indicates four pairs of data lines, generally referred to as screens with single-eight/double-eight signal formats.

After modifying the source code, save the configuration, recompile the kernel to generate the boot.img image, and flash the image to the board.

For specific instructions, please refer to [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](https://forlinx-book.yuque.com/rh74yu/ok3568/thh9g07lw23i25ke). (Click on the blue text to go to the link)

### 2.1.3 LVDS Signal Single/Dual Channel Switching
Modify the &lvds node in the kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi device tree. LVDS is single-channel by default, and after adding the dual-channel; statement, it becomes dual-channel:

```plain
&lvds {
        dual-channel;
        status = "disabled";
        phys = <&video_phy0>;
        phy-names = "phy";

        ports {
                port@1 {
                        reg = <1>;

                        lvds_out_panel: endpoint {
                                remote-endpoint = <&panel_in_lvds>;
                        };
                };
        };
};

```

After modifying the device tree, save the configuration, recompile the kernel to generate the boot.img image, and flash the image to the board.

For specific instructions, please refer to [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](https://forlinx-book.yuque.com/rh74yu/ok3568/thh9g07lw23i25ke). (Click on the blue text to go to the link)

### 2.1.4 View Screen Parameters
After updating the image, you can execute the following command in the command line to view the screen parameters:

```plain
root@OK3568-buildroot:~# cat /sys/kernel/debug/dri/0/summary
Video Port2: ACTIVE
    Connector: LVDS-1
        bus_format[1011]: RGB888_1X7X4_SPWG
        overlay_mode[0] output_mode[0] color_space[0], eotf:0
    Display mode: 1280x800p60
        clk[71000] real_clk[71000] type[48] flag[6]
        H: 1280 1420 1430 1440
        V: 800 802 822 823
    Smart0-win0: ACTIVE
        win_id: 0
        format: XR24 little-endian (0x34325258) SDR[0] color_space[0] glb_alpha[0xff]
        rotate: xmirror: 0 ymirror: 0 rotate_90: 0 rotate_270: 0
        csc: y2r[0] r2y[0] csc mode[0]
        zpos: 0
        src: pos[0, 0] rect[1280 x 800]
        dst: pos[0, 0] rect[1280 x 800]
        buf[0]: addr: 0x000000007e830000 pitch: 5120 offset: 0
```

**Connector: LVDS-1:** The screen node name is LVDS-1;

**bus_format[1011]: RGB888_1X7X4_SPWG:** The LVDS format uses RGB888_1X7X4_SPWG;

**Display mode: 1280x800p60:** The screen resolution is 1280x800p60;

**clk[71000]:** The screen clock is 71MHz;

**H: 1280 1420 1430 1440:**

hdisplay = 1280;hsync_start = 1420;hsync_end = 1430;htotal = 1440

```plain
hfp (horizontal front porch) = hsync_start - hdisplay = 1420 - 1280 = 140
hsync (horizontal sync) = hsync_end - hsync_start = 1430 - 1420 = 10
hbp (horizontal back porch) = htotal - hsync_end = 1440 - 1430 = 10
```

**V: 800 802 822 823**

vdisplay = 800;vsync_start = 802;vsync_end = 822;vtotal = 823

```plain
vfp (Vertical Front Porch) = vsync_start - vdisplay = 802 - 800 = 2
vsync (vertical sync) = vsync_end - vsync_start = 822 - 802 = 20
vbp (vertical back porch) = vtotal - vsync_end = 823 - 822 = 1
```

## 2.3 MIPI Interface
### 2.1.1 Modify Device Tree Screen Parameters
Device tree file path corresponding to OK3568-C:

**OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi  **

Open the device tree file, find the &dsi1 node, and modify the screen parameters according to the corresponding screen manual. The following are the default screen parameters in the source code:

```plain
&dsi1 {
    status = "disabled";
    //rockchip,lane-rate = <1000>;
    dsi1_panel: panel@0 {
        status = "okay";
        compatible = "simple-panel-dsi";
        reg = <0>;
        reset-delay-ms = <60>;
        enable-delay-ms = <60>;
        prepare-delay-ms = <60>;
        unprepare-delay-ms = <60>;
        disable-delay-ms = <60>;
        dsi,flags = <(MIPI_DSI_MODE_VIDEO | MIPI_DSI_MODE_VIDEO_BURST |
                              MIPI_DSI_MODE_LPM | MIPI_DSI_MODE_EOT_PACKET)>;
        dsi,format = <MIPI_DSI_FMT_RGB888>;
        dsi,lanes  = <4>;
        panel-init-sequence = [
        ];

        panel-exit-sequence = [
        ];

        panel-width-mm = <68>;
        panel-height-mm = <121>;
        backlight = <&dsi1_backlight>;
        enable-gpios = <&gpio0 RK_PB0 GPIO_ACTIVE_HIGH>;

        display-timings {
            native-mode = <&panel7_1024x600>;
            panel7_1024x600: timings {
                hback-porch     = <40>;
                hfront-porch    = <40>;
                hactive                 = <1024>;
                hsync-len               = <48>;
                vback-porch     = <40>;
                vfront-porch    = <40>;
                vactive         = <600>;
                vsync-len       = <4>;
                clock-frequency = <43000000>;
                vsync-active    = <0>;
                hsync-active    = <0>;
                de-active       = <0>;
                pixelclk-active = <0>;
            };
```

After modifying the device tree, save the configuration, recompile the kernel to generate the boot.img image, and flash the image to the board.

For specific instructions, please refer to [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](https://forlinx-book.yuque.com/rh74yu/ok3568/thh9g07lw23i25ke). (Click on the blue text to go to the link)

### 2.1.2 MIPI Initialization Sequence
#### 2.1.2.1 MIPI Initialization Sequence Acquisition
Generally, screen manufacturers provide an initialization sequence for MIPI screens similar to the one shown in the figure below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/display/ok3568-linux-5-10-display-interface-adaptation-en/1760668981866_4fc49c08_5f13_43a8_85cd_f2dd8643a9ce.png)

We need to convert the initialization sequence to the format reserved in the RK display subsystem.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/display/ok3568-linux-5-10-display-interface-adaptation-en/1760669245934_18846b76_5dba_4a6a_a327_2f4ef49a0737.png)

#### 2.1.2.2 Initialization Sequence Conversion Rules
39 00 04 ff 98 81 03  
|     |     |   | Parameter Parameter Parameter
Command
Length
Time Delay
CMD Type
  
There are three types of commands:
39 Long Packet Parameters > 2
15 Short Package Parameters ≤ 2
05 Only issue DCS commands without parameters

`05 78 01 11` means a delay of 0x78=120ms before sending command 11

Use VSCode or Notepad++ to achieve the effect shown in the figure below. The shortcut key is `Shift+Alt+Click`.

#### ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/display/ok3568-linux-5-10-display-interface-adaptation-en/1760670229643_92806468_937e_4e65_abd1_ec487828d373.gif)
### 2.1.3 MIPI Signal Single/Dual Channel Switching
In the kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi device tree, find the &dsi1 node. In the `dsi,lanes = 4` device tree, an attribute value greater than 4 indicates the dual-channel mode of the MIPI signal, which can be directly modified to the lanes required by the screen.

```plain
&dsi1 {
        status = "disabled";
        //rockchip,lane-rate = <1000>;
        dsi1_panel: panel@0 {
                status = "okay";
                compatible = "simple-panel-dsi";
                reg = <0>;
                reset-delay-ms = <60>;
                enable-delay-ms = <60>;
                prepare-delay-ms = <60>;
                unprepare-delay-ms = <60>;
                disable-delay-ms = <60>;
                dsi,flags = <(MIPI_DSI_MODE_VIDEO | MIPI_DSI_MODE_VIDEO_BURST |
                        MIPI_DSI_MODE_LPM | MIPI_DSI_MODE_EOT_PACKET)>;
                dsi,format = <MIPI_DSI_FMT_RGB888>;
                dsi,lanes  = <4>;
```

Note:

1. During the actual screen adjustment process, the screen information provided may not be entirely accurate. For example, if the screen display is abnormal (such as color deviation or misalignment), the typical approach is to adjust the pixel format and fine-tune the clock. There is a counterintuitive aspect here. During the initial screen adjustment, the exact value or range of the screen's clock is uncertain. However, if the screen's display is generally normal, the clock must be fairly accurate. If the screen display is abnormal and the usual approach does not yield significant results, you can adjust the screen's frame rate: reduce it from 60 fps to 30 fps, or make other adjustments. The main idea is to adjust the clock over a wide range.

## 2.4 HDMI and EDP Interfaces
HDMI & eDP or automatically obtain EDID, no need to manually modify display parameters.

### 2.4.1 HDMI Fixed Screen Resolution
1. Select HDMI display in the U-Boot stage

2. Modify the kernel/drivers/gpu/drm/bridge/synopsys/dw-hdmi.c driver file, find the dw_hdmi_connector_get_modes function, and add edid = NULL;

```plain
static int dw_hdmi_connector_get_modes(struct drm_connector *connector)
{
    struct dw_hdmi *hdmi = container_of(connector, struct dw_hdmi,
                                            connector);
    struct hdr_static_metadata *metedata =
        &connector->hdr_sink_metadata.hdmi_type1;
    struct edid *edid;
    struct drm_display_mode *mode;
    struct drm_display_info *info = &connector->display_info;
    void *data = hdmi->plat_data->phy_data;
    int i,  ret = 0;

    memset(metedata, 0, sizeof(*metedata));
    edid = dw_hdmi_get_edid(hdmi, connector);
    edid = NULL;
    if (edid) {
        int vic = 0;

        dev_dbg(hdmi->dev, "got edid: width[%d] x height[%d]\n",
                        edid->width_cm, edid->height_cm);
        drm_connector_update_edid_property(connector, edid);
        cec_notifier_set_phys_addr_from_edid(hdmi->cec_notifier, edid);
        ret = drm_add_edid_modes(connector, edid);
        if (hdmi->plat_data->get_color_changed)
            hdmi->plat_data->get_yuv422_format(connector, edid);
        if (hdmi->plat_data->get_colorimetry)
            hdmi->plat_data->get_colorimetry(data, edid);

        list_for_each_entry(mode, &connector->probed_modes, head) {
            vic = drm_match_cea_mode(mode);

            if (mode->picture_aspect_ratio == HDMI_PICTURE_ASPECT_NONE) {
                if (vic >= 93 && vic <= 95)
                    mode->picture_aspect_ratio = HDMI_PICTURE_ASPECT_16_9;
                else if (vic == 98)
                    mode->picture_aspect_ratio = HDMI_PICTURE_ASPECT_256_135;
            }
        }
......
```

3. Continue to modify the kernel/drivers/gpu/drm/bridge/synopsys/dw-hdmi.c driver file, find the dw_hdmi_default_modes[] array, which defines some resolutions. Check if there is the resolution you need, keep only the resolution you need, and comment out the rest of the resolutions. If the resolution you need is not found in this array, you can look for it in the kernel/drivers/gpu/drm/drm_edid.c file and then add it to dw-hdmi.c. Here, we take keeping the 1280x720 resolution as an example:

```plain
static const struct drm_display_mode dw_hdmi_default_modes[] = {
        /* 4 - 1280x720@60Hz 16:9 */
       { DRM_MODE("1280x720", DRM_MODE_TYPE_DRIVER, 74250, 1280, 1390,
                   1430, 1650, 0, 720, 725, 730, 750, 0,
                   DRM_MODE_FLAG_PHSYNC | DRM_MODE_FLAG_PVSYNC),
          .picture_aspect_ratio = HDMI_PICTURE_ASPECT_16_9, },
        /* 16 - 1920x1080@60Hz 16:9 */
/*      { DRM_MODE("1920x1080", DRM_MODE_TYPE_DRIVER, 148500, 1920, 2008,
                   2052, 2200, 0, 1080, 1084, 1089, 1125, 0,
                   DRM_MODE_FLAG_PHSYNC | DRM_MODE_FLAG_PVSYNC),
*/          .picture_aspect_ratio = HDMI_PICTURE_ASPECT_16_9, },
        /* 31 - 1920x1080@50Hz 16:9 */
/*      { DRM_MODE("1920x1080", DRM_MODE_TYPE_DRIVER, 148500, 1920, 2448,
                   2492, 2640, 0, 1080, 1084, 1089, 1125, 0,
                   DRM_MODE_FLAG_PHSYNC | DRM_MODE_FLAG_PVSYNC),
          .picture_aspect_ratio = HDMI_PICTURE_ASPECT_16_9, },
*/      /* 19 - 1280x720@50Hz 16:9 */
/*      { DRM_MODE("1280x720", DRM_MODE_TYPE_DRIVER, 74250, 1280, 1720,
                   1760, 1980, 0, 720, 725, 730, 750, 0,
                   DRM_MODE_FLAG_PHSYNC | DRM_MODE_FLAG_PVSYNC),
          .picture_aspect_ratio = HDMI_PICTURE_ASPECT_16_9, },
*/      /* 17 - 720x576@50Hz 4:3 */
/*      { DRM_MODE("720x576", DRM_MODE_TYPE_DRIVER, 27000, 720, 732,
                   796, 864, 0, 576, 581, 586, 625, 0,
                   DRM_MODE_FLAG_NHSYNC | DRM_MODE_FLAG_NVSYNC),
          .picture_aspect_ratio = HDMI_PICTURE_ASPECT_4_3, },
*/      /* 2 - 720x480@60Hz 4:3 */
/*      { DRM_MODE("720x480", DRM_MODE_TYPE_DRIVER, 27000, 720, 736,
                   798, 858, 0, 480, 489, 495, 525, 0,
                   DRM_MODE_FLAG_NHSYNC | DRM_MODE_FLAG_NVSYNC),
          .picture_aspect_ratio = HDMI_PICTURE_ASPECT_4_3, },
*/};
```

4. Modify the device tree file kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi, and add timing in &route_hdmi, with the following content:

```plain
&route_hdmi {
        status = "disabled";
        connect = <&vp0_out_hdmi>;
        force-output;

        force_timing {
                clock-frequency = <74250000>;
                hactive = <1280>;
                vactive = <720>;
                hback-porch = <220>;
                hfront-porch = <110>;
                vback-porch = <20>;
                vfront-porch = <5>;
                hsync-len = <40>;
                vsync-len = <5>;
                hsync-active = <1>;
                vsync-active = <1>;
                de-active = <0>;
                pixelclk-active = <0>;

        };
};

```

Note: The parameters in the device tree must be consistent with the parameters in the driver's default_modes, otherwise the logo cannot be displayed correctly.

After modifying the source code, save the configuration, recompile the kernel to generate the boot.img image, and flash the image to the board.

For specific instructions, please refer to [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](https://forlinx-book.yuque.com/rh74yu/ok3568/thh9g07lw23i25ke). (Click on the blue text to go to the link)

### 2.4.2 EDP Fixed Screen Resolution
Reference Document: [rockchip_drm_integration_helper-zh.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2026/pdf/22794272/1770342674863-2892528a-2302-44b3-8367-bc93b1e8cceb.pdf)

Modify the kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi device tree file, use the display-timings structure, and directly write the timing of the EDP screen into the DTS file (modify the screen parameters according to the screen manual):

```plain
edp-panel {
                compatible = "simple-panel";
                prepare-delay-ms = <120>;
                enable-delay-ms = <120>;
                unprepare-delay-ms = <120>;
                disable-delay-ms = <120>;
                backlight = <&edp_backlight>;
                enable-gpios = <&gpio0 RK_PC7 GPIO_ACTIVE_HIGH>;
                bus-format = <MEDIA_BUS_FMT_RGB888_1X24>;

                display-timings {
                        native-mode = <&edp_timing1>;

                        edp_timing1: timing1 {
                                clock-frequency = <65000000>;
                                hactive = <1024>;
                                vactive = <768>;
                                hback-porch = <160>;
                                hfront-porch = <136>;
                                vback-porch = <29>;
                                vfront-porch = <6>;
                                hsync-len = <24>;
                                vsync-len = <3>;
                                hsync-active = <0>;
                                vsync-active = <1>;
                                de-active = <1>;
                                pixelclk-active = <0>;
                        };
                };

                port {
                        panel_in_edp: endpoint {
                                remote-endpoint = <&edp_out_panel>;
                        };
                };
        };

```

After modifying the device tree, save the configuration, recompile the kernel to generate the boot.img image, and flash the image to the board.

For specific instructions, please refer to [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](https://forlinx-book.yuque.com/rh74yu/ok3568/thh9g07lw23i25ke). (Click on the blue text to go to the link)

After the update, select EDP for screen display during the U-Boot stage, and you will see the following printout:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/display/ok3568-linux-5-10-display-interface-adaptation-en/1770345280464_ece9c855_0c8c_435f_9624_9ec7c6192928.png)

After startup, the screen parameters have also taken effect:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/display/ok3568-linux-5-10-display-interface-adaptation-en/1770345322505_4d9a0331_39f4_42f9_9d35_3aa4f2681dbe.png)
