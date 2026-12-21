# OK3568 4.19.206 Buildroot Adding a User Application

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Adding User Programs

This article primarily applies to the Forlinx OKT3568-C platform running Linux 4.19.206. Other platforms may also be used as a reference, but differences between platforms exist, and please make modifications accordingly to suit your own applications.

The compiled file system images are located in OK3568-linux-source/buildroot/output/OK3568/images.

You can use the command `mount rootfs.ext2 target/` to mount the filesystem for modifications. After making the changes, use `umount` to unmount it, and then directly flash the rootfs.ext2 to the SoM using the single-step flashing method.

Flash the root.ext2 file to the board step by step.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Adding_User_Programs/1719647401032_2f4cb354_0c36_401d_b58b_37ba149fbd26.png)

If only the filesystem has been modified and an `update.img` is needed, you can execute `./build.sh updateimg` in the `OK3568-linux-source` directory to generate an `update.img` based on the current `rootfs.ext2`. Then, use the `update.img` for flashing.

**Note: This method is a convenient shortcut. If more standardized management of Buildroot is required, please familiarize yourself with the Buildroot filesystem creation process in detail and utilize Buildroot’s management mechanisms for handling.**
