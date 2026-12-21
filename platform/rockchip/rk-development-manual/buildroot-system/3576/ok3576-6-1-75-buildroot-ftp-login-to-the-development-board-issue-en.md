# OK3576 6.1.75 Buildroot FTP Login to the Development Board Issue

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |

## Problem Description
After the development board is configured with an IP address, an FTP client on the PC can connect to the board only anonymously, and cannot see the directories inside the board.

![FTP anonymous login](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-75-buildroot-ftp-login-to-the-development-board-issue-en/1733815911714_168a17c0_8224_4d53_9991_73fa9706b56b.png)![Empty FTP directory](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-75-buildroot-ftp-login-to-the-development-board-issue-en/1733815911807_3210833b_3894_4a6b_97ec_a0a813bcbf0a.png)

As shown above, after only the IP address is configured, FTP allows anonymous login only, and the directory is empty after login.

## Solution
1. Open the `/etc/vsftpd.conf` file and enable the two options that are disabled by default.

   ![vsftpd.conf options](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-75-buildroot-ftp-login-to-the-development-board-issue-en/1733815911893_42921d79_c245_47b2_8a4b_869e638539c5.png)

2. Set a password for the `root` user: `passwd root`.

   ![Setting the root password](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-75-buildroot-ftp-login-to-the-development-board-issue-en/1733815912063_363c42d4_2c7b_40c0_a81c_67952c6fee4c.png)

3. Reboot the development board.

4. Select normal login in the FTP client.

   ![Normal FTP login](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-75-buildroot-ftp-login-to-the-development-board-issue-en/1733815912162_1a4d5aff_fb4e_43eb_89ae_9bf84096fab2.png)

5. The directories on the development board are now visible.

   ![Visible directories](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-75-buildroot-ftp-login-to-the-development-board-issue-en/1733815912247_ac886778_efb0_4e70_8a6b_c438ab728b51.png)

6. Test file transfer.

   ![File transfer test](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-75-buildroot-ftp-login-to-the-development-board-issue-en/1733815912348_ed15e0dc_eb40_452d_89e0_1b78dc58a4ba.png)
