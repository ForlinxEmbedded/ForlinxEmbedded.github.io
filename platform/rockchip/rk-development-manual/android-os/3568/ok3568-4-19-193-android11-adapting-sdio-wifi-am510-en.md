# OK3568 4.19.193 Android 11 Adapting SDIO Wi-Fi on the RK Platform (AM510 as an Example)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/06/2025 | V1.0 | Initial release |

## Overview

This guide describes how to configure SDIO Wi-Fi adaptation on the RK platform.

Related source code: [am510.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45447432/1749260678891-4a9773e4-498f-4500-80ae-bb995a8af2b5.zip). Here `sdiouartiw416_combo_v0.bin` is the firmware corresponding to the module, and `wlan_src` is the source code.

## 1. Wi-Fi Chip Identification Flow

1. At power-on, power on the Wi-Fi module and automatically perform an SDIO scan.
2. When Wi-Fi is turned on after the system starts, read the `uevent` files under the `sys/bus/sdio` (SDIO Wi-Fi), `sys/bus/usb` (USB Wi-Fi), and `sys/bus/pic` (PCIe Wi-Fi) file systems respectively.
3. After obtaining the Wi-Fi chip VID and PID, load the corresponding Wi-Fi `.ko` driver.
4. After the Wi-Fi type is identified, load different `wpa_supplicant` parameters to start Wi-Fi.

## 2. Porting the Driver

Place the `am510` folder from the `AM510_android` folder in the related materials under `kernel/drivers/net/wireless/rockchip_wlan/`, and modify two places as follows.

Source path: `kernel/drivers/net/wireless/rockchip_wlan/am510/Makefile`

```diff
-CONFIG_IMX_SUPPORT=y
+#CONFIG_IMX_SUPPORT=y

WimpGCC_VERSION := $(shell echo `gcc -dumpversion | cut -f1 -d.`| bc )
ifeq ($(shell test $(WimpGCC_VERSION) -ge 7; echo $$?),0)
-ccflags-y += -Wimplicit-fallthrough=3
endif
```

Otherwise, the compilation will report the following error:

```verilog
unrecognized command line option ‘-Wimplicit-fallthrough=3
```

## 3. Device Tree Configuration

The schematic is shown below.

![Module schematic](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-adapting-sdio-wifi-am510-en/7d78a265_0afa_4004_9069_ccf6986ba3cf.png)

```xml
     sdio_pwrseq: sdio-pwrseq {
        compatible = "mmc-pwrseq-simple";
        clocks = <&rk809 1>;
        clock-names = "ext_clock";
        pinctrl-names = "default";
        pinctrl-0 = <&wifi_enable_h>;

        /*
         * On the module itself this is one of these (depending
         * on the actual card populated):
         * - SDIO_RESET_L_WL_REG_ON
         * - PDN (power down when low)
         */
        post-power-on-delay-ms = <200>;
        // Set the corresponding level active state if triggered by high level, and vice versa
        reset-gpios = <&gpio3 RK_PD4 GPIO_ACTIVE_LOW>;
    };

    wireless_wlan: wireless-wlan {
            compatible = "wlan-platdata";
            rockchip,grf = <&grf>;
            wifi_chip_type = "ap6256";// Any value is acceptable here, the RK framework does not use this to load the Wi-Fi firmware
            pinctrl-names = "default";
            pinctrl-0 = <&wifi_host_wake_irq>;
            WIFI,host_wake_irq = <&gpio0 RK_PD4 GPIO_ACTIVE_HIGH>;
            status = "okay";
    };
```

After the configuration is complete and the boot image is flashed, under normal conditions `/sys/bus/sdio/devices/` should show that the SDIO card was detected successfully. If it fails, check the hardware and device tree configuration. After the card is detected, record the VID and PID for system integration.

```shell
# Device recognized successfully after SDIO card enumeration
console:/sys/bus/sdio/devices # ls
mmc3:0001:1
# Query the VID:PID of the current module
console:cat /sys/bus/sdio/devices/mmc3\:0001\:1/uevent                                 
DRIVER=wlan_sdio
SDIO_CLASS=00
# Retrieve the current VID:PID value, we will perform the insmod operation later based on this VID and PID
SDIO_ID=02DF:9159
MODALIAS=sdio:c00v02DFd9159
```

**When compiling the kernel, the Wi-Fi `.ko` file is compiled automatically; when compiling Android, the Wi-Fi `.ko` file is automatically copied into `vendor.img` and stored under `/vendor/lib/modules/`.**

For related preset principles, refer to the following link:

