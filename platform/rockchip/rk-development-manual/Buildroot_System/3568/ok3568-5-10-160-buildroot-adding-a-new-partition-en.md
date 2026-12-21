# OK3568 5.10.160 Buildroot Adding a New Partition

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/04/2025 | V1.0 | Initial release |

## New Partition Addition

This article mainly focuses on adding a new ccc partition through the source code. If you need to store applications or files in a specific partition, you can refer to the following methods to add a partition.

**Modification Methods**

1\. Modify the file /tools/linux/Linux_Pack_Firmware/rockdev/rk356x - package - file in the source code directory to add a new ccc partition.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_5_10_160_Buildroot_New_Partition_Addition/1745979104969_4a0be18d_17c8_4b0d_91c0_ef9fb76f5cfe.png)

2\. Use the following command to create a new ccc.img in the /rockdev path of the source code:

dd if=/dev/zero of=ccc.img bs=1M count=10（the ccc.img size is10M）

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_5_10_160_Buildroot_New_Partition_Addition/1745979188335_a1f35378_6cac_49ef_8eee_7e543e57d11c.png)

3\. Format ccc.img as ext2/ext4.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_5_10_160_Buildroot_New_Partition_Addition/1745979281100_c4355920_3767_4bd4_a53f_02cfd306060a.png)

4\. Add the corresponding partition ccc with a size of 0x5000 in OK3568 - linux - source/rockdev/parameter.txt.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_5_10_160_Buildroot_New_Partition_Addition/1745979330355_c03af42d_c31f_4b9a_9dcb_72ab190e9038.png)

The method to calculate the partition size is as follows:

0x00005000 *512byte = 20480* 512byte = 10,485,760 byte

10,485,760÷1024 = 10240KB

10240÷1024=10MB

So the size set for ccc is 10M.

The rootfs partition is the root partition. The value after @ is the starting address, and the value before @ is the partition size. Note that the starting address of the userdate partition is the starting address of the rootfs plus the partition size.

Each partition is 512 bytes.

5\. Create a new ccc.img file using the mkdir command in the path /buildroot/board/forlinx/ok3568/fs - overlay of the source code.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_5_10_160_Buildroot_New_Partition_Addition/1745979630243_bbbeef30_3b30_4333_89b7_0b39fb1d1a33.png)

6\. Modify OK3568 - linux - sdk5.10/buildroot/output/OK3568/target/etc/fstab and add the content shown in the following figure.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_5_10_160_Buildroot_New_Partition_Addition/1745979671989_0af579a6_5033_4e45_b49e_b1d790f10f32.png)

7\. Verification Method

Run ./build.sh buildroot to compile the file system separately, then run ./build.sh updateimg to package and generate the image. The update.img will be generated in the OK3568_Linux_fs/rockdev folder. You can see the ccc partition by running the command df -h on the development board.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_5_10_160_Buildroot_New_Partition_Addition/1745979770888_b5059be7_cdb8_47f1_9f7d_535bd8f155b9.png)
