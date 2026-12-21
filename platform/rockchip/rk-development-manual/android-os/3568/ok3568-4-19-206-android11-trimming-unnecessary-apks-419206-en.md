# OK3568 4.19.206 Android 11 Trimming Unnecessary APKs

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Defining a New Variable PRODUCT_DEL_PACKAGES

Source path: `build/make/core/product.mk`

```diff
@@ -286,6 +286,7 @@ _product_single_value_vars += PRODUCT_ODM_BASE_FS_PATH

 # The first API level this product shipped with
 _product_single_value_vars += PRODUCT_SHIPPING_API_LEVEL
+_product_single_value_vars += PRODUCT_DEL_PACKAGES

 _product_list_vars += VENDOR_PRODUCT_RESTRICT_VENDOR_FILES
 _product_list_vars += VENDOR_EXCEPTION_MODULES
```

Source path: `build/make/core/main.mk`

```diff
diff --git a/make/core/main.mk b/make/core/main.mk
index 85b5841..29e673c 100644
--- a/make/core/main.mk
+++ b/make/core/main.mk
@@ -1077,6 +1077,8 @@ define product-installed-files
   $(eval ### Filter out the overridden packages and executables before doing expansion) \
   $(eval _pif_overrides := $(call module-overrides,$(_pif_modules))) \
   $(eval _pif_modules := $(filter-out $(_pif_overrides), $(_pif_modules))) \
+  $(eval _pif_dels := $(call get-product-var,$(1),PRODUCT_DEL_PACKAGES)) \
+  $(eval _pif_modules := $(filter-out $(_pif_dels), $(_pif_modules))) \
   $(eval ### Resolve the :32 :64 module name) \
   $(eval _pif_modules_32 := $(patsubst %:32,%,$(filter %:32, $(_pif_modules)))) \
   $(eval _pif_modules_64 := $(patsubst %:64,%,$(filter %:64, $(_pif_modules)))) \
```

Add logic to remove modules that should not be installed from the set of all installed modules.

## 2. Assigning the Modules to Be Deleted to This Variable

Source path: `device/rockchip/rk356x/ok3568_r/ok3568_r.mk`

```diff
diff --git a/rockchip/rk356x/ok3568_r/ok3568_r.mk b/rockchip/rk356x/ok3568_r/ok3568_r.mk
index 430af5d..3645404 100644
@@ -65,3 +66,21 @@ PRODUCT_PACKAGES += \

 PRODUCT_PACKAGES += \
     libbt-vendor-nxp
+
+PRODUCT_DEL_PACKAGES += \
+    watchdogtest \
+    Calendar \
+    Browser2 \
+    Camera2 \
+    Music \
+    Lightning \
+    SoundRecorder \
+    ExactCalculator \
+    DeskClock \
+    Rk4kVideoPlayer \
+    QuickSearchBox \
+    ContactsProvider \
+    Gallery2 \
+    RkExplorer \
```

Rebuild and flash the image.
