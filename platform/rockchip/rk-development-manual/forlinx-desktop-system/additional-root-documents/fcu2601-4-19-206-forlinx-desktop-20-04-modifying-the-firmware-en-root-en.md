# FCU2601 4.19.206 Forlinx Desktop 20.04 Modifying the firmware

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/12/2024 | V1.0 | Initial release |


## Overview

To simplify initial configuration across multiple devices, this manual describes how to modify the system image.

## 1. Use Case

- The FCU2601 hardware and software are not open source. To make flashing easier, this manual provides a method to unpack the image, modify the file system, and repackage it.
- After performing these steps, you do not need to install programs and repeat configuration on every device after each flash.

## 2. Procedure

[Image_pack_tools.tar](https://forlinx-book.yuque.com/attachments/yuque/0/2024/tar/45471259/1734767063257-d24ef6e5-3767-42d7-9159-ed6cd15a8ffc.tar)

### 2.1 Extract the Tool Package

Copy the tool package to any directory in the Ubuntu 18.04 virtual machine provided in the release materials, then extract it:

```text
forlinx@ubuntu:~/test$ tar -xvf Image_pack_tools.tar.bz2
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-modifying-the-firmware-en-root-en/1734768366361_d9093e14_6e32_4d0e_b4e3_c63ed8a786d4.png)

### 2.2 Copy the Image

Copy the default image into the extracted `Image_pack_tools` folder.

### 2.3 Unpack

Enter `Image_pack_tools` in a terminal and run:

```text
forlinx@ubuntu:~/test$ cd Image_pack_tools/
forlinx@ubuntu:~/test/Image_pack_tools$ ./unpack.sh
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-modifying-the-firmware-en-root-en/1734768733539_c8ae18cd_2911_415b_b9a9_77094ac75a98.png)

### 2.4 Modify the File System

Enter the generated `Image` directory, create a new directory, and mount `rootfs.img` so you can modify configuration files or add customer applications.

To add a customer application, place it in `/target/usr/bin` and run `chmod +x <application>` to make it executable. Verify that the auto-start script works after flashing the modified image.

```text
forlinx@ubuntu:~/test/Image_pack_tools/Image$ cd Image
forlinx@ubuntu:~/test/Image_pack_tools/Image$ mkdir target
forlinx@ubuntu:~/test/Image_pack_tools/Image$ sudo mount rootfs.img ./target/
forlinx@ubuntu:~/test/Image_pack_tools/Image$ cd target/
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-modifying-the-firmware-en-root-en/1734769039845_ac01231e_c500_4952_8d37_6b6e54a22e81.png)

Any changes made directly in `target` are applied to the final file system.

You can also use `chroot target` to run with `target` as the root directory, simulating operations on the development board to configure the file system.

To preinstall programs via `apt-get` from the command line, run commands with the mounted file system as the specified root directory:

```text
forlinx@ubuntu:~/test/Image_pack_tools/Image$ sudo chroot target/
```
Search for installed packages:

```text
apt list --installed | grep <package-name>
```
Remove an existing package:

```text
apt remove <exact-package-name>
```
### 2.5 Unmount and Repackage

Unmount the directory and repackage the image. A new image named `update_new.img` is generated in `Image_pack_tools` and can be flashed normally.

```text
forlinx@ubuntu:~/test/Image_pack_tools/Image/target$ cd ..
forlinx@ubuntu:~/test/Image_pack_tools/Image$ sudo umount ./target
forlinx@ubuntu:~/test/Image_pack_tools/Image$ cd ..
forlinx@ubuntu:~/test/Image_pack_tools$ ./mkupdate.sh
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-modifying-the-firmware-en-root-en/1734769125905_d5a446ee_b147_453c_8e47_79414cea5581.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-modifying-the-firmware-en-root-en/1734769164074_38c1dbaf_8e57_41bc_8674_fc96f8aec9c5.png)
