# OK3588 5.10.66 Android 12 Adding TX Power Limit Firmware for the XM458 Wi-Fi Module

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/03/2025 | V1.0 | Initial release |

## Overview

This guide resolves the issue where the transmit frequency and sensitivity of the XM458 module do not meet the parameters stated in its datasheet.

## Applicable Scope

This guide uses Android 12.0 as an example. Other systems follow the same principle and can use this as a reference.

## Introduction

RF Power (radio frequency power) refers to the power level of the electromagnetic waves used in RF signal transmission. It indicates the transmit power or receive power when a wireless device sends or receives signals. When adjusting the RF Power level, relevant laws and regulations must be observed and settings must be made reasonably according to the specific device and network requirements. Excessively high RF Power may cause interference or violate regulations, while excessively low RF Power may limit signal coverage or prevent normal data transmission. Therefore, RF Power adjustment for wireless networks requires reasonable planning and configuration.

## 1. Building the XM458 Txpwrlimit Firmware

System: Android 12.0 (other systems follow the same principle)

Module: AW-XM458

Driver version: PCIE-Wi-Fi-UART-BT-88W9098-mxm6x17423.p6

Firmware version: pcieuart9098_combo_v1.bin (PCIE-Wi-Fi-UART-BT-88W9098-mxm6x17423.p6)

### 1.1 Obtaining the Mlanutl Tool Source

The source of the mlanutl tool is generally located in the `mapp` directory of the driver provided by the manufacturer. If it is not present, clone the mlanutl tool source or the wlan_src source as follows:

```c
git clone https://github.com/nxp-imx/mwifiex/tree/9b08cf4d6418bbde260581677e186464c720583d/mxm_wifiex/wlan_src/mapp/mlanutl
```

### 1.2 Mlanutl Source Location

Copy the source directory to a self-created `mlanutl` directory under `/packages/apps/` of the Android SDK.

### 1.3 Creating Android.mk

Create `Android.mk` under the mlanutl tool to compile the tool and specify the output directory.

```c
LOCAL_PATH := $(call my-dir)

include $(CLEAR_VARS)

LOCAL_MODULE := mlanutl

LOCAL_C_INCLUDES := $(LOCAL_PATH)

LOCAL_SRC_FILES := mlanutl.c
LOCAL_CFLAGS := -Wno-unused-parameter

include $(BUILD_EXECUTABLE)
```

### 1.4 Compiling Android

After a successful build, the tool is generated at `/out/target/product/ok3588_c/system/bin/mlanutl` in the SDK. It does not need to be copied manually because it is already packaged into the system; the tool is located at `/system/bin`.

### 1.5 Obtaining the CFG Configuration File for the Exact Wi-Fi Module from the Manufacturer

See the attached `2458_txpwrlimit_cfg_9098.conf`.

Different power values can also be set for different regions.

