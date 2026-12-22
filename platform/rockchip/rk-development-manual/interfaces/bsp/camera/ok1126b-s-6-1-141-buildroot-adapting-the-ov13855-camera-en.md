# OK1126B-S 6.1.141 Buildroot Adapting the OV13855 Camera

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/01/2026 | V1.0 | Initial release |

## Overview

This document primarily introduces the adaptation of the OV13855 module on the OK1126B-S&OK1126BJ-S_Linux6.1.141 Buildroot system. <font style="color:#DF2A3F;"> Note: This plan is based on OK1126B-S&OK1126BJ-S_Linux6.1.141_User Information_R1</font> <font style="color:#DF2A3F;"> has been modified. Specific changes can be found in the documents in the relevant materials. </font>

Steps
For customers who want to quickly verify functionality, a test kernel and deployment method are provided here. (For testing purposes only; subsequent development still requires self-compilation and development.)

The MIPI port on the edge of the development board corresponds to /dev/video23. The internal MIPI port of the development board corresponds to /dev/video31.

Refer to the Kernel User Manual for single-step flashing:

Place the iq file under /etc/iqfiles:

[13855test.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/46863139/1780043883350-1f5dd27c-f861-46f8-94f2-18b3b06870f6.zip)

## I. Kernel Configuration
Check whether the kernel contains the following configurations. If not, they need to be added.

Configuration file path: kernel/arch/arm64/configs/OK1126B-S-linux_defconfig

```markdown
CONFIG_VIDEO_OV13855=y
CONFIG_VIDEO_DW9763=y
CONFIG_VIDEO_TECHPOINT=y
```

Execute the following command directly in the kernel directory of the SDK to add the corresponding patch       [ov13855_tp2855.diff](https://forlinx-book.yuque.com/attachments/yuque/0/2026/diff/60079601/1769395387948-185f2edc-1dbc-47cb-b0c2-51b2e25d4de2.diff)

```plain
patch -p1 < ov13855_tp2855.diff
```

Recompile the kernel image and flash it to the development board

## II. File System
Place the 13855 iq file ov13855_CMK-OT2016-FV1_default.json in the /etc/iqfiles directory of the development board.
And check whether the rkaiq process is enabled

[ov13855_CMK-OT2016-FV1_default.json](https://forlinx-book.yuque.com/attachments/yuque/0/2026/json/60079601/1769391528358-3d36ca8e-0420-4dcb-acd9-e9ec7ab90139.json)

```plain
root@OK1126B-buildroot:~# ps -ef | grep rkaiq
root        1042       1  0 Jan24 ?        00:00:00 /bin/sh -c /usr/bin/rkaiq_3A_server 2>&1 | logger -t rkaiq_3A
root        1044    1042  0 Jan24 ?        00:00:01 /usr/bin/rkaiq_3A_server
root        1045    1042  0 Jan24 ?        00:00:00 logger -t rkaiq_3A
root        1923    1075  0 00:23 ttyFIQ0  00:00:00 grep --color=auto rkaiq
```

If the process does not exist, the rkaiq process needs to be started.

```plain
root@OK1126B-buildroot:~# /etc/init.d/S40rkaiq_3A start
```

<font style="color:#DF2A3F;"> Note: When executing this statement, ov13855 must be connected to the 4-lane MIPI-CSI interface on the outside of the development board, otherwise there will be no process display. </font>

## III. Camera Test
1. View Device Nodes

```plain
v4l2-ctl --list-devices
```

This paragraph should be included in the printout after executing the command.

```plain
rkisp_mainpath (platform:rkisp-vir0):
        /dev/video23
        /dev/video24
        /dev/video25
        /dev/video26
        /dev/video27
        /dev/video30
        /dev/media3

rkisp_mainpath (platform:rkisp-vir1):
        /dev/video31
        /dev/video32
        /dev/video33
        /dev/video34
        /dev/video35
        /dev/video38
        /dev/media4
```

Where /dev/video23 and /dev/video31 represent the external camera (P9) and the internal camera (P8), respectively.

The following operations use /dev/video23 as an example.

2. Check the formats and resolutions supported by the camera

```plain
v4l2-ctl --list-formats-ext -d /dev/video23
```

3. Camera Preview

```plain
gst-launch-1.0 v4l2src device=/dev/video23 ! video/x-raw, format=NV12, width=640, height=480, framerate=30/1 ! waylandsink
```

4. Take a photo with the camera

```plain
gst-launch-1.0 v4l2src device=/dev/video23 num-buffers=1 ! video/x-raw,format=NV12,width=640,height=480 ! mppjpegenc ! filesink location=pic.jpg
```

Check whether pic.jpg has been generated. You can copy it to a PC to view it.

5. Record video in H.264 format

```plain
gst-launch-1.0 v4l2src device=/dev/video23 num-buffers=100 ! video/x-raw,format=NV12, width=640,height=480 ! tee name=t ! queue ! mpph264enc ! queue ! h264parse ! qtmux ! filesink location=13855_h264.mp4 t. ! queue ! waylandsink
```

6. Play H.264 format videos

```plain
gst-launch-1.0 filesrc location=13855_h264.mp4 ! qtdemux ! queue ! h264parse ! mppvideodec ! waylandsink
```
