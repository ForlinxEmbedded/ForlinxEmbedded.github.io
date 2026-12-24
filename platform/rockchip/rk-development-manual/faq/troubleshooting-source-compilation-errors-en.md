# Troubleshooting Source Compilation Errors

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## Overview

This document describes common issues encountered when compiling the SDK source code provided by Forlinx. It is updated periodically without version numbering.

## General Issues

### Q: Linux source compilation fails. What are the possible causes?

A: Troubleshooting directions:

> **Note:** Once a full build has completed, do not move or rename the source directory; otherwise subsequent builds will fail.

1. We recommend using the matching development environment we provide. If you set up your own environment, the Ubuntu version must match ours, because different kernel versions have different environment requirements, and the required libraries listed in the development environment setup chapter of the manual must be installed strictly as described.
2. Check that the PC has 16 GB RAM and the virtual machine has 8 GB RAM with 4 processors, 1 core each. (If compilation fails, increase VM memory to 10 GB, configured as a multiple of 4 MB.)
   Most compilation failures are caused by too many compiler threads exhausting memory.
3. After copying the source code, verify the MD5 checksum against the correct checksum provided in the source directory of the user documentation. An incorrect checksum means extracted files are missing.
4. Check that the basic VM libraries and all required libraries are installed.
5. Check network connectivity with `ping www.baidu.com` or by opening a website in a browser.
6. On OK3568 Linux, if the first build fails, run `./build.sh` again.

### Q: Linux source build fails in Buildroot. Why?

A: Buildroot downloads the source code of each package during the build, which requires external network access. Network fluctuations, restrictions, or source server problems can cause package downloads to fail or be incomplete, leading to compilation errors. To improve the success rate and shorten build time, we strongly recommend using the pre-downloaded package archive: extract the provided `dl.tar.bz2` into the Buildroot source directory (`buildroot` under the source path in the user documentation).

### Q: Standalone kernel build stops at `Actions Semi Platforms (ARCH_ACTIONS) [N/y/?] (NEW)`. Why?

A: The configuration in `.config` was changed to X86, usually because `make menuconfig` was run directly in the `kernel` directory. The correct command is `make ARCH=arm64 menuconfig`. Revert the build script changes so that `make defconfig` regenerates `.config`, then use the correct command.

### Q: Buildroot fails when compiling qt5webengine 5.14.2. Why?

A: The VM does not have enough available memory. Our minimum VM configuration is 8 GB RAM and 200 GB storage. Many users have hosts with only 8 GB RAM; even if the VM is assigned 8 GB, the host itself needs memory to run, so the host should have at least 16 GB RAM. Some users have also modified the kernel count and memory size of our VM image; on some hosts the VM needs 10 GB RAM to avoid this error. Increase the VM's available memory if you encounter it.

### Q: Buildroot fails when compiling linux-tools. Why?

![linux-tools build error](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/troubleshooting-source-compilation-errors-en/1729756625138_a08fcf67_a4d8_4c5f_8008_bf24e746bad4.png)

A: This happens when `/usr/bin/python` in the build environment links to `python3`, while normal source compilation requires `python2`. Check with `ls -l /usr/bin/python`; if it does not point to `python2`, remove the `python` symlink and recreate it with `ln -s /usr/bin/python2 /usr/bin/python`.

### Q: What do `misc.img`, `oem.img`, `recovery.img`, and `userdata.img` in `rockdev` mean?

A:

- `misc.img`: contains miscellaneous information such as the bootloader state (locked / unlocked).
- `oem.img`: contains OEM-customized data such as the OEM logo, drivers, and scripts.
- `recovery.img`: contains the file system for Recovery mode, a standalone operating system on the device used to update the device, repair issues, or create/restore backups.
- `userdata.img`: contains user data such as application data, settings, and tasks.

These images are used when flashing or upgrading the device. Handle them carefully, as incorrect operations can damage the device or cause data loss.

## RK3568

### Q: Where is the cross-compiler in the Linux source directory?

A: For normal use, we recommend `aarch64-linux-gcc` and `aarch64-linux-g++` in `OK3568-linux-source/buildroot/output/OK3568/host/bin`. This compiler looks for libraries in `OK3568-linux-source/buildroot/output/OK3568/host/aarch64-buildroot-linux-gnu/sysroot/usr`, so libraries added in Buildroot configuration are picked up immediately. Note that the `buildroot/output` directory is generated only after a full source build. Since the first full build takes a long time, if you do not want to build everything, you can try `aarch64-linux-gnu-gcc` and `aarch64-linux-gnu-g++` in `OK3568-linux-source/prebuilts/gcc/linux-x86/aarch64/gcc-linaro-6.3.1-***-gnu/bin`. For details on gcc-linaro-6.3.1 and gcc-buildroot-9.3.0, see Section 5.2.4 (Cross-Compilation Toolchain) of `Rockchip_Developer_Guide_Linux_Software_CN.pdf` in `OK3568-linux-source/docs`.

