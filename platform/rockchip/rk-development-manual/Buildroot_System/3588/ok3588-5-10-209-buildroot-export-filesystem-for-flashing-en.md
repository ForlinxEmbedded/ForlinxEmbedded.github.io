# OK3588 Buildroot 5.10.209 Exporting the Filesystem from the Development Board for Flashing

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/08/2026 | V1.0 | Initial release |

## Overview

A solution for exporting the filesystem of the OK3588 board for image replication and flashing.

**Note:**

**Keep the source development board's filesystem unchanged during testing, then flash the exported filesystem to another development board. Only make overall changes after verifying everything is correct.**

**The test board and system version are OK3588 5.10.209 Buildroot.**

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/08/2026 | V1.0 | Initial release |

## Requirements

1. The customer installed the required environment in the image of the Forlinx Desktop material. Due to resource or environment constraints, they do not want to export the filesystem by connecting to a virtual machine and using incremental `rsync` synchronization.
2. In a field working environment, it is necessary to preserve the filesystem to reproduce the issue; in this case, operating only through the serial port is more convenient.

## Test Preparation

- An OK3588 development board, a USB flash drive or TF card with sufficient capacity, a USB Type-C cable, the RK OTG flashing and debugging environment, and the relevant materials and source code downloaded from the article.
- Check whether the USB flash drive or TF card used to store the exported Forlinx Desktop filesystem is formatted as NTFS; if not, format it as NTFS.

## Attachments

[ok3588_Mirror_Export.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/60826624/1792402577586-b4d9f4df-f29d-4060-a945-7bedcbdfe949.zip)

## 1. Unpacking the Firmware on the PC and Copying Tools and Images to the TF Card

Prepare a TF card of 64 GB or larger (depending on the image size) and format it as NTFS.

Copy `ntfs-3g`, `update.sh`, and `Image_pack_tools` to the TF card.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-export-filesystem-for-flashing-en/1787710804344_9a550154_49a2_4118_a889_1933c61fa93d.png)

Unpack the entire update package.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-export-filesystem-for-flashing-en/1787726638178_3e9e1baf_e21e_4d5d_927b_655af0106837.png)

Copy the three files `MiniLoaderAll.bin`, `package-file`, and `parameter.txt` from `Output/Android` to the `Image_pack_tools` folder.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-export-filesystem-for-flashing-en/1787710753897_4de43554_eed6_4a73_8357_a5030d4ce1cd.png)

Copy `misc.img`, `oem.img`, `recovery.img`, and `uboot.img` from `Output/Android/Image` to the `Image_pack_tools` folder.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-export-filesystem-for-flashing-en/1787710777079_35454fe5_ae74_448a_94d4_143def5b11bb.png)

If you modified the kernel image yourself, copy your generated `boot.img` to `Image_pack_tools` (if not, copy the unpacked `boot.img` to `Image_pack_tools`).

After copying, the files in `Image_pack_tools` are as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-export-filesystem-for-flashing-en/1787711027077_e9eaccc2_954b_4075_876b_eaf2c6e571bd.png)

## 2. On the Board: Entering the Recovery System and Copying the Export Partition Image

Insert the USB flash drive into the board and enter the recovery system.

There are two ways to enter the recovery system:

First, after the system starts or in the U-Boot command line, run `reboot recovery` through the debug serial port and wait for the system to reboot automatically into Recovery mode;

Second, disconnect the board's Type-C 0 port from the Windows PC, then hold the Recovery button and power on, and wait for the recovery system to start.

```bash
root@ok3588-recovery:/# cp /media/udisk0/update.sh ./
root@ok3588-recovery:/# chmod 777 update.sh
root@ok3588-recovery:/# ./update.sh
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-export-filesystem-for-flashing-en/1787725736647_10a8726a_44ab_4ecc_bb68_44a7ccd6c4d3.png)

After copying, the blue LED of the SoM changes from constantly on to a heartbeat pattern.

## 3. Generating the Complete update.img Image

Insert the TF card into the PC and mount it in the virtual machine.

```bash
forlinx@ubuntu:~$ lsblk
NAME   MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
loop0    7:0    0     4K  1 loop /snap/bare/5
loop1    7:1    0    74M  1 loop /snap/core22/2437
loop2    7:2    0  66.8M  1 loop /snap/core24/1643
loop3    7:3    0 266.6M  1 loop /snap/firefox/3836
loop4    7:4    0  74.3M  1 loop /snap/core22/1612
loop5    7:5    0   497M  1 loop /snap/gnome-42-2204/141
loop6    7:6    0 531.5M  1 loop /snap/gnome-42-2204/263
loop7    7:7    0 614.5M  1 loop /snap/gnome-46-2404/164
loop8    7:8    0  91.7M  1 loop /snap/gtk-common-themes/1535
loop9    7:9    0   402M  1 loop /snap/mesa-2404/1839
loop10   7:10   0  12.9M  1 loop /snap/snap-store/1113
loop11   7:11   0  12.2M  1 loop /snap/snap-store/1216
loop12   7:12   0  38.8M  1 loop /snap/snapd/21759
loop13   7:13   0  50.1M  1 loop /snap/snapd/27710
loop14   7:14   0   828K  1 loop /snap/snapd-desktop-integration/391
loop15   7:15   0   452K  1 loop /snap/snapd-desktop-integration/83
sda      8:0    0   200G  0 disk 
├─sda1   8:1    0     1M  0 part 
├─sda2   8:2    0   513M  0 part /boot/efi
└─sda3   8:3    0 199.5G  0 part /var/snap/firefox/common/host-hunspell
                                 /
