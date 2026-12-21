# OK3562 5.10.198 Buildroot LVDS Screen Debugging - Incorrect Screen Colors

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/08/2024 | V1.0 | Initial release |

## 1. Introduction

The ferrite beads on the carrier board can affect the displayed colors of the screen.

## 2. Issue

During LVDS screen debugging, the display colors are abnormal after the screen parameters have been modified correctly, and it has been verified that the problem is unrelated to the JEIDA or VESA format of the LVDS signal.

![Abnormal LVDS screen colors](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-lvds-screen-debugging-incorrect-screen-colors-en/1724121940583_56317c14_96e9_49c6_b0de_04444bfa46dd.webp)

This color issue is related to the hardware ferrite beads. Replacing the ferrite beads with 0-ohm resistors restores normal colors.

![Ferrite bead location on the carrier board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-lvds-screen-debugging-incorrect-screen-colors-en/1724122126905_c226ce97_ce6f_440b_b011_6d6fd7769d1f.webp)

![Normal screen colors after replacing the ferrite beads](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-lvds-screen-debugging-incorrect-screen-colors-en/1724122203978_8f77ad97_3089_4eef_9fd9_755fe5f46588.webp)
