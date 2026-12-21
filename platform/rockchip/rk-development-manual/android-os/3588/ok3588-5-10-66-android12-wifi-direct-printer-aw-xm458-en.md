# OK3588 5.10.66 Android 12 Directly Connecting a Printer via AW-XM458 Wi-Fi Direct (P2P)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 02/12/2025 | V1.0 | Initial release |

## Overview

The version verified in this article is R4.

## Requirement Background

The customer uses a custom carrier board with an OK3588 SoM and the matching AW-XM458 Wi-Fi module, and wants to directly connect a printer using P2P mode. The current version of Wi-Fi only has a `wlan` node.

## Modification Method

Modify the file: `frameworks/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp`

```diff
diff --git a/frameworks/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp b/frameworks/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
index b1d9eed3d0..ffd00036a9 100755
--- a/frameworks/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
+++ b/frameworks/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
@@ -132,7 +132,7 @@ typedef struct _wifi_ko_file_name
 #define UNKKOWN_DRIVER_MODULE_ARG ""
 #define SSV6051_DRIVER_MODULE_ARG "stacfgpath=/vendor/etc/firmware/ssv6051-wifi.cfg"
 #define MVL88W8977_DRIVER_MODULE_ARG "drv_mode=1 fw_name=mrvl/sd8977_wlan_v2.bin cal_data_cfg=none cfg80211_wext=0xf"
-#define NXP_DRIVER_MODULE_ARG "drv_mode=1 sta_name=wlan cal_data_cfg=none ps_mode=2 auto_ds=2 cfg80211_wext=0xf txpwrlimit_cfg=txpwrlimit.bin  fw_name=pcieuart9098_combo_v1.bin"
+#define NXP_DRIVER_MODULE_ARG "sta_name=wlan uap_name=wlan wfd_name=p2p max_vir_bss=1 cfg80211_wext=0xf cal_data_cfg=none  fw_name=pcieuart9098_combo_v1.bin"
 #define NXP_DRIVER_MODULE8997_ARG "sta_name=wlan uap_name=wlan wfd_name=p2p max_vir_bss=1 cfg80211_wext=0xf cal_data_cfg=none fw_name=pcieuart8997_combo_v4.bin"
 
 wifi_ko_file_name module_list[] =
```

After correcting according to the method above, rebuild the source, flash, and verify.

## Verification

After modification and flashing, a `p2p0` node appears.
![p2p0 node](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-5-10-66-android12-wifi-direct-printer-aw-xm458-en/1764640146652_ae1daff6_9187_4aa6_965e_acefe0f49846.png)

After entering the system, the Wi-Fi Direct option can be found in the Wi-Fi interface, and if there is a printer it can be found by searching.
![Wi-Fi Direct](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-5-10-66-android12-wifi-direct-printer-aw-xm458-en/1764640267556_2568c917_3f24_433c_a4a4_195fdd43a026.png)
