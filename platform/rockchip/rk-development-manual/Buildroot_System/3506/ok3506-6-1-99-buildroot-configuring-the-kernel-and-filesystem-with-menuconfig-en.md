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

![Opening kernel menuconfig](https://cdn.nlark.com/yuque/0/2025/png/45444988/1748584635393-599b8214-6233-485c-9ed5-6a920bde7e96.png)

Make sure the architecture is `arm`; otherwise the configuration will not take effect and the build may even fail.

2. After making the selections, the save dialog shows the save path.

![menuconfig save dialog](https://cdn.nlark.com/yuque/0/2025/png/45444988/1748584697518-48c35cae-6bd0-40e0-ae07-f3b968893715.png)

By default it is saved to `source/kernel/.config`. The `.config` file is the configuration file the kernel ultimately uses.

When the kernel is compiled afterwards, the defconfig file `/home/forlinx/3506/OK3506-linux-source/kernel/arch/arm/configs/OK3506-S_linux_defconfig` is invoked to generate a `.config` file. This newly generated `.config` overwrites the one saved by menuconfig, so the menuconfig changes disappear.

3. How to make them take effect:

![Changing the save path to defconfig](https://cdn.nlark.com/yuque/0/2025/png/45444988/1748584729472-e4c53bfa-1dab-4ac2-93cb-c9dac7b3ae35.png)

When saving, change the `.config` path to the defconfig path so the configuration overwrites it. The `.config` generated during compilation then contains the modified configuration, and compiling and flashing takes effect.

### Buildroot

1. The command to configure Buildroot menuconfig is `make menuconfig`.
2. The reason the Buildroot configuration does not take effect is the same as for the kernel: it is also saved to a `.config` file by default.

![Buildroot menuconfig save dialog](https://cdn.nlark.com/yuque/0/2025/png/45444988/1748584742654-4d035f81-5e1b-40c7-b5f6-2e1c257c12ee.png)

3. During compilation, a defconfig file again generates a new `.config` that overwrites the original one. The path to change in this case is `/home/forlinx/3506/OK3506-linux-source/buildroot/configs/rockchip_ok3506_emmc_defconfig`.

![Buildroot defconfig path](https://cdn.nlark.com/yuque/0/2025/png/45444988/1748584759254-4d23f16b-0e77-4405-a403-e03cf1bdb1df.png)

## 2. Correct menuconfig Method

### 2.1 Kernel

Run `./build.sh kconfig` in the `source` directory.

![Opening the kernel config with build.sh](https://cdn.nlark.com/yuque/0/2025/png/45444988/1748584778913-282b024a-8c90-4ab0-965a-d309a43770e2.png)

The architecture shown on entry is `arm`, so the configuration is correct. Save directly to `.config` without changing the save path, then compile to verify the change takes effect.

### 2.2 Buildroot

Run `./build.sh bconfig` in the `source` directory.

![Opening the Buildroot config with build.sh](https://cdn.nlark.com/yuque/0/2025/png/45444988/1748584820300-966c2377-a30e-446b-b5db-0f36ea920455.png)

Save normally without changing the save path, then compile to verify the change takes effect.
