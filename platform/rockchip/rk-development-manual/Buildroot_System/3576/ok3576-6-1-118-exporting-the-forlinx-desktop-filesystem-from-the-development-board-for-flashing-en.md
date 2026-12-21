# OK3576 6.1.118 Exporting the Forlinx Desktop Filesystem from the Development Board for Flashing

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
Export the filesystem of the OK3576 board for image cloning and flashing.

**Note:** During testing, keep the filesystem of the source development board unchanged. Flash the exported filesystem to another development board and perform the full change only after the test passes.

## Background
1. A user is working with a Forlinx Desktop image and has installed the required environment in the development board image. Because of resource or environment constraints, the user does not want to export the filesystem by connecting to a virtual machine and using incremental `rsync` synchronization.
2. In a field environment, the filesystem must be preserved to reproduce the issue; in this case, operating only through the serial port is more convenient.

## Test Preparation
- An OK3576 development board, a USB drive or TF card with sufficient capacity, a USB Type-C cable, the RK OTG flashing and debugging environment, and the related materials and source code from this article.
- Check that the USB drive or TF card used to store the exported Forlinx Desktop filesystem is formatted as NTFS. If not, format it as NTFS.

## Attachment
[ok3576_Mirror_Export.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/60826624/1793330169595-ef721f74-2ebe-4b49-b6c9-d994d6e2807d.zip)

## 3576 6.1.118 Buildroot

### 1. Unpack the Firmware on the PC and Copy the Tools and Image Files to the TF Card
Prepare a TF card of 64 GB or larger (depending on the image size) and format it as NTFS.

Copy `ntfs-3g`, `update.sh`, and `Image_pack_tools` to the TF card.

