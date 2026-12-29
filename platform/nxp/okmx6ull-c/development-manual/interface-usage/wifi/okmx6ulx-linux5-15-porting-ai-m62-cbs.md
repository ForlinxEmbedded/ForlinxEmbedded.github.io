# OKMX6ULx Linux 5.15 Porting ai-m62-cbs

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 5.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/12/2024 | V1.0 | Initial Version |

## Overview

This document describes how to adapt the ai-m62-cbs module on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. Downloading the Source Code

After downloading the driver, extract the source code to any path under the kernel source tree.

  [ai-m62-cbs(1).zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45411062/1738809990369-31c8d87a-d351-4f47-bf0a-fa49379f8a0e.zip)

## 2. Modifying the Makefile

```text
$ vi Makefile
```

Modify the following content:

```text
ARCH := arm
CROSS_COMPILE = arm-poky-linux-gnueabi-
KERNELDIR = /home/forlinx/111/linux-4.1.15（
```

The ai-m62-cbs supports both USB and SDIO interfaces. This document uses the USB interface as an example; the modifications are as follows:

```text
CONFIG_BL_PCIE ?= n
CONFIG_BL_SDIO ?= n
CONFIG_BL_USB ?= y
CONFIG_BL_BTUSB ?= y
...
CONFIG_FW_COMBO ?=y
...
CONFIG_WIFI_BT_USB_ONE_DRV ?= y
```

During compilation you may encounter file permission or Windows line-ending issues; resolve them first with `dos2unix` and `chmod`, as follows:

```text
dos2unix * */*
chmod 777 mklink.sh
```

## 3. Compiling

```text
forlinx@ubuntu:~/111/linux-4.1.15/drivers/net/wireless/wifi6_drv$ make
```

## 4. WiFi Test

```text
insmod bl_usb_drv.ko
wpa_passphrase  <your ssid> <your password> > bf.conf
./bf.sh（
udhcpc -i wlan1

ping www.baidu.com
```

## 5. Bluetooth Test

```text
bt.sh
bluetoothctl
power on
menu advertise
manufacturer 0x1234 0x11 0x22
name ok-mx93
back
advertise on
```

Most phones support only classic Bluetooth, so an app with BLE support is required. Here NRF Connect is used; official link: [https://www.nordicsemi.com/Products/Wireless/Bluetooth-Low-Energy/Development-tools?lang=en#infotabs](https://www.nordicsemi.com/Products/Wireless/Bluetooth-Low-Energy/Development-tools?lang=en#infotabs)
In the app, you can see a Bluetooth device named `ok-mx93` (the name is modified during Bluetooth configuration). Click CONNECT to establish the connection.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/wifi/okmx6ulx-linux5-15-porting-ai-m62-cbs/1738810047215_c77542ca_c2b3_4e5c_97ff_56e458b792ea.png)
