# OK3576 6.1.84 Buildroot Installing Python 3

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/06/2025 | V1.0 | Initial release |

## Overview
This document describes how to add Python support to the Buildroot system with the Linux 6.1.84 kernel on the OK3576.

## Modification Method
This method must be applied to a source tree that has already been fully built. In the `ok3576-linux-source/buildroot` directory, run `make menuconfig` to open the graphical configuration interface:

```text
forlinx@OK3576:~/forlinx/3576/ok3576-linux-source/buildroot$ make menuconfig
```

For the specific configuration options, refer to the following link. After configuring, save, back up the original `defconfig`, replace it with the generated `.config`, and then return to the source directory for a full build.

[https://forlinx-book.yuque.com/rh74yu/rkword/gmqg5dm4lylkg5up](https://forlinx-book.yuque.com/rh74yu/rkword/gmqg5dm4lylkg5up)

```text
forlinx@OK3576:~/forlinx/3576/ok3576-linux-source/buildroot$ cp configs/rockchip_ok3576_defconfig configs/rockchip_ok3576_defconfigbak
forlinx@OK3576:~/forlinx/3576/ok3576-linux-source/buildroot$ cp output/rockchip_ok3576/.config configs/rockchip_ok3576_defconfig
forlinx@OK3576:~/forlinx/3576/ok3576-linux-source$ ./build.sh
```

## Troubleshooting
The following error may occur when building Python:

```text
ok3576-linux-source/buildroot/support/scripts/pycompile.py': [Errno 2] No such file or directory
```

The file is missing from the corresponding directory, and a manual `wget` download also fails. The error is caused by a problem downloading this file. The file is used during the build to check Python files for corresponding function compilation. An identical file from a similar Buildroot version provides the same function. Copy such a file from another Buildroot system into the directory and the build succeeds.

[pycompile.py](https://forlinx-book.yuque.com/attachments/yuque/0/2025/py/43555823/1751282762871-4efdb7e7-49fc-41e5-80ba-f4972d645d07.py)
