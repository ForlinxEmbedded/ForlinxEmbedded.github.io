# OK527 Kernel Modification

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT527 platforms running Linux 5.15. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

Date: 27/02/2025

## **Kernel Driver Configuration**

### Introduction

Kernel configuration changes for OK527 generally involve adding or trimming drivers.

### Modification Method

#### **Understanding Common Kernel Files**

The compilation manual already provides several common file paths; several other files and paths are introduced below.

The compilation manual states that the kernel configuration file is `OK527-C-Linux_defconfig`. During an actual build, intermediate files are generated in `out/kernel/build`, and the `.config` used for compilation is also located in `out/kernel/build`, so the `.config` under `kernel/linux-5.15` has no effect.

Most driver files are located in `OK527-linux-sdk/kernel/linux-5.15/drivers` and `OKT527-linux-sdk/bsp/`, with a few in other folders; for example, the network bridge driver is in `kernel/linux-5.15/net/bridge`.

#### Adding Driver Source Code

To add a new driver, modify the `Kconfig` and `Makefile` files.

For example, to add the `rtl8733` Wi-Fi chip driver, first place the driver in the source tree, e.g., put the vendor-provided `rtl8733` folder into `kernel/linux-5.15/drivers/net/wireless/`. The `rtl8733` folder already contains a vendor-written `Kconfig` and `Makefile` that can be used directly; you only need to modify the `Kconfig` and `Makefile` in `kernel/linux-5.15/drivers/net/wireless/` to add calls to that path.

Add `source "drivers/net/wireless/rtl8733/Kconfig"` to `Kconfig`.

Add `obj-$(CONFIG_RTL8733) += rtl8733/` to `Makefile`.

Now the new driver path can be recognized.

#### **Modifying Kernel Driver Configuration**

The compilation manual describes how to use the graphical configuration interface when building the kernel standalone: run `./build.sh menuconfig` to modify the configuration, and `./build.sh saveconfig` to save the changes to the configuration file used for compilation.

**Note:** running `./build.sh menuconfig` directly on a freshly extracted source tree (or one whose build output has been cleaned) may produce an error. Build the kernel source once before modifying the configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok527n-c/development-manual/interface-usage/ok527-kernel-modification/1740643376224_3d8c231b_ce59_4c84_b9fa_43b3227ad290.png)

The graphical configuration interface is shown above. The blue area at the top displays kernel information and the current menu hierarchy, the upper part of the white area describes control commands for navigating the interface, and the lower part lists the kernel configuration options to modify.

Taking the Ethernet driver as an example, users unfamiliar with the kernel source tree can search directly for the corresponding option. As described at the top, press `/` to enter the search interface and type the keyword `gmac` (partial keywords also work and the search is case-insensitive, but symbols must be exact), then press Enter.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok527n-c/development-manual/interface-usage/ok527-kernel-modification/1740643463145_c4485749_a027_44b1_8dab_fc092358e759.png)

The search results list all options containing the keyword. Use Page Up / Page Down to scroll pages, or the Up / Down arrow keys to scroll the screen.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok527n-c/development-manual/interface-usage/ok527-kernel-modification/1740643646101_2ee7e944_e87d_42ac_9efe_78df048615f1.png)

As shown above, the `AW_GMAC` option is found in the search results and is built into the kernel by default. Press `1` to select its index and jump to the option.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok527n-c/development-manual/interface-usage/ok527-kernel-modification/1740644190714_5297a0d5_7dce_4241_9260_3503a5081694.png)

Press **Space** to change the option state. As described above, `<*>` means built into the kernel, `<M>` means built as a module, and `< >` means not built. Here you can enable or trim drivers. After modifying, use the Left / Right arrow keys to select `< Save >` at the bottom to save, then select `< Exit >`.

Run `./build.sh saveconfig` to save the changes. This completes the driver configuration change; then build the kernel.

### Common Issues

If a driver was built as a module before being trimmed, run `make clean` in `out/kernel/build` to clean the kernel build output before rebuilding; otherwise the driver module remains in the file system.
