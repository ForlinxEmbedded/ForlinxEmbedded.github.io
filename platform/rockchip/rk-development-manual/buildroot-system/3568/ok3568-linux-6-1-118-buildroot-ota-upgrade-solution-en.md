# OK3568 Linux 6.1.118 Buildroot OTA Upgrade Solution

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 05/11/2026 | V1.0 | Initial release |

## Overview
This document describes how to perform an OTA upgrade on the OK3568 platform running Linux 6.1.118.

Material version: 3568 Linux 6.1.118 Buildroot R1.

> **Important:** The Buildroot system image included in the Forlinx material package for the OK3568 Linux 6.1.118 platform already has OTA support enabled. If you only want to verify OTA functionality and have not built the SDK yourself, start directly from section 2, "Building the OTA Image".

## 1. Preparations Before the OTA Upgrade

### 1.1 OTA upgrade tool
The OTA tool is `update`. It is built by default and is located in the source tree at:

`OK3568-linux-source/buildroot/configs/rockchip/base`

> **Note:** This tool supports local upgrades only; it cannot upgrade over the network. For a network-based workflow, download the image to the board over the network first, and then use `update` to perform the local upgrade.

```text
forlinx@ubuntu:~/35xx-nas/6-1_3568/user/OK3568-linux-source/buildroot/configs/rockchip/base$ cat common.config
...
# Basic tools
BR2_PACKAGE_RKTOOLKIT=y    ## This is the update tool built by default
BR2_PACKAGE_RKSCRIPT=y
BR2_PACKAGE_BUSYBOX=y
BR2_PACKAGE_BUSYBOX_SHOW_OTHERS=y
BR2_PACKAGE_BUSYBOX_CONFIG_FRAGMENT_FILES="board/rockchip/common/base/busybox.fragment"
...
```

After compilation, the tool source is available at:

`OK3568-linux-source/buildroot/output/rockchip_ok3568-c/build/rktoolkit-master`

```text
forlinx@ubuntu:~/35xx-nas/6-1_3568/user/OK3568-linux-source/buildroot/output/rockchip_ok3568-c/build$ cd rktoolkit-master/
forlinx@ubuntu:~/35xx-nas/6-1_3568/user/OK3568-linux-source/buildroot/output/rockchip_ok3568-c/build/rktoolkit-master$ ls
debian  io  io.c  libvendor_storage.so  LICENSE  Makefile  minimad.c  rktoolkit-master.tar  sample  update  update.c  update_recv
vendor_storage  vendor_storage.c  vendor_storage.h
```

The installed tool is located at:

`OK3568-linux-source/buildroot/output/rockchip_ok3568-c/target/usr/bin`

```text
forlinx@ubuntu:~/35xx-nas/6-1_3568/user/OK3568-linux-source/buildroot/output/rockchip_ok3568-c/target/usr/bin$ ls -l update
-rwxr-xr-x 1 forlinx forlinx 18288 Nov  5 09:35 update
```

The packaged image must contain the OTA upgrade tool so that it can be found on the board:

```text
root@OK3568-C-buildroot:~# up
update         update-pciids  uptime
root@OK3568-C-buildroot:~# which update
/usr/bin/update
```

### 1.2 Required Buildroot configuration
The required default configuration is:

| Configuration item | Default value | Definition file | Explicitly set in defconfig | Effect if missing |
| :--- | :---: | :--- | :---: | :--- |
| `RK_KERNEL` | y | `device/rockchip/common/configs/Config.in.kernel` | No (default) | `RK_RECOVERY` depends on it; disabling it removes recovery support. |
| `RK_RECOVERY` | y | `device/rockchip/common/configs/Config.in.recovery` | No (default) | `./build.sh recovery` fails with `check_config RK_RECOVERY`. |
| `RK_PARAMETER` | y | `Config.in.firmware` | Yes | Without `misc`, the `boot-recovery` message cannot be passed; without the recovery partition, the system cannot boot into recovery. |
| `RK_UPDATE` | y | `Config.in.update` | No (default) | `./build.sh ota-updateimg` fails with `check_config RK_UPDATE`. |
| `BR2_PACKAGE_RKTOOLKIT` | y | `buildroot/configs/rockchip/base/common.config` | No (default) | `/usr/bin/update` is absent on the device, so `update ota` cannot run. The `misc` partition would have to be modified manually, and OTA would not be triggered. |

All five options above are enabled by default and require no additional configuration.

The tools required by `update` are configured in Buildroot. Recovery also requires a different tool, `rkupdate`, to write the image.

> **Important:** The actual image erase and write operations are performed by `rkupdate`. The `update` tool only triggers the process by putting rootfs into recovery mode, where `rkupdate` performs the flash write.

The required Recovery configuration is:

