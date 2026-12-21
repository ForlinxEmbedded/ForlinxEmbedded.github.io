# OK3588 Android 12 Multi-Display Configuration Guide: MIPI_HDMI_EDP Primary and Secondary Screens with MIPI Rotation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Background

The customer connects their own MIPI screen, which scans in portrait by default.

When connecting a MIPI/HDMI screen or connecting MIPI/HDMI/EDP, the MIPI defaults to portrait orientation. The customer requires the MIPI to display in landscape while preserving the HDMI and EDP resolutions.

Using the device tree `rotation = <90>;` method to rotate does not work and cannot achieve rotation.

## Viewing Display Information from the Terminal

```bash
console:/ # cat /sys/kernel/debug/dri/0/summary
Video Port0: ACTIVE
    Connector: HDMI-A-1
        bus_format[100a]: RGB888_1X24
        overlay_mode[0] output_mode[f] color_space[0], eotf:0
    Display mode: 1920x1080p60
        clk[148500] real_clk[148500] type[48] flag[5]
        H: 1920 2008 2052 2200
        V: 1080 1084 1089 1125
    Esmart0-win0: ACTIVE
        win_id: 8
        format: AB24 little-endian (0x34324241) SDR[0] color_space[0] glb_alpha[0xff]
        rotate: xmirror: 0 ymirror: 0 rotate_90: 0 rotate_270: 0
        csc: y2r[0] r2y[0] csc mode[0]
        zpos: 1
        src: pos[0, 0] rect[1920 x 1080]
        dst: pos[0, 0] rect[1920 x 1080]
        buf[0]: addr: 0x00000000f15f6000 pitch: 7680 offset: 0
    Cluster0-win0: ACTIVE
        win_id: 0
        format: XB24 little-endian (0x34324258)[AFBC] SDR[0] color_space[0] glb_alpha[0xff]
        rotate: xmirror: 0 ymirror: 0 rotate_90: 0 rotate_270: 1   //rotation state
        csc: y2r[0] r2y[0] csc mode[0]
        zpos: 0
        src: pos[422, 58] rect[436 x 1164]
        dst: pos[0, 180] rect[1920 x 720]
        buf[0]: addr: 0x00000000f026e000 pitch: 5120 offset: 0
Video Port1: DISABLED
Video Port2: ACTIVE
    Connector: DSI-1
        bus_format[100a]: RGB888_1X24
        overlay_mode[0] output_mode[0] color_space[0], eotf:0
    Display mode: 720x1920p60
        clk[95000] real_clk[93750] type[48] flag[a]
        H: 720 752 764 790
        V: 1920 1984 1988 2006
    Cluster2-win0: ACTIVE
        win_id: 4
        format: AB24 little-endian (0x34324241)[AFBC] SDR[0] color_space[0] glb_alpha[0xff]
        rotate: xmirror: 0 ymirror: 0 rotate_90: 0 rotate_270: 0
        csc: y2r[0] r2y[0] csc mode[0]
        zpos: 0
        src: pos[0, 0] rect[720 x 1920]
        dst: pos[0, 0] rect[720 x 1920]
        buf[0]: addr: 0x00000000eee70000 pitch: 2880 offset: 0
Video Port3: DISABLED

```

Primary and secondary screens

```plain
console:/ $ dumpsys input | grep Viewport
      Viewport INTERNAL: displayId=0, uniqueId=local:0, port=0, orientation=0, logicalFrame=[0, 0, 1920, 1080], physicalFrame=[0, 0, 1920, 1080], deviceSize=[1920, 1080], isActive=[1]
      Viewports:
        Viewport INTERNAL: displayId=0, uniqueId=local:0, port=0, orientation=0, logicalFrame=[0, 0, 1920, 1080], physicalFrame=[0, 0, 1920, 1080], deviceSize=[1920, 1080], isActive=[1]
        Viewport EXTERNAL: displayId=0, uniqueId=local:1, port=1, orientation=1, logicalFrame=[0, 0, 1920, 1080], physicalFrame=[0, 0, 1920, 720], deviceSize=[1920, 720], isActive=[1]
```

- `displayId`: display device ID; `port`: hardware display port.
- `orientation`: screen rotation angle; 0 = no rotation, 1 = 90 degree rotation (external screen rotation).
- `logicalFrame`: system logical resolution; both screens are logically 1920x1080.
- `physicalFrame`: hardware physical output resolution; internal screen 1920x1080, external screen physical 1920x720.
- `deviceSize`: the size reported by input (touch).
- `isActive=[1]`: the display port is enabled.

