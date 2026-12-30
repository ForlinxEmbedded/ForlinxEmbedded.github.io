# OK527 Buildroot Modification

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK527 platforms running Linux 5.15. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

Date: 22/09/2025

## **OK527 File System Modification**

During development we often need to add tools to the file system. Most tools can be added through Buildroot compilation; configurations for various tools are available under `buildroot/buildroot-202205/package` in T527 Buildroot.

This section uses porting MQTT (`mosquitto`) in Buildroot as an example.

## **1. Configuration File Overview**

First, understand the configuration files involved when porting a feature in Buildroot. Look at existing configuration files in the source tree under `buildroot/buildroot-202205/package/mosquitto`, which contains several files:

Config.in mosquitto.hash mosquitto.mk S50mosquitto

**Config.in****：**

This file uses `BR2_PACKAGE_**` as a switch to tell Buildroot whether the package should be compiled, and the graphical configuration interface modifies the compile state through this file. Similar to `Kconfig` in the kernel, the modified content is stored in `out/t527/okt527/buildroot/buildroot/.config`, while the source file is `buildroot/buildroot-202205/configs/OKT527-C-Linux_defconfig`.

For example, `package/Config.in` contains `source "package/mosquitto/Config.in"`, and `package/mosquitto/Config.in` defines the `BR2_PACKAGE_MOSQUITTO` symbol.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok527n-c/development-manual/file-system/ok527-buildroot-modification/1758530474935_b45f1f6d_744a_492d_a4e4_f9f0960906c3.png)

**demo.m****k****：**

This file declares package information such as the package version, source download URL, storage path, build rules, and toolchain. Information about some sub-features can also be in the `.mk` file of the parent directory. During compilation, Buildroot downloads the source archive from the URL and version specified here to the target path, builds it, and copies the resulting files. It is equivalent to a Makefile.

For example, `mosquitto.mk` starts with the package version and download URL. Visiting that URL in a browser lets you find the corresponding package version. If the file is missing from the source tree during compilation, it is downloaded automatically.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok527n-c/development-manual/file-system/ok527-buildroot-modification/1758530785716_6d7f9d1f_7818_4ec7_bc7a_1f5622b5b952.png)

**demo.hash****：**

This file records the hash checksum of the downloaded source archive, verified during compilation to prevent download errors.

**S50demo****：**

This file is similar to `demo.service` and represents the boot auto-start service currently used on T527; it is copied into the file system automatically during compilation.

**00xx-demo.patch**

Some features involve patch files, generally provided upstream, which can be placed here. During compilation, patches are applied in numerical order to the extracted source (for example, patches in `package/qt5/qt5base`).

The above configuration files are generally provided by the project maintainer or developer. If a feature you port has no configuration file, write one based on an existing configuration file.

When adding a feature, check that the above files are ready, then enable the compile configuration for that option.

When trimming an existing feature, in addition to disabling its compile configuration, delete the compiled file system and rebuild the image.

## **2. Example: Adding MQTT**

The previous section briefly introduced the configuration files. Now let's look at the specific steps for porting MQTT (`mosquitto`).

### 2.1 Adding MQTT in Buildroot

First check that all the files above are ready. Then, in the `OKT527-linux-sdk1.3` directory, run the following commands.

```text
./build.sh buildroot_menuconfig
```

Enter the graphical configuration interface (make sure the shell window is full screen; if it is too small the interface may fail to open. If an error occurs, first install the required command: **`sudo apt-get update` and `sudo apt-get install ncurses`**). Press `/` to search for the feature to configure. As shown, `mosquitto` is in state `n`; press `1` as prompted to enter the target option, press **Space** to set the state to `*`, then save and exit the graphical interface (see the descriptions in the blue area at the top of the interface).

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok527n-c/development-manual/file-system/ok527-buildroot-modification/1758531403559_1aea8ea0_577a_4acf_a03a_120ef05e9b09.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok527n-c/development-manual/file-system/ok527-buildroot-modification/1758531415605_74c0177f_d98d_45ef_8708_7653284128ae.png)

After configuration, the information is saved in `.config`; save it to the default configuration file. Run `./build.sh` to build, then check whether the corresponding file exists in the file system.

```text
./build.sh buildroot_saveconfig
./build.sh
```

**Note:** without network access, the source archive cannot be downloaded automatically. Download it manually from the URL and place it in the source archive path.

### 2.2 Simple Verification of MQTT

After flashing the image, edit `/etc/mosquitto/mosquitto.conf` on the board, add the line `user root` after `#user mosquitto`, and restart the service or the board. Alternatively, kill the process and rerun `/usr/sbin/mosquitto -c /etc/mosquitto/mosquitto.conf`. Then test:

Subscribe to the `test` topic:

```text
mosquitto_sub -t test &
```

Publish to the `test` topic:

```text
mosquitto_pub -t test -m "hello world"
```

Seeing the returned `hello world` text indicates the port succeeded.
