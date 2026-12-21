# OK3588 5.10.209 Buildroot Filesystem Building and System Tool Addition

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/04/2025 | V1.0 | Initial release |

## Overview

This manual applies to the Buildroot system of Linux 5.10.209. It describes how to make customized modifications to the 5.10.209 Buildroot.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/04/2025 | V1.0 | Initial release |
| 13/03/2026 | V1.1 | Added initial compilation notes |

## 1. Introduction

This manual describes the operations for making customized modifications to the 5.10.209 Buildroot.

## 2. Procedure

### 2.1 Download and Extract the SDK Source Code

```shell
forlinx@ubuntu20:~/3-3588-SDK_Kernel_5.10.209/1-Linux5.10.209+Qt5.15.10+Forlinx_Desktop22.04/OK3588-linux-source$ ls
app             build_secret_uboot.sh  debian  external  output     rkbin       rtos    ubuntu
build_close.sh  build.sh               device  kernel    prebuilts  rkflash.sh  tools   uefi
buildroot       common                 docs    Makefile  README.md  rockdev     u-boot  yocto
```

### 2.2 Allow Buildroot Compilation Before Compiling

To compile Buildroot, you must delete or remove `rootfs.ext4` from this directory (you can move it to another directory or rename it).

```shell
forlinx@ubuntu20:~/3-3588-SDK_Kernel_5.10.209/1-Linux5.10.209+Qt5.15.10+Forlinx_Desktop22.04/OK3588-linux-source/prebuilts/forlinx/buildroot$ ls
rootfs.ext4
```

### 2.3 Compiling the Default Configuration

To maintain compatibility with the previous Buildroot default configuration (`forlinx_ok3588_defconfig`), run `./build.sh` or `./build.sh buildroot` to rebuild.

During the build, the build process downloads the source packages of software projects from the server according to the `forlinx_ok3588_defconfig` configuration and places them in the `/buildroot/package` directory.

```shell
forlinx@ubuntu20:~/3-3588-SDK_Kernel_5.10.209/1-Linux5.10.209+Qt5.15.10+Forlinx_Desktop22.04/OK3588-linux-source/buildroot/package$ 
```

After compilation, many files are added and generated. The following files are generated under `buildroot/output/forlinx_ok3588/`:

| Directory | Purpose | Description |
| :--- | :--- | :--- |
| build | Stores intermediate and temporary files generated during compilation | Rebuilding after deletion takes a long time |
| host | Contains tools and binaries compiled for the build host | The cross-compiler |
| images | Stores the final generated firmware images | `rootfs.ext4` is the Buildroot system image and can be replaced directly |
| scripts | Contains various script files used by Buildroot | Used for automated builds, environment configuration, or specific tasks |
| staging | Contains header files, libraries, and other development-related files of the target system | Required during cross-compilation |
| target | Contains the complete content of the root filesystem (rootfs) on the target device | Contains only files required at runtime, not development-related headers or libraries |

After compilation, everything is packaged into `update.img` directly.

Note: Many issues may occur during this process, such as packages that cannot be downloaded due to network timeouts, an insufficient number of compilation threads, insufficient memory, or insufficient swap space. Problems that are not inherent to the software project source code generally fall into these categories. Do not use `sudo` to add root privileges.

### 2.4 Adding System Tools or Required Libraries to the Buildroot System

OpenCV4 is used as an example.

1. Enter the Buildroot directory and compile `forlinx_ok3588_defconfig`.

```shell
make forlinx_ok3588_defconfig
```

2. Open the menuconfig graphical interface and select the projects you want to compile.

```text
make menuconfig ARCH=arm64
```

![](https://typroa-xua.oss-cn-beijing.aliyuncs.com/20250430141844.png)

| Option | Purpose | Description |
| :--- | :--- | :--- |
| Target options | Configure the architecture and hardware parameters of the target device | |
| Build options | Configure the build behavior of Buildroot | |
| Toolchain | Configure the cross-compilation toolchain | |
| System configuration | Configure the basic settings of the target system | |
| Kernel | Configure the Linux kernel | |
| Target packages | Select the software packages to install on the target system | |
| Filesystem images | Configure the type of filesystem image to generate | |
| Bootloaders | Configure the bootloader (such as U-Boot, GRUB) | |
| Host utilities | Configure tools that run on the host | |
| Legacy config options | Handle deprecated or obsolete configuration options | |

For example, to use OpenCV4, you can search in the visual list, check the configuration items you need, and then save to generate a new `.config`.

3. Compilation

Compile a single tool package:

```shell
make opencv4
```

Full compilation: run `make` directly.

```shell
make
```

After full compilation, Buildroot adds the OpenCV4 executable and dependency libraries to the target filesystem; they are present in `buildroot/output/forlinx_ok3588/image/rootfs.ext4`.

Buildroot also copies the libraries required for compiling OpenCV4 into the toolchain, namely the `host` directory under `buildroot/output/forlinx_ok3588` mentioned above. If needed, you can package the compiler for use.

Usage: set the `environment-setup` environment variable in the `host` directory to deploy the cross-compilation environment.

```shell
source environment-setup
```

5. Save the current configuration to defconfig. Backing it up is recommended; keep the original `forlinx_ok3588_defconfig`.

```shell
make savedefconfig
```

### 2.5 Replacement and Porting

Typically, the cross-compilation toolchain and the generated filesystem image are used, located at:

`buildroot/output/forlinx_ok3588/host`

`buildroot/output/forlinx_ok3588/image/rootfs.ext4`

### 2.6 Other

For the initial compilation of Buildroot, refer to the following document:

[OK3588 5.10.209 Precautions for the Initial Buildroot Compilation](https://forlinx-book.yuque.com/rh74yu/rkword/ysmfanwkkqnicbiu)
