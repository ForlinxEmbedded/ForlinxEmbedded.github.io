# OK3576 Issues Encountered When Upgrading from a 6.1.118 Image to the 6.1.84 Kernel and Ubuntu 24 File System via TF Card

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/12/2026 | V1.0 | Initial release |

## Overview

This document describes issues encountered on the OK3576 platform when using a TF card to upgrade a 6.1.118-based image to the 6.1.84 kernel Ubuntu 24 file system image.

## 1. Symptoms
Known issues

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-issues-when-upgrading-to-6-1-84-kernel-and-ubuntu-24-file-system-via-tf-card-en/d17_img001.png)

When the target image to be used by the customer is Ubuntu 24.04, an error occurs during the image-copy step

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-issues-when-upgrading-to-6-1-84-kernel-and-ubuntu-24-file-system-via-tf-card-en/d17_img002.png)

The reason is that the default file system format is FAT32, whose maximum file size is 4 GB

Therefore, change the file system format to another format such as NTFS

## 2. Detailed Procedure
### Creating the Bootable Card
Use card-creation tool v1.76 or later; **modifying `config.ini` in v1.69 has no effect**

:::color4
Format the TF card before creating the bootable card

:::

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-issues-when-upgrading-to-6-1-84-kernel-and-ubuntu-24-file-system-via-tf-card-en/d17_img003.png)

Edit `config.ini` to force the NTFS format

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-issues-when-upgrading-to-6-1-84-kernel-and-ubuntu-24-file-system-via-tf-card-en/d17_img004.png)

Save and exit, then restart the card-creation tool to create the firmware upgrade card.

After creation succeeds, the device is in NTFS format.


![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-issues-when-upgrading-to-6-1-84-kernel-and-ubuntu-24-file-system-via-tf-card-en/d17_img005.png)

Copying the image now completes without errors.

### Boot Process
During the upgrade the following error is reported; this does not mean the upgrade is complete — the board has entered recovery mode.


![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-issues-when-upgrading-to-6-1-84-kernel-and-ubuntu-24-file-system-via-tf-card-en/d17_img006.png)

Because the Ubuntu 24 file system image is very large (about 7–8 GB), flashing takes a long time; please wait patiently.

Remove the TF card only after the message "Please remove SD CARD!!! , wait for reboot" appears

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-issues-when-upgrading-to-6-1-84-kernel-and-ubuntu-24-file-system-via-tf-card-en/d17_img007.png)

The system boots normally
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-issues-when-upgrading-to-6-1-84-kernel-and-ubuntu-24-file-system-via-tf-card-en/d17_img008.png)
