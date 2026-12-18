# OK3588 5.10.66 Android 12.0 Boot Animation Shows Only Part of the Logo After Rotation (with Disclaimer)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/02/2025 | V1.0 | Initial release |

## Overview

Solution for the issue where the boot animation shows only part of the logo after rotation on OK3588 5.10.66 Android 12.0.

## Symptom

![Boot animation showing only part of the logo after rotation](https://forlinx-book.yuque.com/api/filetransfer/images?url=https%3A%2F%2Ftyproa-xua.oss-cn-beijing.aliyuncs.com%2F20240830145825.jpg&sign=2f104ce45c8d87dbb0ba7e35fd90c4cabbc0d7b5063ff997b809af40b9aa26fe)

## Solution

In Android 12, the default system orientation is portrait, while a tablet must display in landscape. During startup, because of rotation, the boot animation sometimes shows only part of the image.

The modification is as follows:

```plain
diff --git a/device/rockchip/rk3588/BoardConfig.mk b/device/rockchip/rk3588/BoardConfig.mk
index b25ebb6a6e..c71120e04d 100644
--- a/device/rockchip/rk3588/BoardConfig.mk
+++ b/device/rockchip/rk3588/BoardConfig.mk
@@ -29,7 +29,7 @@ PRODUCT_KERNEL_CONFIG ?= OK3588-Android_defconfig
 PRODUCT_BOOT_DEVICE := fe2e0000.mmc
 PRODUCT_SDMMC_DEVICE := fe2c0000.mmc
 
-SF_PRIMARY_DISPLAY_ORIENTATION := 0
+SF_PRIMARY_DISPLAY_ORIENTATION := 90
 
 # Disable emulator for "make dist" until there is a 64-bit qemu kernel
 BUILD_EMULATOR := false
diff --git a/frameworks/native/services/surfaceflinger/DisplayDevice.cpp b/frameworks/native/services/surfaceflinger/DisplayDevice.cpp
index 4445eea604..a3cc781ec5 100644
--- a/frameworks/native/services/surfaceflinger/DisplayDevice.cpp
+++ b/frameworks/native/services/surfaceflinger/DisplayDevice.cpp
@@ -262,13 +262,15 @@ void DisplayDevice::setProjection(ui::Rotation orientation, Rect layerStackSpace
     if (!orientedDisplaySpaceRect.isValid()) {
         // The destination frame can be invalid if it has never been set,
         // in that case we assume the whole display size.
-        orientedDisplaySpaceRect = getCompositionDisplay()->getState().displaySpace.bounds;
+         orientedDisplaySpaceRect = getCompositionDisplay()->getState().displaySpace.bounds;
+         orientedDisplaySpaceRect = Rect(orientedDisplaySpaceRect.bottom, orientedDisplaySpaceRect.right);
     }
 
     if (layerStackSpaceRect.isEmpty()) {
         // The layerStackSpaceRect can be invalid if it has never been set, in that case
         // we assume the whole framebuffer size.
         layerStackSpaceRect = getCompositionDisplay()->getState().framebufferSpace.bounds;
+        layerStackSpaceRect = Rect(layerStackSpaceRect.bottom, layerStackSpaceRect.right);
         if (orientation == ui::ROTATION_90 || orientation == ui::ROTATION_270) {
             std::swap(layerStackSpaceRect.right, layerStackSpaceRect.bottom);
         }
diff --git a/frameworks/native/services/surfaceflinger/SurfaceFlinger.cpp b/frameworks/native/services/surfaceflinger/SurfaceFlinger.cpp
index 894c47fb91..5ae5a7c1bf 100755
--- a/frameworks/native/services/surfaceflinger/SurfaceFlinger.cpp
+++ b/frameworks/native/services/surfaceflinger/SurfaceFlinger.cpp
@@ -437,9 +437,10 @@ SurfaceFlinger::SurfaceFlinger(Factory& factory) : SurfaceFlinger(factory, SkipI
             internalDisplayOrientation = ui::ROTATION_270;
             break;
     }
-    ALOGV("Internal Display Orientation: %s", toCString(internalDisplayOrientation));
+    //ALOGV("Internal Display Orientation: %s", toCString(internalDisplayOrientation));
 
     mInternalDisplayPrimaries = sysprop::getDisplayNativePrimaries();
+    ALOGV("Internal Display Orientation: %s", toCString(internalDisplayOrientation));
 
     // debugging stuff...
     char value[PROPERTY_VALUE_MAX];
@@ -2786,8 +2787,14 @@ sp<DisplayDevice> SurfaceFlinger::setupNewDisplayDeviceInternal(
     }
 
     display->setLayerStack(state.layerStack);
-    display->setProjection(state.orientation, state.layerStackSpaceRect,
-                           state.orientedDisplaySpaceRect);
+  //  display->setProjection(state.orientation, state.layerStackSpaceRect,
+    if(!mBootFinished){
+        display->setProjection(ui::ROTATION_0, state.layerStackSpaceRect,
+	                    state.orientedDisplaySpaceRect);
+    }else{
+        display->setProjection(state.orientation, state.layerStackSpaceRect,
+                       state.orientedDisplaySpaceRect);
+   }
     display->setDisplayName(state.displayName);
 
     return display;
@@ -2958,8 +2965,15 @@ void SurfaceFlinger::processDisplayChanged(const wp<IBinder>& displayToken,
         if ((currentState.orientation != drawingState.orientation) ||
             (currentState.layerStackSpaceRect != drawingState.layerStackSpaceRect) ||
             (currentState.orientedDisplaySpaceRect != drawingState.orientedDisplaySpaceRect)) {
-            display->setProjection(currentState.orientation, currentState.layerStackSpaceRect,
+	//    display->setProjection(currentState.orientation, currentState.layerStackSpaceRect,
+         ALOGV("%s currentState.orientation=%d", __FUNCTION__,currentState.orientation);
+	if(!mBootFinished){
+                display->setProjection(ui::ROTATION_0, currentState.layerStackSpaceRect,            	      
+			    currentState.orientedDisplaySpaceRect);
+	}else{
+                display->setProjection(currentState.orientation, currentState.layerStackSpaceRect,
                                    currentState.orientedDisplaySpaceRect);
+       }
             if (isDisplayActiveLocked(display)) {
                 mActiveDisplayTransformHint = display->getTransformHint();
             }

```
