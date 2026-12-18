# OK3588 6.1 Buildroot Adapting the RTL8822CE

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

Adding support for the RTL8822CE Wi-Fi and Bluetooth module to the OK3588 6.1 SDK.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/10/2026 | V1.0 | Initial release |

## Driver Architecture

- **Wi-Fi over PCIe**: driven by the kernel mainline `rtw88` stack, module `rtw_8822ce.ko`.
- **Bluetooth over USB**: driven by the Rockchip vendor driver `rtk_btusb.ko` (source at `external/rkwifibt/drivers/bluetooth_usb_driver`).
- **Firmware**: Wi-Fi firmware in `/lib/firmware/rtw88/`, Bluetooth firmware in `/lib/firmware/rtlbt/` (and `/lib/firmware/`).

### Kernel Configuration `kernel-6.1/arch/arm64/configs/OK3588-C-linux_defconfig`

Add the Realtek `rtw88` WLAN driver (compiled as modules):

```text
CONFIG_WLAN_VENDOR_REALTEK=y
CONFIG_RTW88=y
CONFIG_RTW88_CORE=m
CONFIG_RTW88_PCI=m
CONFIG_RTW88_8822C=m
CONFIG_RTW88_8822CE=m
```

Comment out the two generic Bluetooth drivers to prevent them from binding the device first, and use the vendor `rtk_btusb` instead:

```text
#CONFIG_BT_HCIBTUSB=y
#CONFIG_BT_HCIUART=y
```

### `device/rockchip/common/scripts/post-wifibt.sh`

- Run **`make clean`** in the `bluetooth_usb_driver` directory before building. The reason is that residual `rtk_btusb.o/.ko` from the previous kernel build is reused, causing `insmod` to report **"Invalid module format"** (the vermagic string still looks correct, making it hard to diagnose).
- **Installed artifacts** (Realtek branch):
    - `rtk_btusb.ko` → `$TARGET_DIR/lib/modules/`
    - `firmware/realtek/RTL8822CE/*` → `$TARGET_DIR/lib/firmware/rtlbt/` **and** `$TARGET_DIR/lib/firmware/` (`rtk_btusb` searches both directories for Bluetooth firmware)

### `buildroot/board/rockchip/common/post-build.sh`

Copy `rtw8822c_fw.bin` and `rtw8822c_wow_fw.bin` from the kernel tree `kernel/firmware/rtw88` into `$TARGET_DIR/lib/firmware/rtw88/`. The `rtw_8822ce` driver loads from this path during probing.

### Firmware (fs-overlay, packed into the image along with rootfs)

- `buildroot/board/rockchip/rk3588/fs-overlay/usr/lib/firmware/rtw88/rtw8822c_fw.bin`
- `buildroot/board/rockchip/rk3588/fs-overlay/usr/lib/firmware/rtw88/rtw8822c_wow_fw.bin`

### `buildroot/board/rockchip/rk3588/fs-overlay/etc/init.d/S98Bluez_init`

Add two lines: export the DBus session bus address and start `obexd` (Bluetooth OBEX file transfer service) in the background:

```shell
export DBUS_SESSION_BUS_ADDRESS=unix:path=/var/run/dbus/system_bus_socket
/usr/bin/obexd -a -r /tmp &
```

### [8822ce_wifi_bt.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/43555823/1791444908213-9dba0def-615b-4fe6-8fbe-d088fa2127e6.patch)

[rtw8822c_fw.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/43555823/1791444950869-93869133-d6f3-46f7-8c84-a241ae7f0a11.rar)

[rtw8822c_wow_fw.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/43555823/1791444957056-8ac2a43a-0c51-4926-a228-a97e13e4b1cd.rar)
