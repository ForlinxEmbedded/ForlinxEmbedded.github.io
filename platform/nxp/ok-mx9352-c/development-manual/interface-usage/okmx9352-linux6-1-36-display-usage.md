# OKMX9352 Linux 6.1.36 Display Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2023 | V1.0 | Initial Version |

## Overview

This document describes how to switch between different displays on the OKMX93xx series development board.

> **Note:** Please refer to [Kernel and Device Tree Modification](../kernel-device-tree/okmx9352-linux6-1-36-kernel-and-device-tree-modification.md) to confirm which device tree you are using.

## 1. RGB Interface

The default display on the i.MX93 is RGB at 1024x600 resolution.

Device tree: `OKMX93-linux-kernel/arch/arm64/boot/dts/freescale/OK-MX93-C.dts`

Find `panel-rgb`: you can see RGB screen configurations for 1024x600 and 800x480:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1718871198396_75f4d855_a678_420c_8c80_475a898d87e2.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1718871198685_9997275d_5b9d_499e_8935_0258be06cc2a.png)

The screen parameters are already configured, and the resolution can be switched in the U-Boot menu.

Connect the LCD screen to the RGB interface, set DIP switches 6 and 7 to ON, and set 1, 2, 3, 4, 5, and 8 to OFF:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1718871198948_53acac10_8815_48d3_a17e_7c855150c525.png)

Press Space at startup to enter the U-Boot command line, select `2` to enter the display type selection screen, and enter `1` to switch the resolution and screen type:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1718871199321_29deacf4_86fa_4148_a560_664899f67bf0.png)

Enter `1` to switch the resolution:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1718871199570_b523fc47_6f40_409e_9b46_2caa4617f07d.png)

Enter `0` to save the settings:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1718871199856_a24bfc3e_fae0_478c_98ca_0045e5bec87e.png)

Select `1` to reboot:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1718871200135_6515b9e4_9107_4cb1_81d6_eae9a70e50db.png)

After booting, display and touch work normally.

### 1.1 Modifying Screen Parameters in the Device Tree

Here `clock-frequency = fframe * (hfront + hback + hsync + xres) * (vfront + vback + vsync + yres)`, where `fframe = 60`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1718871200402_6969d93c_2249_42c0_b4a6_d05852832a1e.png)

### 1.2 Rebuilding the DTB File

Refer to the compilation manual to compile the device tree and generate a new `.dtb`, then refer to the User Manual to update the device tree separately, or replace the device tree file with the same name in the flashing tool and re-flash.

> **Note:** These screen parameters are modified directly from the 1024x600 resolution, so the 1024x600 option must be selected in the U-Boot menu. To add a new menu option, the U-Boot source code must be modified, which is not open source.

## 2. LVDS Interface

1. Check the LVDS screen parameters:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1718871263541_34e135cf_416c_4e54_8465_c307f3ed3e31.png)

2. Power off, connect the LVDS screen to the LVDS interface, and set DIP switches 2 and 3 to ON, and 1, 5, 6, 7, and 8 to OFF.

3. Press Space at startup to enter the U-Boot command line, select `2` to enter the screen selection screen, and press `1` to select the LVDS screen type:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1718871263744_eb14e33c_7b89_4cff_b2f5_30f232b12b08.png)

4. Select `0` to save the settings, then select `1` to reboot.

The display works normally and touch is available after power-on.

Currently, Forlinx's 10.1-inch LVDS capacitive touch screen with 1280x800 resolution is supported; please contact sales if required.

> **Note:** Adjusting the LVDS screen resolution is not currently supported.

## 3. MIPI Interface

Adapting a MIPI display generally requires the initialization sequence provided by the panel manufacturer to be written into the driver. The following uses the ILI9881C MIPI display controller as an example.

### 3.1 Device Tree Modification

First, modify the device tree. Open `OK-MX93-C.dts` (if the carrier board follows the Forlinx V1.1 design, open `OK-MX93-C-V1-1.dts`) and change the `compatible` value matching the MIPI driver to `compatible = "bananapi,lhr050h41"`, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723427577000_18a58cb2_60ed_496b_8478_7f0b63cc9f73.png)

### 3.2 Driver Modification

Open the driver corresponding to ILI9881C: `drivers/gpu/drm/panel/panel-ilitek-ili9881c.c`. You can see the array storing the initialization sequence:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723427761651_444d19c4_1585_4023_a2ed_c71bb9dc45ef.png)

For how to fill in this array, refer to the initialization sequence provided by the panel vendor. The figure below shows the vendor-provided initialization sequence and the meaning of the commands:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723427793216_4e00a7a4_6e65_4e94_bb9a_899916febe59.png)

If writing these initialization sequences requires specific timing, follow the timing requirements strictly. For the MIPI panel on hand, writing registers on Page 0 has timing requirements as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723427821032_b4e7f418_a450_402a_bb96_acd74ee82753.png)

Write them according to the requirements:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723427852309_5eadacc3_ab46_4d65_9d9d_cc4e8f604c09.png)

Once the initialization sequence is written, the screen should light up. Next, adjust the screen parameters, which can also be requested from the panel manufacturer. The panel parameters for this driver are not modified in the device tree, so the device tree screen parameters mentioned earlier have no effect; they must be modified in the driver, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723427876396_84b44b80_68d7_444b_87a0_803c368c6fb3.png)

The meaning of each parameter is as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723427892113_dee0e293_2904_477f_bbee_8962035001e0.png)

Ask the manufacturer for the front-porch and back-porch settings (the figure below corresponds to the parameters above, shown only for illustration and not the parameters of this MIPI panel):

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723427918020_32a07979_49db_4cb8_9bbf_67f510093a55.png)

### 3.3 Building the Driver into the Kernel

Configure through the graphical interface. Before running `make menuconfig`, set up the environment variables:

```plain
. /opt/fsl-imx-xwayland/6.1-mickledore/environment-setup-armv8a-poky-linux
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723428085514_6a95ab6b_5a2e_4204_acad_383857c6a6e0.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723428104773_60ec6f6c_bc10_4acf_82b8_b78276343fb8.png)

When the screen below appears, press `1` and then Space to select `*`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723428137572_7dc50b2d_0958_4474_8281_b3b90da4ef47.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723428147130_05225fb5_c2d8_43fc_af80_a340407dc142.png)

After selection, exit all the way and choose Save. At this point, the 9881C driver in `.config` is set to `y`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723428162442_0f3a55df_9f71_4d37_923a_ef681fb86489.png)

After configuration, refer to the i.MX93 compilation manual to build the kernel separately. Finally, place the compiled `Image` in the path below on the board, run `sync`, and reboot:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723428188459_556329d8_2652_446f_a48b_f737cd9c8723.png)

### 3.4 Precautions

If the screen has no control over the reset/power pins, comment out the corresponding parts of the driver; otherwise, loading the driver will fail because the corresponding device tree properties cannot be obtained. If such pins are available, add the corresponding properties to the device tree:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-display-usage/1723428502775_234a94ed_b1c8_4d02_9387_a1926c1ebc12.png)
