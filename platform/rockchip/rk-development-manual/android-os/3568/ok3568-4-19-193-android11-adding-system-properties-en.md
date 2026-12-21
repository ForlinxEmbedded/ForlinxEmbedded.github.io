# OK3568 4.19.193 Android 11 Adding System Properties

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/09/2025 | V1.0 | Initial release |

## 1. Introduction

When using functional interfaces such as the 4G module, the vendor provides an RIL library that reads system properties to implement certain functions. For example, reading `rild.simcom.nr5g_icon=1` enables 5G signal icon notification and identifies the 5G network type.

## 2. Modification Method

Modify `device/rockchip/rk356x/device.mk` to add the system property.

```diff
diff --git a/device/rockchip/rk356x/device.mk b/device/rockchip/rk356x/device.mk
index 9b34f60d8e..4ef02e4a35 100644
--- a/device/rockchip/rk356x/device.mk
+++ b/device/rockchip/rk356x/device.mk
@@ -80,6 +80,8 @@ PRODUCT_PROPERTY_OVERRIDES += \
                 wifi.interface=wlan0 \
                rild.libpath=/vendor/lib64/libreference-ril-em05.so \
                rild.libargs=-d /dev/ttyUSB2 \
+               rild.simcom.nr5g_icon=1 \
                ro.audio.monitorOrientation=true \
                 debug.nfc.fw_download=false \
                 debug.nfc.se=false \

```

After adding it, the `getprop` command cannot retrieve it. Checking the boot log shows the following message.

```markdown
[    4.641981] init: Do not have permissions to set 'rild.simcom.nr5g_icon' to '1' in property file '/vendor/build.prop': SELinux permission check failed
```

This is a permission issue. In `system/core/init/property_service.cpp`, permissions are checked when loading `/vendor/build.prop`.
![Permission error](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-adding-system-properties-en/1758867040862_b705ff3b_07c1_452c_b0b0_b887fb52660e.png)

![Property contexts](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-adding-system-properties-en/1758867159230_4f587920_cc23_41c5_b5db_923d5fc94c20.png)

![Property check](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-adding-system-properties-en/1758867131646_9acdeee0_aeb0_4ec6_acdd_ab0277f6c904.png)

Therefore, set the relevant information for the system property in `device/rockchip/common/sepolicy/private/property_contexts`.

```diff
diff --git a/device/rockchip/common/sepolicy/private/property_contexts b/device/rockchip/common/sepolicy/private/property_contexts
index 8e00910c31..b2a526b591 100644
    --- a/device/rockchip/common/sepolicy/private/property_contexts
+++ b/device/rockchip/common/sepolicy/private/property_contexts
@@ -96,3 +96,7 @@ persist.vendor.flash_of_path        u:object_r:debug_prop:s0
 persist.vendor.fake_data_role           u:object_r:debug_prop:s0
 #rk vulkan support
 persist.vendor.rk_vulkan                u:object_r:debug_prop:s0
+
+#add for simcom
+rild.simcom.nr5g_icon  u:object_r:debug_prop:s0

```

## 3. Testing

After the system starts, query with `getprop | grep rild.simcom.nr5g_icon` and confirm that the setting was successful.
