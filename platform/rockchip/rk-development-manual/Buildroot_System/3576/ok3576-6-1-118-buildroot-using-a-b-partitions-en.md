# OK3576 6.1.118 Buildroot Using A/B Partitions

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/05/2026 | V1.0 | Initial release |

## Overview
OK3576 6.1.118 Buildroot system using A/B partitions.

## Notes
The `updateEngine` tool must not be mixed with the one used on 6.1.84 systems.

## Reference Document
`sdk/docs/cn/Linux/Recovery/Rockchip_Developer_Guide_Linux_Upgrade_CN.pdf`

## Modifications

### U-Boot Modifications
Patch changes:

```text
diff --git a/u-boot/configs/OK3576-C_defconfig b/u-boot/configs/OK3576-C_defconfig
index 3176a61fa..6ed2d2e26 100644
--- a/u-boot/configs/OK3576-C_defconfig
+++ b/u-boot/configs/OK3576-C_defconfig
@@ -227,6 +227,7 @@ CONFIG_AVB_LIBAVB_AB=y
 CONFIG_AVB_LIBAVB_ATX=y
 CONFIG_AVB_LIBAVB_USER=y
 CONFIG_RK_AVB_LIBAVB_USER=y
+CONFIG_ANDROID_AB=y
 CONFIG_OPTEE_CLIENT=y
 CONFIG_OPTEE_V2=y
 CONFIG_OPTEE_ALWAYS_USE_SECURITY_PARTITION=y
```

A/B partitions require corresponding support in U-Boot. Customers who need A/B partitions can contact sales with their requirements to obtain a U-Boot image.

### Modifying Buildroot
```text
diff --git a/buildroot/configs/rockchip_ok3576-c_defconfig b/buildroot/configs/rockchip_ok3576-c_defconfig
index 67c3658be..053663a14 100644
--- a/buildroot/configs/rockchip_ok3576-c_defconfig
+++ b/buildroot/configs/rockchip_ok3576-c_defconfig
@@ -125,3 +125,11 @@ BR2_PACKAGE_PYTHON_NUMPY_ARCH_SUPPORTS=y
 BR2_PACKAGE_PYTHON_NUMPY=y
 BR2_PACKAGE_PYTHON_PIP=y
 BR2_PACKAGE_PYTHON_SETUPTOOLS=y

+#AB System
+BR2_PACKAGE_RECOVERY=y                        # Enable the upgrade function
+BR2_PACKAGE_RECOVERY_BOOTCONTROL=y            # Enable the boot control script
+BR2_PACKAGE_RECOVERY_RETRY=y     # Use retry boot mode; if not configured, successful_boot mode is used by default
+BR2_PACKAGE_RECOVERY_USE_UPDATEENGINE=y       # Use the updateEngine upgrade program
+BR2_PACKAGE_RECOVERY_UPDATEENGINEBIN=y        # Build the updateEngine upgrade program
+BR2_PACKAGE_RECOVERY_NO_UI=y
```

Depending on the bootcontrol setting, there are two boot modes: `successful_boot` and `reset retry`. The two modes are compared below.

![Boot mode comparison](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-118-buildroot-using-a-b-partitions-en/1783576844218_4db28aad_c62d_4641_8b2d_a5a47aa92e9b.png)

Here we configure Buildroot to use the `reset retry` mode.

### Device Modifications

#### Modifying the defconfig File
```text
diff --git a/device/rockchip/.chips/rk3576/OK3576_C_buildroot_defconfig b/device/rockchip/.chips/rk3576/OK3576_C_buildroot_defconfig
index c47e958c4..e4e51623c 100644
--- a/device/rockchip/.chips/rk3576/OK3576_C_buildroot_defconfig
+++ b/device/rockchip/.chips/rk3576/OK3576_C_buildroot_defconfig
@@ -7,6 +7,8 @@ RK_UBOOT_CFG="OK3576-C"
 RK_UBOOT_SPL=y
 RK_KERNEL_CFG="OK3576-C-linux_defconfig"
 RK_KERNEL_DTS_NAME="OK3576-C-linux"
+RK_PARAMETER="parameter-ab.txt"
 RK_EXTRA_PARTITION_NUM=1
 RK_EXTRA_PARTITION_1_SRC="rk3576"
 RK_USE_FIT_IMG=y
+RK_AB_UPDATE=y
```

#### Adding the update-ab.img Packaging Rule Configuration File
```text
diff --git a/device/rockchip/.chips/rk3576/package-file-ab b/device/rockchip/.chips/rk3576/package-file-ab
new file mode 100644
index 000000000..f8787167e
--- /dev/null
+++ b/device/rockchip/.chips/rk3576/package-file-ab
@@ -0,0 +1,12 @@
+# NAME PATH
+package-file   package-file
+parameter      parameter.txt
+bootloader     MiniLoaderAll.bin
+uboot  uboot.img
+misc   misc.img
+boot_a boot.img
+boot_b boot.img
+recovery        recovery.img
+system_a       rootfs.img
+system_b       rootfs.img
+userdata       userdata.img
```

