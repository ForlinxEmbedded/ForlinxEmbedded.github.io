# TP2815 (4-Channel AHD to MIPI-CSI) Module Adaptation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2026/01/15 | V1.0 | Initial release |

## Overview

This document describes the adaptation and debugging of the TP2815 module on the following systems:
OK3562 Linux5.10.198 Buildroot
OK3568 Linux5.10.160 Buildroot
OK3576 Linux6.1.84 Buildroot
OK3588 Linux5.10.66 Buildroot
OK3562-UP4 Linux5.10.198 Buildroot
to adapt and debug the TP2815 module.
Note: This solution is based on the following User Data versions; for details, see the files in the corresponding packages:
OK3562-C_Linux5.10.198_User Data_R2
OK3568-C_Linux5.10.160_User Data_R4
OK3576-C_Linux6.1.84_User Data_R2
OK3588-C_Linux5.10.66+Qt5.15.2_User Data_R5
OK3562J-UP4_Linux5.10.198_User Data_R1
For details, see the files in the corresponding packages.
Test images and test results
[3568-Linux5.10.160-tp2815 Test Results.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1768284136919-6ca15feb-5aa9-4976-8a68-cbd49147b71d.rar)
[3576-Linux6.1.84-tp2815 Test Results.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1778232377520-ce63833d-20e6-4e09-a11c-7b47cee924cf.rar)
[3588-Linux5.10.66-tp2815 Test Results.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1778232417993-627bcbc6-0835-4706-b0f4-ec3a33db21d3.rar)

## 1. Solution Overview
This solution is based on the following User Data versions. For details, see the corresponding patch files.

OK3562-linux5.10.198 patch: [OK3562-linux5.10.198-tp2815.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60079601/1768282290377-f048f258-6ce6-4fa5-a640-3bce08c75efe.patch)

OK3568_linux5.10.160 patch: [OK3568_linux5.10.160-tp2815.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60079601/1768282396126-bc00fa83-c77a-4e2d-aaf4-6015132ee6a3.patch)

OK3576_linux6.1.84 patch: [OK3576_linux6.1.84-tp2815.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60079601/1768282433991-14d6c013-a18b-4ed3-ac28-a300d2266d3d.patch)

OK3588-linux5.10.66 patch: [OK3588-linux5.10.66-tp2815.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60079601/1768461237290-f6836bab-22cf-47c8-aeb9-df4915935de5.patch)

OK3562_UP4-linux5.10.198 patch: [OK3562_UP4_linux5.10.198_tp2815.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60079601/1774601687863-85f7cf48-2feb-4ad3-ad5d-7ec01a412400.patch)

This solution is based on the following User Data versions. For details, see the corresponding patch files.
1. If you are using the corresponding User Data and the SDK has not been modified before, you can apply the corresponding patch directly in the SDK `kernel` directory, then rebuild the image according to the User Compilation Manual and flash it to the development board. The OK3562-linux5.10.198 example is shown below.

Note: 1. Applying the patch on OK3588 requires `sudo`.

2. On OK3576, you cannot flash only the kernel; a full build and flash is required, otherwise the "Bluetooth frame reassembly failed" log will appear repeatedly.

```text
patch -p1 < OK3562-linux5.10.198-tp2815.patch
```

2. If you are using a different version of the User Data, or the device tree or defconfig files in the SDK have been modified, open the patch file and manually apply the changes to the source code, then rebuild the image according to the User Compilation Manual and flash it to the development board.

## 2. Precautions
In all the patches above, note the explanation of the `techpoint_enum_frame_interval` function: in the Linux 5.10 V4L2 framework, `techpoint_enum_frame_interval` is needed to allocate memory for storing frame data, so this function must be added. In Linux 6.1, this issue has been fixed and the function is no longer needed to allocate memory, so `techpoint_enum_frame_interval` can be omitted.

## 3. Camera Troubleshooting Commands
1. Check whether the driver is loaded using the following command:

```text
dmesg | grep "techpoint check"
```

If the output is as shown below, the TP2815 chip has been recognized and the driver is loaded properly. If the chip is not detected, check the following:
1. The Type-C connector on the module is not connected for power supply.
2. The MIPI FPC cable is connected incorrectly; a reversed FPC cable should be used.
3. If no output is printed after running the command, the image built with the patch may not have been flashed correctly.

