# OK3568 4.19.193 Android 11 Adapting the GNSS Module L76-L

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 03/02/2026 | V1.0 | Initial release |

## Overview

This guide describes how to adapt the GNSS module L76-L.

Related links:

- [https://www.cnblogs.com/hzl6255/p/14660255.html](https://www.cnblogs.com/hzl6255/p/14660255.html)
- [Porting a GPS/GNSS Module to RK3568 - CSDN blog](https://blog.csdn.net/weixin_35723192/article/details/128447544)

Related materials: [L76.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/45447432/1784094753556-7e88f28e-1bde-4b9b-9341-f52454864c3c.zip)

## 1. Driver Loading
![Wiring](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-adapting-gnss-module-l76-l-detailed-en/1719041611425_dd43fa89_b624_4215_be63_bf29ebaf47f4.png)

The wiring is simple; just enable `uart3` in the device tree. The L76 module does not need a SIM card.

After building and flashing the kernel, the `/dev/ttyS3` node is generated. Measure the module power supply: `GPS_STANDBHY` 2.2 V, `GPS_NRESET` 2.7 V, `V_BCKP` 3.3 V; the power supply is basically normal.

```shell
# Set the port baud rate，L76-LDefaultis9600
stty -F /dev/ttyS3 ispeed 9600 ospeed 9600 cs8
# View raw NMEA data received by the serial port，cat /dev/ttyS3datadoes not containCheckanddevice
cat /dev/ttyS3
```

## 2. Porting the GNSS HAL

Related materials: [libgps.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/45447432/1784094893757-34261819-525c-407c-adf0-f4186c8d5b92.zip)

The L76 driver is not open source, so the main task is to adapt the HAL layer and enable the GNSS service.

Preset the L76 configuration files (`libgps`) to `device/rockchip/common/libgps` and make them build into the system.

Source path: `device/rockchip/common/device.mk`

```diff
diff --git a/rockchip/common/device.mk b/rockchip/common/device.mk
index 75927f0..1b536e0 100644
--- a/rockchip/common/device.mk
+++ b/rockchip/common/device.mk
@@ -371,7 +371,22 @@ endif

 ifeq ($(BOARD_HAS_GPS),true)
 PRODUCT_COPY_FILES += \
+    frameworks/native/data/etc/android.hardware.location.gps.xml:$(TARGET_COPY_OUT_VENDOR)/etc/permissions/android.hardware.location.gps.xml \
+       $(LOCAL_PATH)/libgps/arm64-v8a/gps.default.so:$(TARGET_COPY_OUT_VENDOR)/lib64/hw/gps.default.so \
+       $(LOCAL_PATH)/libgps/gps_cfg.inf:$(TARGET_COPY_OUT_VENDOR)/etc/gps_cfg.inf \
+    frameworks/native/data/etc/android.hardware.location.xml:$(TARGET_COPY_OUT_VENDOR)/etc/permissions/android.hardware.location.xml \
     frameworks/native/data/etc/android.hardware.location.gps.xml:$(TARGET_COPY_OUT_VENDOR)/etc/permissions/android.hardware.location.gps.xml
+
+PRODUCT_PROPERTY_OVERRIDES += \
+               ro.kernel.android.gps=ttyS3 \
+               ro.kernel.android.gps.speed=9600 \
+               ro.kernel.android.gps.max_rate=1
+
+PRODUCT_PACKAGES += \
+    android.hardware.gnss@1.0-impl \
+    android.hardware.gnss@1.0-service \
+    android.hardware.gnss@1.0-service.rc
+
 endif

 ifeq ($(BOARD_COMPASS_SENSOR_SUPPORT),true
```

Because the L76-L is a GNSS module, `NMEA_PORT_PATH` in `gps_cfg.inf` must be changed to the corresponding serial node. For a GSM/LTE module, change it to `rild-nmea`.

Source path: `device/rockchip/common/libgps/gps_cfg.inf`

```shell
#NMEA_PORT_PATH=rild-nmea
NMEA_PORT_PATH=/dev/ttyS3
```

Add permissions for the node.

Source path: `device/rockchip/common/ueventd.rockchip.rc`

```diff
+/dev/ttyS3                0666   gps        gps
+#/dev/ttyS3              0660   system     system
```

Enable `BOARD_HAS_GPS`.

Source path: `device/rockchip/rk356x/BoardConfig.mk`

```shell
BOARD_HAS_GPS := true
```

Start the `gnss@1.0` service at boot.

Source path: `device/rockchip/rk356x/init.rk356x.rc`

```diff
diff --git a/rockchip/rk356x/init.rk356x.rc b/rockchip/rk356x/init.rk356x.rc
index 7eb8eeb..fe44530 100644
--- a/rockchip/rk356x/init.rk356x.rc
+++ b/rockchip/rk356x/init.rk356x.rc
@@ -29,5 +29,11 @@ on init
     chown system system /sys/class/devfreq/dmc/system_status
     chmod 0666 /sys/class/devfreq/dmc/system_status

+# hardware/interfaces/gnss/3.0/default/android.hardware.gnss@1.0-service.rc
+service gnss_service /vendor/bin/hw/android.hardware.gnss@1.0-service
+    class hal
+    user gps
+    group system gps radio
+
 on property:cts_gts.status=true
```

Finally, select version 1.0 of the GNSS service in the hardware compatibility matrix.

Source path: `hardware/interfaces/compatibility_matrices/compatibility_matrix.5.xml`

```diff
diff --git a/interfaces/compatibility_matrices/compatibility_matrix.5.xml b/interfaces/compatibility_matrices/compatibility_matrix.5.xml
index a535a2a..03b395b 100644
--- a/interfaces/compatibility_matrices/compatibility_matrix.5.xml
+++ b/interfaces/compatibility_matrices/compatibility_matrix.5.xml
@@ -202,7 +202,7 @@
     </hal>
     <hal format="hidl" optional="true">
         <name>android.hardware.gnss</name>
-        <version>2.0-1</version>
+        <version>1.0</version>
         <interface>
             <name>IGnss</name>
             <instance>default</instance>
```

## 3. Verification Method

Related APK: [GPS Test_1.6.5_APKPure.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/45447432/1784094866979-efac2d2d-ce7d-4088-ac66-b8067fb2aeba.zip)

Put the antenna outside a window, or move the platform to an open area, open the `GPS_TEST` APK, and confirm that GNSS Status shows 3D Fix. If GNSS Status always shows No Fixed, check whether any system configuration was missed. If the signal is weak, replace the antenna or contact Quectel.
![GNSS status](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-adapting-gnss-module-l76-l-detailed-en/1719041611515_89675717_5c26_4bdc_aa20_598086585b86.png)

## 4. Patch Integration

```diff
commit e1b7fe12b57b587719a8b37188145fd391ab4ed8
Author: ck <1299009469@qq.com>
Date:   Thu May 30 11:42:55 2024 +0800

    Meatpi: Adapting to gnss modules(L76-L)(device, hardware)

diff --git a/rockchip/common/device.mk b/rockchip/common/device.mk
index 75927f0..1b536e0 100644
--- a/rockchip/common/device.mk
+++ b/rockchip/common/device.mk
@@ -371,7 +371,22 @@ endif
 
 ifeq ($(BOARD_HAS_GPS),true)
 PRODUCT_COPY_FILES += \
+    frameworks/native/data/etc/android.hardware.location.gps.xml:$(TARGET_COPY_OUT_VENDOR)/etc/permissions/android.hardware.location.gps.xml \
+	$(LOCAL_PATH)/libgps/arm64-v8a/gps.default.so:$(TARGET_COPY_OUT_VENDOR)/lib64/hw/gps.default.so \
+	$(LOCAL_PATH)/libgps/gps_cfg.inf:$(TARGET_COPY_OUT_VENDOR)/etc/gps_cfg.inf \
+    frameworks/native/data/etc/android.hardware.location.xml:$(TARGET_COPY_OUT_VENDOR)/etc/permissions/android.hardware.location.xml \
     frameworks/native/data/etc/android.hardware.location.gps.xml:$(TARGET_COPY_OUT_VENDOR)/etc/permissions/android.hardware.location.gps.xml
+
+PRODUCT_PROPERTY_OVERRIDES += \
+		ro.kernel.android.gps=ttyS3 \
+		ro.kernel.android.gps.speed=9600 \
+		ro.kernel.android.gps.max_rate=1
+
+PRODUCT_PACKAGES += \
+    android.hardware.gnss@1.0-impl \
+    android.hardware.gnss@1.0-service \
+    android.hardware.gnss@1.0-service.rc
+
 endif
 
 ifeq ($(BOARD_COMPASS_SENSOR_SUPPORT),true)
diff --git a/rockchip/common/libgps/Quectel_Android_GNSS_Driver_User_Guide_V1.3.pdf b/rockchip/common/libgps/Quectel_Android_GNSS_Driver_User_Guide_V1.3.pdf
new file mode 100644
index 0000000..963868d
Binary files /dev/null and b/rockchip/common/libgps/Quectel_Android_GNSS_Driver_User_Guide_V1.3.pdf differ
diff --git a/rockchip/common/libgps/arm64-v8a/gps.default.so b/rockchip/common/libgps/arm64-v8a/gps.default.so
new file mode 100644
index 0000000..c0f7b66
Binary files /dev/null and b/rockchip/common/libgps/arm64-v8a/gps.default.so differ
diff --git a/rockchip/common/libgps/armeabi-v7a/gps.default.so b/rockchip/common/libgps/armeabi-v7a/gps.default.so
new file mode 100644
index 0000000..10dffcc
Binary files /dev/null and b/rockchip/common/libgps/armeabi-v7a/gps.default.so differ
diff --git a/rockchip/common/libgps/gps_cfg.inf b/rockchip/common/libgps/gps_cfg.inf
new file mode 100644
index 0000000..9e66df3
--- /dev/null
+++ b/rockchip/common/libgps/gps_cfg.inf
@@ -0,0 +1,20 @@
+#you can modify this config file to adapt your demand.
+#the line start with ';' means not support
+#the line start with '#' means use default config
+
+;RMC_HZ=1
+NMEA_PORT_PATH=/dev/ttyS3
+BAUD_RATE=9600
+;DATA_BITS=8
+;STOP_BITS=1
+;PARITY_TYPE=N
+;FLOW_CONTROL=N
+;LOG_LEVEL=LOG_DEBUG
+
+;LOG_TYPE=
+;LOG_PATH=
+;FUNC_NMEA=
+;FUNC_XTRA=
+;FUNC_AGPS
+;I2C_ADDR=
diff --git a/rockchip/common/libgps/gps_debug.conf b/rockchip/common/libgps/gps_debug.conf
new file mode 100644
index 0000000..d590ff8
--- /dev/null
+++ b/rockchip/common/libgps/gps_debug.conf
@@ -0,0 +1,3 @@
+XTRA_SERVER_1=http://xtrapath4.izatcloud.net/xtra2.bin
+XTRA_SERVER_2=http://xtrapath4.izatcloud.net/xtra3grc.bin
+XTRA_SERVER_3=http://xtrapath4.izatcloud.net/xtra3grcej.bin
diff --git a/rockchip/common/sepolicy/vendor/system_server.te b/rockchip/common/sepolicy/vendor/system_server.te
index 097f76f..2fa6fdd 100644
--- a/rockchip/common/sepolicy/vendor/system_server.te
+++ b/rockchip/common/sepolicy/vendor/system_server.te
@@ -28,3 +28,5 @@ binder_call(system_server, zygote)
 
 rw_rockchip_graphic_device(system_server)
 get_prop(system_server,vendor_default_prop)
+#MeatPi Elc
+allow hal_gnss_default serial_device:chr_file { open write read ioctl };
diff --git a/rockchip/common/sepolicy/vendor/untrusted_app.te b/rockchip/common/sepolicy/vendor/untrusted_app.te
index a60b667..7e97b55 100644
--- a/rockchip/common/sepolicy/vendor/untrusted_app.te
+++ b/rockchip/common/sepolicy/vendor/untrusted_app.te
@@ -3,6 +3,7 @@ allow untrusted_app  ota_data_file:dir rw_dir_perms;
 allow untrusted_app  ota_data_file:file rw_file_perms;
 allow untrusted_app  userdata_block_device:blk_file { getattr };
 allow untrusted_app  oemfs:file {execmod};
+allow untrusted_app  serial_device:chr_file { open write read ioctl };
 
 dontaudit untrusted_app mnt_vendor_file:dir { search };
 
diff --git a/rockchip/common/ueventd.rockchip.rc b/rockchip/common/ueventd.rockchip.rc
index 45ab36e..90de3a7 100755
--- a/rockchip/common/ueventd.rockchip.rc
+++ b/rockchip/common/ueventd.rockchip.rc
@@ -53,14 +53,14 @@
 /dev/compassirq           0660   system     system
 
 # for GPS
-#/dev/ttyS3                0600   gps        gps
+/dev/ttyS3                0666   gps        gps
 /dev/gps                  0660   gps        gps
 
 #for hid audio
diff --git a/rockchip/rk356x/BoardConfig.mk b/rockchip/rk356x/BoardConfig.mk
index e2773c1..dfa41ba 100644
--- a/rockchip/rk356x/BoardConfig.mk
+++ b/rockchip/rk356x/BoardConfig.mk
@@ -65,7 +65,7 @@ ENABLE_CPUSETS := true
 WITH_DEXPREOPT := true
 
 BOARD_NFC_SUPPORT := false
-BOARD_HAS_GPS := false
+BOARD_HAS_GPS := true
 
 BOARD_GRAVITY_SENSOR_SUPPORT := true
 BOARD_COMPASS_SENSOR_SUPPORT := false
diff --git a/rockchip/rk356x/init.rk356x.rc b/rockchip/rk356x/init.rk356x.rc
index 7eb8eeb..fe44530 100644
--- a/rockchip/rk356x/init.rk356x.rc
+++ b/rockchip/rk356x/init.rk356x.rc
@@ -29,5 +29,11 @@ on init
     chown system system /sys/class/devfreq/dmc/system_status
     chmod 0666 /sys/class/devfreq/dmc/system_status
 
+# hardware/interfaces/gnss/3.0/default/android.hardware.gnss@1.0-service.rc
+service gnss_service /vendor/bin/hw/android.hardware.gnss@1.0-service
+    class hal
+    user gps
+    group system gps radio
+
 on property:cts_gts.status=true
     setprop vendor.hwc.compose_policy 2
```

```diff
diff --git a/interfaces/compatibility_matrices/compatibility_matrix.5.xml b/interfaces/compatibility_matrices/compatibility_matrix.5.xml
index a535a2a..03b395b 100644
--- a/interfaces/compatibility_matrices/compatibility_matrix.5.xml
+++ b/interfaces/compatibility_matrices/compatibility_matrix.5.xml
@@ -202,7 +202,7 @@
     </hal>
     <hal format="hidl" optional="true">
         <name>android.hardware.gnss</name>
-        <version>2.0-1</version>
+        <version>1.0</version>
         <interface>
             <name>IGnss</name>
             <instance>default</instance>
```

## 5. Problems Encountered

### Problem 1: the GNSS Module Works at 9600 Baud, but the Driver Stops Working After Changing the Baud Rate to 115200.

Related manual: [Quectel_LG77L(C)&Lx0&Lx6&LC86L_Series_GNSS_Protocol_Specification_V2.2.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2026/pdf/45447432/1784094939164-c5822b50-ffff-433e-ac51-ee0b4334e432.pdf)

According to section 2.3.15 of the manual, to change the baud rate you need to send a command to the serial port in the format `PMTK251,baudrate*checksum`.

Checksum tool: [GNSS checksum calculation tool.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/45447432/1784095026682-d1c01212-496d-415a-937a-ea4053338768.zip)

Therefore, use the checksum calculation tool to calculate the checksum for 115200, which is `1F`.
![Checksum calculation](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-adapting-gnss-module-l76-l-detailed-en/1719041611612_41bf1407_fa0a_46da_b624_e8a515df6921.png)

Solution: send a PMTK command to the serial port once each time the device powers on.

```shell
#The L76-L driver uses 9600 baud by default, so first send commands through the serial port at 9600 baud.
#After the driver receives it, switch the baud rate to 115200 to receive satellite data
echo "\$PMTK251,115200*1F\n\r" > /dev/ttyS3
stty -F /dev/ttyS3 115200

#If unsure which string is being sent to the driver, send it to the console for display first
echo "\$PMTK251,115200*1F\n\r" > /dev/ttyFIQ0
```

### Problem 2: Adjusting the Positioning Interval (1 Hz to 10 Hz)

Related manual: [Quectel_LG77L(C)&Lx0&Lx6&LC86L_Series_GNSS_Protocol_Specification_V2.2.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2026/pdf/45447432/1784094944821-ce2b6b12-22d0-4a3c-9a55-c405a16a30a8.pdf)

According to section 2.3.12 of the manual, to change the positioning interval you need to send a command to the serial port in the format `PMTK220,baudrate*checksum`. The manual states that if the baud rate increases, the positioning interval should also be shortened as much as possible to ensure complete data output.
![Positioning interval](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-adapting-gnss-module-l76-l-detailed-en/1719041611691_0fefeb1e_e3c3_40e7_9c57_9398f401ff89.png)

Solution: send a PMTK command to the serial port once each time the device powers on.

```shell
echo "\$PMTK220,100*2F\n\r" > /dev/ttyS3
```

## 6. Reference for Reconfiguring the Baud Rate and Positioning Interval After Power Loss

[OK3568 4.19.206 Android 11 Resolving the Issue Where Sleep/Wake Configuration Is Not Saved](https://forlinx-book.yuque.com/org-wiki-forlinx-book-vclsg5/rock/ovobnogligs96g60)
