# OK3568 4.19.193 Android 11 Locking the Bootloader

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/09/2025 | V1.0 | Initial release |

## Overview

This guide describes how to lock the bootloader.

Requirement: unlock the bootloader.

Source path: `frameworks/base/services/core/java/com/android/server/oemlock/OemLockService.java`

In the function `isDeviceOemUnlocked`, OEM unlock is determined according to `ro.boot.flash.locked`. The Developer Options in the system do not provide a UI to modify this value.

```java
private static final String FLASH_LOCK_PROP = "ro.boot.flash.locked";
private static final String FLASH_LOCK_UNLOCKED = "0"

public boolean isDeviceOemUnlocked() {
    enforceOemUnlockReadPermission();
    String locked = SystemProperties.get(FLASH_LOCK_PROP);
    switch (locked) {
        case FLASH_LOCK_UNLOCKED:
            return true;
        default:
            return false;
    }
}
```

However, this value is initialized according to `ro.boot.verifiedbootstate` in `/system/core/init/init.cpp`. `ro.boot.verifiedbootstate` represents the bootloader unlock state.

```java
static void export_oem_lock_status() {
    if (!android::base::GetBoolProperty("ro.oem_unlock_supported", false)) {
        return;
    }
    SetProperty(
            "ro.boot.flash.locked",
            android::base::GetProperty("ro.boot.verifiedbootstate", "") == "orange" ? "0" : "1");
}
```

| Kernel command line parameter | Description |
| --- | --- |
| `androidboot.verifiedbootstate=green` | Device has booted into GREEN boot state. Boot partition has been verified using the OEM key and it is valid. |
| `androidboot.verifiedbootstate=yellow` | Device has booted into YELLOW boot state. Boot partition has been verified using the certificate embedded into the signature and it is valid. |
| `androidboot.verifiedbootstate=orange` | Device has booted into ORANGE boot state. The device is unlocked and no verification has been performed. |

From this description, we can see that `androidboot.verifiedbootstate=green` is sufficient. However, because the value of `ro.boot.verifiedbootstate` is passed from the value of `androidboot.verifiedbootstate` in `/proc/cmdline` in the kernel, the value of `ro.boot.verifiedbootstate` needs to be initialized, as modified below.

Modification path: `device/rockchip/common/BoardConfig.mk`

Solution: change `androidboot.verifiedbootstate=orange` in `/proc/cmdline` to `androidboot.verifiedbootstate=green`.

```diff
diff --git a/rockchip/common/BoardConfig.mk b/rockchip/common/BoardConfig.mk
index d642ffd..76ee364 100755
--- a/rockchip/common/BoardConfig.mk
+++ b/rockchip/common/BoardConfig.mk
@@ -86,7 +86,7 @@ endif
ifeq ($(BOARD_AVB_ENABLE), true)
BOARD_KERNEL_CMDLINE := androidboot.wificountrycode=CN androidboot.hardware=rk30board androidboot.console=ttyFIQ0 firmware_class.path=/vendor/etc/firmware init=/init rootwait ro init=/init
else # BOARD_AVB_ENABLE is false
-BOARD_KERNEL_CMDLINE := console=ttyFIQ0 androidboot.baseband=N/A androidboot.wificountrycode=CN androidboot.veritymode=enforcing androidboot.hardware=rk30board androidboot.console=ttyFIQ0 androidboot.verifiedbootstate=orange firmware_class.path=/vendor/etc/firmware init=/init rootwait ro
+BOARD_KERNEL_CMDLINE := console=ttyFIQ0 androidboot.baseband=N/A androidboot.wificountrycode=CN androidboot.veritymode=enforcing androidboot.hardware=rk30board androidboot.console=ttyFIQ0 androidboot.verifiedbootstate=yellow firmware_class.path=/vendor/etc/firmware init=/init rootwait ro
endif # BOARD_AVB_ENABLE

BOARD_KERNEL_CMDLINE += loop.max_part=7
diff --git a/rockchip/common/BoardConfig_AB.mk b/rockchip/common/BoardConfig_AB.mk
index 113d6b6..b923301 100755
--- a/rockchip/common/BoardConfig_AB.mk
+++ b/rockchip/common/BoardConfig_AB.mk
@@ -75,7 +75,7 @@ endif
ifeq ($(strip $(BOARD_AVB_ENABLE)), true)
BOARD_KERNEL_CMDLINE := androidboot.wificountrycode=CN androidboot.hardware=rk30board androidboot.console=ttyFIQ0 firmware_class.path=/vendor/etc/firmware init=/init rootwait ro init=/init
else
-    BOARD_KERNEL_CMDLINE := console=ttyFIQ0 androidboot.baseband=N/A androidboot.wificountrycode=CN androidboot.veritymode=enforcing androidboot.hardware=rk30board androidboot.console=ttyFIQ0 androidboot.verifiedbootstate=orange firmware_class.path=/vendor/etc/firmware init=/init rootwait ro init=/init
+    BOARD_KERNEL_CMDLINE := console=ttyFIQ0 androidboot.baseband=N/A androidboot.wificountrycode=CN androidboot.veritymode=enforcing androidboot.hardware=rk30board androidboot.console=ttyFIQ0 androidboot.verifiedbootstate=yellow firmware_class.path=/vendor/etc/firmware init=/init rootwait ro init=/init
endif
ifneq ($(strip $(BOARD_SELINUX_ENFORCING)), true)
       BOARD_KERNEL_CMDLINE += androidboot.selinux=permissive
       diff --git a/rockchip/rk356x/ok3568_r/bootanimation.zip b/rockchip/rk356x/ok3568_r/bootanimation.zip
old mode 100755
new mode 100644
index 04fc7c5..b133a7e
Binary files a/rockchip/rk356x/ok3568_r/bootanimation.zip and b/rockchip/rk356x/ok3568_r/bootanimation.zip differ
```