[Rockchip Android13 GKI Development Guide (gki kernel) - CSDN Blog](https://blog.csdn.net/weixin_43245753/article/details/129308364)

Source path: `vendor/rockchip/common/wifi/wifi.mk`

![wifi.mk configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-adapting-sdio-wifi-am510-en/1749261289285_c3aed394_8454_49b1_8d22_9d5df36768f1.png)

`BOARD_VENDOR_KERNEL_MODULES`: this variable provides the complete list of kernel modules used for the vendor image. Modules listed in this variable are copied into the vendor image's `/lib/modules/` and appear under `/vendor/lib/modules` after being loaded in Android (as required above). The following is a kernel module configuration example:

```makefile
vendor_lkm_dir := device/$(vendor)/lkm-4.x
BOARD_VENDOR_KERNEL_MODULES := \
  $(vendor_lkm_dir)/vendor_module_a.ko \
  $(vendor_lkm_dir)/vendor_module_b.ko \
  $(vendor_lkm_dir)/vendor_module_c.ko
```

Android build is responsible for running `depmod` to generate the required `modules.dep` files in `/vendor/lib/modules` and `/lib/modules` (`recovery ramfs`).

## 4. Android Integration

### 4.1 Adding the AM510 VID and PID

Note: if the matching in this step fails, the driver will not be loaded.

Source path: `framework/opt/net/wifi/libwifi_hal/rk_wifi_ctrl.cpp`

```diff
diff --git a/opt/net/wifi/libwifi_hal/rk_wifi_ctrl.cpp b/opt/net/wifi/libwifi_hal/rk_wifi_ctrl.cpp
index 8e2dc3a3d..8deba5450 100755
--- a/opt/net/wifi/libwifi_hal/rk_wifi_ctrl.cpp
+++ b/opt/net/wifi/libwifi_hal/rk_wifi_ctrl.cpp
@@ -73,6 +73,7 @@ static wifi_device supported_wifi_devices[] = {
        {"RTL8822BE",   "10ec:b822"},
        {"MVL88W8977",  "02df:9145"},
        {"CM358",       "02df:9149"},
+       {"AM510",       "02df:9159"},
        {"SPRDWL",      "0000:0000"},
 };
```

### 4.2 Loading the Corresponding Driver If VID/PID Is Detected

If the VID/PID is detected, load the firmware according to `nxp/wifi_mod_para_iw416.conf`.

Source path: `framework/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp`

```diff
diff --git a/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp b/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
index 69f3ed3e2..574e4592c 100755
--- a/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
+++ b/opt/net/wifi/libwifi_hal/wifi_hal_common.cpp
@@ -60,6 +60,7 @@ extern "C" int delete_module(const char *, unsigned int);

 #define CYW_DRIVER_MODULE_PATH   WIFI_MODULE_PATH"cywdhd.ko"
 #define CM358_DRIVER_MODULE_PATH   WIFI_MODULE_PATH"moal.ko"
+#define AM510_DRIVER_MODULE_PATH   WIFI_MODULE_PATH"moal.ko"

 #define RTL8188EU_DRIVER_MODULE_NAME    "8188eu"
 #define RTL8723BU_DRIVER_MODULE_NAME    "8723bu"
@@ -88,6 +89,7 @@ extern "C" int delete_module(const char *, unsigned int);

 #define CYW_DRIVER_MODULE_NAME   "cywdhd"
 #define CM358_DRIVER_MODULE_NAME  "moal"
+#define AM510_DRIVER_MODULE_NAME  "moal"

 #ifndef WIFI_DRIVER_FW_PATH_STA
 #define WIFI_DRIVER_FW_PATH_STA NULL
@@ -141,6 +143,7 @@ typedef struct _wifi_ko_file_name
 #define SSV6051_DRIVER_MODULE_ARG "stacfgpath=/vendor/etc/firmware/ssv6051-wifi.cfg"
 #define MVL88W8977_DRIVER_MODULE_ARG "drv_mode=1 fw_name=mrvl/sd8977_wlan_v2.bin cal_data_cfg=none cfg80211_wext=0xf"
 #define CM358_DRIVER_MODULE_ARG "mod_para=nxp/wifi_mod_para_sd8987.conf drvdbg=0x7"
+#define AM510_DRIVER_MODULE_ARG "mod_para=nxp/wifi_mod_para_iw416.conf drvdbg=0x7"

 wifi_ko_file_name module_list[] =
 {
@@ -170,7 +173,8 @@ wifi_ko_file_name module_list[] =
        {"APXXX",           BCM_DRIVER_MODULE_NAME,       BCM_DRIVER_MODULE_PATH, UNKKOWN_DRIVER_MODULE_ARG},
        {"MVL88W8977",      MVL_DRIVER_MODULE_NAME,       MVL_DRIVER_MODULE_PATH, MVL88W8977_DRIVER_MODULE_ARG},
        {"CM358",      CM358_DRIVER_MODULE_NAME,       CM358_DRIVER_MODULE_PATH, CM358_DRIVER_MODULE_ARG},
-        {"RK912",         RK912_DRIVER_MODULE_NAME,     RK912_DRIVER_MODULE_PATH, UNKKOWN_DRIVER_MODULE_ARG},
+       {"AM510",      AM510_DRIVER_MODULE_NAME,       AM510_DRIVER_MODULE_PATH, AM510_DRIVER_MODULE_ARG},
+  {"RK912",         RK912_DRIVER_MODULE_NAME,     RK912_DRIVER_MODULE_PATH, UNKKOWN_DRIVER_MODULE_ARG},
        {"SPRDWL",          SPRDWL_DRIVER_MODULE_NAME, SPRDWL_DRIVER_MODULE_PATH, UNKKOWN_DRIVER_MODULE_ARG},
        {"UNKNOW",       DRIVER_MODULE_NAME_UNKNOW,    DRIVER_MODULE_PATH_UNKNOW, UNKKOWN_DRIVER_MODULE_ARG}
```

### 4.3 Presetting the AM510 Configuration File and Firmware

Source path: `vendor/rockchip/common/wifi/wifi.mk`

```makefile
yangcf@ade5babd7ef3:~/lzr/OK3568-android11-source/vendor/rockchip/common/wifi$ cat wifi.mk
WIFI_KO_FILES := $(shell find $(TOPDIR)kernel/drivers/net/wireless/rockchip_wlan -name "*.ko" -type f)

BOARD_VENDOR_KERNEL_MODULES += \
        $(foreach file, $(WIFI_KO_FILES), $(file))

PRODUCT_COPY_FILES += \
        $(CUR_PATH)/wifi/iwconfig:$(TARGET_COPY_OUT_VENDOR)/bin/iwconfig \
        $(CUR_PATH)/wifi/iwlist:$(TARGET_COPY_OUT_VENDOR)/bin/iwlist

WifiFirmwareFile := $(shell ls $(CUR_PATH)/wifi/firmware)
PRODUCT_COPY_FILES += \
        $(foreach file, $(WifiFirmwareFile), $(CUR_PATH)/wifi/firmware/$(file):$(TARGET_COPY_OUT_VENDOR)/etc/firmware/$(file))
# Pre-configure the am510 configuration file
NxpFirmwareFile := $(shell ls $(CUR_PATH)/wifi/nxp)
PRODUCT_COPY_FILES += \
        $(foreach file, $(NxpFirmwareFile), $(CUR_PATH)/wifi/nxp/$(file):$(TARGET_COPY_OUT_VENDOR)/firmware/nxp/$(file))

```

The `wifi.mk` file does the following: 1) preset the Wi-Fi `.ko` file under `/vendor/lib/modules/`; 2) preset the `iwconfig` and `iwlist` tools; 3) preset the Wi-Fi firmware and the corresponding configuration file.

