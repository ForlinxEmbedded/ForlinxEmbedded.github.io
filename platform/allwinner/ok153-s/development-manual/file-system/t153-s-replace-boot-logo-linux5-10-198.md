# T153-S Replacing the Boot Logo (Linux 5.10.198)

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
| 20/02/2022 | V1.0 | Document Created |

## Overview

Based on the OKT153-S R1 documentation, this document describes LVDS, LCD, and MIPI panel adaptation; other platforms may also refer to it.

## **1. Replacing the Logo in the Source Tree**

To replace the logo, simply go to

OK153-linux-sdk/device/config/chips/t153/boot-resource/boot-resource

this folder and replace `bootlogo.bmp` with your own file.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/file-system/t153-s-replace-boot-logo-linux5-10-198/1786431339852_263096fd_25c7_4d4f_9dae_bb6ea8a67550.png)

Important!: the file must be in BMP format.

Before replacement:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/file-system/t153-s-replace-boot-logo-linux5-10-198/1786431606529_390584ea_f3dd_4f5a_924c_41071b3cd397.jpeg)

After replacement:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/file-system/t153-s-replace-boot-logo-linux5-10-198/1786431629444_24396752_0d94_42eb_9e0b_7b2764512d6b.jpeg)

## **2. Replacing the Logo Online**

Create the `boot-resource` folder under the `root` folder:

```text
root@OKT153:/# mkdir root/boot-resource
```

Then mount the `mmcblk0p1` partition, which contains the boot resources including the logo file.

```text
root@OKT153:/# mount -t vfat /dev/mmcblk0p1 /root/boot-resource/
```

Replace `bootlogo.bmp` inside it with your own file.

```text
root@OKT153:/# ls root/boot-resource/
bat  bootlogo.bmp  fastbootlogo.bmp  font24.sft  font32.sft  magic.bin
```

Note: the BMP image must be named `bootlogo.bmp`.

#