sdb      8:16   1  59.5G  0 disk 
└─sdb1   8:17   1  59.5G  0 part /media/forlinx/DC60A5B360A59534
sr0     11:0    1  1024M  0 rom 
forlinx@ubuntu:~$ cd /media/forlinx/DC60A5B360A59534
forlinx@ubuntu:/media/forlinx/DC60A5B360A59534$ ls
 Image_pack_tools   ntfs-3g   rootfs  'System Volume Information'   update.sh   userdata
```

Copy the files from the TF card to the `~/test` directory.

```bash
forlinx@ubuntu:/media/forlinx/DC60A5B360A59534$  cd ~/test
forlinx@ubuntu:~/test$ ls
 Image_pack_tools   ntfs-3g   rootfs  'System Volume Information'   update.sh   userdata
forlinx@ubuntu:~/test$ cd Image_pack_tools
forlinx@ubuntu:~/test/Image_pack_tools$ ls
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-export-filesystem-for-flashing-en/1787725699903_a0cabfb7_96b4_4169_8827_db4478964cad.png)

```bash
forlinx@ubuntu:~/test/Image_pack_tools$ ./rk3588-mkupdate.sh# run rk3588-mkupdate.sh
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-export-filesystem-for-flashing-en/1787725663204_3a4bf0e7_9e46_4d8b_ae86_91c93fb6c088.png)

Finally, `update.img` is generated under `Image_pack_tools/Image`.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-export-filesystem-for-flashing-en/1787724066529_629f1ad3_067f_4472_ae7f_618df8ef6a95.png)

Flash the generated image to the development board to confirm whether it is consistent.

## 4. System Partition Size Changes After Flashing

After reflashing, running `df -h` may show that the partition sizes are incorrect.

```bash
root@ok3588-buildroot:/# df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/root        14G  1.2G   12G   9% /
devtmpfs        1.8G  8.0K  1.8G   1% /dev
tmpfs           1.9G  220K  1.9G   1% /tmp
tmpfs           1.9G  668K  1.9G   1% /run
tmpfs           1.9G  240K  1.9G   1% /var/log
tmpfs           1.9G     0  1.9G   0% /dev/shm
/dev/mmcblk0p7  123M   12M  108M  10% /oem
/dev/mmcblk0p8   14G  290M   13G   3% /userdata
root@ok3588-buildroot:/#
```

Flash the exported image file to another development board and check the system partitions.

```bash
root@ok3588-buildroot:/# df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       1.5G  1.2G  148M  90% /
devtmpfs        1.8G  8.0K  1.8G   1% /dev
tmpfs           1.9G  220K  1.9G   1% /tmp
tmpfs           1.9G  668K  1.9G   1% /run
tmpfs           1.9G  240K  1.9G   1% /var/log
tmpfs           1.9G     0  1.9G   0% /dev/shm
/dev/mmcblk0p7  123M   12M  110M  10% /oem
/dev/mmcblk0p8  1.5G  290M  1.1G  22% /userdata
root@ok3588-buildroot:/#

```

You can run `resize2fs` to reset the partition size.

```bash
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

root@ok3588-buildroot:/# df -h        // check the filesystem partition size after adjustment
Filesystem      Size  Used Avail Use% Mounted on
/dev/root        14G  1.2G   12G   9% /
devtmpfs        1.8G  8.0K  1.8G   1% /dev
tmpfs           1.9G  220K  1.9G   1% /tmp
tmpfs           1.9G  668K  1.9G   1% /run
tmpfs           1.9G  240K  1.9G   1% /var/log
tmpfs           1.9G     0  1.9G   0% /dev/shm
/dev/mmcblk0p7  123M   12M  108M  10% /oem
/dev/mmcblk0p8   15G  290M   14G   3% /userdata

```
