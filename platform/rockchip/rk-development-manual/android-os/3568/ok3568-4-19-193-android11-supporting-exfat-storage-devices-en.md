# OK3568 4.19.193 Android 11 Supporting EXFAT-format Storage Devices

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/12/2025 | V1.0 | Initial release |

## Requirement Background

The current Android 11 system only supports FAT32-format external storage devices. However, devices larger than 32 GB cannot be formatted as FAT32, so this guide provides a method for Android 11 to support EXFAT-format storage devices.

## 1. Attachments

- [external.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45201767/1765528177832-a662ecb4-edc2-440d-9bfe-2af092f06964.zip): place the folder from the archive under `OK3568-android11-source/external`.
- [kernel_fs.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45201767/1765528181880-d22a1956-1c02-49d6-b3ea-a319aa4f616e.zip): place the folder from the archive under `OK3568-android11-source/kernel/fs`.

## 2. Build Procedure

1. Place all folders from the attachment archives under the corresponding source paths.
2. Modify the source code as follows:

```diff
diff --git a/device/rockchip/common/device.mk b/device/rockchip/common/device.mk
index 13b4871f70..f8637296e9 100644
--- a/device/rockchip/common/device.mk
+++ b/device/rockchip/common/device.mk
@@ -813,6 +813,13 @@ PRODUCT_PROPERTY_OVERRIDES += \
     ro.factory.storage_suppntfs=false
 endif
 
+#######################################################
+#build system support exfat
+########################################################
+# exfat binary
+PRODUCT_PACKAGES += \
+	mount.exfat
+
 ########################################################
 # build without barrery
 ########################################################
diff --git a/kernel/arch/arm64/configs/OK3568-C-android_defconfig b/kernel/arch/arm64/configs/OK3568-C-android_defconfig
index cf16097a1b..414b3e2fe0 100644
--- a/kernel/arch/arm64/configs/OK3568-C-android_defconfig
+++ b/kernel/arch/arm64/configs/OK3568-C-android_defconfig
@@ -948,3 +948,6 @@ CONFIG_SCHED_STACK_END_CHECK=y
 # CONFIG_DEBUG_PREEMPT is not set
 CONFIG_ENABLE_DEFAULT_TRACERS=y
 CONFIG_BUG_ON_DATA_CORRUPTION=y
+CONFIG_NTFS_FS=y
+CONFIG_NTFS_RW=y
+CONFIG_EXFAT_FS=y
diff --git a/kernel/fs/Kconfig b/kernel/fs/Kconfig
index b8d003f02b..65ce644afc 100644
--- a/kernel/fs/Kconfig
+++ b/kernel/fs/Kconfig
@@ -133,10 +133,11 @@ endmenu
 endif # BLOCK
 
 if BLOCK
-menu "DOS/FAT/NT Filesystems"
+menu "DOS/FAT/NT/exFAT Filesystems"
 
 source "fs/fat/Kconfig"
 source "fs/ntfs/Kconfig"
+source "fs/exfat/Kconfig"
 
 endmenu
 endif # BLOCK
diff --git a/kernel/fs/Makefile b/kernel/fs/Makefile
index 5030ac9050..d6c02f2217 100644
--- a/kernel/fs/Makefile
+++ b/kernel/fs/Makefile
@@ -80,6 +80,7 @@ obj-$(CONFIG_HUGETLBFS)		+= hugetlbfs/
 obj-$(CONFIG_CODA_FS)		+= coda/
 obj-$(CONFIG_MINIX_FS)		+= minix/
 obj-$(CONFIG_FAT_FS)		+= fat/
+obj-$(CONFIG_EXFAT_FS)		+= exfat/
 obj-$(CONFIG_BFS_FS)		+= bfs/
 obj-$(CONFIG_ISO9660_FS)	+= isofs/
 obj-$(CONFIG_HFSPLUS_FS)	+= hfsplus/ # Before hfs to find wrapped HFS+
diff --git a/system/vold/fs/Exfat.cpp b/system/vold/fs/Exfat.cpp
index 34f1024089..a997424b14 100644
--- a/system/vold/fs/Exfat.cpp
+++ b/system/vold/fs/Exfat.cpp
@@ -44,7 +44,9 @@ status_t Check(const std::string& source) {
     cmd.push_back("-a");
     cmd.push_back(source);
 
-    int rc = ForkExecvp(cmd, nullptr, sFsckUntrustedContext);
+    // exfat devices are currently always trusted
+    return ForkExecvp(cmd, nullptr, sFsckUntrustedContext);
+/*    int rc = ForkExecvp(cmd, nullptr, sFsckUntrustedContext);
     if (rc == 0) {
         LOG(INFO) << "Check OK";
         return 0;
@@ -53,6 +55,7 @@ status_t Check(const std::string& source) {
         errno = EIO;
         return -1;
     }
+*/
 }
 
 status_t Mount(const std::string& source, const std::string& target, int ownerUid, int ownerGid,
diff --git a/system/vold/model/PublicVolume.cpp b/system/vold/model/PublicVolume.cpp
index 4e55189691..4238759469 100644
--- a/system/vold/model/PublicVolume.cpp
+++ b/system/vold/model/PublicVolume.cpp
@@ -111,9 +111,14 @@ status_t PublicVolume::doMount() {
             return -EIO;
         }
     } else if (mFsType == "exfat" && exfat::IsSupported()) {
-        if (exfat::Check(mDevPath)) {
-            LOG(ERROR) << getId() << " failed filesystem check";
-            return -EIO;
+//        if (exfat::Check(mDevPath)) {
+//            LOG(ERROR) << getId() << " failed filesystem check";
+	int res = exfat::Check(mDevPath);
+        if(res == 0 || res == 1) {
+            LOG(DEBUG) << getId() << " passed filesystem check";
+        }else {
+            PLOG(ERROR) << getId() << " failed filesystem check";
+	    return -EIO;
         }
     }  else if (mFsType == "ntfs") {
         char value[PROPERTY_VALUE_MAX];
```

