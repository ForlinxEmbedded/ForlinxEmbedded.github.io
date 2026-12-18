# OK3568 4.19.193 Android 11 SELinux Application Permission Issues

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/03/2025 | V1.0 | Initial release |

## Overview

This guide resolves the issue where a customer's application cannot run on the development board unless the firewall is disabled with `setenforce 0`.

## Introduction

Some Android applications created by customers need to access certain nodes in the source code. After installing the APK on the OK3568 development board, the application runs normally if the firewall is disabled with `su` and `setenforce 0`, but with the firewall enabled, it cannot retrieve node data and therefore cannot run.

## Procedure

### Checking the Debug Serial Output

Check the debug serial output; you can see permission issues of the following type:

```plain
[    4.109643] audit: type=1107 audit(1741655620.506:3): pid=1 uid=0 auid=4294967295 ses=4294967295 subj=u:r:init:s0 msg='avc:  denied  { read } for property=persist.sys.adb_enable pid=0 uid=0 gid=0 scontext=u:r:vendor_init:s0 tcontext=u:object_r:system_prop:s0 tclass=file permissive=1'
[    4.110665] audit: type=1107 audit(1741655620.506:4): pid=1 uid=0 auid=4294967295 ses=4294967295 subj=u:r:init:s0 msg='avc:  denied  { read } for property=flash.success pid=0 uid=0 gid=0 scontext=u:r:vendor_init:s0 tcontext=u:object_r:default_prop:s0 tclass=file permissive=1'
[    6.406500] type=1400 audit(1741655622.803:9): avc: denied { setattr } for comm="init" name="nfc" dev="mmcblk2p14" ino=90 scontext=u:r:vendor_init:s0 tcontext=u:object_r:system_data_file:s0 tclass=dir permissive=1
[   11.216695] type=1400 audit(1741655627.613:254): avc: denied { open } for comm="getprop" path="/dev/__properties__/u:object_r:adbd_prop:s0" dev="tmpfs" ino=10931 scontext=u:r:shell:s0 tcontext=u:object_r:adbd_prop:s0 tclass=file permissive=1
[   11.216959] type=1400 audit(1741655627.613:255): avc: denied { getattr } for comm="getprop" path="/dev/__properties__/u:object_r:adbd_prop:s0" dev="tmpfs" ino=10931 scontext=u:r:shell:s0 tcontext=u:object_r:adbd_prop:s0 tclass=file permissive=1
[   11.217111] type=1400 audit(1741655627.613:256): avc: denied { map } for comm="getprop" path="/dev/__properties__/u:object_r:adbd_prop:s0" dev="tmpfs" ino=10931 scontext=u:r:shell:s0 tcontext=u:object_r:adbd_prop:s0 tclass=file permissive=1
```

Let us analyze one of the six messages above:

```text
[    4.109643] audit: type=1107 audit(1741655620.506:3): pid=1 uid=0 auid=4294967295 ses=4294967295 subj=u:r:init:s0 msg='avc:  denied  { read } for property=persist.sys.adb_enable pid=0 uid=0 gid=0 scontext=u:r:vendor_init:s0 tcontext=u:object_r:system_prop:s0 tclass=file permissive=1'
```

**Explanation of the error:**

- Missing permission: `{ read }`
- Who lacks the permission: `scontext=u:r:vendor_init:s0`
- Which file the permission is missing for: `tcontext=u:object_r:system_prop:s0`
- File type: `tclass=file`

Full meaning: the `vendor_init` process lacks `read` permission on a `file` of type `system_prop`.

That is, in the `vendor_init.te` file, add `allow vendor_init system_prop:file { read };`.

### Solution

Search the Android source code for the `vendor_init.te` file:

```plain
forlinx@ubuntu:~/3568/OK3568-android11-source$ find ./ -name vendor_init.te
./hardware/google/pixel-sepolicy/mm/vendor_init.te
./hardware/google/pixel-sepolicy/sota_app/system_ext/vendor_init.te
./device/generic/goldfish/sepolicy/common/vendor_init.te
./device/rockchip/rk356x/sepolicy_ebook/vendor_init.te
./device/rockchip/rk356x/sepolicy_vendor/vendor_init.te
./device/rockchip/rk356x_box/sepolicy_vendor/vendor_init.te
./device/rockchip/common/sepolicy/vendor/vendor_init.te
./system/sepolicy/prebuilts/api/29.0/private/vendor_init.te
./system/sepolicy/prebuilts/api/29.0/public/vendor_init.te
./system/sepolicy/prebuilts/api/28.0/private/vendor_init.te
./system/sepolicy/prebuilts/api/28.0/public/vendor_init.te
./system/sepolicy/prebuilts/api/30.0/private/vendor_init.te
./system/sepolicy/prebuilts/api/30.0/public/vendor_init.te
./system/sepolicy/private/vendor_init.te
./system/sepolicy/public/vendor_init.te
```

