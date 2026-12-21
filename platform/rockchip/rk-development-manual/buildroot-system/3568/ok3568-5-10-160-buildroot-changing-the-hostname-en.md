# OK3568 5.10.160 Buildroot Changing the Hostname

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Overview
Two methods are available for changing the hostname:

1. Change it directly on the board.
2. Modify the hostname-related files on the host VM, then rebuild and flash the image.

## 2. Method 1: Change the Hostname on the Board
The following steps use `abc` as the new hostname.

1. Run `vi /etc/hostname` and replace the old hostname with the new one.

   ![Edit /etc/hostname](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-changing-the-hostname-en/1756341943975_6b68e50f_8dcf_4c57_bea1_55c69883bc75.png)

2. Run `vi /etc/hosts` and replace the old hostname with the new one.

   > If the hostname is `root`, this step is not required.

   ![Edit /etc/hosts](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-changing-the-hostname-en/1756341952872_8ee4a561_6c99_4c5d_83eb_086d57986876.png)

3. Run `sync` to save the changes, then run `reboot`. The hostname will be updated after the reboot.

   ![New hostname](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-changing-the-hostname-en/1756341968272_786faf5f_929a_4ec2_920c_a4b9f84077d2.png)

## 3. Method 2: Change the Hostname in the Source Code
1. Modify `device/rockchip/common/post-hooks/01-hostname.sh`.

   ![01-hostname.sh](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-changing-the-hostname-en/1756342021732_54f3ff90_8374_4090_a675_4b20d8aa280e.png)
   ![Modified script](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-changing-the-hostname-en/1756342029785_24c5604e_6732_4682_a0fd_1a2cf1ebccb0.png)

2. Modify `buildroot/output/OK3568/target/etc/hostname`.

   ![Modified hostname file](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-changing-the-hostname-en/1756342037335_106f9bfd_99dd_40a3_aff8_2c715272d571.png)

3. Run `./build.sh buildroot`, flash the image to the board, and verify that the hostname has changed.

   ![Verification result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-changing-the-hostname-en/1756342043861_f8949cbf_a7d6_47f2_a5ee_bf405c84f1d0.png)