The above only covers source code modifications. Testing found that modifying only the source code causes SELinux permission errors, so the USB drive is still not recognized. Therefore, the related SELinux permissions must also be modified:

```diff
diff --git a/system/sepolicy/prebuilts/api/30.0/private/coredomain.te b/system/sepolicy/prebuilts/api/30.0/private/coredomain.te
index 86e8009627..08af8eddff 100644
--- a/system/sepolicy/prebuilts/api/30.0/private/coredomain.te
+++ b/system/sepolicy/prebuilts/api/30.0/private/coredomain.te
@@ -118,6 +118,7 @@ full_treble_only(`
     -fsck
     -init
     -ueventd
+    -kernel
   } device:{ blk_file file } no_rw_file_perms;
 
   # debugfs
diff --git a/system/sepolicy/prebuilts/api/30.0/private/kernel.te b/system/sepolicy/prebuilts/api/30.0/private/kernel.te
index 207800e085..5792a218ad 100644
--- a/system/sepolicy/prebuilts/api/30.0/private/kernel.te
+++ b/system/sepolicy/prebuilts/api/30.0/private/kernel.te
@@ -2,6 +2,8 @@ typeattribute kernel coredomain;
 
 domain_auto_trans(kernel, init_exec, init)
 
+allow kernel device:blk_file { create setattr };
+
 # Allow the kernel to read otapreopt_chroot's file descriptors and files under
 # /postinstall, as it uses apexd logic to mount APEX packages in /postinstall/apex.
 allow kernel otapreopt_chroot:fd use;
diff --git a/system/sepolicy/prebuilts/api/30.0/private/vold.te b/system/sepolicy/prebuilts/api/30.0/private/vold.te
index dea24a576f..8bf5cebcd3 100644
--- a/system/sepolicy/prebuilts/api/30.0/private/vold.te
+++ b/system/sepolicy/prebuilts/api/30.0/private/vold.te
@@ -2,6 +2,8 @@ typeattribute vold coredomain;
 
 init_daemon_domain(vold)
 
