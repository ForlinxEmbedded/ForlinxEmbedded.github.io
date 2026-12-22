# OK3568 5.10.160 Modifying the bootdelay Parameter Takes No Effect

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 02/09/2024 | V1.0 | Initial release |

## Overview

Resolves the issue where modifying bootdelay when flashing U-Boot separately takes no effect.

# **Solution**
As described in the title: the user wants to change the U-Boot bootdelay from the default 1s to 3s.

Test by directly modifying u-boot/configs/OK3568_defconfig as follows:
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/uboot/ok3568-5-10-160-modifying-the-bootdelay-parameter-takes-no-effect-en/1724141687283_b67b33eb_0fa2_490c_baac_7decdd1f53d8.png)

After building and flashing U-Boot separately, the change has no effect.

It was found that separately overwriting U-Boot in the R2 materials does not clear the environment variables; you need to type the following in the debug terminal:

```shell
env default -a -f
saveenv
reboot
```

After testing and rebooting, the change takes effect. When building update.img for flashing, there is no issue with environment variables not being cleared.
