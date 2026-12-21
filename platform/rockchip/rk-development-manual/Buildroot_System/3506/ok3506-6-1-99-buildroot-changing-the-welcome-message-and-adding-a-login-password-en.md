# OK3506 6.1.99 Buildroot Changing the Welcome Message and Adding a Login Password

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/05/2025 | V1.0 | Initial release |

## Background

Some users of OK3506 need to add a login password and change the welcome message. Both can be configured in Buildroot; the procedure is described below.

## 1. menuconfig Configuration

Run `./build.sh bconfig` in the source root directory to open the configuration interface, then select **System configuration** and enter it.

![Buildroot configuration main menu](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-changing-the-welcome-message-and-adding-a-login-password-en/1767159595444_281e5b66_6867_45cc_bfa5_0b2ce04dfa88.png)

![System configuration submenu](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-changing-the-welcome-message-and-adding-a-login-password-en/1767159628373_9627464a_daba_4c09_80ed_65cf7e63805e.png)

Configure the options as shown:

![Welcome message and root password settings](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-changing-the-welcome-message-and-adding-a-login-password-en/1767159651295_9439fdad_7570_4b9d_9c5e_3278c65d9f92.png)

This sets the welcome message to `test success !!!!` and adds the login password `root`.

Save the configuration, exit, run a full build, and flash the image to the development board.

## 2. Test Result

![Login prompt and welcome message on the board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-changing-the-welcome-message-and-adding-a-login-password-en/1767159750085_d95ba479_4b6b_4b6a_bdb6_4449874bfcd0.png)
