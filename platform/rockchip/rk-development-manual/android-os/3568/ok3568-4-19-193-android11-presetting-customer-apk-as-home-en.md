# OK3568 4.19.193 Android 11 Presetting a Customer APK as the HOME App

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/02/2026 | V1.0 | Initial release |

## 1. Requirement

The customer needs to preset their own APK as the HOME app. **If your requirement involves multiple launchers, refer directly to section 4.**

## 2. Solution

### 2.1 Adding Attributes

To set an APK as the HOME app, simply add the `HOME` and `DEFAULT` attributes in the manifest file.

```shell
    <category android:name="android.intent.category.HOME" />
    <category android:name="android.intent.category.DEFAULT" />
```

If the APK is a third-party APK, you need to add these two attributes in the SDK according to the package name; this is not covered in detail here.

You can use `adb install -r cus.apk` to install it for verification. Normally, the main app list should contain both `cus.apk` and `Launcher3`. After verification, you can preset the APK into the system.

### 2.2 Removing the Preset Launcher3

After adding the two attributes to the APK, remove the default HOME app Launcher3 from the SDK.

```diff
diff --git a/build/make/core/main.mk b/build/make/core/main.mk
index 85b5841a9b..29e673c63e 100644
--- a/build/make/core/main.mk
+++ b/build/make/core/main.mk
@@ -1077,6 +1077,8 @@ define product-installed-files
   $(eval ### Filter out the overridden packages and executables before doing expansion) \
   $(eval _pif_overrides := $(call module-overrides,$(_pif_modules))) \
   $(eval _pif_modules := $(filter-out $(_pif_overrides), $(_pif_modules))) \
+  $(eval _pif_dels := $(call get-product-var,$(1),PRODUCT_DEL_PACKAGES)) \
+  $(eval _pif_modules := $(filter-out $(_pif_dels), $(_pif_modules))) \
   $(eval ### Resolve the :32 :64 module name) \
   $(eval _pif_modules_32 := $(patsubst %:32,%,$(filter %:32, $(_pif_modules)))) \
   $(eval _pif_modules_64 := $(patsubst %:64,%,$(filter %:64, $(_pif_modules)))) \
diff --git a/build/make/core/product.mk b/build/make/core/product.mk
index f8ba5936f8..e15a2a752f 100644
--- a/build/make/core/product.mk
+++ b/build/make/core/product.mk
@@ -286,6 +286,7 @@ _product_single_value_vars += PRODUCT_ODM_BASE_FS_PATH

 # The first API level this product shipped with
 _product_single_value_vars += PRODUCT_SHIPPING_API_LEVEL
+_product_single_value_vars += PRODUCT_DEL_PACKAGES

 _product_list_vars += VENDOR_PRODUCT_RESTRICT_VENDOR_FILES
 _product_list_vars += VENDOR_EXCEPTION_MODULES
diff --git a/device/rockchip/rk356x/ok3568_r/ok3568_r.mk b/device/rockchip/rk356x/ok3568_r/ok3568_r.mk
index 430af5da58..29593d220b 100644
--- a/device/rockchip/rk356x/ok3568_r/ok3568_r.mk
+++ b/device/rockchip/rk356x/ok3568_r/ok3568_r.mk
@@ -63,5 +63,8 @@ PRODUCT_PACKAGES += \
     libsystemmixservice \
     libsystemmix

+PRODUCT_DEL_PACKAGES += \
+    Launcher3QuickStep
+
 PRODUCT_PACKAGES += \
     libbt-vendor-nxp

```

## 3. Flashing and Verification

Perform a full build and flash.

## 4. Multiple Launchers

[OK3588 5.10.66 Android 12 Setting a Customer App as the HOME App with Multiple Launchers](https://forlinx-book.yuque.com/rh74yu/rkword/arso7gaisu1su0u1)
