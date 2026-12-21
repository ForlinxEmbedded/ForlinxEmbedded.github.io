# OK3568 4.19.193 Android 11 Resolving the Issue Where a Module's Sleep/Wake Configuration Is Not Saved

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 15/08/2025 | V1.0 | Initial release |

## Overview

This guide resolves the issue where a customer's module configuration is not saved after sleep/wake.

Requirement: the customer's GNSS module (L76-L) configuration is not saved when power is removed. The GNSS module's power is controlled by another MCU, and when controlling power, this MCU also sends a pulse to the PMIC to put the SoC into sleep mode. Therefore, the GNSS module must be reconfigured both after the SoC powers on and after sleep/wake.

Approach: initialize a service in `init.rc` for configuring GNSS. Near the code that changes the power state after the screen wakes (if there is no screen, use another wake trigger; the approach is similar), modify the system property and trigger the service.

## 1. Creating the Configuration Script and Placing It in /vendor/

Source path: `device/rockchip/rk356x/ok3568_r/myshell.sh`

```diff
diff --git a/rockchip/rk356x/ok3568_r/myshell.sh b/rockchip/rk356x/ok3568_r/myshell.sh
new file mode 100644
index 0000000..3aa07de
--- /dev/null
+++ b/rockchip/rk356x/ok3568_r/myshell.sh
@@ -0,0 +1,6 @@
+#!/vendor/bin/sh
+echo "Forlinx::::::::::::::::::GNSS_CONFIG start!" > /dev/ttyFIQ0
+echo "\$PMTK220,100*2F\n\r" > /dev/ttyS3
+echo "\$PMTK251,115200*1F\n\r" > /dev/ttyS3
+stty -F /dev/ttyS3 115200
+echo "Forlinx::::::::::::::::::GNSS_CONFIG end!" > /dev/ttyFIQ0
diff --git a/rockchip/rk356x/ok3568_r/ok3568_r.mk b/rockchip/rk356x/ok3568_r/ok3568_r.mk
index 430af5d..cedf00d 100644
--- a/rockchip/rk356x/ok3568_r/ok3568_r.mk
+++ b/rockchip/rk356x/ok3568_r/ok3568_r.mk
@@ -45,7 +45,8 @@ PRODUCT_PROPERTY_OVERRIDES += persist.wifi.sleep.delay.ms=0
 PRODUCT_PROPERTY_OVERRIDES += persist.bt.power.down=true
 
 PRODUCT_COPY_FILES += \
-    $(LOCAL_PATH)/bootanimation.zip:system/media/bootanimation.zip
+    $(LOCAL_PATH)/bootanimation.zip:system/media/bootanimation.zip \
+    $(LOCAL_PATH)/myshell.sh:$(TARGET_COPY_OUT_VENDOR)/bin/myshell.sh
 
 PRODUCT_PACKAGES += \
     watchdogtest \
```

## 2. Defining the System Property and the Script's Security Context

Source paths: `device/rockchip/common/sepolicy/private/property_contexts` and `device/rockchip/common/sepolicy/vendor/file_contexts`

```diff
diff --git a/rockchip/common/sepolicy/private/property_contexts b/rockchip/common/sepolicy/private/property_contexts
index 8e00910..7a018c9 100644
--- a/rockchip/common/sepolicy/private/property_contexts
+++ b/rockchip/common/sepolicy/private/property_contexts
@@ -96,3 +96,5 @@ persist.vendor.flash_of_path        u:object_r:debug_prop:s0
 persist.vendor.fake_data_role           u:object_r:debug_prop:s0
 #rk vulkan support
 persist.vendor.rk_vulkan                u:object_r:debug_prop:s0
+# for forlinx 
+persist.forlinx.gnss.switch             u:object_r:debug_prop:s0
\ No newline at end of file
diff --git a/rockchip/common/sepolicy/vendor/file_contexts b/rockchip/common/sepolicy/vendor/file_contexts
index df2a46a..60aa84e 100644
--- a/rockchip/common/sepolicy/vendor/file_contexts
+++ b/rockchip/common/sepolicy/vendor/file_contexts
@@ -237,4 +237,4 @@
 
 #flash_img
 /vendor/bin/flash_img.sh u:object_r:vendor_install_recovery_exec:s0
-
+# for forlinx 
+/vendor/bin/myshell.sh    u:object_r:myshell_exec:s0
```

## 3. Adding Contexts for the Script and Property

Because the node to be operated on is `/dev/ttyS[0-9]*`, we add a security policy for `serial_device`. If you want to operate on another node, find its definition in `file_contexts`; if there is no definition, define the node yourself.

Source path: `system/sepolicy/private/file_contexts`

```json
...
/dev/tty		u:object_r:owntty_device:s0
/dev/tty[0-9]*		u:object_r:tty_device:s0
/dev/ttyS[0-9]*		u:object_r:serial_device:s0
/dev/ttyUSB[0-9]*	u:object_r:usb_serial_device:s0
/dev/ttyACM[0-9]*	u:object_r:usb_serial_device:s0
...
```

Source path: `device/rockchip/common/sepolicy/vendor/system_server.te`

To allow `init.rc` to modify system properties, add the following TE rules.

```plain
allow system_server debug_prop:property_service set;
```