#### Modifying the Partition Table Description File
```text
diff --git a/device/rockchip/.chips/rk3576/parameter-ab.txt b/device/rockchip/.chips/rk3576/parameter-ab.txt
index efae0c58f..b33b68ea5 100644
--- a/device/rockchip/.chips/rk3576/parameter-ab.txt
+++ b/device/rockchip/.chips/rk3576/parameter-ab.txt
@@ -9,4 +9,7 @@ CHECK_MASK: 0x80
 PWR_HLD: 0,0,A,0,1
 TYPE: GPT
 GROW_ALIGN: 0
-CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(misc),0x00020000@0x00008000(boot_a),0x00040000@0x00028000(boot_b),0x00010000@0x00068000(backup),0x00e00000@0x00078000(system_a),0x00e00000@0x00e78000(system_b),0x00040000@0x01c78000(oem),-@0x01cb8000(userdata:grow)
+CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(env),0x00002000@0x00008000(misc),0x00020000@0x0000a000(boot_a),0x00040000@0x0002a000(boot_b),0x00010000@0x0006a000(backup),0x00e00000@0x0007a000(system_a),0x00e00000@0x00e7a000(system_b),0x00040000@0x01c7a000(oem),-@0x01cba000(userdata:grow)
+uuid:system_a=b3190000-0000-4b61-8000-00d100007443
+uuid:system_b=920f0000-0000-480f-8000-4b5900004973
+uuid:boot_a=83000000-0000-404a-8000-4565000029ca
\ No newline at end of file
```

#### Modifying the updateEngine Application
```text
diff --git a/external/recovery/update_engine/rktools.c b/external/recovery/update_engine/rktools.c
index cd909df82..06bd82e30 100644
--- a/external/recovery/update_engine/rktools.c
+++ b/external/recovery/update_engine/rktools.c
@@ -160,6 +160,7 @@ int getCurrentSlot()
     close(fd);
     char *slot = strstr(cmdline, "android_slotsufix");
     if (slot == NULL) slot = strstr(cmdline, "androidboot.slot_suffix");
+    if (slot == NULL) slot = strstr(cmdline, "android_slotsuffix");
     if (slot != NULL) {
         slot = strstr(slot, "=");
         if (slot != NULL && *(++slot) == '_') {
```

## Verification
1. Rebuild the image.

Note: delete `OK3576-linux-source/prebuilts/forlinx/rk3576/buildroot/rootfs.ext4` and rebuild the filesystem so that the `updateEngine` tool is updated.

```text
./build.sh
```

2. Flash `sdk/rockdev/update.img`.

Reading the device partition table shows the A/B images and system.

![A/B partition table](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-118-buildroot-using-a-b-partitions-en/1773983635830_49bade52_219f_467e_8611_0caf5455fe4f.png)

3. Replace the `updateEngine` tool.

The `/usr/bin/updateEngine` installed by default in the Buildroot filesystem is old and does not match the current system; running it exits immediately.

Manually copy `SDK/buildroot/output/rockchip_ok3576-c/build/recovery-develop/updateEngine` to the development board.

To set the current partition as bootable through misc, run the following after the system has booted successfully, marking the system as successfully started:

```text
./updateEngine --misc=now
```

To boot the other partition:

```text
./updateEngine --misc=other --reboot
```

Process description:

1. Write a command to the misc offset 4K; this command instructs the system to boot the other partition.
2. Reboot.
   Optional parameter: `--reboot`; if omitted, the machine does not reboot immediately and the change takes effect at the next reboot.

Note: the `updateEngine` program sets this automatically after the OTA upgrade finishes; no manual setting is needed.

### Tips

#### reset retry Mode
Note that the default configuration is `reset retry` mode, so in the U-Boot log (the red line below), `successful_boot` is always 0. This is a healthy state, not a failure to mark success.

The real "boot health counter" is `tries_remain`. Each normal boot of slot **A** decrements it by 1 and writes it back. After the system boots successfully, run `updateEngine --misc=now` to restore it to 7.

If slot **A** fails to boot repeatedly, or if `updateEngine --misc=now` is not run after a successful boot, `tries_remain` decreases to 0 and U-Boot rolls back to slot **B**.

```text
U-Boot 2017.09 (Jul 07 2026 - 18:23:25 +0800)

Model: Forlinx OK3576-C board
MPIDR: 0x0
PreSerial: 0, raw, 0x2ad40000
DRAM:  2 GiB
Sysmem: init
Relocation Offset: 7d906000
Relocation fdt: bb7f9e30 - bb7fecd8
CR: M/C/I
optee api revision: 2.0
mmc@2a310000: 1, mmc@2a330000: 0
Bootdev(atags): mmc 0
MMC0: HS400 Enhanced Strobe, 200Mhz
PartType: EFI
A/B-slot: _a, successful: 0, tries-remain: 7
TEEC: Waring: Could not find security partition
DM: v2
RESC: 'boot_a', blk@0x0001e426
resource: sha256+
FIT: no signed, no conf required
```

#### successful_boot Mode
If this mode is selected, after one successful boot, running `updateEngine --misc=now` acts as a permanent mark and no rollback occurs.

The U-Boot startup log changes to:

```text
A/B-slot: _a, successful: 1, tries-remain: 0
```

#### Checking Whether the updateEngine Application Is the Correct Version
```text
strings /usr/bin/updateEngine | grep slotsuffix
```

![Checking the updateEngine version](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-118-buildroot-using-a-b-partitions-en/1783655468860_894e5967_00bf_4e3f_ba32_35da7f000303.png)

If the returned information does not contain `android_slotsuffix`, the binary is the old, incorrect one.

## Automatically Marking a Successful Boot at Startup
In `reset retry` mode, to automatically mark a successful boot when the system starts, configure a startup script:

```text
root@OK3576-C-buildroot:~# cat /etc/init.d/S99_bootcontrol
case "$1" in
  start)
        /root/updateEngine --misc=now
        ;;
  stop)
        printf "stop finished\n"
        ;;
  *)
        echo "Usage: $0 {start|stop}"
        exit 1
        ;;
esac
exit 0
```

Modify this script; the highlighted path is the actual path of the `updateEngine` tool.
