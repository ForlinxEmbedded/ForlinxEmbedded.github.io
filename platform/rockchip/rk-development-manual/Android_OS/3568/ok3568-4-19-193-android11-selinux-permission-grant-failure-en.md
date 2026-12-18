# OK3568 4.19.193 Android 11 SELinux Permission Grant Failure After Adding Permissions

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 16/11/2024 | V1.0 | Initial release |

## Overview

This guide provides a solution to the problem that permissions fail to be granted after adding SELinux permissions.

## 1. Symptom

We encountered an AVC error today, as shown below:

```diff
W Thread-635: type=1400 audit(0.0:750): avc: denied { write read} for name="ttyS4" dev="tmpfs" ino=11573 scontext=u:r:untrusted_app:s0:c125,c256,c512,c768 tcontext=u:object_r:serial_device:s0 tclass=chr_file permissive=0 app=com.napko.aaa.bbbb.ccc
```

The customer wants to use their own third-party app to access (read/write) the serial port. It works after `setenforce 0`.

## 2. Troubleshooting

So we used `audio2allow` to add rules under vendor:

```diff
diff --git a/rockchip/common/sepolicy/vendor/untrusted_app.te b/rockchip/common/sepolicy/vendor/untrusted_app.te
index a60b667..7e97b55 100644
--- a/rockchip/common/sepolicy/vendor/untrusted_app.te
+++ b/rockchip/common/sepolicy/vendor/untrusted_app.te
@@ -3,6 +3,7 @@ allow untrusted_app  ota_data_file:dir rw_dir_perms;
allow untrusted_app  ota_data_file:file rw_file_perms;
allow untrusted_app  userdata_block_device:blk_file { getattr };
allow untrusted_app  oemfs:file {execmod};
+allow untrusted_app  serial_device:chr_file { open write read ioctl };
```

Compilation and verification still failed (NG); only the `read` permission passed, but there is still no `write` permission. The issue persists.

```diff
W Thread-635: type=1400 audit(0.0:750): avc: denied { write } for name="ttyS4" dev="tmpfs" ino=11573 scontext=u:r:untrusted_app:s0:c125,c256,c512,c768 tcontext=u:object_r:serial_device:s0 tclass=chr_file permissive=0 app=com.napko.aaa.bbbb.ccc
```

Query the TE files of the customer's app and `ttyS4` on the command line:

```diff
130|ok3568_r:/ # ps -efZ |grep napko
u:r:untrusted_app:s0:c125,c256,c512,c768 u0_a125 2462 263 42 06:53:39 ?    00:06:09 com.napko.aaa.bbbb.ccc

ok3568_r:/ # ls -Z /dev/ttyS4
u:object_r:serial_device:s0 /dev/ttyS4
```

We found that after `s0` there is a string `c125,c256,c512,c768`, meaning the security levels of the two are different. So we thought the `write` permission might be stricter than `read`.

We searched online to see whether others had a similar situation and found some; their solution is as follows:

```diff
type serial_device, dev_type, mlstrustedobject;
```

We tried it and it worked. Looking at the code, it simply adds some attributes to `serial_device`. But even with this added, the security levels of the two are still different. So we checked the MLS-related rules in the source code and found this description:

Source path: `system/sepolicy/private/mls`

```diff
# Read operations: Subject must dominate object unless the subject
# or the object is trusted.
...

mlsconstrain { file lnk_file sock_file chr_file blk_file } { read getattr execute }
	     (t2 == app_data_file or t2 == privapp_data_file or t2 == appdomain_tmpfs or 
         l1 dom l2 or t1 == mlstrustedsubject or t2 == mlstrustedobject);

# Write operations: Subject must be equivalent to the object unless the
# subject or the object is trusted.
...

mlsconstrain { file lnk_file sock_file chr_file blk_file } { write setattr append unlink link rename }
	     (t2 == app_data_file or t2 == privapp_data_file or t2 == appdomain_tmpfs or 
         l1 eq l2 or t1 == mlstrustedsubject or t2 == mlstrustedobject);
...
```

Here we can see that to obtain `read` permission, one of the following conditions must be met:

```diff
(t2 == app_data_file or t2 == privapp_data_file or t2 == appdomain_tmpfs or 
         l1 dom l2 or t1 == mlstrustedsubject or t2 == mlstrustedobject);
```

One of the conditions is `l1 dom l2`, meaning the subject's security level must be ≥ the object's security level. The customer's third-party app satisfies this (`s0:c125,c256,c512,c768 > s0`), so our `allow` request for `read` permission succeeded. But to request `write` permission, the conditions are not enough; one of the following must be satisfied:

```diff
(t2 == app_data_file or t2 == privapp_data_file or t2 == appdomain_tmpfs or 
         l1 eq l2 or t1 == mlstrustedsubject or t2 == mlstrustedobject);
```

We can see that the difference between read and write is `l1 dom l2` versus `l1 eq l2`, meaning the two security levels must be exactly equal. This condition is not met, so we use another condition instead: we give the object the `mlstrustedobject` attribute to achieve the same goal, just like the solution above.

## 3. Consolidated Patch

This approach may cause some GMS to fail. If you have a better method, please share it.

```diff
#device
diff --git a/rockchip/common/sepolicy/vendor/untrusted_app.te b/rockchip/common/sepolicy/vendor/untrusted_app.te
index a60b667..7e97b55 100644
--- a/rockchip/common/sepolicy/vendor/untrusted_app.te
+++ b/rockchip/common/sepolicy/vendor/untrusted_app.te
@@ -3,6 +3,7 @@ allow untrusted_app  ota_data_file:dir rw_dir_perms;
allow untrusted_app  ota_data_file:file rw_file_perms;
allow untrusted_app  userdata_block_device:blk_file { getattr };
allow untrusted_app  oemfs:file {execmod};
+allow untrusted_app  serial_device:chr_file { open write read ioctl };
#system
diff --git a/sepolicy/prebuilts/api/30.0/public/device.te b/sepolicy/prebuilts/api/30.0/public/device.te
index 32563d6..f5b22f8 100644
--- a/sepolicy/prebuilts/api/30.0/public/device.te
+++ b/sepolicy/prebuilts/api/30.0/public/device.te
@@ -35,7 +35,7 @@ type null_device, dev_type, mlstrustedobject;
type random_device, dev_type, mlstrustedobject;
type secure_element_device, dev_type;
type sensors_device, dev_type;
-type serial_device, dev_type;
+type serial_device, dev_type, mlstrustedobject;
type socket_device, dev_type;
type owntty_device, dev_type, mlstrustedobject;
type tty_device, dev_type;
diff --git a/sepolicy/public/device.te b/sepolicy/public/device.te
index 32563d6..f5b22f8 100644
--- a/sepolicy/public/device.te
+++ b/sepolicy/public/device.te
@@ -35,7 +35,7 @@ type null_device, dev_type, mlstrustedobject;
type random_device, dev_type, mlstrustedobject;
type secure_element_device, dev_type;
type sensors_device, dev_type;
-type serial_device, dev_type;
+type serial_device, dev_type, mlstrustedobject;
type socket_device, dev_type;
type owntty_device, dev_type, mlstrustedobject;
type tty_device, dev_type;
```
