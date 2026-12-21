# OK3568 4.19.206 Buildroot Enabling NFS Service Support

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Implementing Support for NFS Services

The 3568 Linux system does not support the NFS service by default. You can use the following methods to support NFS.

Open the file /OK3568-linux-source/buildroot/configs/OK3568_defconfig, and add

<font style="color:#000000;">BR2_PACKAGE_NFS_UTILS=y </font>

<font style="color:#000000;">BR2_PACKAGE_NFS_UTILS_RPCDEBUG=y BR2_PACKAGE_NFS_UTILS_RPC_LOCKD=y </font>

<font style="color:#000000;">BR2_PACKAGE_NFS_UTILS_RPC_NFSD=y BR2_PACKAGE_NFS_UTILS_RPC_RQUOTAD=y</font>

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Implementing_Support_for_NFS_Services/1719646560973_5dc78252_004f_4c54_ab4d_655a7fbeafe6.png)

Then compile according to the./build. sh buildroot shown above.

When compiling, choose whether to overwrite the original config file, do not enter, let it run automatically.

Results:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Implementing_Support_for_NFS_Services/1719646561206_0199043d_3077_4f9b_95a5_98f7b36f38ba.png)

And then the generated rootfs. IMG is separately programmed into the development board.

Type cd sbin in the development board and then ls to view it. As shown in the following figure, when you see mount.nfs, it indicates that the NFS service has been successfully started.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Implementing_Support_for_NFS_Services/1732070183020_a4714234_fab6_4500_b9a6_349dbe71eb1a.png)