![Wi-Fi txpwrlimit power configuration table](https://typroa-xua.oss-cn-beijing.aliyuncs.com/20240820163211.png)

Here, 11b, 11g, 11n, and 11ax refer to different Wi-Fi protocols and standards; 11 Mbps, 54 Mbps, HT20 MCS7, and so on are modulation groups, which are classification groups used in wireless communication to describe different modulation schemes and data rates. Modulation groups organize different modulation schemes and data rates together for configuration and management in wireless communication systems.

![Wi-Fi modulation and data rate table](https://typroa-xua.oss-cn-beijing.aliyuncs.com/20240820113726.png)

- 11b (11 Mbps) has index 0 and RF power 18.
- 11g (54 Mbps) has index 3 and RF power 17.
- 11n (HT20 MCS7) has index 6 and RF power 16.
- 11n (HT40 MCS7) has index 9 and RF power 16.
- 11ax (HE20 MCS11) has index 29 and RF power 14.
- 11ax (HE40 MCS11) has index 30 and RF power 14.

Modify according to the attached `NXP txpwrlimit configuration guide_210708`.

For the relationship between wireless standards and modulation schemes, see [the Wi-Fi rate reference table (CSDN blog)](https://blog.csdn.net/wgl307293845/article/details/130640502).

### 1.6 Building the Txpwrlimit Firmware from the txpwrlimit.cfg File

Enter the development board and use the mlanutl tool added to the system to generate the corresponding firmware for the STA node.

```shell
 ./mlanutl wlan0 hostcmd 2458_txpwrlimit_cfg_9098.conf generate_raw txpwrlimit.bin
```

See [AN13009.pdf (nxp.com.cn)](https://www.nxp.com.cn/docs/en/application-note/AN13009.pdf): Wi-Fi Tx Power Management in Linux.

## 2. Verifying the Txpwrlimit Firmware on Android 12.0

### 2.1 Entering Adb for Testing

```shell
adb root
adb remount
adb shell
```

### 2.2 Unloading the Originally Auto-Loaded Wi-Fi Driver

```shell
ok3588_c:/ # lsmod
Module                  Size  Used by
moal                  659456  0 
mlan                  499712  1 moal
ok3588_c:/ # rmmod moal
ok3588_c:/ # rmmod mlan
ok3588_c:/ # lsmod
Module                  Size  Used by
ok3588_c:/ #
```

### 2.3 Loading the Wi-Fi Driver Module and Txpwrlimit Firmware

```shell
ok3588_c:/ # insmod /vendor/lib/modules/mlan.ko
ok3588_c:/ # insmod /vendor/lib/modules/moal.ko drv_mode=1 sta_name=wlan cal_data_cfg=none ps_mode=2 auto_ds=2 cfg80211_wext=0xf txpwrlimit_cfg=txpwrlimit.bin  fw_name=pcieuart9098_combo_v1.bin
ok3588_c:/ # dmesg | grep txpwrlimit.bin    //The following output shows that the txpwrlimit firmware was loaded
[   72.902932] Download txpwrlimit_cfg=txpwrlimit.bin
[   72.963172] Download txpwrlimit_cfg=txpwrlimit.bin
```

### 2.4 Viewing the Txpwrlimit Firmware Contents

```shell
ok3588_c:/ # mlanutl wlan0 get_txpwrlimit 0                                                                                      
------------------------------------------------------------------------------------
Get txpwrlimit: sub_band=0x0 len=1132
StartFreq: 2407
ChanWidth: 20
ChanNum:   1
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
StartFreq: 2407
ChanWidth: 20
ChanNum:   2
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
StartFreq: 2407
ChanWidth: 20
ChanNum:   3
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
StartFreq: 2407
ChanWidth: 20
ChanNum:   4
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
StartFreq: 2407
ChanWidth: 20
ChanNum:   5
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
StartFreq: 2407
ChanWidth: 20
ChanNum:   6
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
StartFreq: 2407
ChanWidth: 20
ChanNum:   7
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
StartFreq: 2407
ChanWidth: 20
ChanNum:   8
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
StartFreq: 2407
ChanWidth: 20
ChanNum:   9
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
StartFreq: 2407
ChanWidth: 20
ChanNum:   10
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
StartFreq: 2407
ChanWidth: 20
ChanNum:   11
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
StartFreq: 2407
ChanWidth: 20
ChanNum:   12
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
StartFreq: 2407
ChanWidth: 20
ChanNum:   13
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
StartFreq: 2414
ChanWidth: 20
ChanNum:   14
Pwr:0,18,1,17,2,17,3,17,4,16,5,16,6,16,7,16,8,16,9,16,10,16,11,16,12,16,13,16,14,16,15,16,16,0,17,0,18,0,19,0,20,0,21,0,22,0,23,0,24,0,25,0,26,0,27,0,28,14,29,14,30,14,31,0,32,14,33,14,34,14,35,0
```

## 3. Adding Firmware Loading to the Android 12.0 SDK

### 3.1 Compiling the Firmware into the File System

```c
--- a/device/rockchip/rk3588/ok3588_c/BoardConfig.mk
+++ b/device/rockchip/rk3588/ok3588_c/BoardConfig.mk
@@ -42,4 +42,5 @@ BOARD_HS_ETHERNET := true
 # NXP 9098 8997 Wifi and Bluetooth Combo Firmware
 PRODUCT_COPY_FILES += \
 vendor/nxp/imx-firmware/nxp/FwImage_9098/pcieuart9098_combo_v1.bin:vendor/etc/firmware/pcieuart9098_combo_v1.bin \
-vendor/nxp/imx-firmware/nxp/FwImage_8997/pcieuart8997_combo_v4.bin:vendor/etc/firmware/pcieuart8997_combo_v4.bin
+vendor/nxp/imx-firmware/nxp/FwImage_8997/pcieuart8997_combo_v4.bin:vendor/etc/firmware/pcieuart8997_combo_v4.bin \
+vendor/nxp/imx-firmware/nxp/FwImage_9098/txpwrlimit.bin:vendor/etc/firmware/txpwrlimit.bin
```

Place the txpwrlimit firmware in the same location as the initialization firmware: `vendor/nxp/imx-firmware/nxp/FwImage_9098/`. After compilation it is copied to the system's `vendor/etc/firmware` directory.

### 3.2 Changing the Module Auto-Load Parameters

```c
--- a/frameworks/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
+++ b/frameworks/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
@@ -125,14 +125,14 @@ typedef struct _wifi_ko_file_name
        char wifi_name[64];
        char wifi_driver_name[64];
        char wifi_module_path[128];
-       char wifi_module_arg[128];
+       char wifi_module_arg[192];
 
 }wifi_ko_file_name;
 
 #define UNKKOWN_DRIVER_MODULE_ARG ""
 #define SSV6051_DRIVER_MODULE_ARG "stacfgpath=/vendor/etc/firmware/ssv6051-wifi.cfg"
 #define MVL88W8977_DRIVER_MODULE_ARG "drv_mode=1 fw_name=mrvl/sd8977_wlan_v2.bin cal_data_cfg=none cfg80211_wext=0xf"
-#define NXP_DRIVER_MODULE_ARG "sta_name=wlan uap_name=wlan wfd_name=p2p max_vir_bss=1 cfg80211_wext=0xf cal_data_cfg=none fw_name=pcieuart9098_combo_v1.bin"
+#define NXP_DRIVER_MODULE_ARG "sta_name=wlan uap_name=wlan wfd_name=p2p max_vir_bss=1 cfg80211_wext=0xf txpwrlimit_cfg=txpwrlimit.bin cal_data_cfg=none fw_name=pcieuart9098_combo_v1.bin"
 #define NXP_DRIVER_MODULE8997_ARG "sta_name=wlan uap_name=wlan wfd_name=p2p max_vir_bss=1 cfg80211_wext=0xf cal_data_cfg=none fw_name=pcieuart8997_combo_v4.bin"
 
 wifi_ko_file_name module_list[] =
diff --git a/vendor/nxp/imx-firmware/nxp/FwImage_9098/txpwrlimit.bin b/vendor/nxp/imx-firmware/nxp/FwImage_9098/txpwrlimit.bin
new file mode 100644
index 0000000000..e73ef69a49
```

### 3.3 Verifying Whether Firmware Loading Takes Effect

```shell
ok3588_c:/ # dmesg | grep txpwrlimit.bin    //The following output shows that the txpwrlimit firmware was loaded
[   72.902932] Download txpwrlimit_cfg=txpwrlimit.bin
[   72.963172] Download txpwrlimit_cfg=txpwrlimit.bin
```

## 4. Testing Whether the Power Is Set Successfully

Transmit power and RF sensitivity are generally measured by wired conduction in a laboratory.

## 5. Fixed-Frequency Testing (Test Method)

Fixed-frequency testing is a method that forces the transmission of signals at a configured operating frequency, bandwidth, and channel from user space.

Because the XM458 is an integrated plug-in module with the antenna connected to it, the RF power loss cannot be measured when the antenna is routed to the carrier board. However, when the customer designs an antenna connector on the carrier board or selects a transmission line and antenna, it is a more convenient way to verify the loss on the carrier board.

Fixed-frequency testing is non-signaling and can force transmission, while signaling has uncertainty; it is simpler and more accurate for testing hardware loss.

Obtain detailed documentation for the specific model.

1. Load the firmware for the corresponding fixed frequency into the driver module.
2. Use the labtool tool to send commands for testing.

See the attached `2458_txpwrlimit_cfg_9098.conf` and [AW-CM358_labtool Command User Guide_v02_20211104.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2025/pdf/34340616/1743065973571-6c8dbafa-565d-40ef-b24f-44fde865540b.pdf).