| Configuration item | Default value | Definition file | Effect if missing |
| :--- | :---: | :--- | :--- |
| `BR2_PACKAGE_RECOVERY` | y | `buildroot/configs/rockchip/base/recovery.config` | No `recovery.img` is generated, so the system cannot enter recovery after reboot. |
| `BR2_PACKAGE_RECOVERY_USE_RKUPDATE` | y | `buildroot/package/rockchip/recovery/Config.in` | `rkupdate` is not selected for the recovery image. |
| `BR2_PACKAGE_RKUPDATE` | y | `buildroot/configs/rockchip/base/recovery.config` | `/usr/bin/rkupdate` is absent in recovery and flashing fails. |

The dependency relationships are selected automatically; no manual configuration is needed:

```text
BR2_PACKAGE_RECOVERY_USE_RKUPDATE=y
    └─ select BR2_PACKAGE_RECOVERY_RECOVERYBIN=y   → install /usr/bin/recovery
BR2_PACKAGE_RECOVERY=y
    └─ select LIBDRM / LIBPNG / LIBPTHREAD_STUBS / LIBZ
              E2FSPROGS / E2FSPROGS_RESIZE2FS / LIBCURL / BZIP2
```

All three options above are enabled by default and require no additional configuration.

In addition to the tools above, check whether the `/dev/block/by-name` directory exists. If it does not, place `61-persistent-internal-storage.rules` in `/usr/lib/udev/rules.d/`.

Contents of `61-persistent-internal-storage.rules`:

```text
# persistent internal storage links(Android style): /dev/block/by-name
#
# based on udev's 60-persistent-storage.rules

ACTION=="remove", GOTO="persistent_storage_end"

SUBSYSTEM!="block", GOTO="persistent_storage_end"

# ignore removable devices
ATTRS{removable}=="1", GOTO="persistent_storage_end"

# ignore SD Cards
ATTRS{TYPE}=="SD", GOTO="persistent_storage_end"

# honor various types of names
ENV{ID_PART_ENTRY_NAME}=="?*", \
  SYMLINK+="block/by-name/$env{ID_PART_ENTRY_NAME}", GOTO="persistent_storage_end"
ENV{PARTNAME}=="?*", SYMLINK+="block/by-name/$env{PARTNAME}", \
  GOTO="persistent_storage_end"
ENV{ID_FS_LABEL}=="?*", SYMLINK+="block/by-name/$env{ID_FS_LABEL}", \
  GOTO="persistent_storage_end"
KERNEL=="mtdblock*", TEST=="device/name", SYMLINK+="block/by-name/$attr{device/name}"

LABEL="persistent_storage_end"
```

The OTA tools depend on the files under `/dev/block/by-name`.

All of the above configurations are already included in the source SDK and require no additional setup. A full build enables OTA support by default; the information above is provided for reference.

## 2. Building the OTA Image
An OTA image usually does not contain every partition image listed in `parameter`.

```text
# NAME  PATH
package-file    package-file
parameter       parameter.txt
bootloader     MiniLoaderAll.bin
uboot  uboot.img
env    env.img
misc   misc.img
boot    boot.img
recovery        recovery.img
logo   logo.img
userdata       userdata.img
rootfs  rootfs.img
```

The default `package-file` includes many components such as U-Boot, kernel, and rootfs, which makes the image large. For a full-image update, Rockchip's OTG or TF-card flashing method is recommended instead.

This example verifies a partial image update. To perform a partial update, edit `package-file` and comment out the images that do not need to be updated.

```text
### Run the following command in the source tree to open the package-file described above
forlinx@ubuntu:~/35xx-nas/6-1_3568/user/OK3568-linux-source$ ./build.sh edit-ota-package-file
```

![OTA package-file editor](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869184659_8fa54400_1390_4437_a773_04444411434b.png)

> **Important:** Testing shows that this file must contain `package-file`, `parameter.txt`, and `recovery.img`. If any one of them is missing, the OTA update image will fail to be generated.

In this example, the `boot` and `rootfs` images are kept. To make the change easy to identify, both the kernel and filesystem images were modified.

![Selected OTA package entries](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869184759_532d2d12_3e08_4355_b664_a091cdf3e956.png)

After editing the file, rebuild the components and then package the image. Because an OTA image is being packaged, use the OTA packaging command so that the edited `ota-package-file` is used.

