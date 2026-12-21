# OK3568 5.10.160 Buildroot Assigning a Fixed Device Node to a UVC Camera

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/01/2026 | V1.0 | Initial release |

## 1. Overview
When an application accesses a USB camera through a `/dev/videoX` device node, the video number may change after the board is powered off and on again. This document describes how to bind the camera to a fixed device node based on its USB port.

## 2. Solution
For a camera connected through a USB port, list the available device nodes:

```text
ls -l /dev/v4l/by-path/
```

![by-path device nodes](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-assigning-a-fixed-device-node-to-a-uvc-camera-en/1769848549045_fed62b74_95e2_4402_ad8e_6d3030c89409.png)

In the output, `platform-xhci-hcd.0.auto-usb-0:1:1.0-video-index0` identifies the physical USB port, and `video9` is the generated video node. If an application originally opens `/dev/video9`, it can instead open:

```text
/dev/v4l/by-path/platform-xhci-hcd.0.auto-usb-0:1:1.0-video-index0
```

This avoids problems caused by changes to the `video` node number after a power cycle.
