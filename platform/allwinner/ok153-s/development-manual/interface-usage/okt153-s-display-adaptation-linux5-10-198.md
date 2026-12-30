# OKT153-S Display Interface Adaptation (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ok153 platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 15/07/2026 | V1.0 | Document Created |

## Overview

Based on the OKT153-S R1 documentation, this document describes LVDS, LCD, and MIPI panel adaptation; other platforms may also refer to it.

## 1. U-Boot Modification

U-Boot in the T153 SDK is not open source. When debugging a brand-new display, change the U-Boot panel selection to `none` mode.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1784104685077_05d54394_9c67_4157_a517_57c03457d046.png)

You can also modify the environment variables in `env.cfg` in the source tree.

NAND version: `device/config/chips/t153/configs/okt153_nand/buildroot/env.cfg`

eMMC version: `device/config/chips/t153/configs/okt153_emmc/buildroot/env.cfg`

Modification:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1784105165151_10ad777e_3ae9_4998_a25e_a5195de6748d.png)

Only after making these changes can you debug panel timings normally in the kernel. Once debugging is finished, if you want to

## 2. LCD Panel Adaptation

This section uses an adapted 1024*600 LCD panel as an example.

### 2.1 Enabling the Display Path in the Device Tree

Enable `route_rgb0`:

Device tree path: `bsp/configs/linux-5.10-origin/sun8iw22p1.dtsi`

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1785223043726_ec24b006_97aa_45e8_ac22_45de86ec34ef.png)

Enable `rgb0`:

Device tree path: `device/product/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux.dts`

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1785223496091_bc200086_9482_41f4_abba_d4ced516c6f6.png)

Enable `rgb_panel`:

Device tree path: `device/product/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux.dts`

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1785223285418_167ac24b_515c_4198_b35e_f7baca409b4d.png)

### 2.2 Tuning Panel Timings

Check the panel vendor's datasheet for the timing section; a screenshot is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1784105718638_8a59682e_b6f9_4994_93d2_67661aa4a1d0.png)

Refer to the panel datasheet and write the following parameters in the **`rgb_timing0`** node of the device tree:

| Device Tree Parameter | Meaning (DRM Standard Definition) | Datasheet Parameter | Current Value |
| --- | --- | --- | --- |
| **clock-frequency** | Pixel clock (DCLK) frequency | fclk | 51.2 MHz |
| **hactive** | Horizontal active display area (resolution width) | thd | 1024 |
| **hfront-porch** | Idle cycles from the end of active data to the start of HSYNC | thfp | 83 |
| **hsync-len** | HSYNC pulse width (low or high level duration in cycles) | thpw | 161 |
| **hback-porch** | Idle cycles from the end of HSYNC to the start of active data | thbp | 35 |
| **vactive** | Vertical active display area (resolution height) | tvd | 600 |
| **vfront-porch** | Idle lines from the end of active data to the start of VSYNC | tvfp | 15 |
| **vsync-len** | VSYNC pulse width (lines) | tvpw | 10 |
| **vback-porch** | Idle lines from the end of VSYNC to the start of active data | tvb | 25 |
| **hsync-active = <0>** | HSYNC signal polarity, 0 = active low | - | Active low |
| **vsync-active = <0>** | VSYNC signal polarity, 0 = active low | - | Active low |
| **de-active = <0>** | DE (Data Enable) signal polarity, 0 = active low | - | Active low |
| **pixelclk-active = <0>** | Pixel clock sampling edge, 0 = falling/rising edge (driver-dependent) | - | Falling or rising edge |

All corresponding parameters can be found in the datasheet provided by the panel vendor, which typically recommends min, typ, and max values. During daily tuning, if the display result is not satisfactory, adjust these values up or down around the typical values. When changing a timing parameter, update the overall pixel clock accordingly.

Calculation formula: Pixel clock = Horizontal total period × Vertical total period × Refresh rate. Horizontal total period = **hactive + hfront-porch + hsync-len + hback-porch**. Vertical total period = **vactive + vfront-porch + vsync-len + vback-porch**. Refresh rate: **generally 60 Hz, as stated in the screenshot above**.

## 3. LVDS Panel Adaptation

### 3.1 Enabling the Display Path in the Device Tree

Enable `route_lvds0`:

Device tree path: `bsp/configs/linux-5.10-origin/sun8iw22p1.dtsi`

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1785226207458_9f4022f5_da44_4f9e_b3c1_46f3e727a7f0.png)

Enable `lvds0`:

Device tree path: `device/product/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux.dts`

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1785226453329_9ef3cafb_802c_4a26_abdc_ffc760d0d26d.png)

Enable the `lvds_panel` node:

Path: `device/product/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux.dts`

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1785226416270_7dcffc9a_b2fe_4fd2_99e5_51f54e1f92e2.png)

### 3.2 LVDS Interface Mode Description

The **`dual-channel`** parameter under the **`lvds0`** node has the following values:

`0`: single 8-lane panel, output from `lvds0`.

`1`: dual 8-lane panel, with `lvds0` and `lvds1` outputting one image together.

`2`: two single 8-lane panels, with `lvds0` and `lvds1` outputting the same image to drive two displays (both panels must have the same timings and resolution).

The **`bus-format`** parameter under the **`lvds_panel`** node has the following options:

`MEDIA_BUS_FMT_RGB666_1X7X3_SPWG`: 18-bit RGB, 3 data lanes, SPWG bit order

`MEDIA_BUS_FMT_RGB888_1X7X4_SPWG`: 24-bit RGB, 4 data lanes, SPWG bit order

`MEDIA_BUS_FMT_RGB888_1X7X4_JEIDA`: 24-bit RGB, 4 data lanes, JEIDA bit order

**SPWG vs. JEIDA:** **SPWG** (also called VESA) is the mainstream modern panel standard, with the high bit first. **JEIDA** is an older Japanese standard whose bit order differs from SPWG (MSB/LSB arrangement is reversed).

Search for these parameters in the panel datasheet; selecting the wrong one will cause abnormal colors.

### 3.3 Tuning Panel Timings

Check the panel vendor's datasheet for the timing section; a screenshot is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1785229034381_ccb60c33_2136_4f69_a663_ca9074424cb7.png)

Refer to the panel datasheet and write the following parameters in **`lvds_timing0`**:

| Category | Device Tree Field | Meaning (DRM Standard Definition) | Datasheet Parameter | Current Value |
| --- | --- | --- | --- | --- |
| **Clock** | clock-frequency | Pixel clock (DCLK) | fclk | **72000000** |
| **Horizontal Timing** | hactive | Horizontal active display area | thd | **1280** |
| | hfront-porch | Idle cycles from the end of active data to the start of sync | thfp | **140** |
| | hsync-len | HSYNC pulse width (low or high level duration) | thpw | **10** |
| | hback-porch | Idle cycles from the end of HSYNC to the start of active data | thbp | **10** |
| **Vertical Timing** | vactive | Vertical active display area | tvd | **800** |
| | vfront-porch | Idle lines from the end of active data to the start of VSYNC | tvfp | **2** |
| | vsync-len | VSYNC pulse width (lines) | tvpw | **20** |
| | vback-porch | Idle lines from the end of VSYNC to the start of active data | tvbp | **1** |

In this datasheet, only the horizontal and vertical active display areas are fixed; the other parameters are given as combined totals. In this case, you need to distribute the remaining total reasonably among the individual parameters.

Calculation formula: Pixel clock = Horizontal total period × Vertical total period × Refresh rate. Horizontal total period = **hactive + hfront-porch + hsync-len + hback-porch**. Vertical total period = **vactive + vfront-porch + vsync-len + vback-porch**. Refresh rate: **generally 60 Hz, as stated in the screenshot above**.

## 4. MIPI Panel Adaptation

### 4.1 Enabling the Display Path in the Device Tree

Enable the **`route_dsi0`** node:

Device tree path: `bsp/configs/linux-5.10-origin/sun8iw22p1.dtsi`

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1785232208796_9eef9353_bccf_465f_837c_d3e0d058f4b8.png)

Enable the **`dsi0`** node:

Device tree path: `device/product/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux.dts`

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1785232256703_8f62cb44_5d5f_447a_b799_c25a144dff46.png)

Enable the **`panel_0@0`** node:

Device tree path: `device/product/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux.dts`

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1785232373914_20685fb9_a7d3_418d_9c53_6d42afa5e174.png)

### 4.2 Tuning Panel Timings

Check the panel vendor's datasheet for the timing section; a screenshot is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1785304990661_7af11231_1f65_433d_9586_40cc0c13b8bc.png)

Refer to the panel datasheet and write the following parameters in **`timing0`**:

| Category | Device Tree Field | Meaning (DRM Standard Definition) | Datasheet Parameter | Current Value |
| --- | --- | --- | --- | --- |
| **Clock** | clock-frequency | Pixel clock (DCLK) | fclk | **4500000** |
| **Horizontal Timing** | hactive | Horizontal active display area | thd | **1024** |
| | hfront-porch | Idle cycles from the end of active data to the start of sync | thfp | **40** |
| | hsync-len | HSYNC pulse width (low or high level duration) | thpw | **48** |
| | hback-porch | Idle cycles from the end of HSYNC to the start of active data | thbp | **48** |
| **Vertical Timing** | vactive | Vertical active display area | tvd | **600** |
| | vfront-porch | Idle lines from the end of active data to the start of VSYNC | tvfp | **40** |
| | vsync-len | VSYNC pulse width (lines) | tvpw | **4** |
| | vback-porch | Idle lines from the end of VSYNC to the start of active data | tvbp | **48** |

