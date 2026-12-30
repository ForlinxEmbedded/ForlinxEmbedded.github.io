# OK104xA Ubuntu 18.04 Displaying Chinese File Names

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx OK104xA-C3 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 29/02/2024 | V1.0 | Initial Version |

## 1. Overview

Customers reported that Chinese-named files created on a PC appear as question marks (garbled) on LS104xA development boards, and Chinese file names created on the board appear incomplete on a PC, affecting normal file copying and use. The following describes how to enable the kernel option that displays Chinese file names correctly on both sides.

## 2. Modification Procedure

## **2.1 Modifying the Kernel Configuration**

Enable `CONFIG_FAT_DEFAULT_UTF8` in the kernel and rebuild the kernel.

```text

root@ubuntu:~/work/OK10xx-linux-fs/flexbuild# flex-builder -c linux:custom -m ls1046ardb -a arm64

```

Modify the menuconfig configuration:

```text

-> File systems  
  -> DOS/FAT/NT Filesystems 
    -> VFAT (Windows-95) fs support (VFAT_FS [=y])
[*]   Enable FAT UTF-8 option by default

```

Save and exit, overwrite the `.config` file, and compile the kernel separately:

```text

root@ubuntu:~/work/OK10xx-linux-fs/flexbuild$ cp build/linux/linux/arm64/output/.config packages/linux/linux/arch/arm64/configs/ls1046_defconfig
root@ubuntu:~/work/OK10xx-linux-fs/flexbuild$ flex-builder -c linux -a arm64 -m ls1046ardb

```

Copy the compiled kernel and device tree files to the `build/images` directory:

```text

root@ubuntu:~/work/OK10xx-linux-fs/flexbuild$ flex-builder -i genboot -m ls1046ardb

```

Replace the contents of the `boot` folder in `OK10xx-linux-fs/flexbuild/build/images` on the flashing card, then flash.

## **2.2 Creating a Chinese-Named Text File for Verification**

Create a text file with a Chinese name on a USB flash drive:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/FileSystem/ok104xa-ubuntu18-04-displaying-chinese-file-names/1721979878471_9d485b90_2430_442b_a68f_00f6a316bbce.png)

Insert the USB drive into the development board to check the result:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/FileSystem/ok104xa-ubuntu18-04-displaying-chinese-file-names/1721979894456_b922da88_aa1f_45ed_840f_ac9b30c66d1f.png)

Create a Chinese-named text file on the development board:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/FileSystem/ok104xa-ubuntu18-04-displaying-chinese-file-names/1721979914581_3e96ab11_ebe6_482a_a7e3_b767b0c2b324.png)

Verify on the PC:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/FileSystem/ok104xa-ubuntu18-04-displaying-chinese-file-names/1721979931353_611c086e_3cd8_4819_9591_dc61a058539a.png)
