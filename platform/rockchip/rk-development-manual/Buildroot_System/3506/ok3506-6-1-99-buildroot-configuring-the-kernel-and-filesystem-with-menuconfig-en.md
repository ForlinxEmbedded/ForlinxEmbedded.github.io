# OK3506 6.1.99 Buildroot Configuring the Kernel and Filesystem with menuconfig

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/05/2025 | V1.0 | Initial release |

## Background

Normally, menuconfig is opened with `make menuconfig`. On the OK3506 kernel and filesystem, using this command causes the configuration to have no effect after compiling and flashing.

## 1. Why menuconfig Changes Do Not Take Effect and How to Fix It

```text
For the correct menuconfig method, go directly to Section 2!!
```

### Kernel

1. The command to enter menuconfig in the kernel is `make menuconfig ARCH=arm`.

![Opening kernel menuconfig](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-configuring-the-kernel-and-filesystem-with-menuconfig-en/1748584635393_599b8214_6233_485c_9ed5_6a920bde7e96.png)

Make sure the architecture is `arm`; otherwise the configuration will not take effect and the build may even fail.

2. After making the selections, the save dialog shows the save path.

![menuconfig save dialog](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-configuring-the-kernel-and-filesystem-with-menuconfig-en/1748584697518_48c35cae_6bd0_40e0_ae07_f3b968893715.png)

By default it is saved to `source/kernel/.config`. The `.config` file is the configuration file the kernel ultimately uses.

When the kernel is compiled afterwards, the defconfig file `/home/forlinx/3506/OK3506-linux-source/kernel/arch/arm/configs/OK3506-S_linux_defconfig` is invoked to generate a `.config` file. This newly generated `.config` overwrites the one saved by menuconfig, so the menuconfig changes disappear.

3. How to make them take effect:

![Changing the save path to defconfig](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-configuring-the-kernel-and-filesystem-with-menuconfig-en/1748584729472_e4c53bfa_1dab_4ac2_93cb_c9dac7b3ae35.png)

When saving, change the `.config` path to the defconfig path so the configuration overwrites it. The `.config` generated during compilation then contains the modified configuration, and compiling and flashing takes effect.

### Buildroot

1. The command to configure Buildroot menuconfig is `make menuconfig`.
2. The reason the Buildroot configuration does not take effect is the same as for the kernel: it is also saved to a `.config` file by default.

![Buildroot menuconfig save dialog](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-configuring-the-kernel-and-filesystem-with-menuconfig-en/1748584742654_4d035f81_5e1b_40c7_b5f6_2e1c257c12ee.png)

3. During compilation, a defconfig file again generates a new `.config` that overwrites the original one. The path to change in this case is `/home/forlinx/3506/OK3506-linux-source/buildroot/configs/rockchip_ok3506_emmc_defconfig`.

![Buildroot defconfig path](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-configuring-the-kernel-and-filesystem-with-menuconfig-en/1748584759254_4d23f16b_0e77_4405_a403_e03cf1bdb1df.png)

## 2. Correct menuconfig Method

### 2.1 Kernel

Run `./build.sh kconfig` in the `source` directory.

![Opening the kernel config with build.sh](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-configuring-the-kernel-and-filesystem-with-menuconfig-en/1748584778913_282b024a_8c90_4ab0_965a_d309a43770e2.png)

The architecture shown on entry is `arm`, so the configuration is correct. Save directly to `.config` without changing the save path, then compile to verify the change takes effect.

### 2.2 Buildroot

Run `./build.sh bconfig` in the `source` directory.

![Opening the Buildroot config with build.sh](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-configuring-the-kernel-and-filesystem-with-menuconfig-en/1748584820300_966c2377_a30e_446b_b5db_0f36ea920455.png)

Save normally without changing the save path, then compile to verify the change takes effect.