```diff
diff --git a/rockchip/common/sepolicy/vendor/system_server.te b/rockchip/common/sepolicy/vendor/system_server.te
index 9f01562..38fcc41 100644
--- a/rockchip/common/sepolicy/vendor/system_server.te
+++ b/rockchip/common/sepolicy/vendor/system_server.te
@@ -3,6 +3,20 @@ allow system_server abc:dir { read open getattr };
 allow system_server serial_device:chr_file rw_file_perms;
 allow system_server sysfs_hctosys:file { read open getattr };
 allow system_server sysfs_extcon:file r_file_perms;
+# for forlinx 
+allow system_server debug_prop:property_service set;
+
+type myshell, domain;
+type myshell_exec, exec_type,vendor_file_type,file_type;
+
+init_daemon_domain(myshell)
+
+allow myshell vendor_shell_exec:file rx_file_perms;
+allow myshell vendor_toolbox_exec:file rx_file_perms;
+allow myshell console_device:chr_file { open write };
+allow myshell myshell:capability { sys_module };
+allow myshell vendor_file:system { module_load };
+
 
 # for storage
 allow system_server storage_stub_file:dir getattr;
@@ -30,4 +44,5 @@ rw_rockchip_graphic_device(system_server)
 get_prop(system_server,vendor_default_prop)
 
+# for forlinx 
+allow myshell serial_device:chr_file { ioctl open read write };
 #MeatPi Elc
 allow hal_gnss_default serial_device:chr_file { read write open ioctl};
\ No newline at end of file
```

## 5. Modifying the System Property After Sleep/Wake to Trigger the Configuration Service (Optional)

If you only need the service to run once at boot, you do not need to add the following patch.

Source path: `framework/base/services/core/java/com/android/server/display/DisplayPowerController.java`

```diff
diff --git a/core/rootdir/init.rc b/core/rootdir/init.rc
index a9af0b0..03555d1 100644
--- a/core/rootdir/init.rc
+++ b/core/rootdir/init.rc
@@ -978,11 +978,22 @@ on property:vold.decrypt=trigger_shutdown_framework
     class_reset_post_data core
     class_reset_post_data hal
 
+service myshell /vendor/bin/myshell.sh
+    class main
+    user root
+    group root diag everybody external_storage sdcard_rw sdcard_r media_rw reserved_disk graphics system oem_2901
+    disabled
+    oneshot
+
 on property:sys.boot_completed=1
     bootchart stop
     # Setup per_boot directory so other .rc could start to use it on boot_completed
     exec - system system -- /bin/rm -rf /data/per_boot
     mkdir /data/per_boot 0700 system system encryption=Require key=per_boot_ref
+    start myshell
+
+on property:persist.forlinx.gnss.switch=1
+    start myshell
 
 # system server cannot write to /proc/sys files,
 # and chown/chmod does not work for /proc/sys/ entries.
```

## 6. Building

```diff
diff --git a/base/services/core/java/com/android/server/display/DisplayPowerController.java b/base/services/core/java/com/android/server/display/DisplayPowerController.java
index 7c0f41973..8da15fce2 100644
--- a/base/services/core/java/com/android/server/display/DisplayPowerController.java
+++ b/base/services/core/java/com/android/server/display/DisplayPowerController.java
@@ -17,6 +17,7 @@
 package com.android.server.display;
 
 import android.animation.Animator;
 import android.animation.ObjectAnimator;
 import android.annotation.Nullable;
 import android.annotation.UserIdInt;
@@ -1125,6 +1126,18 @@ final class DisplayPowerController implements AutomaticBrightnessController.Call
             Slog.v(TAG, "Brightness [" + brightnessState + "] reason changing to: '"
                     + mBrightnessReasonTemp.toString(brightnessAdjustmentFlags)
                     + "', previous reason: '" + mBrightnessReason + "'.");
+            Slog.v(TAG, "Forlinx::::::meatpi config gnss start!!!!!");
+            
+            if(mBrightnessReasonTemp.toString(brightnessAdjustmentFlags).equals("manual")){
+                SystemProperties.set("persist.forlinx.gnss.switch", "1");
+                Slog.v(TAG, "Forlinx::::::meatpi gnss.switch open!!!!!");
+            } else {
+                SystemProperties.set("persist.forlinx.gnss.switch", "0");
+                Slog.v(TAG, "Forlinx::::::meatpi gnss.switch close!!!!!");
+            }
+
+            SystemProperties.set("persist.forlinx.gnss.switch", "0");
+            Slog.v(TAG, "Forlinx::::::meatpi config gnss end!!!!!");
             mBrightnessReason.set(mBrightnessReasonTemp);
         }
```

## 7. Verification Method

We can verify whether the service has run by checking whether the shell commands above were executed.

```shell
#sdkdirectoryunderwithundercommand
source build/envsetup.sh;lunch 17
mmm system/sepolicy
# mmm system/sepolicyerrorfull buildhaveerroravcpermissions
# After resolving the issuefull build
./build.sh -UKAup
```

## 7. Verification Method

We can verify whether the service has run by checking whether the shell commands above were executed. If the service reports that some tool commands cannot be found, refer to the following link to modify the source code or system:

[OK3568 4.19.193 Android 11 Some Tools Not Found When a Binary Service Is in the Vendor Partition](https://forlinx-book.yuque.com/rh74yu/rkword/yus1mrd3xxc3fgil)

```shell
# situationyou can uselogcat |grep Forlinxdmesg |grep ForlinxViewwhethermyshell.shinPrint
#ifhaveplatformModifyPrintlevelmay not be visible，you can also usewithunderCheckissuccessful
#Default/dev/ttyS3as9600，ifsuccessfulas115200
1|ok3568_r:/ # stty -F /dev/ttyS3
speed 115200 baud; line = 0;
hupcl clocal
-brkint ixon -imaxbel
```
