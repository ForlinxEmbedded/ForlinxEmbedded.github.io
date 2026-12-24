# OK3562 5.10.198 Buildroot LVDS Display Debugging - Incorrect Screen Colors

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/08/2024 | V1.0 | Initial release |


## Overview

When debugging an LVDS display, after the screen parameters are modified as normal, the displayed colors may be abnormal. Verification shows that the color issue is unrelated to the JEIDA or VESA LVDS signal format. This manual provides an alternative troubleshooting approach.

## 1. Introduction

Ferrite beads on the carrier board can affect the display colors of the screen.

## 2. Issue

After the LVDS screen parameters are modified as normal during display debugging, the displayed colors are abnormal, and testing confirms that the issue is unrelated to the JEIDA or VESA LVDS signal format. The color issue is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/display/ok3562-5-10-198-buildroot-lvds-display-debugging-incorrect-screen-colors-en/1724121940583_56317c14_96e9_49c6_b0de_04444bfa46dd.webp)

This color issue is related to the hardware ferrite beads. Replacing the ferrite beads with 0-ohm resistors restores normal colors.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/display/ok3562-5-10-198-buildroot-lvds-display-debugging-incorrect-screen-colors-en/1724122126905_c226ce97_ce6f_440b_b011_6d6fd7769d1f.webp)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/display/ok3562-5-10-198-buildroot-lvds-display-debugging-incorrect-screen-colors-en/1724122203978_8f77ad97_3089_4eef_9fd9_755fe5f46588.webp)
