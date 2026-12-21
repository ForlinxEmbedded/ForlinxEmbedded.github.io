# OK3506 6.1.99 Buildroot Modifying the fstab File in Source for NAND Firmware

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 16/01/2026 | V1.0 | Initial release |

**Test version: OK3506 Release Version 3**

## Issue Description

The NAND version of the firmware has a read-only root filesystem, but the `userdata` folder in the root directory is writable. Customers may have requirements for the writable folder, such as its name.

In the Buildroot build environment of the RK3506 (Rockchip) platform, attempting to replace `/etc/fstab` in the root filesystem through the standard **Board Overlay** mechanism (placing a custom file under `board/forlinx/ok3506/fs-overlay-nand/etc/`) completes without build errors. However, after flashing, `/etc/fstab` in the filesystem is still the system-generated default and the custom modification has no effect.

**This document solves the problem of replacing the `/etc/fstab` file in the source tree, so the writable folder name can be customized.**

## Cause Analysis

Core reason: after the custom script is added, a post-processing script provided by the vendor overwrites `/etc/fstab` a second time.

The Buildroot compile log shows:

```text
# 1. The overlay copy runs first (your custom fstab is now in the target directory)
2026-01-15T22:48:46 >>>    Copying overlay board/forlinx/ok3506/fs-overlay-nand/

# ... intermediate steps ...

# 2. The vendor script 30-fstab.sh runs afterwards
2026-01-15T22:48:48 >>> Running 30-fstab.sh for .../target (buildroot init=busybox)...

# 3. The script prints that it is rewriting fstab (overwriting your file)
Fixing up /etc/fstab...
```

The `device/rockchip/common/post-hooks/30-fstab.sh` script force-regenerates fstab and erases the overlay modification.

Note: `lrwxrwxrwx 1 forlinx forlinx 24 Nov 20 17:11 device/rockchip/common/post-hooks/30-fstab.sh -> ../scripts/post-fstab.sh`

The actual script path is `device/rockchip/common/scripts/post-fstab.sh`.

## Solution

Use a script tag. Modify the custom source file by adding a specific comment marker as the first line of `buildroot/board/forlinx/ok3506/fs-overlay-nand/etc/fstab`:

```text
# FORLINX_CUSTOM_FSTAB	  // Added tag; detection and handling for this tag is added in post-fstab.sh
# <file system> <mount pt>      <type>  <options>       <dump>  <pass>
/dev/root       /               auto    rw,noauto       0       1
tmpfs           /tmp            tmpfs   mode=1777       0       0
tmpfs           /run            tmpfs   mode=0755,nosuid,nodev  0       0
tmpfs           /var/log        tmpfs   mode=0755,nosuid,nodev  0       0
proc    /proc   proc    defaults        0 0
devtmpfs        /dev    devtmpfs        defaults        0 0
devpts  /dev/pts        devpts  mode=0620,ptmxmode=0000,gid=5   0 0
tmpfs   /dev/shm        tmpfs   nosuid,nodev,noexec     0 0
sysfs   /sys    sysfs   nosuid,nodev,noexec     0 0
configfs        /sys/kernel/config      configfs        defaults        0 0
debugfs /sys/kernel/debug       debugfs defaults        0 0
pstore  /sys/fs/pstore  pstore  nosuid,nodev,noexec     0 0
PARTLABEL=oem   /oem    ubi     defaults        0 2
PARTLABEL=userdata      /work   ubi     defaults        0 2    // Modified: mount userdata to the work directory
```

Modify the vendor script `device/rockchip/common/post-hooks/30-fstab.sh` by adding detection logic at the top of the file:

```text
diff --git a/device/rockchip/common/scripts/post-fstab.sh b/device/rockchip/common/scripts/post-fstab.sh
index 4d8a1501a..3d094c55f 100755
--- a/device/rockchip/common/scripts/post-fstab.sh
+++ b/device/rockchip/common/scripts/post-fstab.sh
@@ -2,6 +2,12 @@
 
 source "${RK_POST_HELPER:-$(dirname "$(realpath "$0")")/../post-hooks/post-helper}"
 
+TARGET_FSTAB="$TARGET_DIR/etc/fstab"
+if [ -f "$TARGET_FSTAB" ] && grep -q "FORLINX_CUSTOM_FSTAB" "$TARGET_FSTAB"; then
+    message "[CUSTOM FSTAB] Custom fstab from Overlay detected (signature present), skipping auto-generation."
+    exit 0
+fi
+
 FSTAB="$TARGET_DIR/etc/fstab"
 
 fixup_root()
```

If a custom file with the tag is detected, the vendor's auto-generation logic is skipped and the custom fstab is used. After the change, the script prints a message and exits with `exit 0` (success) as soon as it detects the custom file, and no longer runs the overwrite logic. The log should contain:

