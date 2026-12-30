# OKT153-S Tool Porting (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK153 platforms running Linux 5.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

Date: 06/08/2026

## **Porting Tools to the OK153 File System**

During development we often need to add tools to the file system. Most tools can be added through Buildroot compilation; configuration files for various tool commands are available under `buildroot/buildroot-202205/package` in the T153 buildroot tree.

This section uses porting `ethtool` in Buildroot as an example.

## **1. Configuration File Overview**

First, understand the configuration files involved when porting a feature in Buildroot. Let's look at the existing configuration files in the source tree under `buildroot/buildroot-202205/package/ethtool/`, which contains several files:

Config.in ethtool.hash ethtool.mk

**Config.in****：**

This file uses `BR2_PACKAGE_**` as a switch to tell Buildroot whether the package should be compiled, and the graphical configuration interface modifies the compile state through this file. Similar to `Kconfig` in the kernel, the modified content is stored in `out/t153/okt153_emmc/buildroot/buildroot/.config` (eMMC build path), while the source file is `buildroot/buildroot-202205/configs/OKT153-S-Linux_defconfig` (eMMC version).

For example, `package/Config.in` contains `source "package/ethtool/Config.in"`, and `package/ethtool/Config.in` defines the `BR2_PACKAGE_ETHTOOL` symbol.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/file-system/okt153-s-tool-porting-linux5-10-198/1786001731113_dfe2b400_dbbb_42c1_a0d2_253c4063117b.png)

**demo.m****k****：**

This file declares package information such as the package version, source download URL, storage path, build rules, and toolchain. During compilation, Buildroot downloads the source archive from the URL and version specified here to the target path, builds it, and copies the resulting files. It is equivalent to a Makefile.

For example, `ethtool.mk` starts with the package version, name, and download URL, followed by build rules.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/file-system/okt153-s-tool-porting-linux5-10-198/1786002150109_46c0cf21_fa52_41a0_8b62_0bf556da8883.png)

It uses the variable `BR2_KERNEL_MIRROR`, whose value in `buildroot/buildroot-202205/Config.in` is `https://cdn.kernel.org/pub`. Visiting the full URL in a browser lets you find the source archive for the corresponding version. If the file is missing from the source tree during compilation, it is downloaded automatically.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/file-system/okt153-s-tool-porting-linux5-10-198/1786002035441_61f1ed7d_bb8e_419c_ac2a_f6ccbb88e489.png)

**demo.hash****：**

This file records the hash checksum of the downloaded source archive to prevent download errors. If the tool version is changed, update the checksum in this file so that the new source archive can be verified.

There may also be other files, such as:

**demo.service：**

This file is for a systemd service; at boot, systemd starts the demo service based on this file, and `demo.mk` specifies its source path and installation path. T153 currently **does not use** this service.

**S50demo****：**

This file is similar to `demo.service` and represents the boot service type currently used on T153. Among these, `Config.in`, `demo.hash`, and `demo.mk` are mandatory; other files are configured as needed. Refer to existing files and actual requirements for specific configuration content. Configuration files for `ethtool` are already written and can be used directly; generally, configuration files are provided by the project maintainer or developer. If a tool you port has no configuration file, write one by referring to an existing configuration file.

**Patch files:**

Some tool packages include patch files, typically to fix bugs found upstream. These patches are applied automatically when the source archive is extracted; no manual operation is required.

## **2. Example: Adding ethtool**

The previous section briefly introduced the configuration files. Now let's look at the specific steps for porting `ethtool`.

### 2.1 Adding ethtool in Buildroot

First, enter the extracted `OK153-linux-sdk` source directory:

```text
./build.sh buildroot_menuconfig
```

Enter the graphical configuration interface (make sure the shell window is full screen; if it is too small the interface may fail to open. If an error occurs, first install the required command: **`sudo apt-get update` and `sudo apt-get install ncurses`**). In the graphical interface, press `/` to search for the feature to configure; as shown, `ethtool` is in state `n`. Press `1` as prompted to enter the target option, press **Space** to set the state to `*`, then save and exit the graphical interface (see the descriptions at the top of the interface for operation tips).

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/file-system/okt153-s-tool-porting-linux5-10-198/1786002746362_c125dd4c_d8e7_48ee_b733_f823784860ff.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/file-system/okt153-s-tool-porting-linux5-10-198/1786002776973_30bcf179_3cc9_47f9_9b82_5f7cd1d1e137.png)

After configuration, the information is saved in `out/t153/okt153_emmc/buildroot/buildroot/.config`.

Save the modified configuration to the default configuration file:

```text
./build.sh buildroot_saveconfig
```

Run `./build.sh` in the current directory to build the file system. After the build completes, check whether the corresponding file exists in the file system.

```text
./build.sh rootfs			//build the file system
./build.sh pack				//package the image
```

**Note:** without network access, the source archive cannot be downloaded automatically. Download it manually from the URL and place it in the source archive directory `buildroot/buildroot-202205/dl/ethtool/`.

### 2.2 Simple Verification of ethtool

After the build completes, flash the image and test:

```text
root@OKT153:/# ethtool eth0
Settings for eth0:
        Supported ports: [ TP MII ]
        Supported link modes:   10baseT/Half 10baseT/Full 
                                100baseT/Half 100baseT/Full 
                                1000baseT/Full 
        Supported pause frame use: Symmetric Receive-only
        Supports auto-negotiation: Yes
        Supported FEC modes: Not reported
        Advertised link modes:  10baseT/Half 10baseT/Full 
                                100baseT/Half 100baseT/Full 
                                1000baseT/Full 
        Advertised pause frame use: Symmetric Receive-only
        Advertised auto-negotiation: Yes
        Advertised FEC modes: Not reported
        Link partner advertised link modes:  10baseT/Full 
                                             100baseT/Full 
                                             1000baseT/Full 
        Link partner advertised pause frame use: No
        Link partner advertised auto-negotiation: Yes
        Link partner advertised FEC modes: Not reported
        Speed: 1000Mb/s
        Duplex: Full
        Port: Twisted Pair
        PHYAD: 2
        Transceiver: external
        Auto-negotiation: on
        MDI-X: Unknown
        Supports Wake-on: g
        Wake-on: d
        Current message level: 0x0000003f (63)
                               drv probe link timer ifdown ifup
        Link detected: yes
root@OKT153:/#
```

The command exists and works; you can check the Ethernet interface mode, negotiated speed, and other information.
