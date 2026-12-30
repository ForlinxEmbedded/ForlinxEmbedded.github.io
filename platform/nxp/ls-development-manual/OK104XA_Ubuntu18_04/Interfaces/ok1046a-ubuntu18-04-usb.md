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

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721974679480-6cec35dc-5e0d-4d94-9ec9-ab887b263206.png)

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721974697087-97cc3503-bfa5-4bea-b9b2-170ce7705c86.png)![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721974716068-f2f28e6b-f4aa-4f74-bc7d-7e86a7121927.png)

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721974736255-beaa8175-b66a-4edd-9a53-6e8f706022f0.png)

Save and exit. The generated configuration file is **build/linux/linux/arm64/output/*/.config**; overwrite `packages/linux/linux/arch/arm64/configs/ls1046_defconfig` with the modified file.

## 1.2 Modifying the Device Tree

Path: `OK10xx-linux-fs/flexbuild/packages/linux/linux/arch/arm64/boot/dts/freescale/fsl-ls1046a.dtsi`

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721974790014-4794f62c-9ee2-4b2c-92a3-a78ed87f327d.png)

After the modification, perform a full build, flash the generated image, and verify.

```text

root@localhost:~# cat /sys/kernel/debug/*.usb/mode
host
device
host

```
