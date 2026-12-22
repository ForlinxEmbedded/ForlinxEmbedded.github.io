# OK3568 5.10.160 U-Boot Exceeding the Size Limit

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/02/2025 | V1.0 | Initial release |

## Overview

Modifying U-Boot-related content can easily make U-Boot exceed its size limit, causing the build to fail.

## Issue Cause
After adding files to the U-Boot source or enabling a macro, the following error occurs during compilation.

```plain
ERROR: pack uboot.img failed! fit/uboot.itb actual: 2109952 bytes, max limit: 2097152 bytes
ERROR: Running /home/rk3568ubuntu/OK3568_Linux_fs/device/rockchip/common/build-hooks/70-loader.sh - run_command failed!
```

The main reason is that when packaging uboot.img, the check finds that uboot.itb exceeds its allowed size.

## Solution
Edit /u-boot/configs/OK3568_defconfig and add the following line to the configuration:

```plain
CONFIG_SPL_FIT_IMAGE_KB=2150
```

CONFIG_SPL_FIT_IMAGE_KB is the macro that controls the maximum size of the FIT image that can be loaded during the SPL stage. Setting it to 2150 relaxes the limit to about 2.15 MB.

After modifying, a full build or a separate U-Boot build will succeed.
