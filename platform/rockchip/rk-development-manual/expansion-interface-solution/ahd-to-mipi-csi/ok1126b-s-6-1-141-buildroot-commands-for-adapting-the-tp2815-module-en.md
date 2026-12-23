# OK1126B-S 6.1.141 Buildroot Commands for Adapting the TP2815 Module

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
| 2026/01/26 | V1.0 | Initial release |

## Overview

This document describes the commands for adapting the TP2815 module on the OK1126B-S & OK1126BJ-S Linux6.1.141 Buildroot system.
Flash `update.img` from the OK1126B-S & OK1126BJ-S Linux6.1.141 User Data R1 package; no changes to the image are required.

## 1. Camera Troubleshooting Commands
1. Check whether the driver is loaded using the following command:

```text
dmesg | grep "techpoint check"
```

If the output is as shown below, the TP2815 chip has been recognized and the driver is loaded properly. If the chip is not detected, check the following:

1. The Type-C connector on the module is not connected for power supply.

2. The MIPI FPC cable is connected incorrectly; a reversed FPC cable should be used.

```text
root@OK1126B-buildroot:~# dmesg | grep "techpoint check"
[    4.792233] techpoint 3-0044: techpoint check chip id CHIP_TP2855 !
[    4.927989] techpoint 4-0044: techpoint check chip id failed !
```

2. Check the device nodes

```text
v4l2-ctl --list-devices
```

```text
rkcif (platform:rkcif-mipi-lvds):
    /dev/video1
    /dev/video2
    /dev/video3
    /dev/video4
    /dev/video5
    /dev/video6
    /dev/video7
    /dev/video8
    /dev/video9
    /dev/video10
    /dev/video11
    /dev/media1
```

The outer camera (P9) nodes are: `/dev/video1`, `/dev/video2`, `/dev/video3`, `/dev/video4`
The inner camera (P8) nodes are: `/dev/video12`, `/dev/video13`, `/dev/video14`, `/dev/video15`

The following commands use the outer camera (P9) as an example:

3. Check the video formats and resolutions supported by the camera

```text
v4l2-ctl --list-formats-ext -d /dev/video1
```

4. Camera preview

```text
gst-launch-1.0 v4l2src device=/dev/video1 ! video/x-raw,format=NV12,width=1024,height=600 ! waylandsink async=false
```

5. Capture a still image from the camera

```text
gst-launch-1.0 v4l2src device=/dev/video1 num-buffers=1 ! video/x-raw,format=NV12,width=1920,height=1080 ! mppjpegenc ! filesink location=pic.jpg
```

Check whether `pic.jpg` is generated; you can copy it to a PC to view it.

6. Record a video in H.264 format

```text
gst-launch-1.0 v4l2src device=/dev/video1 num-buffers=100 ! video/x-raw,format=NV12, width=1920,height=1080 ! tee name=t ! queue ! mpph264enc ! queue ! h264parse ! qtmux ! filesink location=tp2855_video1_h264.mp4 t. ! queue ! waylandsink
```

Check whether the H.264 file `tp2855_video1_h264.mp4` is generated.

7. Play back the H.264 video

```text
gst-launch-1.0 filesrc location=tp2855_video1_h264.mp4 ! qtdemux ! h264parse ! mppvideodec ! waylandsink
```
