# OK536x-C U-Boot Boot Delay Modification

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT536-C platforms running Linux 5.10.198. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 14/07/2025 | V1.0 | Initial Version |

## Overview

This document introduces U-Boot boot delay configuration on the OKT536-C development board; users can refer to it for operation.

## I. Modifying the U-Boot Boot Delay

During T536 startup, U-Boot has a default 1-second delay to allow developers to select a display panel. If you need to shorten this startup time later, follow the method provided in this document.

T536 Linux controls the U-Boot boot delay through an environment variable in `device/config/chips/t536/configs/OKT536-C/buildroot/env.cfg`, which contains these two lines:

```text
#uboot system env config
bootdelay=1
#default bootcmd, will change at runtime according to key press
bootcmd=run setargs_nand boot_normal#default nand boot
```

Modify the value after `bootdelay` to adjust the U-Boot delay. Setting it to 0 removes the delay and boots immediately.

Note: if the delay is removed, the user cannot enter the U-Boot panel selection menu; keep this in mind during development.
