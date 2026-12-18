# OK3568 4.19.193 Android 11 Adapting rtl8821cu (USB Wi-Fi)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/08/2025 | V1.0 | Initial release |

## Overview

This guide describes how to adapt rtl8821cu in the system.

Related materials:

- [Rockchip_Developer_Guide_Linux_WIFI_BT_CN.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2024/pdf/45447432/1728478822307-1862b693-7d3b-49cb-9b2f-614f6ccdd494.pdf)
- [Rockchip_Introduction_REALTEK_WIFI_Driver_Porting_CN&EN.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2024/pdf/45447432/1728478971358-f3e1a897-9103-4401-b873-605029bde918.pdf)

### 1. Presetting rtl8821CU

Driver link: [https://pan.baidu.com/s/1OMCtHDqbrmlFnPx9dfQI4w?pwd=937i](https://pan.baidu.com/s/1OMCtHDqbrmlFnPx9dfQI4w?pwd=937i), extraction code: `937i`

Obtain the driver from Realtek support; I have renamed it and put it in the link. Place the driver in the following source path: `soc/kernel/drivers/net/wireless/rockchip_wlan/`.

After flashing the kernel, use `lsusb` to check the ID.

```shell
console:/ # lsusb
Bus 005 Device 001: ID 1d6b:0002
Bus 003 Device 001: ID 1d6b:0001
Bus 001 Device 001: ID 1d6b:0002
Bus 006 Device 001: ID 1d6b:0003
Bus 001 Device 002: ID 1a40:0101
Bus 004 Device 001: ID 1d6b:0001
Bus 002 Device 001: ID 1d6b:0002
//rtl8821cu
Bus 001 Device 003: ID 0bda:c820
```

After flashing the kernel, use `lsusb` to check the ID.

```diff
diff --git a/drivers/net/wireless/rockchip_wlan/Kconfig b/drivers/net/wireless/rockchip_wlan/Kconfig
index dc162f280..68679f39d 100644
--- a/drivers/net/wireless/rockchip_wlan/Kconfig
+++ b/drivers/net/wireless/rockchip_wlan/Kconfig
@@ -47,6 +47,7 @@ source "drivers/net/wireless/rockchip_wlan/rtl8189fs/Kconfig"
 source "drivers/net/wireless/rockchip_wlan/rtl8821cs/Kconfig"
+source "drivers/net/wireless/rockchip_wlan/rtl8821cu/Kconfig"
 source "drivers/net/wireless/rockchip_wlan/rtl8822bs/Kconfig"
 endif
​
diff --git a/drivers/net/wireless/rockchip_wlan/Makefile b/drivers/net/wireless/rockchip_wlan/Makefile
index 985867a6c..f029db860 100644
--- a/drivers/net/wireless/rockchip_wlan/Makefile
+++ b/drivers/net/wireless/rockchip_wlan/Makefile
@@ -6,6 +6,7 @@ obj-$(CONFIG_RTL8189FS) += rtl8189fs/
 obj-$(CONFIG_RTL8821CS) += rtl8821cs/
+obj-$(CONFIG_RTL8821CU) += rtl8821cu/
 obj-$(CONFIG_RTL8822BS) += rtl8822bs/
 obj-$(CONFIG_MVL88W8977)       += mvl88w8977/
 obj-$(CONFIG_MVL88W8987)       += cm358/
```

## 2. Modifying Kconfig and Makefile

Source paths:

- `kernel/drivers/net/wireless/rockchip_wlan/Kconfig`
- `kernel/drivers/net/wireless/rockchip_wlan/Makefile`

```diff

diff --git a/arch/arm64/configs/OK3568-C-android_defconfig b/arch/arm64/configs/OK3568-C-android_defconfig
index e3f058dca..6d4068fed 100644
--- a/arch/arm64/configs/OK3568-C-android_defconfig
+++ b/arch/arm64/configs/OK3568-C-android_defconfig
@@ -422,10 +422,14 @@ CONFIG_USB_SIERRA_NET=y
 CONFIG_WL_ROCKCHIP=y
 CONFIG_WIFI_BUILD_MODULE=y
 CONFIG_MVL88W8987=m
+CONFIG_RTW_WIFI_HAL=y
 # CONFIG_MXMWIFIEX is not set
 # CONFIG_AP6XXX is not set
 # CONFIG_RTL8723CS is not set
-CONFIG_RTL8821CS=m
+CONFIG_BT_RTKBTUSB=y
+# CONFIG_RTL8821CS=m
+CONFIG_RTL8821CU=m
+
 # CONFIG_RTL8822BS is not set
 CONFIG_LTE=y
 CONFIG_LTE_RM310=y
```

Source path: `kernel/arch/arm64/configs/OK3568-C-android_defconfig`

```shell
CONFIG_PLATFORM_I386_PC = n
CONFIG_PLATFORM_ARM_RK3188 = y
CONFIG_RTW_ANDROID = 11
...
ifeq ($(CONFIG_PLATFORM_ARM_RK3188), y)
EXTRA_CFLAGS += -DCONFIG_LITTLE_ENDIAN -DCONFIG_PLATFORM_ANDROID -DCONFIG_PLATFORM_ROCKCHIPS
# default setting for Android 4.1, 4.2, 4.3, 4.4
EXTRA_CFLAGS += -DCONFIG_IOCTL_CFG80211 -DRTW_USE_CFG80211_STA_EVENT
EXTRA_CFLAGS += -DCONFIG_CONCURRENT_MODE
EXTRA_CFLAGS += -DCONFIG_RESUME_IN_WORKQUEUE
# default setting for Power control
​
#######################Comment out DRTW_ENABLE_WIFI_CONTROL_FUNC
#EXTRA_CFLAGS += -DRTW_ENABLE_WIFI_CONTROL_FUNC
ifeq ($(CONFIG_SDIO_HCI), y)
EXTRA_CFLAGS += -DRTW_SUPPORT_PLATFORM_SHUTDOWN
endif
# default setting for Special function
ARCH := arm
CROSS_COMPILE := /home/android_sdk/Rockchip/Rk3188/prebuilts/gcc/linux-x86/arm/arm-eabi-4.6/bin/arm-eabi-
KSRC := /home/android_sdk/Rockchip/Rk3188/kernel
​
########################Change the module name to 8821cu
MODULE_NAME := 8821cu
endif
...
```

Source path: `kernel/drivers/net/wireless/rockchip_wlan/rtl8821cu/Makefile`

Modify the following items:

```diff
diff --git a/opt/net/wifi/libwifi_hal/rk_wifi_ctrl.cpp b/opt/net/wifi/libwifi_hal/rk_wifi_ctrl.cpp
index 8e2dc3a3d..e83230197 100755
--- a/opt/net/wifi/libwifi_hal/rk_wifi_ctrl.cpp
+++ b/opt/net/wifi/libwifi_hal/rk_wifi_ctrl.cpp
@@ -61,6 +61,7 @@ static wifi_device supported_wifi_devices[] = {
        {"RTL8192DU",   "0bda:8194"},
        {"RTL8812AU",   "0bda:8812"},
        {"RTL8821CS",   "024c:c821"},
+       {"RTL8821CU",   "0bda:c820"},
         {"RTL8822CU",   "0bda:c82c"},
        {"RTL8822CS",   "024c:c822"},
        {"SSV6051",     "3030:3030"},
@@ -72,7 +74,6 @@ static wifi_device supported_wifi_devices[] = {
       	{"AP6255",      "02d0:a9bf"},
       	{"RTL8822BE",	"10ec:b822"},
       	{"MVL88W8977",	"02df:9145"},
-      	{"CM358",	"02df:9149"},
       	{"SPRDWL",	"0000:0000"},
       };
diff --git a/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp b/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
index 69f3ed3e2..0daa92d44 100755
--- a/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
+++ b/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
@@ -47,6 +47,7 @@ extern "C" int delete_module(const char *, unsigned int);
 #define RTL8812AU_DRIVER_MODULE_PATH    WIFI_MODULE_PATH"8812au.ko"
 #define RTL8822BE_DRIVER_MODULE_PATH    WIFI_MODULE_PATH"8822be.ko"
 #define RTL8821CS_DRIVER_MODULE_PATH     WIFI_MODULE_PATH"8821cs.ko"
+#define RTL8821CU_DRIVER_MODULE_PATH     WIFI_MODULE_PATH"8821cu.ko"
 #define RTL8822CU_DRIVER_MODULE_PATH     WIFI_MODULE_PATH"8822cu.ko"
 #define RTL8822CS_DRIVER_MODULE_PATH     WIFI_MODULE_PATH"8822cs.ko"
 #define SSV6051_DRIVER_MODULE_PATH      WIFI_MODULE_PATH"ssv6051.ko"
@@ -76,6 +77,7 @@ extern "C" int delete_module(const char *, unsigned int);
 #define RTL8812AU_DRIVER_MODULE_NAME    "8812au"
 #define RTL8822BE_DRIVER_MODULE_NAME    "8822be"
 #define RTL8821CS_DRIVER_MODULE_NAME    "8821cs"
+#define RTL8821CU_DRIVER_MODULE_NAME    "8821cu"
 #define RTL8822CU_DRIVER_MODULE_NAME     "8822cu"
 #define RTL8822CS_DRIVER_MODULE_NAME     "8822cs"
 #define SSV6051_DRIVER_MODULE_NAME      "ssv6051"
@@ -158,6 +160,7 @@ wifi_ko_file_name module_list[] =
        {"RTL8189FS", RTL8189FS_DRIVER_MODULE_NAME, RTL8189FS_DRIVER_MODULE_PATH, UNKKOWN_DRIVER_MODULE_ARG},
        {"RTL8822BE", RTL8822BE_DRIVER_MODULE_NAME, RTL8822BE_DRIVER_MODULE_PATH, UNKKOWN_DRIVER_MODULE_ARG},
        {"RTL8821CS", RTL8821CS_DRIVER_MODULE_NAME, RTL8821CS_DRIVER_MODULE_PATH, UNKKOWN_DRIVER_MODULE_ARG},
+       {"RTL8821CU", RTL8821CU_DRIVER_MODULE_NAME, RTL8821CU_DRIVER_MODULE_PATH, UNKKOWN_DRIVER_MODULE_ARG},
        {"RTL8822CU", RTL8822CU_DRIVER_MODULE_NAME, RTL8822CU_DRIVER_MODULE_PATH, UNKKOWN_DRIVER_MODULE_ARG},
         {"RTL8822CS", RTL8822CS_DRIVER_MODULE_NAME, RTL8822CS_DRIVER_MODULE_PATH, UNKKOWN_DRIVER_MODULE_ARG},
        {"SSV6051",     SSV6051_DRIVER_MODULE_NAME,   SSV6051_DRIVER_MODULE_PATH, SSV6051_DRIVER_MODULE_ARG},
```

## 3. Modifying the Driver Entry Function

Driver modification reference: [Rockchip_Introduction_REALTEK_WIFI_Driver_Porting_CN&EN.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2024/pdf/45447432/1728478971358-f3e1a897-9103-4401-b873-605029bde918.pdf)

See section 2.3 of the manual.

## 4. Framework Integration

If adapting on a Forlinx development board, you need to request the CM358 driver loading, because the RK HAL prioritizes loading SDIO Wi-Fi by default.
