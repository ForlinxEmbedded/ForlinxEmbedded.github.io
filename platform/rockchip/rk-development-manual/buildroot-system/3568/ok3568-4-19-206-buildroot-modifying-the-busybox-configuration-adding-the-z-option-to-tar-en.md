# OK3568 4.19.206 Buildroot Modifying the BusyBox Configuration (Adding the -z Option to tar)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/06/2025 | V1.0 | Initial release |

## Modification of BusyBox Configuration

This document takes adding the -z parameter to the tar command as an example..

```text
[root@ok3568:/]# tar --help
BusyBox v1.27.2 (2023-03-19 08:54:20 PDT) multi-call binary.

Usage: tar -[cxthvO] [-X FILE] [-T FILE] [-f TARFILE] [-C DIR] [FILE]...

Create, extract, or list files from a tar file

Operation:
        c       Create
        x       Extract
        t       List
        f       Name of TARFILE ('-' for stdin/out)
        C       Change to DIR before operation
        v       Verbose
        O       Extract to stdout
        h       Follow symlinks
        exclude File to exclude
        X       File with names to exclude
        T       File with names to include
[root@ok3568:/]#
```

Execute the following command in the Ubuntu source directory /OK3568-linux-source/buildroot/output/OK3568 to enter the busybox configuration interface.

```text
source/buildroot/output/OK3568$ make busybox-menuconfig		//If an error is reported, execute sudo
make busybox-menuconfig
```

In the graphical interface, locate the two marked options and enable them.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Modification_of_BusyBox_Configuration/1722501507457_da40b882_2d07_43b1_a270_f774b9046711.png)

Press Esc to exit and select Yes to save the configuration.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Modification_of_BusyBox_Configuration/1722501603729_f5182bb8_3947_45e0_a590_3423f86d701a.png)

Regenerate the file system.

```text
forlinx@ubuntu:~/3568/OK3568-linux-source$ ./build.sh  buildroot
```

The generated busybox is located at /OK3568-linux-source/buildroot/output/OK3568/build/busybox-1.27.2/busybox-1.27.2.tar. Extract it to the root directory of the development board for use.

```text
[root@ok3568:/home]# tar --help
BusyBox v1.27.2 (2024-08-01 16:11:32 CST) multi-call binary.

Usage: tar -[cxtzjhvO] [-X FILE] [-T FILE] [-f TARFILE] [-C DIR] [FILE]...

Create, extract, or list files from a tar file

Operation:
        c       Create
        x       Extract
        t       List
        f       Name of TARFILE ('-' for stdin/out)
        C       Change to DIR before operation
        v       Verbose
        z       (De)compress using gzip
        j       (De)compress using bzip2
        O       Extract to stdout
        h       Follow symlinks
        exclude File to exclude
        X       File with names to exclude
        T       File with names to include
```