```text
Running 30-fstab.sh ...

[CUSTOM FSTAB] Custom fstab from Overlay detected (signature present), skipping auto-generation.

Running build.sh - post-rootfs succeeded.
```

To mount `userdata` to `work` (a custom folder), besides changing the fstab file, you must also create the corresponding folder in the overlay. Without the target folder, the system reports `mount: /work: mount point does not exist` at boot.

![Mount point does not exist error](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-modifying-the-fstab-file-in-source-for-nand-firmware-en/1768528352551_3e7eba54_36c7_4d73_83c8_2df7029c5d4b.png)

After completing the above steps, rebuild the filesystem, flash the board, and test.

![Custom mount path verified](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-modifying-the-fstab-file-in-source-for-nand-firmware-en/1768528364541_dc2de532_90b9_4a1d_b83e_ed60737e4d8f.png)

The modification is successful.

## Fixing SSH Login Failure

After the steps above, mounting the `userdata` partition to the `work` directory prevents SSH login; the log shows:

```text
mkdir: cannot create directory '/userdata/etc': Read-only file system

ssh-keygen: generating new host keys: RSA Could not save your private key in /userdata/etc/ssh/ssh_host_rsa_key.XXXX7XGypS: No such file or directory

ssh-keygen: generating new host keys: ECDSA Could not save your private key in /userdata/etc/ssh/ssh_host_ecdsa_key.XXXXlJobRM: No such file or direct

ssh-keygen: generating new host keys: ED25519 Could not save your private key in /userdata/etc/ssh/ssh_host_ed25519_key.XXXXYw6ytr: No such file or di

Starting sshd: Unable to load host key: /work/etc/ssh/ssh_host_rsa_key

Unable to load host key: /work/etc/ssh/ssh_host_ecdsa_key

Unable to load host key: /work/etc/ssh/ssh_host_ed25519_key

sshd: no hostkeys available -- exiting.
```

Investigation shows the following modifications are required.

1. Modify `buildroot/board/forlinx/ok3506/fs-overlay-nand/etc/init.d/S50sshd`:

```text
diff --git a/buildroot/board/forlinx/ok3506/fs-overlay-nand/etc/init.d/S50sshd b/buildroot/board/forlinx/ok3506/fs-overlay-nand/etc/init.d/S50sshd
index 91eab1787..a050a3a16 100755
--- a/buildroot/board/forlinx/ok3506/fs-overlay-nand/etc/init.d/S50sshd
+++ b/buildroot/board/forlinx/ok3506/fs-overlay-nand/etc/init.d/S50sshd
@@ -10,8 +10,8 @@ umask 077
 
 start() {
        # Create any missing keys
-       mkdir -p /userdata/etc/ssh/
-       /usr/bin/ssh-keygen -A -f /userdata
+       mkdir -p /work/etc/ssh/
+       /usr/bin/ssh-keygen -A -f /work
 
        printf "Starting sshd: "
        /usr/sbin/sshd
```

2. Modify `buildroot/board/forlinx/ok3506/fs-overlay-nand/etc/ssh/sshd_config`:

```text
diff --git a/buildroot/board/forlinx/ok3506/fs-overlay-nand/etc/ssh/sshd_config b/buildroot/board/forlinx/ok3506/fs-overlay-nand/etc/ssh/sshd_config
index 03f81a6dd..ed1919ce3 100644
--- a/buildroot/board/forlinx/ok3506/fs-overlay-nand/etc/ssh/sshd_config
+++ b/buildroot/board/forlinx/ok3506/fs-overlay-nand/etc/ssh/sshd_config
@@ -15,9 +15,9 @@
 #ListenAddress 0.0.0.0
 #ListenAddress ::
 
-HostKey /userdata/etc/ssh/ssh_host_rsa_key
-HostKey /userdata/etc/ssh/ssh_host_ecdsa_key
-HostKey /userdata/etc/ssh/ssh_host_ed25519_key
+HostKey /work/etc/ssh/ssh_host_rsa_key
+HostKey /work/etc/ssh/ssh_host_ecdsa_key
+HostKey /work/etc/ssh/ssh_host_ed25519_key
 
 # Ciphers and keying
 #RekeyLimit default none
```

After these changes, rebuild the filesystem, flash, and test. The log shows the following and SSH works normally:

```text
ssh-keygen: generating new host keys: RSA ECDSA ED25519

Starting sshd: OK
```

## Fixing the Boot Auto-Start Script

By default, the auto-start script path specified in `/etc/init.d/S90autorun.sh` is:

![Default auto-start script path](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-modifying-the-fstab-file-in-source-for-nand-firmware-en/1768988337240_32f7ebba_21e5_4df9_8ab0_3cf908476bd5.png)

After changing the default mount path, `userdata` here must also be changed to the target mount path. The file to modify is `OK3506-linux-source/buildroot/board/forlinx/ok3506/fs-overlay-nand/etc/init.d/S90autorun.sh`. Rebuild the filesystem and flash to test after the change.
