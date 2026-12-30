# OKA40I File System Interface Application Note (Linux 5.10)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 5.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/05/2026 | V1.0 | Initial Version |

## Overview

This document introduces how to use GPIO on the OKA40i-C development board; users can refer to it for operation.

## I. Changing the Root Partition Size to 4 GB

### 1. Modifying the Partition Table

```text
diff --git a/device/config/chips/a40i_h/configs/OKA40i-C/buildroot/sys_partition.fex b/device/config/chips/a40i_h/configs/OKA40i-C/buildroot/sys_partition.fex
index e1fc8de8..6c696d3b 100755
--- a/device/config/chips/a40i_h/configs/OKA40i-C/buildroot/sys_partition.fex
+++ b/device/config/chips/a40i_h/configs/OKA40i-C/buildroot/sys_partition.fex
@@ -60,16 +60,16 @@ size = 16384
 [partition]
     name         = rootfsA
     ;size         = 524288
-    size         = 786432 
+    size         = 8388608 
     downloadfile = "rootfs.fex"
     user_type    = 0x8000

-[partition]
-    name         = rootfsB
+;[partition]
+;    name         = rootfsB
;size         = 524288
-    size         = 786432
-    downloadfile = "rootfs.fex"
-    user_type    = 0x8000
+ ;   size         = 786432
+  ;  downloadfile = "rootfs.fex"
+   ; user_type    = 0x8000

[partition]
name         = private
```

### 2. Adding the resizefs Tool

1. Select `BR2_PACKAGE_E2FSPROGS_RESIZE2FS=y` in Buildroot to build this tool into the file system; after a full build, run the following two commands.

OKA40i-linux-sdk/buildroot/buildroot-202205$ make e2fsprogs-dirclean, 

OKA40i-linux-sdk/buildroot/buildroot-202205$ make e2fsprogs

2. Change `BR2_TARGET_ROOTFS_EXT2_SIZE` to `4G`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-file-system-interface/1774919271510_49671f1a_c3a8_4bb7_96c6_306906de0cd3.png)

### 3. Adding the Space Expansion Script

Place `S99rootfs_resize` in `OKA40i-linux-sdk/buildroot/config/buildroot/custom/etc/init.d` and grant execute permission.

```text
#!/bin/sh

case "$1" in
start)
# Using the fixed by-name path is safest because it automatically points to the correct mmcblk0pX
if [ -x /sbin/resize2fs ]; then
echo "Auto resizing rootfs to fill 4GB partition..."
/sbin/resize2fs /dev/by-name/rootfsA
fi
;;
stop)
;;
*)
exit 0
;;
esac
```

### 4. Testing

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-file-system-interface/1774921001945_33dab489_b247_4ce7_b81e_b0d34ac7aeb8.png)