Configuration file source path: `wlan_src/mapp/mlanconfig/config/wifi_mod_para.conf`

Rename this file to `wifi_mod_para_iw416.conf` and place it under `vendor/rockchip/common/wifi/nxp/`. According to the logic in section 4.2, after the card is detected, the system will look here for the configuration file to add the driver. Open `wifi_mod_para_iw416.conf` to view its contents:

```makefile

SDIW612={
cfg80211_wext=0xf   //Specifies the type of kernel API to use. The value 0xf here corresponds to cfg80211
wfd_name=p2p     //Specifies the name of WiFi Direct (P2P)
max_vir_bss=1    //Specifies the maximum number of virtual infrastructure BSS
cal_data_cfg=none  //Specifies the configuration method of calibration data. Setting it to none here means no calibration data configuration is required
drv_mode=7     //Specifies the driver mode. The value is set to 7 here, and its specific definition should be confirmed by referring to the manufacturer's official documentation
fw_name=nxp/sduart_nw61x_v1.bin.se  //Specifies the name of the firmware, which is used to drive the corresponding Wi-Fi module
}

SD8997 = {
    cfg80211_wext=0xf
    wfd_name=p2p
    max_vir_bss=1
    cal_data_cfg=nxp/WlanCalData_ext_8997_QFN_TB.conf
    drv_mode=7
}

#SD8997_1 = {
#       cfg80211_wext=0xf
#       wfd_name=wfd0
#       max_vir_bss=1
#       cal_data_cfg=nxp/WlanCalData_ext_8997_QFN_TB.conf
#       drv_mode=5
#}

#SD8887 = {
#	cfg80211_wext=0xf
#	wfd_name=p2p
#	max_vir_bss=1
#	cal_data_cfg=nxp/WlanCalData_ext_8997_QFN_TB.conf
#	drv_mode=7
#}
```

