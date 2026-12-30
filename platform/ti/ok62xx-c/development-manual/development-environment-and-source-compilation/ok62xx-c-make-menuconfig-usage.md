# OK62xx-C Using make menuconfig

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK62xx platforms running Linux 6.1.33. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This document describes how to use make menuconfig on OK62xx series development boards; users can refer to it for operation.

## 1. Modifying make menuconfig

Issue 1: After making the required changes in `make menuconfig` and then running `build.sh` to build, the changes do not take effect. Reopening `make menuconfig` shows the configuration reverted to its original state.

Cause analysis:

1. `build.sh` build flow

`. build.sh defconfig → .config → build`

2. `make menuconfig` flow

`make menuconfig → .config → ./build.sh defconfig → .config → build`

`defconfig` is the initial configuration file for 62xx.

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/development-environment-and-source-compilation/ok62xx-c-make-menuconfig-usage/1718323678541_c053a253_a820_4fc6_978e_9e95f75f3ea7.png)

When you run `make menuconfig`, the changes made to `.config` are overwritten during the build by the initial `.config` generated from `defconfig`, so the `make menuconfig` changes do not take effect.

Solution:

After modifying the configuration with `make menuconfig`,

run `sudo ./build.sh kernel`.

The following prompt will appear:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/development-environment-and-source-compilation/ok62xx-c-make-menuconfig-usage/1718323678750_7ab67230_a066_4ed2_9da1_0ed106305e5f.png)

If you select `Y`, flow 2 is executed and the modifications are lost.

Therefore, select `N` to build directly from the modified `.config` file so that your changes take effect.

Issue 2:

When configuring with `make menuconfig ARCH=arm64`, the following error may occur.

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/development-environment-and-source-compilation/ok62xx-c-make-menuconfig-usage/1718323678974_85d15092_7344_4458_b732_a738025559df.png)

Solution: `. /opt/arago-2023.04/environment-setup-aarch64-oe-linux`
