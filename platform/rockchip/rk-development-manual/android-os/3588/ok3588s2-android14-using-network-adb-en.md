# OK3588S2 Android 14 Using Network Adb

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/11/2026 | V1.0 | Initial release |

## Overview

OK3588S2 Android 14 supports not only USB adb but also network adb, which can be further divided into wired network adb and wireless network adb.

## Wireless Network Adb

1. First, enable Wi-Fi and connect.
2. Enter the developer options on the development board.
3. Enable wireless debugging.

![Enabling wireless debugging](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588s2-android14-using-network-adb-en/1794193689571_8544e120_740d_472f_947a_dcfb5a7f49dc.png)

## Wired Network Adb

**Make `adbd` listen on port 5555 at boot.**

### Manual Execution

For manual execution, you still need to start with USB adb or the debug serial port.

#### Effective Only in the Current Session

![Setting effective only in the current session](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588s2-android14-using-network-adb-en/1794194626883_7cb48b72_c51e_4dcd_bd66_0d32b9d321f9.png)

#### Persistent Effect

Write the `persist` property to `/data/property`. After a reboot, `adbd` listens on port 5555 at boot, so you can connect directly over Ethernet without plugging in USB again.

![Writing the persist property](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588s2-android14-using-network-adb-en/1794194149801_229aa973_5e0e_4e4c_9f77_0e11ff34487d.png)

![Persist property takes effect after reboot](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588s2-android14-using-network-adb-en/1794194857693_8828b80d_394a_43cc_8f57_602af83c98f6.png)

### Adding to the Default Configuration

Add to `device/rockchip/rk3588/ok3588s2_c/ok3588s2_c.mk`.

Add the highlighted line to the existing `PRODUCT_SYSTEM_DEFAULT_PROPERTIES` configuration.

```shell
PRODUCT_SYSTEM_DEFAULT_PROPERTIES += sys.usb.controller=fc000000.usb

PRODUCT_SYSTEM_DEFAULT_PROPERTIES += \
    persist.adb.tcp.port=5555 \
    persist.sys.statusbar.enable=true \
    persist.sys.navigationbar.enable=true \
    sys.mouse.presentation=1
```
