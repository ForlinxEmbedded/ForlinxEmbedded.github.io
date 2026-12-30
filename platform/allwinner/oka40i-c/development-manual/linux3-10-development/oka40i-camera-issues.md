# OKA40i Camera Troubleshooting Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/09/2022 | V1.0 | Initial Version |

## Overview

This document introduces camera troubleshooting on the OKA40i-C development board; users can refer to it for operation.

## OV5640 Camera Issues

Some OV5640 cameras show abnormal preview image colors. The driver needs to be modified; the color difference before and after modification is shown in the figure below.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-camera-issues/1728721090194_80a23f90_676d_4e78_8985_c384eec78db0.png)

## Modifying the Kernel Driver

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-camera-issues/1728721090538_0a1c7a42_2c3e_496a_a8ce_f6f387aeb855.png)

After modifying according to the figure, run `./build.sh -m kernel` in the `lichee` directory to compile the kernel, and `./build.sh pack` to repackage the image.

**Note**: Some cameras display normally; this can be ignored.
