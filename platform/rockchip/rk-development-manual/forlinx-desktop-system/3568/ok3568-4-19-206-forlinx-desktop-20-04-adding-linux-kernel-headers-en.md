# OK3568 4.19.206 Forlinx Desktop 20.04 Adding Linux Kernel Headers

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/02/2025 | V1.0 | Initial release |


## Overview

When compiling a driver on the development board, the `linux-headers` package may be required. This document describes how to add Linux kernel headers.

## 1. Background

When running `make` on the development board, you may encounter the following error because the kernel header package is missing:

![Missing kernel headers error](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-adding-linux-kernel-headers-en/1739860878517_cdf962b7_d6f1_4b9d_ba3b_ca01b47f3e84.jpeg)

## 2. Source

Package and copy the `kernel` directory from the `OK3568-linux-source` source tree to the development board:

```text
forlinx@ok3568:~$ ls
kernel
```text
## 3. Build Procedure

All commands below are run on the OK3568 development board.

Install the required libraries:

```text
forlinx@ok3568:~/kernel$ sudo apt update
forlinx@ok3568:~/kernel$ sudo apt install python flex bison libssl-dev bc git
```text
Build the kernel:

```text
forlinx@ok3568:~/kernel$ zcat /proc/config.gz > .config
forlinx@ok3568:~/kernel$ make menuconfig
forlinx@ok3568:~/kernel$ make -j6
forlinx@ok3568:~/kernel$ sudo make modules_install
```text
Link the built kernel into `/lib/modules`:

```text
forlinx@ok3568:~/kernel$ sudo ln -sf /home/forlinx/kernel/ /lib/modules/
```text
Install the driver:

```text
forlinx@ok3568:~/igb-5.16.9/src$ sudo make install
```text
## 4. Verification

Compile again; the error no longer occurs and the build proceeds normally.

![Driver compilation succeeds](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-adding-linux-kernel-headers-en/1739861261217_9202df64_9acf_409d_aae5_f91763c986c4.png)