```text
forlinx@ubuntu:~/35xx-nas/6-1_3568/user/OK3568-linux-source$ ./build.sh ota-updateimg
...
### The following output is printed
Making update image for OTA...
==========================================
          Start packing update-ota image
==========================================
Packing /home/forlinx/35xx-nas/6-1_3568/user/OK3568-linux-source/output/firmware/update-ota.img for update-ota...
Android Firmware Package Tool v2.29
------ PACKAGE ------
Add file: ./package-file
package-file,Add file: ./package-file done,offset=0x800,size=0xe5,userspace=0x1
Add file: ./parameter.txt
parameter,Add file: ./parameter.txt done,offset=0x1000,size=0x1f6,userspace=0x1,flash_address=0x00000000
Add file: ./boot.img
boot,Add file: ./boot.img done,offset=0x1800,size=0x2aff200,userspace=0x55ff,flash_address=0x0000a000
Add file: ./recovery.img
recovery,Add file: ./recovery.img done,offset=0x2b01000,size=0x333fc00,userspace=0x6680,flash_address=0x0002a000
Add file: ./rootfs.img
rootfs,Add file: ./rootfs.img done,offset=0x5e41000,size=0x61e00000,userspace=0xc3c00,flash_address=0x0047a000
Add CRC...
Make firmware OK!
------ OK ------
********rkImageMaker ver 2.29********
Generating new image, please wait...
Writing head info...
Writing boot file...
Writing firmware...
Generating MD5 data...
MD5 data generated successfully!
New image generated successfully!

Run 'make edit-ota-package-file' if you want to change the package-file.

Running 90-updateimg.sh - build_ota_updateimg succeeded.
```

Only the images that are not commented out in the file are packaged.

The generated update image is placed in:

`OK3568-linux-source/output/update-ota`

![Generated OTA image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869184856_fc2aa71e_ca6c_4353_b7b2_8ce767d57579.png)

## 3. Performing the OTA Upgrade
The OTA image can be placed on the board or on external storage such as a USB drive or TF card. If it is placed on the board, it must be stored in the `userdata` directory and **must not** be placed in any directory mounted from the rootfs filesystem. This example uses a USB drive for the OTA upgrade test.

After the OTA image is copied to the USB drive and the drive is connected, it is mounted automatically. In this example, the mount path is `/run/media/sda1`.

![USB drive mount path](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869184939_87280788_f7bd_41ff_9826_0dd04936c4ae.png)

> **Important:** By default, the rootfs filesystem and the recovery partition mount USB drives and TF cards at different paths. As a result, recovery cannot find `update.img` and the OTA upgrade fails.

The mount paths under the rootfs filesystem are shown below.

![Mount paths in rootfs](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869185027_19a55f50_4104_468b_9f96_d7734600543f.png)

The corresponding paths in the recovery partition are shown below.

![Mount paths in recovery](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869185131_762ad608_3b1e_422f_9941_62c42d4705c4.png)

Because the paths differ, change the mount path in the rootfs filesystem before starting the OTA upgrade.

![Modified USB mount path](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869185210_ea47d3be_24fa_4402_8975_d40b133f5176.png)

Set it to the same USB mount path used in recovery so that `rkupdate` can find `update.img`.

Run the following command to start the OTA upgrade:

```text
update ota /mnt/udisk/update.img
```

Use the actual path of `update.img`; the path above is only an example.

The system information before the upgrade is shown below.

![System information before upgrade](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869185344_da023c57_0dd9_4a93_ae7a_a639ac313590.png)

![Kernel and rootfs information before upgrade](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869185422_a76fa7c0_78a7_40e7_8733_1a31c0f5e86b.png)

When the screens above appear, the system reboots into recovery to write the image.

In recovery, query the `rkupdate` process as shown below.

![rkupdate process in recovery](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869185505_7b6feb3f_5c3a_4f8d_9b37_ca7e665859e9.png)

This confirms that the upgrade process is running normally and that `rkupdate` is working.

During the upgrade, the heartbeat LED on the SoM remains solid. After the upgrade completes, the heartbeat LED resumes blinking.

The system reboots automatically when the upgrade finishes. Check whether the OTA upgrade took effect.

![System information after upgrade](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869185587_18e19a19_708a_439e_a0d9_06915a0fb0ca.png)

Both the kernel and rootfs changes are present, so the OTA upgrade was successful.

> **Note:** After a successful upgrade, the original OTA image file is deleted.

![Deleted OTA image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869185663_0c5c307b_2baf_4bfa_b947_4d42382315de.png)

The procedure above uses a USB drive. The TF-card procedure is the same, except that the TF-card mount path must be changed accordingly.

You can also place the update image directly in the `userdata` directory. This method requires no path changes because `userdata` has the same name and path in both rootfs and recovery. Check the available space in the `userdata` partition first. In this example, `update.img` is 1.62 GB, while only 1.5 GB is available in `userdata`; therefore, the OTA upgrade cannot be performed from `userdata`.

![userdata partition capacity](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869185734_d9d05513_5439_4ed1_a030_21b7f490bd27.png)![update.img size](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-ota-upgrade-solution-en/1793869185803_d4ee0832_dd0c_4ead_9cdd_3253a95ec8f6.png)