It mainly records some configuration of the NXP chip used in the module. Our AM510 uses the iw416 IC, so find the corresponding configuration and modify it:

```makefile
SDIW416 = {
        cfg80211_wext=0xf
        wfd_name=p2p
        sta_name=wlan
        hw_name=SDIW416
        max_vir_bss=1
        max_vir_bss=1
        cal_data_cfg=none
        drv_mode=7
        ps_mode=2
        auto_ds=2
        fw_name=nxp/sdiouartiw416_combo_v0.bin
}
```

Similarly, you also need to preset `sdiouartiw416_combo_v0.bin` under `vendor/rockchip/common/wifi/nxp/`. Then, after the SDIO card is detected, the firmware can be loaded.

**PS: For Buildroot or Ubuntu systems, you need to place `sdiouartiw416_combo_v0.bin` under `/lib/firmware/` in advance; otherwise, the error `WLAN: request_firmware() failed` will occur.**

```verilog
root@ok3576-unknown:/bxwl_func# insmod ./tool/moal.ko cal_data_cfg=none fw_name=sdiouart8987_combo_v0.bin sta_name=wlan cfg80211_wext=12
[ 1174.833320] wlan: Loading MWLAN driver
[ 1174.834571] wlan: Register to Bus Driver...
[ 1174.834758] vendor=0x02DF device=0x9149 class=0 function=1
root@ok3576-unknown:/bxwl_func# [ 1174.834862] Attach moal handle ops, card interface type: 0x105
    [ 1174.834878] rps set to 0 from module param
    [ 1174.834887] No module param cfg file specified
    [ 1174.834898] SDIO: max_segs=256 max_seg_size=4096
    [ 1174.834908] rx_work=1 cpu_num=8
    [ 1174.836842] Request firmware: sdiouart8987_combo_v0.bin
    [ 1174.836908] WLAN: request_firmware() failed, error code = -2
    [ 1174.836915] woal_request_fw failed
    [ 1174.836921] Firmware Init Failed
    [ 1174.840563] Free module params
    [ 1174.840579] woal_add_card failed
    [ 1174.840933] wlan: Register to Bus Driver Done
    [ 1174.840947] wlan: Driver loaded successfully
```

### 4.4 Adding wpa_supplicant Startup Parameters

Source path: `device/rockchip/common/init.connectivity.rc`

```makefile
service wpa_supplicant /vendor/bin/hw/wpa_supplicant \ 
          /vendor/etc/wifi/wpa_config.txt 
#      we will start as root and wpa_supplicant will switch to user wifi 
#      after setting up the capabilities required for WEXT 
#      user wifi 
#      group wifi inet keystore 
  interface android.hardware.wifi.supplicant@1.0::ISupplicant default 
  interface android.hardware.wifi.supplicant@1.1::ISupplicant default 
interface android.hardware.wifi.supplicant@1.2::ISupplicant default 
          class main 
          socket wpa_wlan0 dgram 660 wifi wifi 
          disabled 
          oneshot 
```

The parameters of the `wpa_supplicant` service are read from the `/vendor/etc/wifi/wpa_config.txt` file, which holds the `wpa_supplicant` parameters for each Wi-Fi module vendor, so we add the parameters for the AM510.

Source path: `device/rockchip/common/wpa_config.txt`

```diff
diff --git a/rockchip/common/wpa_config.txt b/rockchip/common/wpa_config.txt
index 281fef4..78d661e 100644
--- a/rockchip/common/wpa_config.txt
+++ b/rockchip/common/wpa_config.txt
@@ -25,6 +25,20 @@
 -O/data/vendor/wifi/wpa/sockets
 -g@android:wpa_wlan0

+[AM510]
+/vendor/bin/hw/wpa_supplicant
+-ip2p0 -Dnl80211
+-c/vendor/etc/wifi/p2p_supplicant_overlay.conf
+-N
+-iuap0 -Dnl80211
+-c/vendor/etc/wifi/wpa_supplicant.conf
+-N
+-iwlan0 -Dnl80211
+-c/vendor/etc/wifi/wpa_supplicant.conf
+-O/data/vendor/wifi/wpa/sockets
+-puse_p2p_group_interface=1
+-g@android:wpa_wlan0
+
```

At this point, the configuration is complete. Perform a full build, flash, and test.
