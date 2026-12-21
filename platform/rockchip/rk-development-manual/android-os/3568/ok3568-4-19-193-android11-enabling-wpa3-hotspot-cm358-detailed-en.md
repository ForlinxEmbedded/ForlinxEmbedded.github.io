# OK3568 4.19.193 Android 11 Enabling WPA3 Hotspots on the Haihua CM358

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/10/2024 | V1.0 | Initial release |

## Overview

This guide describes how to enable WPA3 hotspots on the Haihua CM358.

Solution: to support a WPA3-encrypted hotspot, the `host_mlme=1` parameter must be added when running `insmod`, so it is integrated in the framework.

```diff
Under the framework directory:
diff --git a/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp b/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
index 69f3ed3e2..5852d789a 100755
--- a/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
+++ b/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
@@ -140,7 +140,7 @@ typedef struct _wifi_ko_file_name
 #define UNKKOWN_DRIVER_MODULE_ARG ""
 #define SSV6051_DRIVER_MODULE_ARG "stacfgpath=/vendor/etc/firmware/ssv6051-wifi.cfg"
 #define MVL88W8977_DRIVER_MODULE_ARG "drv_mode=1 fw_name=mrvl/sd8977_wlan_v2.bin cal_data_cfg=none cfg80211_wext=0xf"
-#define CM358_DRIVER_MODULE_ARG "mod_para=nxp/wifi_mod_para_sd8987.conf drvdbg=0x7"
+#define CM358_DRIVER_MODULE_ARG "mod_para=nxp/wifi_mod_para_sd8987.conf drvdbg=0x7 host_mlme=1"

 wifi_ko_file_name module_list[] =
 {ed
```
