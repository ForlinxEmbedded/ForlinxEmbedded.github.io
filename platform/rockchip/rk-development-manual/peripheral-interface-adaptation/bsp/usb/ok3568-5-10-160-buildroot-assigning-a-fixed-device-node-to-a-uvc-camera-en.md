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

## Overview

When some users use a UDC camera, if the application accesses the device via a videoX node, the video number may not match the previous boot after the board is powered off and on again. Therefore, this section provides a method to fix the camera node via the USB port.

# **Solution**
For a camera connected through a USB port, you can check it with the following command:

ls -l /dev/v4l/by-path/

The result is as follows:


![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/ok3568-5-10-160-buildroot-assigning-a-fixed-device-node-to-a-uvc-camera-en/1769848549045_fed62b74_95e2_4402_ad8e_6d3030c89409.png)

Here platform-xhci-hcd.0.auto-usb-0:1:1.0-video-index0 indicates the actual node, and video9 is the generated video node. That is, if the original program accessed /dev/video9, it can now access /dev/v4l/by-path/platform-xhci-hcd.0.auto-usb-0:1:1.0-video-index0 to avoid the video node changing after a power cycle.