```text
[root@ok3568:/]# dmesg | grep "techpoint check"
[    1.842107] techpoint 2-0044: techpoint check chip id CHIP_TP2855 !
```

**Note:**

1. You cannot tell whether the TP2815 is successfully driven by checking whether its indicator LED stays on after power-on. For example, on OK3588 the LED does not stay on even when the module is driven; it lights up only while the command is running.

2. On OK3588, this command cannot be used to check whether the driver is loaded, because the kernel identification string is not "techpoint check".

The module and wiring diagram are shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/ahd-to-mipi-csi/tp2815-4-channel-ahd-to-mipi-csi-module-adaptation-en/d05_img001.jpg)
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/ahd-to-mipi-csi/tp2815-4-channel-ahd-to-mipi-csi-module-adaptation-en/d05_img002.jpg)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/ahd-to-mipi-csi/tp2815-4-channel-ahd-to-mipi-csi-module-adaptation-en/d05_img003.jpg)

Wiring requirements:

1. Power the USB interface with a 5V supply.

2. Connect the MCSI-4LANE interface to the development board MIPI-CSI interface (OK3562 defaults to OV13850 MIPI, OK3568 has only one MIPI-CSI interface, and OK3576/OK3588 default to CAM1).

3. Connect the PX port of the TP2815 chip to the camera video signal line (usually yellow), and connect the power line (usually red) to the power adapter matching the camera model.

Note: VIN1 (`video0`) output is labeled P1 on the Forlinx module silkscreen; refer to the schematic for the exact mapping, or try each port one by one if it cannot be confirmed.

On the OK3562-UP4, silkscreen P1 corresponds to `video25`.

2. Command to query device nodes

```text
v4l2-ctl --list-devices --all
```

The printed output should contain the following section; the TP2815 uses the `rkcif_mipi_lvds` link.

```text
rkcif (platform:rkcif_mipi_lvds):
        /dev/video0
        /dev/video1
        /dev/video2
        /dev/video3
        /dev/video4
```

3. Display all video formats and detailed parameters supported by the specified device (`/dev/video0`); the TP2815 provides four channels, so you can query `video0` to `video3`.

```text
v4l2-ctl --list-formats-ext -d /dev/video0
```

4. Camera preview commands

1. Full-screen preview

```text
gst-launch-1.0 v4l2src device=/dev/video0 ! video/x-raw, format=NV12, width=1920,height=1080, framerate=30/1 ! waylandsink async=false
```

2. Fixed-position preview: set the window size to 500x300 with the origin at (0,0). To preview four video channels simultaneously on one screen, plan the window sizes and coordinates accordingly.

```text
gst-launch-1.0 v4l2src device=/dev/video0 ! videoconvert ! waylandsink render-rectangle="<0,0,500,300>" &
```

Fixed-position preview runs in the background. To stop it, find its process ID and terminate it with the `kill` command.

```text
ps -ef | grep gst-launch-1.0 | grep -v grep
```

If no preview image appears after running the command, check the following:

1. The AHD camera outputs no data. Check whether the camera connector is plugged in correctly against the module schematic. Currently, port VIN1 (`video0`) of the TP2815 chip is labeled P1 on the Forlinx module silkscreen; refer to the schematic for the exact mapping, or try each port one by one if it cannot be confirmed.

2. Check whether the AHD camera power supply is connected.

3. The preview command may be outputting to another display that is not connected. Select the screen according to the User Manual and set single-display mode for the current screen.

4. Poor FPC cable contact or bending may degrade the MIPI signal quality; try replacing the FPC cable and testing again.

+ If the camera image is corrupted after previewing, check whether the AHD camera resolution matches the one reported by the query command.

5. Camera video recording

1. Record 100 frames of H.264-encoded video while previewing. The output file `tp2855_video0_h264.mp4` is generated in the current directory.

```text
gst-launch-1.0 v4l2src device=/dev/video0 num-buffers=100 ! video/x-raw,format=NV12, width=640,height=480 ! tee name=t ! queue ! mpph264enc ! queue ! h264parse ! qtmux ! filesink location=tp2815_video0_h264.mp4 t. ! queue ! waylandsink
```

2. Decode and play back the H.264 video previously recorded from the AHD camera.

```text
gst-launch-1.0 filesrc location=tp2815_video0_h264.mp4 ! qtdemux ! h264parse ! mppvideodec ! waylandsink
```
