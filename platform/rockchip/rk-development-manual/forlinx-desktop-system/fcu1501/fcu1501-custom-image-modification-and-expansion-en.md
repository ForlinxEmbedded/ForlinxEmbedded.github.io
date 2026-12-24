# FCU1501 Custom Image Modification and Expansion

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/05/2026 | V1.0 | Initial release |


## Overview

For the Forlinx FCU1501 embedded control unit, this manual describes how to add custom applications, libraries, or data scripts to the system (typically the `userdata` partition) without system source code, so that all devices can be flashed with a uniform image.

## Preparation

1. Extract the packaging tool in any directory of the virtual machine: [Image_pack_tools.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/45444988/1779088485812-f5bf9e41-9982-4602-950b-bf62f74bbcef.rar)

![](https://cdn.nlark.com/yuque/0/2026/png/45444988/1779088417638-84093f78-6f13-449a-bda6-6418b4e40992.png)

2. Prepare a default image and the files to be added to it.

---

## Procedure

### Step 1: Unpack the Default Image

```text
forlinx@ubuntu:~/test/Image_pack_tools$ ./myunpack.sh update.img
```text
![](https://cdn.nlark.com/yuque/0/2026/png/45444988/1779088522523-079f8827-1be1-436e-93a1-e97726edd46a.png)

### Step 2: Mount the userdata Image Partition

On the FCU1501, the `userdata` partition occupies all remaining space after the other partitions, so it is very large in the system. Therefore, **custom files are placed in `userdata` by default** and you do not need to worry about exceeding the partition limit.

![](https://cdn.nlark.com/yuque/0/2026/png/45444988/1779088538518-8ad28c13-bb9c-4e69-a3b8-0787146be520.png)

**If you need to place files in another partition (for example `root`), contact a Forlinx engineer.**

Create `userdata-mount` as the mount point for the image file:

```text
forlinx@ubuntu:~/test/Image_pack_tools$ sudo mount Image/userdata.img userdate-mount/
[sudo] password for forlinx:
forlinx@ubuntu:~/test/Image_pack_tools$ cd userdate-mount/
forlinx@ubuntu:~/test/Image_pack_tools/userdate-mount$ ls
```text
![](https://cdn.nlark.com/yuque/0/2026/png/45444988/1779088573229-2d502aa9-a1e0-4d7f-820c-d0d51725a6f0.png)

If the corresponding `/dev/loopX` device shows **Use% = 100%**, you must perform the expansion in Step 3 first. If there is sufficient space, skip to Step 4.

### Step 3: Expand the Image File

**Note: Before operating on the image file, make sure it is not mounted.**

1. Unmount the current mount point:

```text
sudo umount ~/test/Image_pack_tools/userdate-mount
```text
2. Enlarge the physical file. Enter the image directory and use `truncate` to add the required space (the example adds 200 MB):

```text
cd ~/test/Image_pack_tools/Image/
truncate -s +200M ./userdata.img
```text
3. Check and repair the file system:

```text
e2fsck -f ./userdata.img
```text
_You must wait until all 5 passes complete successfully._

4. Expand the file system boundary so ext4 recognizes the added space:

```text
resize2fs ./userdata.img
```text
![](https://cdn.nlark.com/yuque/0/2026/png/45444988/1779088665078-c9e1b4c8-2889-4474-a529-d4cbe1e524b6.png)

### Step 4: Mount the Image and Write Files

1. Mount the image to the specified directory:

```text
sudo mount ~/test/Image_pack_tools/Image/userdata.img ~/test/Image_pack_tools/userdate-mount/
```text
![](https://cdn.nlark.com/yuque/0/2026/png/45444988/1779088681088-aac09b81-5f54-4e8c-8e32-5822f09b84d9.png)

2. Copy the custom files (for example `control_paint-3568-5-10`) into the mount directory. Adding `-u` updates only changed files:

```text
forlinx@ubuntu:~/test/Image_pack_tools$ sudo cp control_paint-3568-5-10 userdate-mount/ -r -u
```text
![](https://cdn.nlark.com/yuque/0/2026/png/45444988/1779088696114-0700d498-6614-43cb-82d9-f1de73b1a76d.png)

3. Flush disk caches to ensure all data is written from memory into the image file:

```text
sync
```text
---

### Step 5: Unmount the Image

After copying the files, **always unmount the image** before packaging the firmware; otherwise the generated flashing package will be corrupted.

```text
sudo umount ~/test/Image_pack_tools/userdate-mount/
```text
---

### Step 6: Package the Image

Run the packaging script and **give the new image a new name**:

```text
forlinx@ubuntu:~/test/Image_pack_tools$ ./mymkupdate.sh -o update_new.img
```text
![](https://cdn.nlark.com/yuque/0/2026/png/45444988/1779088715003-849f6313-34d0-461c-b7ec-d6db0723ebfe.png)

Finally, flash the new image to the board for verification.
