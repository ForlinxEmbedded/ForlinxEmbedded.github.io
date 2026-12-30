# OK1028A-C Ubuntu 18.04 LVDS Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the OK1028A-C platform running Ubuntu 18.04, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/04/2022 | V1.0 | Initial Version |

## 1. Screen Rotation

Weston supports 0°, 90°, 180°, and 270° screen rotation. Modify the configuration file `/etc/xdg/weston/weston.ini`; for example, to rotate by 90°, set the `transform` option to `90`.

```text

root@forlinx:~# vi /etc/xdg/weston/weston.ini
……
[output]
name=DP-1
mode=1280x800@60
force-on=true
transform=90                                  //uncomment this line by removing the leading "#" to rotate by 90 degrees
……

```

## 2. Disabling Desktop Display

The demo interface on the 1028 board is implemented through the `marix.service` service. Check the status of the `marix.service` service.

```text

root@forlinx:~# systemctl status matrix.service
● matrix.service - matrix-browser
Loaded: loaded (/lib/systemd/system/matrix.service; enabled; vendor preset: enabled)
Active: active (running) since Thu 2022-06-09 14:59:37 CST; 6min ago
Main PID: 505 (matrix-browser.)
Tasks: 9 (limit: 1978)
CGroup: /system.slice/matrix.service
├─505 /bin/bash /usr/bin/matrix-browser.sh
└─515 /usr/bin/matrix-browser 127.0.0.1

Jun 09 14:59:37 forlinx systemd[1]: Started matrix-browser.
Jun 09 14:59:38 forlinx matrix-browser.sh[505]: libpng warning: iCCP: known incorrect sRGB profile
Jun 09 14:59:38 forlinx matrix-browser.sh[505]: libpng warning: iCCP: known incorrect sRGB profile
Jun 09 14:59:39 forlinx matrix-browser.sh[505]: Using Wayland-EGL
Jun 09 14:59:39 forlinx matrix-browser.sh[505]: Using the 'xdg-shell-v6' shell integration

```

Stopping the `matrix.service` service disables the desktop display.

## 2.1 Temporarily Disabling and Checking the Result

```text

root@forlinx:~# systemctl  stop matrix.service  //stop the service
root@forlinx:~# systemctl restart matrix.service  //restart the service

```

## 2.2 Permanently Disabling the Display

```text

root@forlinx:~# systemctl  disable matrix.service  //disable the service at boot
Removed /etc/systemd/system/multi-user.target.wants/matrix.service.

```

## 2.3 Permanently Enabling the Display

```text

root@forlinx:~# systemctl enable matrix.service  //enable the service at boot
Created symlink /etc/systemd/system/multi-user.target.wants/matrix.service → /lib/systemd/system/matrix.service.

```

## 3. Adapting a Single-Channel 8-Bit LVDS Panel

The native DP signal of OK1028A-C is converted to LVDS by LT7211; the current firmware is configured for single-port, 8-bit, VESA format. Forlinx currently uses a single-channel 8-bit LVDS panel with 1280x800 resolution. This section uses adapting a single-channel 8-bit LVDS panel with 1028x768 resolution as an example. Since panel manuals differ, the method is for reference only.

## **3.1 Preparations**

### 3.1.1 Hardware Principles

When you first receive a panel, first check whether the hardware itself is functional. It is recommended to have a hardware engineer inspect it. Key points when tuning a panel:

1) Ensure normal power supply;

2) Ensure the PWM pin selection and mode configuration are correct;

3) Measure whether the PWM pin signal has a normal waveform;

4) Some panel driver circuits also have a backlight enable signal; make sure it is enabled when the panel should light up.

### 3.1.2 Checking the Panel Manual

The clock frequency range of this panel is 50 MHz–80 MHz; resolution is 1024x768.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051445415-a3146a9d-376c-436f-94a6-0a4367825ed7.png)

