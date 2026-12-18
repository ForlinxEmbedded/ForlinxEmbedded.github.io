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

![PC fails to recognize the USB OTG device](https://cdn.nlark.com/yuque/0/2026/png/49293577/1787822861978-99a1d831-d70a-4ffc-9a6e-7f3e1e88e2d3.png)

This guide describes how to resolve this situation.

## 2. Procedure

Right-click and select Update driver.

![Selecting Update driver](https://cdn.nlark.com/yuque/0/2026/png/49293577/1787822862145-0b7aeab5-35a8-476d-9887-d5c25540587d.png)

Select Browse my computer for drivers.

![Browsing the computer for drivers](https://cdn.nlark.com/yuque/0/2026/png/49293577/1787822862276-31866c42-d3a7-4cf2-99df-5a35978abb01.png)

On the page that appears, select Portable Devices.

![Selecting Portable Devices](https://cdn.nlark.com/yuque/0/2026/png/49293577/1787822862353-30256139-d227-4214-81c7-e3db6707df50.png)

Select Let me pick from a list of available drivers on my computer.

![Picking from the driver list](https://cdn.nlark.com/yuque/0/2026/png/49293577/1787822862531-7f4e09aa-4995-4eef-8f60-ba6f815874c3.png)

Select MTP USB Device, then double-click it or click Next.

![Selecting the MTP USB device driver](https://cdn.nlark.com/yuque/0/2026/png/49293577/1787822862623-4d357b45-d4a9-42cd-8042-86ea9c334e99.png)

The installation succeeds.

![Driver installation complete](https://cdn.nlark.com/yuque/0/2026/png/49293577/1787822862781-f80966ee-e7ea-48ea-b051-650829358442.png)

The device can now be recognized.

![Device recognized by the PC](https://cdn.nlark.com/yuque/0/2026/png/49293577/1787822862891-23106758-53f7-402f-beaa-a86115058c44.png)
