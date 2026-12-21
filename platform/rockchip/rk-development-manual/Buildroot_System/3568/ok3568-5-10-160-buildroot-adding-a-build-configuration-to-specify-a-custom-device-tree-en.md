# OK3568 5.10.160 Buildroot Adding a Build Configuration to Specify a Custom Device Tree

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/07/2025 | V1.0 | Initial release |

## 1. Overview
This document describes how to add a custom device tree for the OK3568 and select it through the `./build.sh chip` configuration.

## 2. Modification Method

### 2.1 Adding the Device Tree
Add the customer's device tree file under `kernel/arch/arm64/boot/dts/rockchip/`. It is recommended that the file include the Forlinx device tree:

```shell
forlinx@ubuntu:~/work/OK3568_Linux_fs$ vi kernel/arch/arm64/boot/dts/rockchip/OK3568-new.dts

#include "OK3568-C-common.dtsi"            /* include the Forlinx device tree */

/ {

  [……]     /* custom device tree content */

};
```

### 2.2 Locating the Configuration
Change to `OK3568_Linux_fs/device/rockchip/.chips/` and open `OK3568/OK3568-C-linux_defconfig` to review the existing configuration format:

```shell
forlinx@ubuntu:~/work/OK3568_Linux_fs$ cd device/rockchip/.chips/
forlinx@ubuntu:~/work/OK3568_Linux_fs/device/rockchip/.chips$ vi OK3568/OK3568-C-linux_defconfig
RK_KERNEL_CFG=OK3568-C-linux_defconfig
RK_YOCTO_CFG="rockchip-rk3568-evb"
RK_WIFIBT_TTY="ttyS8"
RK_KERNEL_DTS_NAME="OK3568-C-linux"
RK_PARAMETER="parameter-buildroot-fit.txt"
RK_USE_FIT_IMG=y
```

### 2.3 Adding a Configuration File
Create a new configuration file based on the existing `defconfig` and fill it in using the same format:

```shell
forlinx@ubuntu:~/work/OK3568_Linux_fs/device/rockchip/.chips$ mkdir OK3568_new
forlinx@ubuntu:~/work/OK3568_Linux_fs/device/rockchip/.chips$ cd OK3568-new/
forlinx@ubuntu:~/work/OK3568_Linux_fs/device/rockchip/.chips/OK3568-new$ cp ../OK3568/* ./
forlinx@ubuntu:~/work/OK3568_Linux_fs/device/rockchip/.chips/OK3568-new$ ls
boot4recovery.its  boot.its  OK3568-C-linux_defconfig  parameter-buildroot-fit-ab.txt  parameter-buildroot-fit.txt  parameter-buildroot-spi-nor-64M.txt  zboot.its
forlinx@ubuntu:~/work/OK3568_Linux_fs/device/rockchip/.chips/OK3568-new$ mv OK3568-C-linux_defconfig OK3568-new_defconfig
forlinx@ubuntu:~/work/OK3568_Linux_fs/device/rockchip/.chips/OK3568-new$ vi OK3568-new_defconfig
RK_KERNEL_CFG=OK3568-C-linux_defconfig
RK_YOCTO_CFG="rockchip-rk3568-evb"
RK_WIFIBT_TTY="ttyS8"
RK_KERNEL_DTS_NAME="OK3568-new.dts"                        /* change to the new device tree name */
RK_PARAMETER="parameter-buildroot-fit.txt"
RK_USE_FIT_IMG=y
```

- `RK_KERNEL_DTS_NAME`: followed by the new device tree name.
- `RK_KERNEL_CFG`: if the kernel configuration file has also changed, enter the new configuration file name here. Kernel configuration files are located in `OK3568_Linux_fs/kernel/arch/arm64/configs/`.

### 2.4 Selecting the Configuration

```shell
forlinx@ubuntu:~/work/OK3568_Linux_fs/device/rockchip/.chips/OK3568-new$ cd ../../../..
forlinx@ubuntu:~/work/OK3568_Linux_fs$ ./build.sh chip
Log saved at /home/forlinx/work/OK3568_Linux_fs/output/sessions/2025-07-25_09-44-11

Pick a chip:

1. OK3568
2. OK3568-new
3. rk3566_rk3568
4. rk3588
Which would you like? [1]: 2
Switching to defconfig: /home/forlinx/work/OK3568_Linux_fs/device/rockchip/.chip/OK3568-new_defconfig
make: Entering directory '/home/forlinx/work/OK3568_Linux_fs/device/rockchip/common'
#
# configuration written to /home/forlinx/work/OK3568_Linux_fs/output/.config
#
make: Leaving directory '/home/forlinx/work/OK3568_Linux_fs/device/rockchip/common'
forlinx@ubuntu:~/work/OK3568_Linux_fs$ ./build.sh
```

This confirms that the configuration was added successfully. The corresponding configuration can now be selected for compilation.

### 2.5 Flashing and Verification
Flash the generated image to the board and verify that the custom device tree is in use.
