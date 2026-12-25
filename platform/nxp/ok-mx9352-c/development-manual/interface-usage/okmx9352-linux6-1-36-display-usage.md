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

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871198396-75f4d855-a678-420c-8c80-475a898d87e2.png)

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871198685-9997275d-5b9d-499e-8935-0258be06cc2a.png)

The screen parameters are already configured, and the resolution can be switched in the U-Boot menu.

Connect the LCD screen to the RGB interface, set DIP switches 6 and 7 to ON, and set 1, 2, 3, 4, 5, and 8 to OFF:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871198948-53acac10-8815-48d3-a17e-7c855150c525.png)

Press Space at startup to enter the U-Boot command line, select `2` to enter the display type selection screen, and enter `1` to switch the resolution and screen type:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871199321-29deacf4-86fa-4148-a560-664899f67bf0.png)

Enter `1` to switch the resolution:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871199570-b523fc47-6f40-409e-9b46-2caa4617f07d.png)

Enter `0` to save the settings:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871199856-a24bfc3e-fae0-478c-98ca-0045e5bec87e.png)

Select `1` to reboot:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871200135-6515b9e4-9107-4cb1-81d6-eae9a70e50db.png)

After booting, display and touch work normally.

### 1.1 Modifying Screen Parameters in the Device Tree

Here `clock-frequency = fframe * (hfront + hback + hsync + xres) * (vfront + vback + vsync + yres)`, where `fframe = 60`:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871200402-6969d93c-2249-42c0-b4a6-d05852832a1e.png)

### 1.2 Rebuilding the DTB File

Refer to the compilation manual to compile the device tree and generate a new `.dtb`, then refer to the User Manual to update the device tree separately, or replace the device tree file with the same name in the flashing tool and re-flash.

> **Note:** These screen parameters are modified directly from the 1024x600 resolution, so the 1024x600 option must be selected in the U-Boot menu. To add a new menu option, the U-Boot source code must be modified, which is not open source.

## 2. LVDS Interface

1. Check the LVDS screen parameters:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871263541-34e135cf-416c-4e54-8465-c307f3ed3e31.png)

2. Power off, connect the LVDS screen to the LVDS interface, and set DIP switches 2 and 3 to ON, and 1, 5, 6, 7, and 8 to OFF.

3. Press Space at startup to enter the U-Boot command line, select `2` to enter the screen selection screen, and press `1` to select the LVDS screen type:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871263744-eb14e33c-7b89-4cff-b2f5-30f232b12b08.png)

4. Select `0` to save the settings, then select `1` to reboot.

The display works normally and touch is available after power-on.

Currently, Forlinx's 10.1-inch LVDS capacitive touch screen with 1280x800 resolution is supported; please contact sales if required.

> **Note:** Adjusting the LVDS screen resolution is not currently supported.

## 3. MIPI Interface

Adapting a MIPI display generally requires the initialization sequence provided by the panel manufacturer to be written into the driver. The following uses the ILI9881C MIPI display controller as an example.

### 3.1 Device Tree Modification

First, modify the device tree. Open `OK-MX93-C.dts` (if the carrier board follows the Forlinx V1.1 design, open `OK-MX93-C-V1-1.dts`) and change the `compatible` value matching the MIPI driver to `compatible = "bananapi,lhr050h41"`, as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723427577000-18a58cb2-60ed-496b-8478-7f0b63cc9f73.png)

### 3.2 Driver Modification

Open the driver corresponding to ILI9881C: `drivers/gpu/drm/panel/panel-ilitek-ili9881c.c`. You can see the array storing the initialization sequence:

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723427761651-444d19c4-1585-4023-a2ed-c71bb9dc45ef.png)

For how to fill in this array, refer to the initialization sequence provided by the panel vendor. The figure below shows the vendor-provided initialization sequence and the meaning of the commands:

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723427793216-4e00a7a4-6e65-4e94-bb9a-899916febe59.png)

If writing these initialization sequences requires specific timing, follow the timing requirements strictly. For the MIPI panel on hand, writing registers on Page 0 has timing requirements as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723427821032-b4e7f418-a450-402a-bb96-acd74ee82753.png)

Write them according to the requirements:

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723427852309-5eadacc3-ab46-4d65-9d9d-cc4e8f604c09.png)

Once the initialization sequence is written, the screen should light up. Next, adjust the screen parameters, which can also be requested from the panel manufacturer. The panel parameters for this driver are not modified in the device tree, so the device tree screen parameters mentioned earlier have no effect; they must be modified in the driver, as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723427876396-84b44b80-68d7-444b-87a0-803c368c6fb3.png)

The meaning of each parameter is as follows:

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723427892113-dee0e293-2904-477f-bbee-8962035001e0.png)

Ask the manufacturer for the front-porch and back-porch settings (the figure below corresponds to the parameters above, shown only for illustration and not the parameters of this MIPI panel):

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723427918020-32a07979-49db-4cb8-9bbf-67f510093a55.png)

### 3.3 Building the Driver into the Kernel

Configure through the graphical interface. Before running `make menuconfig`, set up the environment variables:

```plain
. /opt/fsl-imx-xwayland/6.1-mickledore/environment-setup-armv8a-poky-linux
```

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723428085514-6a95ab6b-5a2e-4204-acad-383857c6a6e0.png)

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723428104773-60ec6f6c-bc10-4acf-82b8-b78276343fb8.png)

When the screen below appears, press `1` and then Space to select `*`:

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723428137572-7dc50b2d-0958-4474-8281-b3b90da4ef47.png)

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723428147130-05225fb5-c2d8-43fc-af80-a340407dc142.png)

After selection, exit all the way and choose Save. At this point, the 9881C driver in `.config` is set to `y`:

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723428162442-0f3a55df-9f71-4d37-923a-ef681fb86489.png)

After configuration, refer to the i.MX93 compilation manual to build the kernel separately. Finally, place the compiled `Image` in the path below on the board, run `sync`, and reboot:

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723428188459-556329d8-2652-446f-a48b-f737cd9c8723.png)

### 3.4 Precautions

If the screen has no control over the reset/power pins, comment out the corresponding parts of the driver; otherwise, loading the driver will fail because the corresponding device tree properties cannot be obtained. If such pins are available, add the corresponding properties to the device tree:

![](https://cdn.nlark.com/yuque/0/2024/png/45411062/1723428502775-234a94ed-b1c8-4d02-9387-a1926c1ebc12.png)
