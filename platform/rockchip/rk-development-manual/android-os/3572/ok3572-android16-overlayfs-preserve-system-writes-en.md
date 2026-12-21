# OK3572 Android 16 Preserving /system Write Modifications with Overlayfs

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/11/2026 | V1.0 | Initial release |

## Overview

OK3572 Android 16 enables `adb remount` through `overlayfs`, which temporarily mounts `/system` as read-write. In `adb shell`, you can create files and write content under `/system` normally. However, after a device reboot, files added under `/system` are lost.

After the modification, the overlay dm node is created normally and changes to the overlay upper layer are preserved.

## Problem Description

```bash
# Write to the file
ok3572_c:/ # echo 123 > /system/123
ok3572_c:/ # cat  /system/123
123

# Restart the device
PS D:\software\platform-tools> .\adb reboot

# Check after reboot, the files are gone.
ok3572_c:/ $ cat  /system/123
cat: /system/123: No such file or directory
```

Previously, you could only read previously written content after remounting again.

```bash
PS D:\software\platform-tools> .\adb remount
AVB verification is disabled, disabling verity state may have no effect
Using overlayfs for /system
Using overlayfs for /vendor
...
Overlayfs enabled.
Remount succeeded
Now reboot your device for settings to take effect

PS D:\software\platform-tools> .\adb shell
ok3572_c:/ # cat  /system/123
123
ok3572_c:/ #
```

After reboot, the overlay upper-layer changes were not preserved, the upper-layer dm device node was not created normally, and overlay changes could not be loaded.

## Modification Method

Modify `system/core/fs_mgr/fs_mgr_overlayfs_control.cpp` as follows:

Change the parameter passed to `init()` from the device basename to the full device path, so that first-stage init goes through `BlockDevInitializer::initDmDevice()` to create the dm device node normally.

```bash
system/core/fs_mgr/fs_mgr_overlayfs_control.cpp:910:

  -        init({android::base::Basename(device)});
  +        // Use the full device path so that first-stage init routes it through
  +        // BlockDevInitializer::InitDmDevice(). The basename form ("dm-N") only
  +        // reaches InitRequiredDevices(), whose uevent handling here skips
  +        // non-boot-controller events (dm devices live under /sys/devices/virtual),
  +        // so the /dev/block/dm-N node would never be created.
  +        init({device});
```

![Modified code](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3572/ok3572-android16-overlayfs-preserve-system-writes-en/1795146146784_a72e978f_06f1_4682_b1fd_0235ff475927.png)

After the modification, rebuild the full firmware and flash it to the development board. For build operations, refer to [04_Android System Build](https://forlinx-book.yuque.com/rh74yu/ok3572/gtng47hmlo17077u).

## Verification

```bash
# 1. adb shell Access the device and write the test file to /system
PS D:\software\platform-tools> .\adb shell
ok3572_c:/ # echo 123 > /system/123
ok3572_c:/ # cat  /system/123
123

# 2. Log out and restart the device
ok3572_c:/ # exit
PS D:\software\platform-tools> .\adb reboot

# 3. Once the restart is complete, return to the shell to verify the files
PS D:\software\platform-tools> .\adb shell
ok3572_c:/ $ cat  /system/123
123
```
