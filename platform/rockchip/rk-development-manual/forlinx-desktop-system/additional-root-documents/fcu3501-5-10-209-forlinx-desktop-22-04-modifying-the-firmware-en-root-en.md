# FCU3501 5.10.209 Forlinx Desktop 22.04 Modifying the firmware

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 29/09/2025 | V1.0 | Initial release |

## Overview

To simplify initial configuration of multiple devices, this document describes how to modify the image.

## 1. Application Scenario
+ The FCU3501 hardware and software are not open source, so to simplify flashing, this document provides a method to unpack the image, modify the file system, and repackage it.
+ After performing the steps below, you no longer need to reinstall programs and repeat configuration on every device after each flash.

### 2. Procedure
[Image_pack_tools.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45535139/1759115769368-f868bb9a-676d-49ed-aa72-5183f3515c88.zip)

👿👿👿 Do not mix this with the FCU2601 annex package, or an error will occur.

#### 1. Extracting the Toolkit
Copy the toolkit to any directory in the development environment provided with the release materials (Ubuntu 22.04 virtual machine) and extract it with the following command

```shell
forlinx@ubuntu:~/pxy/fcu3501$ unzip Image_pack_tools
Archive:  Image_pack_tools.zip
   creating: Image_pack_tools/
  inflating: Image_pack_tools/rk3588-mkupdate.sh
  inflating: Image_pack_tools/afptool
  inflating: Image_pack_tools/rkImageMaker
  inflating: Image_pack_tools/unpack.sh
```


#### 2. Copying the Image
Copy the default image into the extracted `Image_pack_tools` folder

#### 3. Unpacking
Enter `Image_pack_tools` in the terminal and unpack with the following command

```shell
forlinx@ubuntu:~/pxy/fcu3501$ cd Image_pack_tools
forlinx@ubuntu:~/pxy/fcu3501/Image_pack_tools$ ls
afptool  rk3588-mkupdate.sh  rkImageMaker  unpack.sh
forlinx@ubuntu:~/pxy/fcu3501/Image_pack_tools$ ./unpack.sh
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-5-10-209-forlinx-desktop-22-04-modifying-the-firmware-en-root-en/d33_img001.png)

#### 4. Modifying the File System
Enter the generated `Image` folder in the terminal, create a new directory, and mount `rootfs.img`.

You can then modify configuration files or add customer applications.

For example, to add a customer application, place it in `/target/usr/bin` and run `chmod +x <application>` to add execute permission.

Tested together with the auto-start script configuration method; after flashing the modified image, the auto-start script works normally.

```shell
forlinx@ubuntu:~/pxy/fcu3501/Image_pack_tools$ mkdir target
forlinx@ubuntu:~/pxy/fcu3501/Image_pack_tools$ sudo mount rootfs.img target/
forlinx@ubuntu:~/pxy/fcu3501/Image_pack_tools$ cd target/
forlinx@ubuntu:~/pxy/fcu3501/Image_pack_tools/target$
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-5-10-209-forlinx-desktop-22-04-modifying-the-firmware-en-root-en/d33_img002.png)

Modifying the `target` directory directly modifies the final file system.

You can also use `chroot target` to treat `target` as the root directory `/` (see the `chroot` documentation for details)

to simulate operating on the development board and configure the file system.

To pre-install packages with `apt-get` from the command line, run commands with the mounted file system directory specified as the root directory:

```shell
forlinx@ubuntu:~/pxy/fcu3501/Image_pack_tools/target$ cd ..
forlinx@ubuntu:~/pxy/fcu3501/Image_pack_tools$ sudo chroot target/
```

Search for installed packages:

```plain
apt list --installed | grep package_name
```

Uninstall an existing package based on the search results:

```plain
apt remove package_name
```


#### 5. Unmounting and Repackaging
Use the following command to unmount and repackage the image. A new modified `update.img` is generated in `Image_pack_tools`; flash it normally.

```shell
forlinx@ubuntu:~/pxy/fcu3501/Image_pack_tools/target$ cd ..
forlinx@ubuntu:~/pxy/fcu3501/Image_pack_tools$ sudo umount target
$ ./rk3588-mkupdate.sh
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-5-10-209-forlinx-desktop-22-04-modifying-the-firmware-en-root-en/d33_img003.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu3501/fcu3501-5-10-209-forlinx-desktop-22-04-modifying-the-firmware-en-root-en/d33_img004.png)