### Q: Environment variable path for cross-compilation

A: Configure `PATH`:

```text
export PATH=$PATH:/home/forlinx/linux-3568/OK3568-linux-source/buildroot/output/OK3568/host/bin
```text
Commands to cross-compile and run a program:

```text
export PATH=/home/forlinx/3568/OK3568-linux-source/buildroot/output/OK3568/host/bin/:$PATH
aarch64-linux-gcc test.c -o test
```text
### Q: Difference between `./build.sh buildroot` and a full build

A: `./build.sh buildroot` generates only the file system image under `/OK3568-linux-source/buildroot/output/OK3568/images`.

A full build generates all partition images and `update.img` under `/OK3568-linux-source/IMAGE/OK3568-C-LINUX_20230714.0034_RELEASE_TEST/IMAGES`.

### Q: Kernel configuration via `make ARCH=arm64 menuconfig` does not take effect. Why?

A: `menuconfig` only modifies `.config`. If you then run `build.sh` to generate the image, the `make defconfig` command inside the script regenerates `.config` and overwrites the `menuconfig` configuration. There are two ways to make the configuration take effect:

1. Edit the defconfig file directly: `kernel/arch/arm64/configs/OK3568-C-linux_defconfig`.
2. Comment out the `make defconfig` command used when building the kernel at line 509 of `build.sh`.

![Commenting out make defconfig in build.sh](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/troubleshooting-source-compilation-errors-en/1729756694333_b5ef1bd2_552c_4e0c_8006_333dfe6173d2.png)

### Q: Extracting Linux/Ubuntu/Android source fails with an EOF archive error

A: First verify the MD5 of the archive against the MD5 we provide. A mismatch means the download is corrupt. If the MD5 matches, note that our source packages are split into multiple parts (`.aa`–`.af`, collectively `a*`). Combine the parts before extracting:

```text
cat OK3568-linux-source.tar.bz2.a* > OK3568-linux-source.tar.bz2
```text
Then extract the combined archive:

```text
tar -xvf OK3568-linux-source.tar.bz2
```text
### Q: Android source compilation fails

![Android build error](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/troubleshooting-source-compilation-errors-en/1729756740002_c7824a70_6f15_4104_b832_086115487ac6.png)

A: Some users encounter the above error when building the OK3568 Android source; running the build again succeeds, and the earlier error does not affect the result.

Note: Run the following two commands before compiling Android source:

```text
source build/envsetup.sh
lunch ok3568_r-userdebug
```text
These configure temporary build environment variables tied to the current terminal window; if you open a new terminal, run them again.

### Q: The Android manual has no section on standalone flashing. Is standalone flashing unsupported?

A: After a full build has been performed once, Android also supports standalone compilation and flashing.

### Q: Kernel build fails due to an incorrect voltage domain selected in the GUI configuration

![Voltage domain configuration error](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/troubleshooting-source-compilation-errors-en/1729756845444_9f446197_555e_47d9_803f_afbbf071afa3.png)

![Voltage domain error detail](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/troubleshooting-source-compilation-errors-en/1729756834124_088a02cb_e0e4_4c15_b886_7abb86263612.png)

A: Incorrect voltage domain on Linux / Forlinx Desktop:

Delete the `.OK3568-C-linux.dtb.dts.tmp.domain` file:

```text
forlinx@ubuntu:~/OK3568-linux-source/kernel/arch/arm64/boot/dts/rockchip$ ls -a
```text
![Listing hidden files](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/troubleshooting-source-compilation-errors-en/1729756822125_8d7e56c5_f0cb_4da5_8f71_fc4cf0859b9e.png)

```text
forlinx@ubuntu:~/OK3568-linux-source/kernel/arch/arm64/boot/dts/rockchip$ rm .OK3568-C-linux.dtb.dts.tmp.domain
```text
Rebuild the image:

```text
forlinx@ubuntu:~/OK3568-linux-source$ ./build.sh
```text
Incorrect voltage domain on Android:

Delete the `.OK3568-C-android.dtb.dts.tmp.domain` file:

```text
forlinx@ubuntu:~/android-ok3568/OK3568-android11-source/kernel/arch/arm64/boot/dts/rockchip$ ls -a
```text
![Listing hidden files in Android source](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/troubleshooting-source-compilation-errors-en/1729756871885_c29045fd_80a3_4439_b918_e91b2bf6c779.png)

```text
forlinx@ubuntu:~/android-ok3568/OK3568-android11-source/kernel/arch/arm64/boot/dts/rockchip$ rm .OK3568-C-android.dtb.dts.tmp.domain
```text
Rebuild the image:

```text
forlinx@ubuntu:~/android-ok3568/OK3568-android11-source$ source build/envsetup.sh
forlinx@ubuntu:~/android-ok3568/OK3568-android11-source$ lunch ok3568_r-userdebug
forlinx@ubuntu:~/android-ok3568/OK3568-android11-source$ ./build.sh -UKAup
```text
