# OK3588S2 6.1 Android 14 Screen Off and Sleep Notes

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/10/2026 | V1.0 | Initial release |

## Overview

Applicable platform: Forlinx OK3588s2_c, Android 14, kernel 6.1.

This guide describes five power-management mechanisms and solutions: automatic screen off, touch wake after screen off, keeping an APK from turning off the screen, conditions for the system to enter sleep, and automatically keeping the screen on for 10 minutes after repeated undimming.

## Requirement Background

| # | Requirement | Solution |
| :---: | :--- | :--- |
| 1 | Automatically turn off the screen after a period of inactivity | Set `screen_off_timeout` |
| 2 | Double-tap the screen to wake after screen off | Touch IC gesture plus touch interrupt as wake source |
| 3 | Do not turn off the screen while an app is running | Add `FLAG_KEEP_SCREEN_ON` to the window |
| 4 | System sleeps when no wakelock is held and no background process exists | Release all wakelocks; the system sleeps automatically after the screen turns off |
| 5 | After undimming, automatically keep the screen on for 10 minutes, configurable on or off | The DeviceConfig switch of `ScreenUndimDetector` |

Screen off and sleep are two different things: screen off is determined by PowerManagerService, while sleep is determined by wakelocks and kernel wake sources. Turning off the screen does not necessarily mean the system sleeps.

## 1. Source Locations

Use the Forlinx OK3588 and OK3588S2 Android 14 SDK (`OK3588s2-android14-source/`). The relevant locations are:

| Content | Path |
| :--- | :--- |
| Power management | `frameworks/base/services/core/java/com/android/server/power/PowerManagerService.java` |
| Undim detection | `frameworks/base/services/core/java/com/android/server/power/ScreenUndimDetector.java` |
| Touch driver and gestures | `kernel-6.1/drivers/input/touchscreen/focaltech_touch/` |
| Sleep and wake configuration | `kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588S2-C-Common.dtsi` |

## 2. Implementation

### 2.1 Automatic Screen Off

**Scenario:** The screen automatically dims and turns off after a period of inactivity.

**Solution:** Set the screen-off timeout in milliseconds.

```bash
adb shell settings put system screen_off_timeout 60000        # 60 seconds
adb shell settings put system screen_off_timeout 2147483647   # Never turn off the screen
adb shell svc power stayon true                               # Keep the screen on while charging
```

Change the factory default in `device/rockchip/rk3588/overlay/frameworks/base/packages/SettingsProvider/res/values/defaults.xml`:

```xml
<integer name="def_screen_off_timeout">60000</integer>

```

### 2.2 Touch Wake After Screen Off (Touch IC with Gesture Support)

**Scenario:** After the screen turns off and the system sleeps, wake the screen through a gesture such as double-tap. This applies to all touch ICs with gesture support.

**Solution:** During sleep, the gesture IC detects only gestures. When a gesture is recognized, it pulls the interrupt low to wake the system, and the driver reports the gesture as a power key so Android turns on the screen.

This solution can refer to the following link:

### 2.3 Keeping the Screen on in an App

**Scenario:** The screen must not turn off while the app is running.

**Solution:** Declare `FLAG_KEEP_SCREEN_ON` on the foreground window. No permission is required, and it automatically becomes invalid when the window leaves the foreground.

```java
getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
```

Alternatively, write `android:keepScreenOn="true"` on the root View of the layout.

| Declaration | Effect | Permission |
| :--- | :--- | :--- |
| `FLAG_KEEP_SCREEN_ON` | Keep the screen on (recommended) | None |
| `SCREEN_BRIGHT_WAKE_LOCK` | Keeps the screen on; deprecated, foreground only | `WAKE_LOCK` |
| `PARTIAL_WAKE_LOCK` | Only prevents sleep; **does not prevent screen off** | `WAKE_LOCK` |

When the CPU must keep running in the background:

```java
PowerManager.WakeLock wl = getSystemService(PowerManager.class)
        .newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "jaka:run");
wl.acquire(10 * 60 * 1000L);   // Always use a timeout and call release when finished
```

### 2.4 Conditions for the System to Enter Sleep

**Scenario:** Determine exactly when the system enters sleep.

**Solution:** The system sleeps automatically when all of the following conditions are met:

1. The screen is already off.
2. No app holds `PARTIAL_WAKE_LOCK` and no app holds a keep-screen-on declaration in the foreground.
3. No native process holds a wakelock (`/sys/power/wake_lock` is empty).
4. The kernel has no active wake sources and all driver suspend callbacks return normally.

In other words: **if the screen is off and no app or process holds a declaration, the system sleeps.**

**Keeping screen off without sleep persistently:** If the scenario requires never sleeping while keeping the screen off, modify the following.

```java
// PowerManagerService.updateSuspendBlockerLocked()
final boolean needWakeLockSuspendBlocker = true;
```

To restore sleep, the normal setting is as follows:

```java
final boolean needWakeLockSuspendBlocker = ((mWakeLockSummary & WAKE_LOCK_CPU) != 0);
```

### 2.5 Screen Automatically Stays on for 10 Minutes After Repeated Undimming

**Scenario:** The screen dims and the user turns it on again, indicating that someone is still watching. When this happens repeatedly, the system keeps the screen on for 10 minutes for the user, then resumes normal screen-off behavior.

**Solution:** Android 14 includes `ScreenUndimDetector`, which is enabled by default:

- After the screen dims and is turned on again, one occurrence is counted. When **2 occurrences accumulate within 5 minutes**, the system holds `UndimDetectorWakeLock` to keep the screen on for **10 minutes**.
- When the 10 minutes expire or the power key turns the screen off, the lock is released and normal screen-off behavior resumes.

Controlled through DeviceConfig and applied immediately at runtime:

```bash
# Check (null means default: enabled, 10 minutes)
adb shell cmd device_config get attention_manager_service keep_screen_on_enabled

# Disable
adb shell cmd device_config put attention_manager_service keep_screen_on_enabled false

# Restore default (enabled)
adb shell cmd device_config delete attention_manager_service keep_screen_on_enabled
```

Configurable parameters (in the same `attention_manager_service` namespace):

| Key | Default | Meaning |
| :--- | :--- | :--- |
| `keep_screen_on_enabled` | true | Master switch |
| `keep_screen_on_for_millis` | 600000 | Duration to keep the screen on (10 minutes) |
| `undims_required` | 2 | Number of undims required to trigger (1 to 5) |
| `max_duration_between_undims_millis` | 300000 | Maximum interval between two undims (5 minutes) |

For example, to change it to 3 minutes:

```bash
adb shell cmd device_config put attention_manager_service keep_screen_on_for_millis 180000
```

To disable it by default in the firmware, modify `ScreenUndimDetector.java`:

```java
private static final boolean DEFAULT_KEEP_SCREEN_ON_ENABLED = false;   // Originally true
```

## Summary
