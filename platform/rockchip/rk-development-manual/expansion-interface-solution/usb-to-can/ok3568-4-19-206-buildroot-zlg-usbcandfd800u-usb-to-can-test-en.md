# OK3568 4.19.206 Buildroot ZLG USBCANFD800U (USB-to-CAN) Test

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2024/08/21 | V1.0 | Initial release |

## Overview

This document describes the driver configuration steps for the ZLG USBCANFD800U on the OK3568 4.19.206 Buildroot platform.

Target system: Linux 4.19.206 + Buildroot

Driver installation instructions: [linux_socketcan installation guide (zlg.cn)](https://manual.zlg.cn)

## 1. Building the USBCANFD800U Driver
Driver [download link](https://manual.zlg.cn/server/index.php?s=/api/attachment/visitFile/sign/fa044c55d852fe6e8a6841b57d5849ee)

### 1. Download the driver from the link above into the corresponding development environment, as shown below.
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/usb-to-can/ok3568-4-19-206-buildroot-zlg-usbcandfd800u-usb-to-can-test-en/d22_img001.png)

### 2. Modify the Makefile Configuration
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/usb-to-can/ok3568-4-19-206-buildroot-zlg-usbcandfd800u-usb-to-can-test-en/d22_img002.png)
Change `KDIR` to the KERNEL path of the OK3568 SDK source in your current environment.

### 3. Build
After modifying the Makefile, run `make ARCH=arm64` directly.

This generates the `usbcanfd800u.ko` file.
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/usb-to-can/ok3568-4-19-206-buildroot-zlg-usbcandfd800u-usb-to-can-test-en/d22_img003.png)

## 2. Loading and Using the USBCANFD800U Driver
Copy `usbcanfd800u.ko` to the board and run `insmod`; the extended CAN nodes appear.
(The board used here is not a standard development board: it already has three nodes CAN0 to CAN2, so loading the driver generates CAN3 to CAN10.)
Before loading the driver:
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/usb-to-can/ok3568-4-19-206-buildroot-zlg-usbcandfd800u-usb-to-can-test-en/d22_img004.png)

After loading the driver:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/usb-to-can/ok3568-4-19-206-buildroot-zlg-usbcandfd800u-usb-to-can-test-en/d22_img005.png)

Configure and send/receive data on the generated nodes using SocketCAN.

### CAN & CANFD Initialization
```c
# Standard CAN initialization
ip link set can0 type can bitrate 500000
# CAN FD initialization
ip link set can0 up type can bitrate 1000000 sample-point 0.75 dbitrate 5000000 dsample-point 0.8 fd on
```

### Difference Between `cansend` Frame Formats for CAN and CANFD
`cansend # <data>` sends a standard CAN frame.
`cansend ## <dlc> <data>` sends a CANFD frame.

### CAN Frame Send/Receive Test
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/usb-to-can/ok3568-4-19-206-buildroot-zlg-usbcandfd800u-usb-to-can-test-en/d22_img006.png)

### CANFD Frame Send/Receive Test
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/usb-to-can/ok3568-4-19-206-buildroot-zlg-usbcandfd800u-usb-to-can-test-en/d22_img007.png)
