# OK3576 6.1.84 Adapting the XR21V1414 USB-to-Serial Module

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
| 2026/07/01 | V1.0 | Initial release |

## Overview

This document describes how to adapt the XR21V1414 driver on Linux 6.1.84 to support USB-to-serial functionality. The method is similar for other platforms or systems and can be used as a reference.

## Note
The OK3576 6.1.84 Buildroot system, Ubuntu system, and 6.1.118 Ubuntu system do not include XR21V1414 support in the kernel by default.

and the 6.1.118 Ubuntu system do not include XR21V1414 support in the kernel by default.

## 1. Add the Configuration
Add the driver option to `SDK/kernel/arch/arm64/configs/OK3576-C-ubuntu_defconfig`.

```shell
CONFIG_USB_SERIAL=y
CONFIG_USB_SERIAL_GENERIC=y
CONFIG_USB_SERIAL_CP210X=y
CONFIG_USB_SERIAL_FTDI_SIO=y
CONFIG_USB_SERIAL_KEYSPAN=y
CONFIG_USB_SERIAL_PL2303=y
CONFIG_USB_SERIAL_OTI6858=y
CONFIG_USB_SERIAL_QUALCOMM=y
CONFIG_USB_SERIAL_SIERRAWIRELESS=y
CONFIG_USB_SERIAL_OPTION=y
+CONFIG_USB_SERIAL_XR=y
CONFIG_USB_GADGET=y
CONFIG_USB_GADGET_DEBUG_FILES=y
CONFIG_USB_GADGET_VBUS_DRAW=500
```


## 2. Build and Flash
Rebuild the kernel and flash it to the development board.

## 3. Testing
After boot, run the following command to check whether the configuration took effect; `=y` indicates success.

```shell
root@OK3576-C-buildroot:~# zcat /proc/config.gz | grep XR
# CONFIG_AF_RXRPC is not set
# CONFIG_GPIO_XRA1403 is not set
# CONFIG_HID_PXRC is not set
CONFIG_USB_SERIAL_XR=y
# CONFIG_LEDS_MLXREG is not set
# CONFIG_ADXRS290 is not set
# CONFIG_ADXRS450 is not set
```

Then check whether a new node is created under `/dev/` on the development board to confirm successful adaptation.
