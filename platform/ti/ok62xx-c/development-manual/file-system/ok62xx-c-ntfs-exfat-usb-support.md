# OK62xx-C NTFS and exFAT Support for USB Flash Drives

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

This document describes how to add NTFS and exFAT support for USB flash drives on OK62xx series development boards; users can refer to it for operation.

## 1. NTFS and exFAT Support for USB Flash Drives

1.1 In the `~OK62xx-linux-sdk` directory

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/file-system/ok62xx-c-ntfs-exfat-usb-support/1718323688822_56091ecd_5c4e_40df_942f_0b977351ea3f.png)

```text
forlinx@ubuntu:~/62xx/OK62xx-linux-sdk$ . build.sh 
forlinx@ubuntu:~/62xx/OK62xx-linux-sdk$ cd OK62xx-linux-kernel/
forlinx@ubuntu:~/62xx/OK62xx-linux-sdk/OK62xx-linux-kernel$ make menuconfig ARCH=arm64
```

After entering the graphical configuration interface:

File systems --->

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/file-system/ok62xx-c-ntfs-exfat-usb-support/1718323689068_5361a478_0f3c_4080_b4ea_3546e6054383.png)

DOS/FAT/EXFAT/NT Filesystems --->

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/file-system/ok62xx-c-ntfs-exfat-usb-support/1718323689369_b50aed1d_eb6e_485f_8d84_278550a05f38.png)

Enable exFAT and NTFS format support.

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/file-system/ok62xx-c-ntfs-exfat-usb-support/1718323689673_94738ae2_6fb9_4917_8f97_49e6479f1500.png)

Save and exit.

Return to the parent directory and run `sudo ./build.sh kernel`.

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/file-system/ok62xx-c-ntfs-exfat-usb-support/1718323689863_c6697577_c3fa_4396_b4d6_ba6f24dc1acf.png)

Select `N`.

Press Enter for the remaining prompts and wait for the build to complete. The kernel configuration now supports the NTFS file system.

1.2 Copy the two files from the attachment to the development board, extract them in the root directory, run `sync`, and reboot.

After testing, USB flash drives formatted as NTFS and exFAT are supported.

## 2. Attachments
