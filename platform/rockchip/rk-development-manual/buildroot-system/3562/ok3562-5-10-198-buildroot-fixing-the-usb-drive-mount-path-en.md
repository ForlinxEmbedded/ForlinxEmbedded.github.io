# OK3562 5.10.198 Buildroot Fixing the USB Drive Mount Path

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/10/2025 | V1.0 | Initial release |

## Issue

A USB drive is automatically mounted to `/run/media/sda1` (the mount point is generated dynamically from the device name, so the path is not fixed). After unplugging and replugging, a new mount point is created while the old directory under `/run/media/` remains. Repeated plug/unplug cycles leave more and more leftover directories.

## Modification Method

The issue before the modification:

![Residual USB drive mount directories](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-fixing-the-usb-drive-mount-path-en/1793677676480_726c8d86_f88c_4e4f_af9d_d54a90e94e48.jpeg)

The `add`, `remove`, and `change` events in the udev rule `automount.rules` call the `mount.sh` script, so the original `mount.sh` must be modified:

```text
diff --git a/buildroot/board/forlinx/ok3562/fs-overlay/etc/udev/scripts/mount.sh b/buildroot/board/forlinx/ok3562/fs-overlay/etc/udev/scripts/mount.sh
index fceecf5e9..6a2708096 100755
--- a/buildroot/board/forlinx/ok3562/fs-overlay/etc/udev/scripts/mount.sh
+++ b/buildroot/board/forlinx/ok3562/fs-overlay/etc/udev/scripts/mount.sh
@@ -71,12 +71,23 @@ fi
 
 
 if [ "$ACTION" = "remove" ] || [ "$ACTION" = "change" ] && [ -x "$UMOUNT" ] && [ -n "$DEVNAME" ]; then
-	for mnt in `cat /proc/mounts | grep "$DEVNAME" | cut -f 2 -d " " `
-	do
-		$UMOUNT $mnt
-	done
-
-	# Remove empty directories from auto-mounter
-	name="`basename "$DEVNAME"`"
-	test -e "/tmp/.automount-$name" && rm_dir "/run/media/$name"
+        name="`basename "$DEVNAME"`"
+
+        /bin/fuser -k -m "/run/media/$name" > /dev/null 2>&1
+
+        sleep 0.2
+
+        for mnt in `cat /proc/mounts | grep "$DEVNAME" | cut -f 2 -d " " `
+        do
+
+                /bin/fuser -k -m $mnt > /dev/null 2>&1
+
+                $UMOUNT $mnt
+        done
+
+        /bin/umount -l "/run/media/$name" > /dev/null 2>&1
+
+        # Remove empty directories from auto-mounter
+        test -e "/tmp/.automount-$name" && rm_dir "/run/media/$name"
 fi
```

After this change, no new mount points are created no matter how many times the drive is hot-plugged; the mount path stays fixed. [mount.sh](https://forlinx-book.yuque.com/attachments/yuque/0/2026/sh/58711201/1793678052690-8faee2d7-84ea-4492-9845-093b856e8d84.sh)
