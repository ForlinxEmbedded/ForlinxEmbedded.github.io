# OKT153-S Modifying bootDelay (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ok153 platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This chapter applies to the t153-S eMMC version. Other development boards may refer to it.

## **1. Modifying bootDelay (Temporary)**

For a temporary change, press Space during the U-Boot countdown when the development board starts to enter the U-Boot command line, then run a command to check the bootdelay value.

```text
=> printenv bootdelay
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/uboot/okt153-s-modify-bootdelay-linux5-10-198/1781748693039_d531ea55_3f32_4d29_9e96_a8d170826625.png)

You can see that `bootdelay` is 1 second.

For example, to change it to 3 seconds, run the following command:

```text
=> setenv bootdelay 3     
=> saveenv                //save 
=> printenv bootdelay
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/uboot/okt153-s-modify-bootdelay-linux5-10-198/1781748961452_3140f415_77fe_452b_80f5_e1f3c69103fe.png)

You can see that `bootdelay` has been changed to 3 seconds.

Reboot.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/uboot/okt153-s-modify-bootdelay-linux5-10-198/1781749649360_b23d747c_5b30_42b0_9b8d_4cdbba4751e1.png)

- Note: this modification is temporary only! Reflashing the image will restore the bootdelay value baked into the image!!!

## **2. Modifying bootDelay (Permanent)**

Enter the following file:

```text
vi OK153-linux-sdk/device/config/chips/t153/configs/okt153_emmc/buildroot/env.cfg
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/uboot/okt153-s-modify-bootdelay-linux5-10-198/1781750135648_62444eb8_c49c_41c1_8193_610618571b21.png)

The image currently defaults to 1 second; change it to 3 seconds.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/uboot/okt153-s-modify-bootdelay-linux5-10-198/1781750253725_679cf4b3_63e9_42e0_a276_6a55ed29a01e.png)

Return to the SDK directory and run `./build.sh` to rebuild, then `./build.sh pack` to package, and flash the image.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/uboot/okt153-s-modify-bootdelay-linux5-10-198/1781751136843_9fb7e853_7b6c_46e1_b332_f4cf1233aac3.png)

You can see that `bootdelay` is now 3 seconds.
