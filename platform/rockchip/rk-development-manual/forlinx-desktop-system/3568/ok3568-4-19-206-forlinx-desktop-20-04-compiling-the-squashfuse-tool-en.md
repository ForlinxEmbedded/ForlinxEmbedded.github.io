# OK3568 4.19.206 Forlinx Desktop 20.04 Compiling the squashfuse Tool

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 14/02/2025 | V1.0 | Initial release |


## Overview

Build the `squashfuse` tool on the 4.19.206 Forlinx Desktop system. Squashfuse allows mounting SquashFS archives in user space.

## 1. Background

Squashfuse lets you mount SquashFS archives in user space. It supports nearly all features of the SquashFS format and is fast and efficient. SquashFS is a highly compressed read-only storage format.

Source: [https://github.com/vasi/squashfuse?tab=readme-ov-file#readme](https://github.com/vasi/squashfuse?tab=readme-ov-file#readme)

## 2. Build Procedure

1. Copy the source archive to the root directory of the development board with a USB drive.
2. Extract it with `unzip`.
3. Enter the extracted `squashfuse` directory and run `./autogen.sh`.
4. Run `./configure`.

![Running configure](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-compiling-the-squashfuse-tool-en/1739497383138_9f49491c_ff82_45da_bb24_a3b372f5065d.png)

This step requires the board to have internet access; otherwise the following error occurs:

![Configure error without network](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-compiling-the-squashfuse-tool-en/1739497433593_a2b93049_ac6b_4288_8775_0ee03d529a76.png)

5. After configuring the network, run `apt update` and then `./configure` again:

![Configure succeeds](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-compiling-the-squashfuse-tool-en/1739497465118_6974bcc5_aad1_4f72_9d64_883afa642fa0.png)

6. Run `make` to build:

![Building with make](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-compiling-the-squashfuse-tool-en/1739497482625_2b52a92e_723c_4610_befd_093f9f8876c3.png)

## 3. Verification

The build is complete when the following output appears:

![Build complete output](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-compiling-the-squashfuse-tool-en/1739497540172_9d78b8f0_bd74_4fd0_a425_48a59b189ec0.png)

## 4. Attachment

[squashfuse-master-source.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45781369/1739497646602-6ec68c87-036e-44ee-af23-9dfd96a921df.zip)
