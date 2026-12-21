# OK3562 6.1.141 Android 14 USB OTG Interface Cannot Transfer Files

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/08/2026 | V1.0 | Initial release |

## Overview

This guide describes how to resolve the issue where the USB OTG interface on the OK3562 platform running Android 14 cannot recognize the device during file transfers. The material version used is OK3562 & OK3562J-C Android 14 User Materials R1. Users can follow this document; other platforms can also use it as a reference, but differences exist between platforms, so customers need to adapt the steps to their own use.

## 1. Introduction

Some customers find that when testing the "3.18 USB OTG Interface Test" section of the development manual and selecting file transfer on the development board, the PC fails to recognize the device.

![PC fails to recognize the USB OTG device](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3562/ok3562-6-1-141-android14-usb-otg-file-transfer-issue-en/1787822861978_99a1d831_d70a_4ffc_9a6e_7f3e1e88e2d3.png)

This guide describes how to resolve this situation.

## 2. Procedure

Right-click and select Update driver.

![Selecting Update driver](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3562/ok3562-6-1-141-android14-usb-otg-file-transfer-issue-en/1787822862145_0b7aeab5_35a8_476d_9887_d5c25540587d.png)

Select Browse my computer for drivers.

![Browsing the computer for drivers](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3562/ok3562-6-1-141-android14-usb-otg-file-transfer-issue-en/1787822862276_31866c42_d3a7_4cf2_99df_5a35978abb01.png)

On the page that appears, select Portable Devices.

![Selecting Portable Devices](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3562/ok3562-6-1-141-android14-usb-otg-file-transfer-issue-en/1787822862353_30256139_d227_4214_81c7_e3db6707df50.png)

Select Let me pick from a list of available drivers on my computer.

![Picking from the driver list](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3562/ok3562-6-1-141-android14-usb-otg-file-transfer-issue-en/1787822862531_7f4e09aa_4995_4eef_8f60_ba6f815874c3.png)

Select MTP USB Device, then double-click it or click Next.

![Selecting the MTP USB device driver](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3562/ok3562-6-1-141-android14-usb-otg-file-transfer-issue-en/1787822862623_4d357b45_d4a9_42cd_8042_86ea9c334e99.png)

The installation succeeds.

![Driver installation complete](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3562/ok3562-6-1-141-android14-usb-otg-file-transfer-issue-en/1787822862781_f80966ee_e7ea_48ea_b051_650829358442.png)

The device can now be recognized.

![Device recognized by the PC](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3562/ok3562-6-1-141-android14-usb-otg-file-transfer-issue-en/1787822862891_23106758_53f7_402f_beaa_a86115058c44.png)