This panel supports both single-channel 6-bit and single-channel 8-bit modes: when `SEL68` is low, it is in single 6-bit mode; when `SEL68` is high, single 8-bit mode. The LVDS data format is VESA.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051472329-3fa4410e-9da9-4372-87a2-49bbac8eac81.png)

## **3.2 Software Modifications**

### 3.2.1 Modifying Timing Parameters

Path of the timing parameter file:

OK1028-linux-fs/packages/linux/OK1028-linux-kernel/drivers/gpu/drm/bridge/cadence/cdns-dp-core.c

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051492016-5b2f6a18-8c9e-44c8-998f-982220281ac1.png)

For the meaning of parameter values, refer to the `DRM_MODE` macro definitions in the header file `include/drm/drm_modes.h`:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051507968-63a92130-52fb-4a54-b938-a6aca0006b3e.png)

Meaning of each parameter:

```text

.hdisplay：1280         [horizontal display size ]
.hysnc_start(hss): 1328    [horizontal sync start]
.hsync_end(hse):1360    [horizontal sync end]
.htotal(ht):1440          [horizontal total size]
.hskew(hsk):0            [horizontal skew]    
.vdisplay(vd):800          [ vertical display size]
.vsync_start(vss):803       [vertical sync start]
.vsync_end(vse):809       [vertical sync end]
.vtotal(vt):823            [vertical total size]
.vscan(vs):0              [vertical scan?!]
.flags(f)=

```

Horizontal and vertical timings are defined according to the diagram below:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051538822-c001ca91-b49b-42a6-a628-c82f4083d46a.png)

Refer to the panel manual to obtain the corresponding timing parameters, as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051552946-8efdd359-42bd-41f2-b9e5-cd8d6cc84329.png)

```text

.name(nm): 1024x768
.clock(c):64995
.hdisplay(hd)： 1024
.hysnc_start(hss):1084
.hsync_end(hse):1184
.htotal(ht):1344
.hskew(hsk):0
.vdisplay(vd):768
.vsync_start(vss):778
.vsync_end(vse):787
.vtotal(vt):806

```

Actual calculation method for the Pixel clock:

Hsync_total * Vsync_total * vrefresh = 1344 x 806 x 60 = 64995 kHz

Enter the above information into the driver and comment out the original panel timings

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051581363-cd71fc18-23d8-4ff2-b6c3-58733279a81a.png)

### 3.2.2 Modifying the Kernel Device Tree

Modify the `Mode` in the DTS

Device tree path:

OK1028-linux-fs/packages/linux/OK1028-linux-kernel/arch/arm64/boot/dts/freescale/OK1028A-C.dts

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051606763-94569686-265e-4842-b2d4-4b56eed64f61.png)

### 3.2.3 Modifying the DP Clock in the DTSI

DP clock calculation:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051624665-35b281f9-de8f-4b01-8475-1df885382b31.png)

fpll_phi = fpll_VCO / PLLDV[RFDHI]

DP pixel clock = fpll_VCO = fpll_phi x PLLDV[RFDHI]

`fpll_VCO` must be specified in the device tree and cannot be changed after system startup; it ranges from 650 MHz to 1300 MHz. `PLLDV[RFDHI]` ranges from 1 to 64; simply ensure that VCO is divisible by the LVDS pixel clock and the divisor is between 1 and 64.

For example, Forlinx's default panel clock is 71100 kHz; here `vco-frequency=1066500000` Hz and `PLLDV[RFDHI]=15`.

Device tree path: `OK1028-linux-fs/packages/linux/OK1028-linux-kernel/arch/arm64/boot/dts/freescale/fsl-ls1028a.dtsi`

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051644024-710fdbe9-f91e-41b1-bf78-dd2e9522893f.png)

