# OK3568 4.19.206 Forlinx Desktop 20.04 Configuring optional power button parameters

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2024/09/03 | V1.0 | Initial release |

## Overview

This document provides a reference example of modifying the POWER button behavior.

## 1. Introduction
Compares the default POWER button behavior in Ubuntu 20.04 with the behavior after modifying the configuration file.

## 2. Procedure
### 2.1 Default POWER Button Behavior in Ubuntu 20.04
Case 1: Pressing the POWER button triggers the shutdown procedure; after shutdown completes, the heartbeat LED stops blinking.

The console output shows that the shutdown procedure runs and the board finally powers down

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-optional-power-button-parameters-en-root-en/d12_img001.webp)

Press the POWER button again; the board wakes up and boots normally

Case 2: Long-press the POWER button (about 5 s) to power off the board directly; the heartbeat LED turns off immediately and no shutdown messages are printed.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-optional-power-button-parameters-en-root-en/d12_img002.webp)

Press the POWER button again; the board boots normally

### 2.2 Modifying the Configuration File
1. Open the configuration file

```plain
etc/systemd/logind.conf
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-optional-power-button-parameters-en-root-en/d12_img003.webp)

2. Modify line 21:

(1) Uncomment the line and change the value after `=` to `suspend`,

Save the configuration file, run `sync`, and reboot the development board (the same applies below)

Suspends the system (enters sleep mode) when the power button is pressed

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-optional-power-button-parameters-en-root-en/d12_img004.webp)

Observed behavior:

As soon as the button is pressed (triggered on press, regardless of whether it is released), the board enters sleep mode

If the button press is quick (about 0.5 s between press and release), the board only enters sleep mode.

If the button press is slow (about 1 s between press and release), the board enters sleep mode immediately on press and wakes up when the button is released after 1 s.

In addition, the Bluetooth module repeatedly reports errors; there is currently no solution to this issue

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-optional-power-button-parameters-en-root-en/d12_img005.webp)

(2) Uncomment the line and change the value after `=` to `ignore`

Pressing the power button performs no action, but long-press shutdown is still provided by the RK809 PMIC by default, so a long press on the power button still triggers shutdown

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-optional-power-button-parameters-en-root-en/d12_img006.webp)

Observed behavior:

A quick press of the POWER button has no effect; a long press (about 6 s) powers off the board, the heartbeat LED turns off, and only the red power LED remains lit.

Press the POWER button quickly again and the board boots.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-optional-power-button-parameters-en-root-en/d12_img007.webp)

(3) Uncomment the line and change the value after `=` to `reboot`

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-optional-power-button-parameters-en-root-en/d12_img008.webp)

Observed behavior:

Immediately after pressing the POWER button, the board powers off and then reboots

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-optional-power-button-parameters-en-root-en/d12_img009.webp)

A long press of the POWER button (about 5 s) powers off the board directly, and the console output stops at the 5th second of the shutdown procedure

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-optional-power-button-parameters-en-root-en/d12_img010.webp)

Press the POWER button again and the board boots.
