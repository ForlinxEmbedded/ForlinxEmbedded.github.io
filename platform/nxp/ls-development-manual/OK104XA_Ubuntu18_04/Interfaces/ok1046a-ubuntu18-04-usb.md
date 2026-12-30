# OK1046A Ubuntu 18.04 USB

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the LS1046 platform running Ubuntu 18.04. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/05/2022 | V1.0 | Initial Version |

## 1. Configuring USB as a Device

LS1046 has three USB controllers. This section describes registering USB2 as a device; other USB nodes can refer to it. The configuration steps are as follows.

Prerequisite: the source code must have been built beforehand.

## 1.1 Opening the Kernel Configuration

```text

root@ubuntu:~/work/OK10xx-linux-fs/flexbuild$ flex-builder -c linux:custom -m ls1046ardb -a arm64

```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1046a-ubuntu18-04-usb/1721974679480_6cec35dc_5e0d_4d94_9ec9_ab887b263206.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1046a-ubuntu18-04-usb/1721974697087_97cc3503_bfa5_4bea_b9b2_170ce7705c86.png)![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1046a-ubuntu18-04-usb/1721974716068_f2f28e6b_f4aa_4f74_bc7d_7e86a7121927.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1046a-ubuntu18-04-usb/1721974736255_beaa8175_b66a_4edd_9a53_6e8f706022f0.png)

Save and exit. The generated configuration file is **build/linux/linux/arm64/output/*/.config**; overwrite `packages/linux/linux/arch/arm64/configs/ls1046_defconfig` with the modified file.

## 1.2 Modifying the Device Tree

Path: `OK10xx-linux-fs/flexbuild/packages/linux/linux/arch/arm64/boot/dts/freescale/fsl-ls1046a.dtsi`

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1046a-ubuntu18-04-usb/1721974790014_4794f62c_9ee2_4b2c_92a3_a78ed87f327d.png)

After the modification, perform a full build, flash the generated image, and verify.

```text

root@localhost:~# cat /sys/kernel/debug/*.usb/mode
host
device
host

```