For a 1024x768 LVDS panel: pixel clock `fpll_phi = 64995` kHz, `PLLDV[RFDHI] = 15`, `fpll_VCO = fpll_phi * PLLDV[RFDHI] = 64995 * 15 = 974925000` Hz.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051660117-20a5b1e3-693d-405a-9447-f429238b1ea7.png)

### 3.2.4 Modifying Boot Parameters

File path: `OK1028-linux-fs/configs/board/ls1028ardb/manifest`

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051679060-f30f8e48-3ec5-4e33-b701-1c517cf6cccb.png)

### 3.2.5 Display Result

Perform a full build, flash the image, and verify; the result is shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051702687-eb65137f-87c7-483b-a2b0-a706ca27e4df.png)

## 4. Adapting a Dual-LVDS Panel

The native DP signal of OK1028A-C is converted to LVDS by LT7211; the current firmware is configured for single-port, 8-bit, VESA format.

To use dual LVDS in VESA format, both hardware and software timings and clocks must be modified. The following uses adapting a dual-LVDS panel with 1920x1080 resolution as an example.

## **4.1 Hardware Modification**

Change the LT7211 GPIO2 setting to a 1 kΩ pull-down.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051826616-900e90de-e37c-4b91-9786-31a6785dd720.png)

## **4.2 Software Modification**

Add the 1920x1080 timings according to the panel manual

Panel manual:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051848830-d7f92496-3abc-48f5-b0bb-2da90b955ee5.png)

The manual provides single-channel timings; obtain the required timings:

```text

hdisplay=Thd=960x2=1920
Hsync_start=1050x2=2100
Hsync_end=1065x2=2130
Hsync_total=1075x5=2150
Vdisplay=1080
Vsync_start=1090
Vsync_end=1110
Vsync_total=1130

```

Pixel clock range (60x2 ~ 75x2) = (120 ~ 150) MHz

Actual Pixel clock calculation: Hsync_total * Vsync_total * vrefresh = 2150

* 1130 * 60 = 145770

Enter the above information into the driver and comment out the original panel timings

Path of the timing parameter file:

OK1028-linux-fs/packages/linux/OK1028-linux-kernel/drivers/gpu/drm/bridge/cadence/cdns-dp-core.c

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051881912-6e6ea9bb-9c86-4405-9f7b-b08142884a46.png)

Modify the `Mode` in the DTS

Kernel device tree path:

OK1028-linux-fs/packages/linux/OK1028-linux-kernel/arch/arm64/boot/dts/freescale/OK1028A-C.dts

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051920320-e50f9d85-91c0-42e1-824d-db2b942c5804.png)

Modify the DP clock in the DTSI

Device tree path:

OK1028-linux-fs/packages/linux/OK1028-linux-kernel/arch/arm64/boot/dts/freescale/fsl-ls1028a.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051946458-af42c21f-2cd1-4136-a5a2-c2361258f5cd.png)

The DP clock calculation here is as follows:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051960296-7a03e017-ffe7-4342-b857-c80dd4a1e6bc.png)

DP pixel clock = fpll_phi = fpll_VCO / PLLDV[RFDHI]

`fpll_VCO` must be specified in the device tree and cannot be changed after system startup; it ranges from 600 MHz to 1300 MHz.

`PLLDV[RFDHI]` ranges from 1 to 64; simply ensure that VCO is divisible by the LVDS pixel clock and the divisor is between 1 and 64.

For example, Forlinx's default panel clock is 71100 kHz; here `vco-frequency=1066500000`, `PLLDV[RFDHI]=15`.

Here the pixel clock is 145770 kHz and `PLLDV[RFDHI]=8`; the DP clock is calculated as:

145770 kHz * 8 = 1166160000 Hz

For more details, refer to `LSDKUG_rev20.04.pdf`, page 459, and the kernel driver `drivers/clk/clk-plldig.c`.

Modify the environment variables in the manifest

vim configs/board/ls1028ardb/manifest

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051995336-592bf025-ef3c-466b-ad23-0f9244ba5f3c.png)