## Command-Line Testing

When you manually test rotating the primary screen in the terminal, the secondary screen rotates along with it. 0 = 0 degrees portrait, 1 = 90 degrees landscape, 2 = 180 degrees inverted portrait, 3 = 270 degrees inverted landscape.

`persist.` means persistent; after a reboot the set parameters remain saved.

```bash
settings put system user_rotation 1
```

`persist.` means persistent; after a reboot, the set parameters remain saved.

```bash
setprop persist.sys.rotation.einit-X 1
```

```bash
getprop persist.sys.rotation.einit-X
```

Full-screen stretch; after setting, the board must be restarted.

```bash
setprop persist.sys.rotation.efull true
```

```plain
getprop persist.sys.rotation.efull
```

## Scenario 1: MIPI Primary Screen + HDMI Secondary Screen

The MIPI displays in landscape and the HDMI displays normally.

1. In `BoardConfig.mk`, change the default primary display rotation parameter `SF_PRIMARY_DISPLAY_ORIENTATION` from 0 to 90.
2. In `DisplayDevice.cpp`, add a `Rect` assignment inside `setProjection` to swap the display area dimensions.
3. In `SurfaceFlinger.cpp`, add a `mBootFinished` startup-completion check: **force ROTATION_0 during the boot phase and apply the real screen rotation only after the system has finished starting**, to avoid abnormal image or touch coordinates caused by rotation during boot.

```bash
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
index 4445eea604..79217c26f2 100644
--- a/frameworks/native/services/surfaceflinger/DisplayDevice.cpp
+++ b/frameworks/native/services/surfaceflinger/DisplayDevice.cpp
@@ -263,12 +263,14 @@ void DisplayDevice::setProjection(ui::Rotation orientation, Rect layerStackSpace
         // The destination frame can be invalid if it has never been set,
         // in that case we assume the whole display size.
         orientedDisplaySpaceRect = getCompositionDisplay()->getState().displaySpace.bounds;
+        orientedDisplaySpaceRect = Rect(orientedDisplaySpaceRect.bottom, orientedDisplaySpaceRect.right);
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
index 121bc98f90..ac2c27db6f 100755
--- a/frameworks/native/services/surfaceflinger/SurfaceFlinger.cpp
+++ b/frameworks/native/services/surfaceflinger/SurfaceFlinger.cpp
@@ -2789,8 +2789,16 @@ sp<DisplayDevice> SurfaceFlinger::setupNewDisplayDeviceInternal(
 
     display->setLayerStack(state.layerStack);
 
-    display->setProjection(state.orientation, state.layerStackSpaceRect,
-                           state.orientedDisplaySpaceRect);
+    // display->setProjection(state.orientation, state.layerStackSpaceRect,
+    //                        state.orientedDisplaySpaceRect);
+
+    if (!mBootFinished) {
+        display->setProjection(ui::ROTATION_0, state.layerStackSpaceRect,
+                               state.orientedDisplaySpaceRect);
+    } else {
+        display->setProjection(state.orientation, state.layerStackSpaceRect,
+                               state.orientedDisplaySpaceRect);
+    }
 
     display->setDisplayName(state.displayName);
 
@@ -2962,17 +2970,32 @@ void SurfaceFlinger::processDisplayChanged(const wp<IBinder>& displayToken,
             display->setFlags(currentState.flags);
         }
 
+        // if ((currentState.orientation != drawingState.orientation) ||
+        //     (currentState.layerStackSpaceRect != drawingState.layerStackSpaceRect) ||
+        //     (currentState.orientedDisplaySpaceRect != drawingState.orientedDisplaySpaceRect)) {
+        //     display->setProjection(currentState.orientation, currentState.layerStackSpaceRect,
+        //                            currentState.orientedDisplaySpaceRect);
+        //     if (isDisplayActiveLocked(display)) {
+        //         mActiveDisplayTransformHint = display->getTransformHint();
+        //     }
+        // }
+
+
         if ((currentState.orientation != drawingState.orientation) ||
             (currentState.layerStackSpaceRect != drawingState.layerStackSpaceRect) ||
             (currentState.orientedDisplaySpaceRect != drawingState.orientedDisplaySpaceRect)) {
-            display->setProjection(currentState.orientation, currentState.layerStackSpaceRect,
-                                   currentState.orientedDisplaySpaceRect);
+            if (!mBootFinished) {
+                display->setProjection(ui::ROTATION_0, currentState.layerStackSpaceRect,
+                                       currentState.orientedDisplaySpaceRect);
+            } else {
+                display->setProjection(currentState.orientation, currentState.layerStackSpaceRect,
+                                       currentState.orientedDisplaySpaceRect);
+            }
             if (isDisplayActiveLocked(display)) {
                 mActiveDisplayTransformHint = display->getTransformHint();
-            }
+            } 
         }
 
-
         if (currentState.width != drawingState.width ||
             currentState.height != drawingState.height) {
```