Select the `vendor_init.te` file under the `device/rockchip/common/sepolicy/` path and modify it:

```plain
forlinx@ubuntu:~/3568/OK3568-android11-source$ vi device/rockchip/common/sepolicy/vendor/vendor_init.te
Add:
allow vendor_init system_data_file:dir { setattr };
allow vendor_init system_prop:file { read };
allow vendor_init default_prop:file { read };
```

Similarly, referring to the message in section 2.1, modify the `shell.te` file:

```plain
forlinx@ubuntu:~/3568/OK3568-android11-source$ vi device/rockchip/common/sepolicy/vendor/shell.te
Add:
allow shell adbd_prop:file { open getattr map };
```

## Building and Flashing

```plain
forlinx@ubuntu:~/3568/OK3568-android11-source$ source build/envsetup.sh
forlinx@ubuntu:~/3568/OK3568-android11-source$ lunch ok3568_r-userdebug
forlinx@ubuntu:~/3568/OK3568-android11-source$ make installclean
forlinx@ubuntu:~/3568/OK3568-android11-source$ ./build.sh -UKAup
```

Run `make installclean` and then rebuild for the changes to take effect.

## Errors During Compilation

### Error 1:

![Compilation error 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-selinux-application-permission-issues-en/1741829133390_8f074dbc_56b6_4904_b213_9ef772178c1e.png)

```text
libsepol.report_failure: neverallow on line 892 of system/sepolicy/public/domain.te (or line 12741 of policy.conf) violated by allow vendor_init system_data_file:dir { setattr };
libsepol.check_assertions: 1 neverallow failures occurred
Error while expanding policy
```

**Cause:**

The `vendor_init` process tries to perform a `setattr` operation on the `system_data_file` directory, but this operation is forbidden by the `neverallow` rule.

Purpose of the `neverallow` rule: `neverallow` rules are used to ensure that certain operations are never allowed.

```plain
forlinx@ubuntu:~/3568/OK3568-android11-source$ vi system/sepolicy/public/domain.te +892
full_treble_only(`
  # vendor domains may only access dirs in /data/vendor, never core_data_file_types
  neverallow {
    domain
    -appdomain # TODO(b/34980020) remove exemption for appdomain
    -coredomain
    -data_between_core_and_vendor_violators # TODO(b/34980020) Remove once all violators have been cleaned up
    } {
      system_data_file # default label for files on /data. Covered below
    }:dir ~{ getattr search };
')
```

All subjects of type `domain` (except `appdomain`, `coredomain`, and `data_between_core_and_vendor_violators`) are not allowed to read or write `system_data_file`.

**Solution:**

Add the following at the location above:

```plain
full_treble_only(`
  # vendor domains may only access dirs in /data/vendor, never core_data_file_types
  neverallow {
    domain
    -appdomain # TODO(b/34980020) remove exemption for appdomain
    -coredomain
    -data_between_core_and_vendor_violators # TODO(b/34980020) Remove once all violators have been cleaned up
    -vendor_init
    } {
      system_data_file # default label for files on /data. Covered below
    }:dir ~{ getattr search };
')
```

### Error 2:

![Compilation error 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-selinux-application-permission-issues-en/1741830432993_d0b87a00_718b_4413_b8a9_ffc064f40c43.png)

```text
Files system/sepolicy/prebuilts/api/30.0/public/domain.te and system/sepolicy/public/domain.te differ
```

**Cause:**

The contents of `system/sepolicy/prebuilts/api/30.0/public/domain.te` and `system/sepolicy/public/domain.te` are inconsistent.

**Solution:**

Modify `system/sepolicy/prebuilts/api/30.0/public/domain.te` exactly as `system/sepolicy/public/domain.te` was modified:

```plain
forlinx@ubuntu:~/3568/OK3568-android11-source$ vi system/sepolicy/prebuilts/api/30.0/public/domain.te +892
full_treble_only(`
  # vendor domains may only access dirs in /data/vendor, never core_data_file_types
  neverallow {
    domain
    -appdomain # TODO(b/34980020) remove exemption for appdomain
    -coredomain
    -data_between_core_and_vendor_violators # TODO(b/34980020) Remove once all violators have been cleaned up
    -vendor_init
    } {
      system_data_file # default label for files on /data. Covered below
    }:dir ~{ getattr search };
')
```

## Same Permission Problem Still Occurs After Modifying Permissions

If, after following the above changes, the same error still occurs, the modified permission has not taken effect. You can grant full permissions directly in the permission file:

```plain
forlinx@ubuntu:~/3568/OK3568-android11-source$ vi device/rockchip/common/sepolicy/vendor/vendor_init.te

permissive vendor_init;
```

## Verifying on the Development Board

Reflash the successfully compiled image into the development board for verification. When there are no more permission errors, open the application and you will find that the permission problem is gone.

> **Note:** Permission errors do not all appear at once. Often, after fixing one batch and trying again, a second batch appears, so the modification process requires care and patience.
