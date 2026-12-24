# FCU2601 4.19.206 Forlinx Desktop 20.04 Modifying the Firmware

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
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45471259/1734768366361-d9093e14-6e32-4d0e-b4e3-c63ed8a786d4.png)

### 2.2 Copy the Image

Copy the default image into the extracted `Image_pack_tools` folder.

### 2.3 Unpack

Enter `Image_pack_tools` in a terminal and run:

```text
forlinx@ubuntu:~/test$ cd Image_pack_tools/
forlinx@ubuntu:~/test/Image_pack_tools$ ./unpack.sh
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45471259/1734768733539-c8ae18cd-2911-415b-b9a9-77094ac75a98.png)

### 2.4 Modify the File System

Enter the generated `Image` directory, create a new directory, and mount `rootfs.img` so you can modify configuration files or add customer applications.

To add a customer application, place it in `/target/usr/bin` and run `chmod +x <application>` to make it executable. Verify that the auto-start script works after flashing the modified image.

```text
forlinx@ubuntu:~/test/Image_pack_tools/Image$ cd Image
forlinx@ubuntu:~/test/Image_pack_tools/Image$ mkdir target
forlinx@ubuntu:~/test/Image_pack_tools/Image$ sudo mount rootfs.img ./target/
forlinx@ubuntu:~/test/Image_pack_tools/Image$ cd target/
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45471259/1734769039845-ac01231e-c500-4952-8d37-6b6e54a22e81.png)

Any changes made directly in `target` are applied to the final file system.

You can also use `chroot target` to run with `target` as the root directory, simulating operations on the development board to configure the file system.

To preinstall programs via `apt-get` from the command line, run commands with the mounted file system as the specified root directory:

```text
forlinx@ubuntu:~/test/Image_pack_tools/Image$ sudo chroot target/
```text
Search for installed packages:

```text
apt list --installed | grep <package-name>
```text
Remove an existing package:

```text
apt remove <exact-package-name>
```text
### 2.5 Unmount and Repackage

Unmount the directory and repackage the image. A new image named `update_new.img` is generated in `Image_pack_tools` and can be flashed normally.

```text
forlinx@ubuntu:~/test/Image_pack_tools/Image/target$ cd ..
forlinx@ubuntu:~/test/Image_pack_tools/Image$ sudo umount ./target
forlinx@ubuntu:~/test/Image_pack_tools/Image$ cd ..
forlinx@ubuntu:~/test/Image_pack_tools$ ./mkupdate.sh
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45471259/1734769125905-d5a446ee-b147-453c-8e47-79414cea5581.png)

![](https://cdn.nlark.com/yuque/0/2024/png/45471259/1734769164074-38c1dbaf-8e57-41bc-8674-fc96f8aec9c5.png)