Build separately.

```bash
forlinx@ubuntu20:~/3588-Android12/OK3588-android-source$ ./forlinx.sh android
```

Flash the `super.img` image to the board.

The MIPI screen can now display in landscape at startup.

The MIPI resolution is 1920x720, so the secondary HDMI screen renders at 1920x720, which produces black bars at the top and bottom. Use a command to stretch it to fit the full screen.

## Scenario 2: HDMI Primary Screen + MIPI Secondary Screen (MIPI Rotation Configuration)

Preserve the HDMI resolution while rotating the MIPI screen and filling the full screen.

```bash
diff --git a/device/rockchip/common/sepolicy/private/property_contexts b/device/rockchip/common/sepolicy/private/property_contexts
index 58e4119c5f..47ac2c2497 100644
--- a/device/rockchip/common/sepolicy/private/property_contexts
+++ b/device/rockchip/common/sepolicy/private/property_contexts
@@ -43,3 +43,7 @@ persist.vendor.flash_of_path        u:object_r:debug_prop:s0
 persist.vendor.fake_data_role           u:object_r:debug_prop:s0
 #rk vulkan support
 persist.vendor.rk_vulkan                u:object_r:debug_prop:s0
+
+
+persist.sys.rotation.einit-1            u:object_r:debug_prop:s0
+persist.sys.rotation.efull            u:object_r:debug_prop:s0
diff --git a/device/rockchip/rk3588/device.mk b/device/rockchip/rk3588/device.mk
index 1e24dfac28..1ca83549a7 100644
--- a/device/rockchip/rk3588/device.mk
+++ b/device/rockchip/rk3588/device.mk
@@ -92,6 +92,10 @@ PRODUCT_PROPERTY_OVERRIDES += \
                 ro.build.shutdown_timeout=6 \
                 persist.enable_task_snapshots=false \
                 ro.vendor.frameratelock=true\
+                persist.sys.rotation.einit-1=1\
+                persist.sys.rotation.efull=true \
+                persist.vendor.hdmi.clone=0 \
+                ro.sys.rotation.sensor=false
 
 PRODUCT_COPY_FILES += \
        $(LOCAL_PATH)/uboot_env_util/fw_printenv:system/bin/fw_printenv \
diff --git a/kernel-5.10/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi b/kernel-5.10/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
index 104d9db009..a5dafd24a6 100644
--- a/kernel-5.10/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/kernel-5.10/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -37,7 +37,7 @@ forlinx-control {
         MIPI0 	= "VP2";
 //		MIPI1 	= "VP3";
 //		RGB 	= "OFF";
-		primary_display = "MIPI0";
+		primary_display = "HDMI0";
         primary_display_resolution = "1920x1080p60";
         disp_type = "sync";
     };

```

After modification, run `./forlinx.sh all` for a full build. The compiled images are located in `rockdev/Image-ok3588_c/` and the image file is `update.img`.

## Scenario 3: HDMI Primary Screen + MIPI/EDP Dual Secondary Screens (MIPI Rotation)

![Scenario 3: HDMI primary with MIPI and EDP dual secondary screens](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-android12-multi-display-configuration-guide-en/1790733076908_05fc9902_dfa5_48ff_9569_6155602c7bf3.png)

The suffix X in `persist.sys.rotation.einit-X` is the **display port number. When three screens are enabled and connected in the device tree, the MIPI display port number is 2, so you need to modify the `property_contexts` and `device.mk` files.**

When you manually test rotating the primary screen in the terminal, the secondary screens rotate along with it.

```bash
setprop persist.sys.rotation.einit-2 1
```

```bash
getprop persist.sys.rotation.einit-2
```

Actual serial console output from the customer:

![Actual serial console output](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-android12-multi-display-configuration-guide-en/1790739937117_3f187bb2_8bc9_4193_976e_b1ea79757f46.png)
