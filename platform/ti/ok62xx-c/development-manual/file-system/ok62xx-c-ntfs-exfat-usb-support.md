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

![](https://cdn.nlark.com/yuque/0/2024/png/45205328/1718323688822-56091ecd-5c4e-40df-942f-0b977351ea3f.png)

```text
forlinx@ubuntu:~/62xx/OK62xx-linux-sdk$ . build.sh 
forlinx@ubuntu:~/62xx/OK62xx-linux-sdk$ cd OK62xx-linux-kernel/
forlinx@ubuntu:~/62xx/OK62xx-linux-sdk/OK62xx-linux-kernel$ make menuconfig ARCH=arm64
```

After entering the graphical configuration interface:

File systems --->

![](https://cdn.nlark.com/yuque/0/2024/png/45205328/1718323689068-5361a478-0f3c-4080-b4ea-3546e6054383.png)

DOS/FAT/EXFAT/NT Filesystems --->

![](https://cdn.nlark.com/yuque/0/2024/png/45205328/1718323689369-b50aed1d-eb6e-485f-8d84-278550a05f38.png)

Enable exFAT and NTFS format support.

![](https://cdn.nlark.com/yuque/0/2024/png/45205328/1718323689673-94738ae2-6fb9-4917-8f97-49e6479f1500.png)

Save and exit.

Return to the parent directory and run `sudo ./build.sh kernel`.

![](https://cdn.nlark.com/yuque/0/2024/png/45205328/1718323689863-c6697577-c3fa-4396-b4d6-ba6f24dc1acf.png)

Select `N`.

Press Enter for the remaining prompts and wait for the build to complete. The kernel configuration now supports the NTFS file system.

1.2 Copy the two files from the attachment to the development board, extract them in the root directory, run `sync`, and reboot.

After testing, USB flash drives formatted as NTFS and exFAT are supported.

## 2. Attachments
