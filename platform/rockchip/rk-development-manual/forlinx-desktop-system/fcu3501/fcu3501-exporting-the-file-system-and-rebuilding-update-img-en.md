# FCU3501 Exporting the File System and Rebuilding update.img

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/10/2026 | V1.0 | Initial release |


## Overview

The customer installed software packages on an FCU3501 Ubuntu 22.04 image and now needs to reflash the board, so the board's file system must be exported to create a flashing card.

## Preparation

- An NTFS-formatted TF card of at least 64 GB for image export.
- A 16 GB TF card for a boot card (used if Recovery mode cannot be entered).
- A 16 GB TF card for the flashing card.

Original board partitions:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792726098539_704aaacf_86ee_4a2d_a122_5ef5549ffe0a.png)

You can create test files in the original system to verify that the exported image and recreated flashing card contain the expected data:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792737420273_f2db55b6_f2d8_446f_aae7_0c8cab2bdcc6.png)

## Attachment

[FCU3501_Mirror_Export.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/60826624/1792985168158-afd3e4ff-d9b8-4dee-8849-385c848fc5fe.zip)

## 1. Unpacking the Firmware on the PC and Copying Tools to the TF Card

Prepare a TF card of 64 GB or larger (depending on image size) and format it as NTFS. Copy `ntfs-3g`, `update.sh`, and `Image_pack_tools` to the TF card:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792981093833_8953c868_449f_4b70_bf2c_7ab09114a5d5.png)

Unpack the complete `update.img`:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792981602123_77138f53_7471_4bbe_877e_45ad48ec994b.png)

Copy `MiniLoaderAll.bin`, `package-file`, and `parameter.txt` from `Output/Android` into `Image_pack_tools`:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792981716780_e2abf291_838f_497e_abd5_6bdac746aae3.png)

Copy `misc.img`, `oem.img`, `recovery.img`, and `uboot.img` from `Output/Android/Image` into `Image_pack_tools`:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792981750118_f58c4615_0932_47c5_8020_65ce9d154809.png)

If you modified the kernel image yourself, copy your generated `boot.img` into `Image_pack_tools` (otherwise copy the unpacked `boot.img`):

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792981822195_7eb37217_9062_4f4e_ac9d_df1577e18275.png)

## 2. Exporting Partition Images on the Board

### 2.1 Entering Recovery Mode

Insert the USB drive into the board and boot into Recovery mode. After the system starts or from the U-Boot command line, run `reboot recovery` over the debug serial port and wait for the system to reboot into Recovery mode.

**Note: If Recovery mode cannot be entered, see section 2.2.**

```text
root@ok3588-recovery:/# cp /media/udisk0/update.sh ./
root@ok3588-recovery:/# chmod 777 update.sh
root@ok3588-recovery:/# ./update.sh
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1787725736647_10a8726a_44ab_4ecc_bb68_44a7ccd6c4d3.png)

After copying completes, the SoM's blue LED changes from steady on to a heartbeat pattern.

### 2.2 When Recovery Mode Cannot Be Entered

#### 2.2.1 Creating a Boot Card

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792986051487_eb75f5ac_fcb1_4103_b962_3d8ed87bc3f6.png)

**Note: If card creation fails, try using v1.69 of the card-creation tool.**

Insert the boot card and power on the board:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792986029102_340f1470_393a_4511_a5d1_2a488d36a1e9.png)

Check the root file system mount source:

- `TARGET="/" SOURCE="/dev/mmcblk0p6"` → eMMC boot (current case)
- `TARGET="/" SOURCE="/dev/mmcblk1p6"` → SD card boot

```text
root@FCU3501:~# findmnt /     # Check the root file system mount source
TARGET SOURCE         FSTYPE OPTIONS
/      /dev/mmcblk1p6 ext4   rw,relatime
```
#### 2.2.2 Remounting the USB Drive (Optional)

To standardize the path, unmount the USB drive from its default path and remount it at `/media/udisk0`:

```text
# 1. Unmount the current USB drive mount
umount /run/media/sda1

# 2. Create a new mount point and mount the USB drive
mkdir -p /media/udisk0

# Your USB drive may be NTFS; ntfs-3g is the most reliable option
ntfs-3g /dev/sda1 /media/udisk0
```
#### 2.2.3 Mounting the Original rootfs and userdata Partitions

```text
# Mount the rootfs partition (mmcblk0p6)
mkdir -p /mnt/rootfs
mount /dev/mmcblk0p6 /mnt/rootfs

# Mount the userdata partition (mmcblk0p8)
mkdir -p /mnt/userdata
mount /dev/mmcblk0p8 /mnt/userdata
```
---

#### 2.2.4 Exporting the rootfs and userdata Images

Create blank images sized according to actual usage. Check the `Used` column of `df -h /rootfs`; for example, if the original system is 3006 MB, divide by 0.8 and round up: 3006 / 0.8 ≈ 3758, so `count` should be at least 3758. Reference: [OK3588 5.10.66 Forlinx Desktop 20.04 Exporting the File System Directly for Flashing](https://forlinx-book.yuque.com/rh74yu/rkword/hn0h2277s9ss0fxq#DeG6g).

```text
# 1. Create a 12 GB image file
dd if=/dev/zero of=/media/udisk0/rootfs.img bs=1M count=12288   # Adjust count as needed

# 2. Format as ext4
mkfs.ext4 -F -L linuxroot /media/udisk0/rootfs.img