![Tools copied to the TF card](https://cdn.nlark.com/yuque/0/2026/png/60826624/1787710804344-9a550154-49a2-4118-a889-1933c61fa93d.png)

Unpack the factory image `update.img` as shown below.

![Unpacking update.img](https://cdn.nlark.com/yuque/0/2026/png/60826624/1793329971579-a26faa3d-e85c-4da7-9eb7-4da6d9e48f8d.png)

Copy the three files `MiniLoaderAll.bin`, `package-file`, and `parameter.txt` from the `Output/Android` directory to the `Image_pack_tools` folder.

![Copying loader files](https://cdn.nlark.com/yuque/0/2026/png/60826624/1787710753897-4de43554-eed6-4a73-8357-a5030d4ce1cd.png)

Copy `misc.img`, `oem.img`, `recovery.img`, `uboot.img`, and `env.img` from the `Output/Android/Image` directory to the `Image_pack_tools` folder.

![Copying image files](https://cdn.nlark.com/yuque/0/2026/png/60826624/1787726869405-4141907e-8d03-47d2-b64d-85da5f5bd175.png)

If you have modified the kernel image yourself, copy your generated `boot.img` to `Image_pack_tools` (if not, copy the unpacked `boot.img` there).

After copying, the `Image_pack_tools` folder contains the following files:

![Image_pack_tools contents](https://cdn.nlark.com/yuque/0/2026/png/60826624/1787727143481-f30be34f-ebb2-4d32-b7b8-b7a005949aff.png)

During the operation, check the actual system partitions and modify the MMC partitions in `update.sh` accordingly.

### 2. On the Board, Enter the Recovery System and Copy the Exported Partition Images
```text
# mkdir -p /media                       # Create a mount directory and mount it at /media/udisk0; needed only once, skip if the directory already exists
# ln -s /mnt/udisk /media/udisk0

# cp /media/udisk0/update.sh ./        # Copy the partition image export script
# chmod 777 update.sh
# ./update.sh
```

![Export in progress](https://cdn.nlark.com/yuque/0/2026/png/60826624/1787724108779-c842a630-12bb-4921-997f-e81757b119f1.png)

After the copy completes, the blue LED on the SoM changes from steady on to a heartbeat pattern.

### 3. Generate the update.img Image
```text
forlinx@OK3576:/media/forlinx/0C38EB5238EB397A$ cd ~/test
forlinx@OK3576:~/test$ ls
 Image_pack_tools   rootfs                       update.sh
 ntfs-3g           'System Volume Information'   userdata
forlinx@OK3576:~/test$ cd Image_pack_tools
forlinx@OK3576:~/test/Image_pack_tools$ ls
```

![Directory listing](https://cdn.nlark.com/yuque/0/2026/png/60826624/1787724222241-d1d78c64-e9ad-4b3f-8fc4-588104ed128b.png)

```text
forlinx@OK3576:~/test/Image_pack_tools$ ./rk3576-mkupdate.sh
```

The following error may occur:

```text
forlinx@OK3576:~/test/Image_pack_tools$ ./rk3576-mkupdate.sh
start to make update.img...
Error:No found parameter!
```

To fix it, modify the addresses in the red boxes in the image below as indicated. Alternatively, create an `Image` folder under `Image_pack_tools` and copy the required images—`parameter.txt`, `MiniLoaderAll.bin`, `boot.img`, `misc.img`, `env.img`, `oem.img`, `recovery.img`, `rootfs.img`, `userdata.img`, and `uboot.img`—from the `Image_pack_tools` directory into it.

![Fixing the parameter paths](https://cdn.nlark.com/yuque/0/2026/png/60826624/1787724574706-c8595ffe-bb27-4e0a-add9-3859eabd9e05.png)

Generate the `update.img` image.

![Generated image](https://cdn.nlark.com/yuque/0/2026/png/60826624/1787725580354-fc94c285-ab80-4726-9cb7-15bdb195cc80.png)

![Generated image 2](https://cdn.nlark.com/yuque/0/2026/png/60826624/1787725618039-9a325b3c-0fca-45ff-b30e-ade996ff7f4e.png)

Flash the generated image to the development board to confirm that it is consistent.

### 4. Adjust the Partition Size
Run the `resize2fs` command to reset the partition size.

```text
root@OK3576-C-buildroot:~# df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/root        55G  1.5G   51G   3% /
devtmpfs        3.9G     0  3.9G   0% /dev
tmpfs           3.9G     0  3.9G   0% /dev/shm
tmpfs           1.6G  1.8M  1.6G   1% /run
tmpfs           3.9G  4.0K  3.9G   1% /tmp
/dev/mmcblk0p7  1.9G  170M  1.7G  10% /userdata
root@OK3576-C-buildroot:~#
```

```text
root@OK3576-C-buildroot:~# df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       1.9G  1.6G  200M  89% /
devtmpfs        965M     0  965M   0% /dev
tmpfs           977M     0  977M   0% /dev/shm
tmpfs           391M  1.8M  389M   1% /run
tmpfs           977M  4.0K  977M   1% /tmp
/dev/mmcblk0p7  1.9G  170M  1.6G  10% /userdata
```

```text
root@OK3576-C-buildroot:~# resize2fs /dev/mmcblk0p8
resize2fs 1.47.0 (5-Feb-2023)
Filesystem at /dev/mmcblk0p8 is mounted on /; on-line resizing required
old_desc_blocks = 1, new_desc_blocks = 4
The filesystem on /dev/mmcblk0p8 is now 6958075 (4k) blocks long.

root@OK3576-C-buildroot:~# resize2fs /dev/mmcblk0p7
resize2fs 1.47.0 (5-Feb-2023)
Filesystem at /dev/mmcblk0p7 is mounted on /userdata; on-line resizing required
old_desc_blocks = 1, new_desc_blocks = 1
The filesystem on /dev/mmcblk0p7 is now 524288 (4k) blocks long.

root@OK3576-C-buildroot:~# df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/root        27G  1.6G   24G   7% /
devtmpfs        965M     0  965M   0% /dev
tmpfs           977M     0  977M   0% /dev/shm
tmpfs           391M  1.8M  389M   1% /run
tmpfs           977M  4.0K  977M   1% /tmp
/dev/mmcblk0p7  2.0G  170M  1.7G  10% /userdata
root@OK3576-C-buildroot:~#
```
