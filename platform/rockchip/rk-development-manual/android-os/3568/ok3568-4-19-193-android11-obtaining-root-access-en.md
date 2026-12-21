# OK3568 4.19.193 Android 11 Obtaining Root Access

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Obtaining Root Access on Android

Reference materials and test program location:
![Reference materials](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-obtaining-root-access-en/1719540620510_a28023d0_8ad1_47c7_878c_beec7299af09.png)

## 1. Build the Userdebug Version

## 2. Disable SELinux

Modify the configuration according to the red text below.

Source: `device/rockchip/common/BoardConfig.mk`

```makefile
BOARD_MKBOOTIMG_ARGS :=
BOARD_PREBUILT_DTBOIMAGE ?= $(TARGET_DEVICE_DIR)/dtbo.img
BOARD_ROCKCHIP_VIRTUAL_AB_ENABLE ?= false
BOARD_SELINUX_ENFORCING ?= false
```

`false` disables it; `true` enables it.

## 3. Comment Out the User Group Permission Check

Comment out the following two lines.

Source: `system/extras/su/su.cpp`

```cpp
int main(int argc, char** argv) {
    // uid_t current_uid = getuid();
    // if (current_uid != AID_ROOT && current_uid != AID_SHELL) error(1, 0, "not allowed");
    // Handle -h and --help.
    ++argv;
```

## 4. Grant Root Permission to the Su File by Default

(1) Source: `system/core/libcutils/fs_config.cpp`

```cpp
static const struct fs_path_config android_files[] = {
    // ...
    // the following two files are INTENTIONALLY set-uid, but they
    // are NOT included on user builds.
    { 06755, AID_ROOT, AID_ROOT, 0, "system/xbin/procmem" },
    { 06755, AID_ROOT, AID_SHELL, 0, "system/xbin/su" },
    // the following files have enhanced capabilities and ARE included
    // in user builds.
```

(2) Source: `frameworks/base/core/jni/com_android_internal_os_Zygote.cpp`

```cpp
static void DropCapabilitiesBoundingSet(fail_fn_t fail_fn) {
/*
  for (int i = 0; prctl(PR_CAPBSET_READ, i, 0, 0, 0) >= 0; i++) {;
    if (prctl(PR_CAPBSET_DROP, i, 0, 0, 0) == -1) {
      if (errno == EINVAL) {
        ALOGE("prctl(PR_CAPBSET_DROP) failed with EINVAL. Please verify "
              "your kernel is compiled with file capabilities support");
      } else {
        fail_fn(CREATE_ERROR("prctl(PR_CAPBSET_DROP, %d) failed: %s", i, strerror(errno)));
      }
    }
  }
*/
}
```

(3) Source: `kernel/security/commoncap.c`

```c
static int cap_prctl_drop(unsigned long cap)
{
    struct cred *new;
/*
    if (!ns_capable(current_user_ns(), CAP_SETPCAP))
        return -EPERM;
    if (!cap_valid(cap))
        return -EINVAL;
*/
    new = prepare_creds();
    if (!new)
        return -ENOMEM;
    cap_lower(new->cap_bset, cap);
    return commit_creds(new);
}
```

## 5. Completing the Build and Flashing

After a full build and flash, you can install `RootChecker.apk` to check whether Android has obtained root access.

If it shows "Root check pass", root access has been obtained.