+allow vold vold_exec:lnk_file { read };
+
 # Switch to more restrictive domains when executing common tools
 domain_auto_trans(vold, sgdisk_exec, sgdisk);
 domain_auto_trans(vold, sdcardd_exec, sdcardd);
diff --git a/system/sepolicy/prebuilts/api/30.0/public/domain.te b/system/sepolicy/prebuilts/api/30.0/public/domain.te
index 73f2c5fa91..2113d1c5a2 100644
--- a/system/sepolicy/prebuilts/api/30.0/public/domain.te
+++ b/system/sepolicy/prebuilts/api/30.0/public/domain.te
@@ -405,7 +405,7 @@ neverallow {
 } keychord_device:chr_file *;
 
 # Ensure that all entrypoint executables are in exec_type or postinstall_file.
-neverallow * { file_type -exec_type -postinstall_file }:file entrypoint;
+neverallow * { file_type -exec_type -postinstall_file -system_file }:file entrypoint;
 
 # The dynamic linker always calls access(2) on the path. Don't generate SElinux
 # denials since the linker does not actually access the path in case the path
@@ -945,6 +945,7 @@ full_treble_only(`
         -appdomain
         -vendor_executes_system_violators
         -vendor_init
+        -fsck_untrusted
     } {
         system_file_type
         -system_lib_file
@@ -953,6 +954,7 @@ full_treble_only(`
         -iorap_prefetcherd_exec
         -iorap_inode2filename_exec
         -netutils_wrapper_exec
+        -system_file
         userdebug_or_eng(`-tcpdump_exec')
     }:file { entrypoint execute execute_no_trans };
 ')
@@ -1032,6 +1034,7 @@ full_treble_only(`
     # vendor_init needs access to init_exec for domain transition. vendor_init
     # neverallows are covered in public/vendor_init.te
     -vendor_init
+    -fsck_untrusted
   } {
     system_file_type
     -crash_dump_exec
@@ -1050,6 +1053,7 @@ full_treble_only(`
     -system_security_cacerts_file
     -system_zoneinfo_file
     -task_profiles_file
+    -fsck_exec
     userdebug_or_eng(`-tcpdump_exec')
   }:file *;
 ')
diff --git a/system/sepolicy/prebuilts/api/30.0/public/fsck_untrusted.te b/system/sepolicy/prebuilts/api/30.0/public/fsck_untrusted.te
index 8510c94247..ec8296b507 100644
--- a/system/sepolicy/prebuilts/api/30.0/public/fsck_untrusted.te
+++ b/system/sepolicy/prebuilts/api/30.0/public/fsck_untrusted.te
@@ -46,4 +46,4 @@ neverallow fsck_untrusted {
 # Only allow entry from vold via fsck binaries
 neverallow { domain -vold } fsck_untrusted:process transition;
 neverallow * fsck_untrusted:process dyntransition;
-neverallow fsck_untrusted { file_type fs_type -fsck_exec }:file entrypoint;
+neverallow fsck_untrusted { file_type fs_type -fsck_exec -system_file }:file entrypoint;
diff --git a/system/sepolicy/private/coredomain.te b/system/sepolicy/private/coredomain.te
index 86e8009627..08af8eddff 100644
--- a/system/sepolicy/private/coredomain.te
+++ b/system/sepolicy/private/coredomain.te
@@ -118,6 +118,7 @@ full_treble_only(`
     -fsck
     -init
     -ueventd
+    -kernel
   } device:{ blk_file file } no_rw_file_perms;
 
   # debugfs
diff --git a/system/sepolicy/private/kernel.te b/system/sepolicy/private/kernel.te
index 207800e085..5792a218ad 100644
--- a/system/sepolicy/private/kernel.te
+++ b/system/sepolicy/private/kernel.te
@@ -2,6 +2,8 @@ typeattribute kernel coredomain;
 
 domain_auto_trans(kernel, init_exec, init)
 
+allow kernel device:blk_file { create setattr };
+
 # Allow the kernel to read otapreopt_chroot's file descriptors and files under
 # /postinstall, as it uses apexd logic to mount APEX packages in /postinstall/apex.
 allow kernel otapreopt_chroot:fd use;
diff --git a/system/sepolicy/private/vold.te b/system/sepolicy/private/vold.te
index dea24a576f..8bf5cebcd3 100644
--- a/system/sepolicy/private/vold.te
+++ b/system/sepolicy/private/vold.te
@@ -2,6 +2,8 @@ typeattribute vold coredomain;
 
 init_daemon_domain(vold)
 
+allow vold vold_exec:lnk_file { read };
+
 # Switch to more restrictive domains when executing common tools
 domain_auto_trans(vold, sgdisk_exec, sgdisk);
 domain_auto_trans(vold, sdcardd_exec, sdcardd);
diff --git a/system/sepolicy/public/domain.te b/system/sepolicy/public/domain.te
index 73f2c5fa91..2113d1c5a2 100644
--- a/system/sepolicy/public/domain.te
+++ b/system/sepolicy/public/domain.te
@@ -405,7 +405,7 @@ neverallow {
 } keychord_device:chr_file *;
 
 # Ensure that all entrypoint executables are in exec_type or postinstall_file.
-neverallow * { file_type -exec_type -postinstall_file }:file entrypoint;
+neverallow * { file_type -exec_type -postinstall_file -system_file }:file entrypoint;
 
 # The dynamic linker always calls access(2) on the path. Don't generate SElinux
 # denials since the linker does not actually access the path in case the path
@@ -945,6 +945,7 @@ full_treble_only(`
         -appdomain
         -vendor_executes_system_violators
         -vendor_init
+        -fsck_untrusted
     } {
         system_file_type
         -system_lib_file
@@ -953,6 +954,7 @@ full_treble_only(`
         -iorap_prefetcherd_exec
         -iorap_inode2filename_exec
         -netutils_wrapper_exec
+        -system_file
         userdebug_or_eng(`-tcpdump_exec')
     }:file { entrypoint execute execute_no_trans };
 ')
@@ -1032,6 +1034,7 @@ full_treble_only(`
     # vendor_init needs access to init_exec for domain transition. vendor_init
     # neverallows are covered in public/vendor_init.te
     -vendor_init
+    -fsck_untrusted
   } {
     system_file_type
     -crash_dump_exec
@@ -1050,6 +1053,7 @@ full_treble_only(`
     -system_security_cacerts_file
     -system_zoneinfo_file
     -task_profiles_file
+    -fsck_exec
     userdebug_or_eng(`-tcpdump_exec')
   }:file *;
 ')
diff --git a/system/sepolicy/public/fsck_untrusted.te b/system/sepolicy/public/fsck_untrusted.te
index 8510c94247..ec8296b507 100644
--- a/system/sepolicy/public/fsck_untrusted.te
+++ b/system/sepolicy/public/fsck_untrusted.te
@@ -46,4 +46,4 @@ neverallow fsck_untrusted {
 # Only allow entry from vold via fsck binaries
 neverallow { domain -vold } fsck_untrusted:process transition;
 neverallow * fsck_untrusted:process dyntransition;
-neverallow fsck_untrusted { file_type fs_type -fsck_exec }:file entrypoint;
+neverallow fsck_untrusted { file_type fs_type -fsck_exec -system_file }:file entrypoint;
```

3. After completing the above modifications, build the source with the full build command and reflash with the newly built image.

## 3. Test Method

Start the development board, insert an EXFAT-format USB drive, and check in Settings -> Storage. If the USB drive mounts normally, the porting is successful.
