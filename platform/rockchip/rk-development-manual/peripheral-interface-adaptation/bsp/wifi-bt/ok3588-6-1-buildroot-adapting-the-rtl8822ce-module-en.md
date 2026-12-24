# OK3588 6.1 Buildroot Adapting the RTL8822CE Module

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/10/2026 | V1.0 | Initial release |

## Overview

Add support for the 8822ce WiFi/Bluetooth module in the OK3588 6.1 SDK.

# Driver Structure
+ **WiFi over PCIe**: driven by the mainline kernel rtw88 stack, module `rtw_8822ce.ko`.
+ **Bluetooth over USB**: driven by the Rockchip vendor driver `rtk_btusb.ko`
(source: `external/rkwifibt/drivers/bluetooth_usb_driver`).

# Modifications
## Kernel Modifications
`Modified file: kernel-6.1/arch/arm64/configs/OK3588-C-linux_defconfig`

The corresponding drivers are integrated in the kernel source by default; you only need to modify OK3588-C-linux_defconfig to enable compilation of the Realtek rtw88 WLAN driver (as a module):

```plain
CONFIG_WLAN_VENDOR_REALTEK=y
CONFIG_RTW88=y
CONFIG_RTW88_CORE=m
CONFIG_RTW88_PCI=m
CONFIG_RTW88_8822C=m
CONFIG_RTW88_8822CE=m
```

Comment out the two generic Bluetooth drivers to prevent them from binding to the device first, and use the vendor `rtk_btusb` instead:

```plain
#CONFIG_BT_HCIBTUSB=y
#CONFIG_BT_HCIUART=y
```

## Bluetooth Module Build Script
`Modified file: device/rockchip/common/scripts/post-wifibt.sh`

Add compilation of the Bluetooth driver using the SDK's default driver, and copy the built module into the file system image.

## Firmware
Copy the firmware from the attachment to buildroot/board/rockchip/rk3588/fs-overlay/usr/lib/firmware/rtw88.

## Bluetooth Auto-Start Service Configuration
In /buildroot/board/rockchip/rk3588/fs-overlay/etc/init.d/S98Bluez_init, add two lines: export the DBus session bus address and start `obexd` in the background (Bluetooth OBEX file transfer service). The original Bluetooth script only checks the AW-XM458 module supported by default by Forlinx, so file transfer service configuration for other modules will not work properly.

```shell
export DBUS_SESSION_BUS_ADDRESS=unix:path=/var/run/dbus/system_bus_socket
/usr/bin/obexd -a -r /tmp &
```

### [8822ce_wifi_bt.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/43555823/1791444908213-9dba0def-615b-4fe6-8fbe-d088fa2127e6.patch)
[rtw8822c_fw.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/43555823/1791444950869-93869133-d6f3-46f7-8c84-a241ae7f0a11.rar)

[rtw8822c_wow_fw.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/43555823/1791444957056-8ac2a43a-0c51-4926-a228-a97e13e4b1cd.rar)