# 3. Mount the image
mkdir -p /media/udisk0/rootfs
mount /media/udisk0/rootfs.img /media/udisk0/rootfs

# 4. Copy the file system
cd /mnt/rootfs && tar -cpf - . | (cd /media/udisk0/rootfs && tar -xpf -)
```
```text
# 1. Create a 2 GB image file
dd if=/dev/zero of=/media/udisk0/userdata.img bs=1M count=2048

# 2. Format as ext4
mkfs.ext4 -F -L userdata /media/udisk0/userdata.img

# 3. Mount the image
mkdir -p /media/udisk0/userdata
mount /media/udisk0/userdata.img /media/udisk0/userdata

# 4. Copy the file system
cd /mnt/userdata && tar -cpf - . | (cd /media/udisk0/userdata && tar -xpf -)
```
#### 2.2.5 Syncing Data and Safely Unmounting

Unmount in order to avoid data corruption:

```text
# 1. Sync caches
sync

# 2. Check image space usage
df -h /media/udisk0/rootfs /media/udisk0/userdata

# 3. Unmount the images and original partitions in order
umount /media/udisk0/rootfs
umount /media/udisk0/userdata
umount /mnt/rootfs
umount /mnt/userdata

# 4. Unmount the USB drive
umount /media/udisk0
```
The generated `rootfs.img` and `userdata.img` must be moved into the `Image_pack_tools` directory before packaging in the virtual machine.

---

## 3. Generating the Complete update.img

After export succeeds, insert the TF card into the PC and mount it in the virtual machine:

```text
forlinx@ubuntu:/media/forlinx/0E04BBC004BBA8DB/Mirror_Export/Image_pack_tools$ df -h
Filesystem      Size  Used Avail Use% Mounted on
tmpfs           3.2G  3.7M  3.2G   1% /run
/dev/sda3       639G  417G  195G  69% /
tmpfs            16G     0   16G   0% /dev/shm
tmpfs           5.0M  4.0K  5.0M   1% /run/lock
vmhgfs-fuse     1.3T  1.1T  206G  84% /mnt/hgfs
/dev/sda2       512M  6.1M  506M   2% /boot/efi
tmpfs           3.2G  112K  3.2G   1% /run/user/1000
/dev/sdb1        60G   60G  400K 100% /media/forlinx/0E04BBC004BBA8DB
```
Copy the files from the USB drive to a local directory in the virtual machine first, then package there and copy the result back to the PC. This is faster than working directly on the USB drive and avoids errors caused by insufficient space during packaging:

```text
forlinx@ubuntu:/media/forlinx/0E04BBC004BBA8DB$ ls
 Mirror_Export  'System Volume Information'
forlinx@ubuntu:/media/forlinx/0E04BBC004BBA8DB$ cp -r Mirror_Export ~/1   # Custom directory
```
```text
forlinx@ubuntu:~/1/Mirror_Export/Image_pack_tools$ ls
afptool   MiniLoaderAll.bin  package-file   rk3588-mkupdate.sh  uboot.img
boot.img  misc.img           parameter.txt  rkImageMaker        unpack.sh
Image     oem.img            recovery.img   rootfs.img          userdata.img
forlinx@ubuntu:~/1/Mirror_Export/Image_pack_tools$ ./rk3588-mkupdate.sh  # Package firmware
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792986289191_f53f8ea5_dcce_4a8f_8ee3_8c93fd3e916f.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792986368620_c6d3ebbe_c81b_4522_86be_d9aaffbbb687.png)

Transfer `update.img` from `Image_pack_tools` to the PC to create the flashing card.

**Note: In testing, using `update.img` from the `Image` directory caused an "open failed" error when creating the flashing card; use the one in `Image_pack_tools` instead.**

## 4. Board Flashing Test

With the board powered off, insert the 16 GB TF flashing card into the TF slot and power on to flash; the process takes about 20–30 minutes.

See Chapter 4 ("System Firmware Update") of [FCU3501 User Manual (Forlinx Desktop)](https://forlinx-book.yuque.com/ypna42/izr18f/b96a60d34f696875fad2b0e82311deef#RYBtz) for detailed flashing steps.

After flashing succeeds, run `df -h` in the serial console; partition sizes differ from the original system because of the blank image size used during export. Run `resize2fs` to reset partition sizes:

```text
root@ok3588-buildroot:/# resize2fs /dev/mmcblk0p6
resize2fs 1.46.5 (30-Dec-2021)
Filesystem at /dev/mmcblk0p6 is mounted on /; on-line resizing required
old_desc_blocks = 1, new_desc_blocks = 2
The filesystem on /dev/mmcblk0p6 is now 3670016 (4k) blocks long.

root@ok3588-buildroot:/# resize2fs /dev/mmcblk0p8
resize2fs 1.46.5 (30-Dec-2021)
Filesystem at /dev/mmcblk0p8 is mounted on /userdata; on-line resizing required
old_desc_blocks = 1, new_desc_blocks = 2
The filesystem on /dev/mmcblk0p8 is now 3813371 (4k) blocks long.
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792986310106_93bf5df0_095c_446a_9854_2872dee037c2.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792986329188_e737bdbe_aef2_46f9_90cf_350bbcc52fee.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-exporting-the-file-system-and-rebuilding-update-img-en/1792986346600_f3f44fee_b262_4918_ada2_3d2f6e8e4474.png)
