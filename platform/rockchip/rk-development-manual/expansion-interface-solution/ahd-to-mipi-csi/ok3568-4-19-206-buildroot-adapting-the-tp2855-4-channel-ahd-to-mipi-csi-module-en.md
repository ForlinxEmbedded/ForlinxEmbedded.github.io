# OK3568 4.19.206 Buildroot Adapting the TP2855 (4-Channel AHD to MIPI-CSI) Module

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
| 2026/05/26 | V1.0 | Initial release |

## Overview

This document provides the adaptation solution for the TP2855 module on the OK3568 4.19.206 Buildroot platform.

Patch for Linux 4.19.206

[OK3568_linux4.19-tp2855.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2024/patch/45387297/1724219185948-50ba2f10-87d6-4109-a07c-d96011ed0ff4.patch)

Test images and test results

[3568-Linux4.19.206-tp2855 Test Results.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2024/rar/45471242/1734076369047-ce4f0c6c-3202-424b-bfed-58447315d311.rar)

This solution is based on the following User Data versions. For details, see the corresponding patch files.

+ OK3568-C_Linux4.19.206_User Data_R3 (updated: 20231201)

1. If you are using this version of the User Data and the SDK has not been modified before, you can apply the patch directly in the SDK `kernel` directory with the command below, then rebuild the image according to the User Compilation Manual and flash it to the development board.

```shell
patch -p1 < OK3568_linux4.19-tp2855.patch
```

2. If you are using a different version of the User Data, or the device tree or defconfig files in the SDK have been modified, open the patch file and manually apply the changes to the source code, then rebuild the image according to the User Compilation Manual and flash it to the development board.


1. Check whether the driver is loaded using the following command:

```shell
dmesg | grep "techpoint check"
```

If the output is as shown below, the TP2855 chip has been recognized and the driver is loaded properly. If the chip is not detected, check the following:

1. The 3.3V power supply on the module is not connected or is insufficient.

2. The MIPI FPC cable is connected incorrectly; check whether a straight or reversed FPC cable is required.

3. If no output is printed after running the command, the image built with the patch may not have been flashed correctly.

```shell
[root@ok3568:/]# dmesg | grep "techpoint check"
[    1.842107] techpoint 2-0044: techpoint check chip id CHIP_TP2855 !
```

2. Command to query device nodes

```shell
v4l2-ctl --list-devices --all
```

The printed output should contain the following section; the TP2855 uses the `rkcif_mipi_lvds` link.

```shell
rkcif (platform:rkcif_mipi_lvds):
        /dev/video0
        /dev/video1
        /dev/video2
        /dev/video3
        /dev/video4
```

3. Display all video formats and detailed parameters supported by the specified device (`/dev/video0`); the TP2855 provides four channels, so you can query `video0` to `video3`.

```shell
v4l2-ctl --list-formats-ext -d /dev/video0
```

4. Camera preview commands

1. Full-screen preview

```shell
gst-launch-1.0 v4l2src device=/dev/video0 ! video/x-raw, format=NV12, width=1920,height=1080, framerate=30/1 ! waylandsink async=false
```

2. Fixed-position preview: set the window size to 500x300 with the origin at (0,0). To preview four video channels simultaneously on one screen, plan the window sizes and coordinates accordingly.

```shell
gst-launch-1.0 v4l2src device=/dev/video0 ! video/x-raw, format=NV12, width=1920,height=1080, framerate=30/1 ! waylandsink window-width=500 window-height=300 window-x=0 window-y=0 async=false
```

If no preview image appears after running the command, check the following:

1. The AHD camera outputs no data. Check whether the camera connector is plugged in correctly against the module schematic. Currently, port VIN1 (`video0`) of the TP2855 chip is labeled P4 on the Forlinx module silkscreen; refer to the schematic for the exact mapping, or try each port one by one if it cannot be confirmed.

2. Check whether the AHD camera power supply is connected.

3. The preview command may be outputting to another display that is not connected. Select the screen according to the User Manual and set single-display mode for the current screen.

4. Poor FPC cable contact or bending may degrade the MIPI signal quality; try replacing the FPC cable and testing again.

+ If the camera image is corrupted after previewing, check whether the AHD camera resolution matches the one reported by the query command.

5. Camera video recording

1. Record 100 frames of H.264-encoded video while previewing. The output file `tp2855_video0_h264.mp4` is generated in the current directory.

```shell
gst-launch-1.0 v4l2src device=/dev/video0 num-buffers=100 ! video/x-raw,format=NV12, width=640,height=480 ! tee name=t ! queue ! mpph264enc ! queue ! h264parse ! qtmux ! filesink location=tp2855_video0_h264.mp4 t. ! queue ! waylandsink
```

2. Decode and play back the H.264 video previously recorded from the AHD camera.

```shell
gst-launch-1.0 filesrc location=tp2855_video0_h264.mp4 ! qtdemux ! h264parse ! mppvideodec ! waylandsink
```
