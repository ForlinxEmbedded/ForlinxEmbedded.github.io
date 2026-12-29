# OKMX6ULx Linux 4.1.15 Kernel and DTB Backup

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6UL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/04/2021 | V1.0 | Initial Version |

## Overview

This document describes how to back up the kernel and DTB on the OKMX6UL-C development board. Users can follow this document to perform the operations.

**Note: Currently only OKMX6UL-C supports this feature.**

## 1. Kernel and Device Tree Backup

The OKMX6UL-C platform's 1 GB NAND Flash and eMMC Flash both include backups of the kernel and DTB.

1. For eMMC:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718864020320-49e2b945-b61c-410d-bc9a-317d3d462006.png)

Here `zImagebak` and `imx6ul-14x14-evk-c-emmc-bak.dtb` are the backed-up kernel and DTB.

Delete the primary image `zImage`:

```text
root@imx6ulevk:~# rm -rf /run/media/mmcblk1p1/zImage
root@imx6ulevk:~# sync
```

Reboot the system. The partial log below shows U-Boot loading the backed-up kernel into RAM to start the Linux OS:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718864020531-b0c4253a-22fa-422d-b89a-8491454ce912.png)

Delete `imx6ul-14x14-evk-c-emmc.dtb`, which is loaded by default at boot:

```text
root@imx6ulevk:~# rm -rf /run/media/mmcblk1p1/imx6ul-14x14-evk-c-emmc.dtb
root@imx6ulevk:~# sync
```

Reboot the system, press Space during U-Boot to enter the U-Boot menu, select `1` and then `9` ("back up 1024x600 dtb(c7)"), and choose the backed-up DTB `imx6ul-14x14-evk-emmc-c-bak.dtb`; the system then boots normally.

For 1 GB NAND Flash:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718864020782-eb280653-1a80-4336-8a48-2cd1b28ee1ae.png)

Partitions `mtd5` and `mtd6` contain the backed-up DTB and kernel.

Erase the first 512 KB of partition `mtd4`:

```text
root@imx6ulevk:~# flash_erase /dev/mtd4 0 0
Erasing 512 Kibyte @ 780000 -- 100 % complete
rroot@imx6ulevk:~# sync
```

Reboot the system. The partial log below shows U-Boot loading the backed-up kernel into RAM to start the Linux OS:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718864021061-5d0291b2-784c-47c0-a63b-491d34d9444f.png)

Erase the first 512 KB of partition `mtd3`:

```text
root@imx6ulevk:~# flash_erase /dev/mtd3 0 0
```

Erasing 512 Kibyte @ 280000 -- 100 % complete

```text
root@imx6ulevk:~# sync
```

Reboot the system; U-Boot loads the backed-up DTB into RAM and the system starts normally.