This datasheet does not provide **`hback-porch`** or **`vback-porch`**. There are two options: try some values yourself, or consult the panel manufacturer about the timing configuration.

### 4.3 Initialization Sequence

Our panel does not require an initialization sequence, so none is written above. However, some panels do require one, so the following describes how to fill in the initialization sequence.

For example, suppose the vendor provides the following initialization sequence:

```text
//L19881C-0D+HSD7.0IPS(HSD07OBWW5-A)800x1280_4line_20211006
SSD_SEND(0x0F,0x98,0x81,0x03);
//GIP_1
SSD_SEND(0x01,0x00);
SSD_SEND(0x02,0x00);
SSD_SEND(0x03,0x72);    //STVA 3H
SSD_SEND(0x04,0x00);    //STVB
SSD_SEND(0x05,0x00);    //STVC
SSD_SEND(0x06,0x09);    //STVA_Rise
SSD_SEND(0x07,0x00);    //STVB_Rise
SSD_SEND(0x08,0x00);    //STVC_Rise
SSD_SEND(0x09,0x00);    //STVA_non overlap 2.5us=14
SSD_SEND(0x0a,0x00);
SSD_SEND(0x0b,0x00);
//...
SSD_SEND(0x11,0x00);
Delay,0x120
SSD_SEND(0x29,0x00);
Delay,0x20
```

Conversion rule description:

| Element | Format Description |
| --- | --- |
| **Command Format** | [Instruction Type] [Delay/Length] [Parameter Count] [Command] [Parameters...] |
| **Instruction Type** | `39` → Long packet (parameter count > 2); `15` → Short packet (parameter count ≤ 2); `05` → DCS command only, no parameters |
| **Delay** | Hexadecimal value, e.g., `0x78` = 120 ms, representing the delay after command execution |
| **Parameter Length** | The byte immediately following the instruction indicates the number of parameters (excluding the command byte) |

Example analysis:

Original line: `SSD_SEND(0x0F,0x98,0x81,0x03);`

- Command: `0x0F`

- Parameters: `0x98, 0x81, 0x03` (3 parameters in total)

- Parameter count > 2 → use instruction type `39`

- No delay → delay is `00`

- Conversion result: `39 00 04 ff 98 81 03` (note that the actual command byte may be `ff`; see below)

Write the final conversion result under the **`timing0`** node of the device tree:

```text
panel-init-sequence = [
    39 00 04 ff 98 81 03
    15 00 02 01 00
    15 00 02 02 00
    15 00 02 03 72
    15 00 02 04 00
    15 00 02 05 00
    15 00 02 06 00
    15 00 02 07 00
    15 00 02 08 00
    15 00 02 09 00
    15 00 02 0a 00
    15 00 02 0b 00
    15 00 02 0c 00
    05 78 01 11
    05 14 01 29
];
```

As shown below: ![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-display-adaptation-linux5-10-198/1785374989431_dffef040_d62d_4c48_bd64_83ba4a66f795.png)

Of course, some panels do not need many initialization commands; simply send the following parameters in the initialization sequence:

```text
panel-init-sequence = [
    05 78 01 11
    05 14 01 29
];
```

## 4. Common Issues

### 1. clock-frequency (Pixel Clock)

- **Too high**: the display shows "Out of Range", or the image flickers / shows water-ripple interference.

- **Too low**: the image becomes dim and the refresh appears slow; in severe cases the screen goes black or the image is horizontally compressed.

#### 2. hfront-porch & hback-porch (Horizontal Front/Back Porch)

- **Sum far smaller than the typical value in the datasheet**: although the total period is within the allowed range, the **front and back porch distribution is uneven**. Symptom: **the image is shifted left or right as a whole**. If Front Porch is too small, the right edge of the image may be clipped with a black bar on the left; if Back Porch is too small, the left edge is clipped with a black bar on the right.

##### 3. hsync-len (HSYNC Pulse Width) — **The Most Critical Risk at Present**

- **An overly wide HSYNC pulse** prevents the panel's internal horizontal phase-locked loop (H-PLL) from locking properly or causes loss of lock. Symptom: **severe horizontal jitter, tearing, or a completely black screen** (some panels enter protection mode). Even if an image appears, jagged distortion may occur at the edges.

##### 4. vfront-porch & vback-porch & vsync-len (Vertical Timing)

- **If any of the three is set too extremely**: the image will **scroll vertically, flicker**, or show repeated halves of the image.

- **If the total number of lines is too high**: the screen goes black or the image is vertically compressed with large black bars.

##### 5. Polarity Configuration (hsync/vsync/de)

- **HSYNC/VSYNC polarity reversed**: the screen shows severe noise, garbled content, or vertical/horizontal desynchronization (diagonal tearing). This is the most common mistake and usually must be adjusted when replacing a panel.

- **DE polarity reversed**: the display area is incorrect and the active area is shifted, possibly producing a **white screen or colored vertical stripes**, because invalid data is mistakenly treated as active pixels.
