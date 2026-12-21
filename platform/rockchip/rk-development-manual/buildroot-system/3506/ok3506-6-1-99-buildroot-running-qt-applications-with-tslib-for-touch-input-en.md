# OK3506 6.1.99 Buildroot Running Qt Applications with tslib for Touch Input

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/01/2025 | V1.0 | Initial release |

## Filesystem Modification

Enable `TSLIB` and `QT5BASE_TSLIB` in the configuration:

```text
--- a/buildroot/configs/rockchip_ok3506_emmc_defconfig
+++ b/buildroot/configs/rockchip_ok3506_emmc_defconfig
@@ -126,6 +126,7 @@ BR2_PACKAGE_QT5BASE_GIF=y
 BR2_PACKAGE_QT5BASE_JPEG=y
 BR2_PACKAGE_QT5BASE_PNG=y
 BR2_PACKAGE_QT5BASE_SQLITE_SYSTEM=y
+BR2_PACKAGE_QT5BASE_TSLIB=y
+BR2_PACKAGE_TSLIB=y
 BR2_PACKAGE_QT5CHARTS=y
 BR2_PACKAGE_QT5SERIALPORT=y
 BR2_PACKAGE_QT5VIRTUALKEYBOARD=y
```

![TSLIB option in Buildroot](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-running-qt-applications-with-tslib-for-touch-input-en/1777449965375_df82bf19_79e0_495a_a353_e0d3bcd79c24.png)

![QT5BASE_TSLIB option in Buildroot](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-running-qt-applications-with-tslib-for-touch-input-en/1777449954099_29e337e6_6720_498a_b0c0_7aaf4718df4e.png)

`ts.conf` is the configuration file of the tslib touch-screen library. It determines how raw, jittery touch signals from the lower layer are filtered and calibrated layer by layer into precise coordinates that upper-layer applications can identify.

```text
--- /dev/null
+++ b/buildroot/board/forlinx/ok3506/fs-overlay-emmc/etc/ts.conf
@@ -0,0 +1,44 @@
+# Access plugins
+################
+
+# Uncomment if you wish to use the linux input layer event interface
+module_raw input
+
+# For other driver modules, see the ts.conf man page
+
+
+# Filter plugins
+################
+
+# Uncomment if first or last samples are unreliable
+module skip nhead=3 ntail=3
+
+# Uncomment if needed for devices that measure pressure
+module pthres pmin=450
+
+# Uncomment if needed
+module debounce drop_threshold=40
+
+# Uncomment if needed to filter spikes
+module median depth=5
+
+# Uncomment to enable smoothing of fraction N/D
+# module iir N=6 D=10
+
+# Uncomment if needed
+# module lowpass factor=0.1 threshold=1
+
+# Uncomment if needed to filter noise samples
+module dejitter delta=100
+
+# Uncomment to define threshold in number of events from device
+# module evthres N=5
+
+# Uncomment and adjust if you need to invert an axis or both
+# module invert x0=800 y0=480
+
+# Uncomment to use ts_calibrate's settings
+module linear
+
+# Uncomment to drop events outside of the framebuffer
+# module crop
```

## Kernel Modification

Add the `INPUT_UINPUT` and `FB` configurations:

```text
@@ -220,6 +220,7 @@ CONFIG_LS_STK3332=y
 CONFIG_PROXIMITY_DEVICE=y
 CONFIG_PS_STK3332=y
 CONFIG_INPUT_MISC=y
+CONFIG_INPUT_UINPUT=y
 CONFIG_INPUT_RK805_PWRKEY=y
 # CONFIG_SERIO is not set
 # CONFIG_VT is not set
@@ -274,6 +275,7 @@ CONFIG_ROCKCHIP_DW_MIPI_DSI=y
 CONFIG_ROCKCHIP_RGB=y
 CONFIG_DRM_PANEL_SIMPLE=y
 CONFIG_DRM_SII902X=y
+CONFIG_FB=y
 CONFIG_BACKLIGHT_CLASS_DEVICE=y
 CONFIG_BACKLIGHT_PWM=y
 CONFIG_ROCKCHIP_MULTI_RGA=y
```

## Board-Side Environment Changes

```text
# Kill all ts_uinput processes
killall ts_uinput

# Kill your Qt application
killall your_qt_app

# Unset the Qt tslib plugin variables
unset QT_QPA_GENERIC_PLUGINS
unset QT_QPA_EGLFS_TSLIB

# Declare the base environment variables
export TSLIB_CONSOLEDEVICE=none
export TSLIB_CALIBFILE=/etc/pointercal
export TSLIB_PLUGINDIR=/usr/lib/ts
export TSLIB_TSDEVICE=/dev/input/event0
export TSLIB_CONFFILE=/etc/ts.conf
export TSLIB_FBDEVICE=/dev/fb0

# Start ts_uinput, and start it only once
ts_uinput -d /dev/input/event0 &
```

![ts_uinput started on the board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-running-qt-applications-with-tslib-for-touch-input-en/1777450508551_c042d6d1_ec9a_440f_b8df_bf5019c646f4.png)

Wait one or two seconds, then run `evtest` to confirm the number of the newly created node. Assuming `evtest` shows the new node as `/dev/input/event4`:

```text
# Point Qt at this virtual device
export QT_QPA_EVDEV_TOUCHSCREEN_PARAMETERS="/dev/input/event4"
```

Alternatively, modify `/buildroot/board/forlinx/ok3506/fs-overlay-emmc/etc/profile.d/qt.sh` in the source tree. Add the following content to `qt.sh` so Qt automatically points to the generated virtual device:

```text
TSLIB_EVENT=$(awk -F= '/Name="ts_uinput"/{f=1} f && /Handlers=/ {event=$2} END {gsub(/[ \t]+/,"",event); print event}' /proc/bus/input/devices)
export QT_QPA_EVDEV_TOUCHSCREEN_PARAMETERS="/dev/input/$TSLIB_EVENT"
```

## Additional Notes

Calibration command:

```text
ts_calibrate
```
