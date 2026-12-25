# OK3568 4.19.206 Adding make menuconfig to the Kernel build.sh Script

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 02/08/2024 | V1.0 | Initial release |

## 1. Adding the menuconfig Command

As shown in the figure below, edit the `build.sh` script in the kernel source directory and add the following line inside the `build_kernel` function:

```shell
 make ARCH=$RK_ARCH menuconfig
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/3568/ok3568-4-19-206-adding-make-menuconfig-to-the-kernel-build-sh-en/e15_12_img025.png)
