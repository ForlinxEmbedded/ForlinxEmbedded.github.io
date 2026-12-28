# OKMX8MM Linux 4.14.78 Creating a Boot Animation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MM platform. OKMX8MM currently has no boot animation, only a boot logo that remains visible from U-Boot until the kernel finishes booting. Customers who want a boot animation may follow this chapter. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to create a boot animation on the OKMX8MM Linux 4.14.78 system.

## 1. Downloading the psplash Source

1. Download psplash with `git clone git://git.yoctoproject.org/psplash`; it will be placed in the `psplash` folder in the current directory:

```plain
forlinx@ubuntu:~$ git clone git://git.yoctoproject.org/psplash
Cloning into 'psplash'...
remote: Enumerating objects: 11, done.
remote: Counting objects: 100% (11/11), done.
remote: Compressing objects: 100% (11/11), done.
remote: Total 306 (delta 2), reused 0 (delta 0), pack-reused 295
Receiving objects: 100% (306/306), 128.73 KiB | 74.00 KiB/s, done.
Resolving deltas: 100% (192/192), done.
```

2. After the download completes, a `psplash` folder is created in the current directory. Enter it.

```plain
forlinx@ubuntu:~$ cd psplash/
forlinx@ubuntu:~/psplash$ ls
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mm-linux4-14-78-boot-animation/1719372500180_0098bf9d_93ea_4e07_a1e0_9e55247091f5.png)

You will see a `make-image-header.sh` script, which will be used later to convert images into header files.

3. Before using the script, install the required libraries; otherwise an error will occur.

```plain
forlinx@ubuntu:~/psplash$ sudo apt-get install libgdk-pixbuf2.0-dev
[sudo] password for forlinx:
Reading package lists... Done
Building dependency tree
Reading state information... Done
The following package was automatically installed and is no longer required:
  linux-hwe-5.4-headers-5.4.0-84
Use 'sudo apt autoremove' to remove it.
[…]
forlinx@ubuntu:~/psplash$ sudo apt-get install build-essential libncurses5-dev
Reading package lists... Done
Building dependency tree
Reading state information... Done
[…]
```

4. Copy the image you want to use into the `psplash` folder. Here the Forlinx logo is used, named `logo-1024x600.png`, and the progress bar frame is named `logo-bar.png`.

Main image `logo-1024x600.png`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mm-linux4-14-78-boot-animation/1719372500429_de859075_2c18_4bae_b942_6a99ff68c0a5.png)

Progress bar image `logo-bar.png`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mm-linux4-14-78-boot-animation/1719372500704_2e4e1f6d_7714_4f92_8071_27f1afa0cb34.png)

Copy both images into the `psplash` source directory, as shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mm-linux4-14-78-boot-animation/1719372500905_17cdef82_c00c_4303_aad9_503a695f7fe9.png)

## 2. Creating the Logo and Progress Bar

1. Run the following command in the `psplash` source directory to generate `logo-1024x600-img.h`:

```plain
forlinx@ubuntu:~/psplash$ ./make-image-header.sh logo-1024x600.png POKY
forlinx@ubuntu:~/psplash$ ls
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mm-linux4-14-78-boot-animation/1719372501138_315f1154_d71a_4dd3_b6ee_39a36dc37840.png)

The `POKY` parameter is simply a variable passed into `logo-1024x600-img.h`; you can open the file to inspect it.

```plain
forlinx@ubuntu:~/psplash$ vi logo-1024x600-img.h
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mm-linux4-14-78-boot-animation/1719372501345_6c5dc38e_6c5f_4265_ae21_6a1d59f9a756.png)

As can be seen, the `POKY` parameter is required because this macro definition is used elsewhere.

2. Return to the `psplash` source directory and run the following command to generate `logo-bar-img.h`:

```plain
forlinx@ubuntu:~/psplash$ ./make-image-header.sh logo-bar.png BAR
forlinx@ubuntu:~/psplash$ ls
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mm-linux4-14-78-boot-animation/1719372501552_185b8c87_204a_4bf5_8703_703557a2d322.png)

Likewise, open `logo-bar-img.h`. It must include the `BAR` parameter because this macro definition is used elsewhere.

```plain
forlinx@ubuntu:~/psplash$ vi logo-bar-img.h
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mm-linux4-14-78-boot-animation/1719372501741_b2898e98_9263_4d26_8282_322bcd9d884d.png)

3. Open `psplash.c` and change `#include "psplash-poky-img.h"` to `#include "logo-1024x600-img.h"`, and `#include "psplash-bar-img.h"` to `#include "logo-bar-img.h"`. The result is shown below.

```plain
forlinx@ubuntu:~/psplash$ vi psplash.c
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mm-linux4-14-78-boot-animation/1719372502562_d25fa61f_2fd4_45c7_bd80_e08b23a74cb1.png)

Save and exit `psplash.c`, then return to the source directory.

4. Create the `autogen.sh` script used to generate the `Makefile`:

```plain
forlinx@ubuntu:~/psplash$ vi autogen.sh
```

Content:

```plain
#!/bin/bash
aclocal
autoheader
automake --add-missing
autoconf
```

After creating the script, grant it executable permission and run it.

```plain
forlinx@ubuntu:~/psplash$ chmod 777 autogen.sh
forlinx@ubuntu:~/psplash$ ./autogen.sh
configure.ac:7: installing './compile'
configure.ac:3: installing './install-sh'
configure.ac:3: installing './missing'
Makefile.am: installing './INSTALL'
Makefile.am: installing './depcomp'
```

5. Modify `Makefile.am`, replacing `psplash-poky-img.h` with `logo-1024x600-img.h` and `psplash-bar-img.h` with `logo-bar-img.h`.

```plain
forlinx@ubuntu:~/psplash$ vi Makefile.am
```

The modified `Makefile.am` is shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mm-linux4-14-78-boot-animation/1719372502776_72ceda23_4d54_4418_b215_69e6d9e35717.png)

Save and exit `Makefile.am`, then return to the source directory.

6. Run the following command to enable the environment variables.

```plain
forlinx@ubuntu:~/psplash$ . /opt/fsl-imx-xwayland/4.14-sumo/environment-setup-aarch64-poky-linux
```

7. Once the environment variables are enabled, run the following command to configure the cross-compilation toolchain.

```plain
forlinx@ubuntu:~/psplash$ ./configure --host=aarch64-poky-linux
configure: loading site script /opt/fsl-imx-xwayland/4.14-sumo/site-config-aarch64-poky-linux
checking for a BSD-compatible install... /usr/bin/install -c
checking whether build environment is sane... yes
checking for aarch64-poky-linux-strip... aarch64-poky-linux-strip
checking for a thread-safe mkdir -p... /bin/mkdir -p
checking for gawk... no
checking for mawk... mawk
checking whether make sets $(MAKE)... yes
checking whether make supports nested variables... yes
checking for style of include used by make... GNU
[…]
```

8. Run `make` to build.

```plain
forlinx@ubuntu:~/psplash$ make
cd . && /bin/bash /home/forlinx/psplash/missing automake-1.15 --gnu Makefile
 cd . && /bin/bash ./config.status Makefile depfiles
config.status: creating Makefile
config.status: executing depfiles commands
./make-image-header.sh base-images/psplash-bar.png BAR
make  all-am
make[1]: Entering directory '/home/forlinx/psplash'
aarch64-poky-linux-gcc  --sysroot=/opt/fsl-imx-xwayland/4.14-sumo/sysroots/aarch64-poky-linux -DHAVE_CONFIG_H -I.    -g -Wall -Wextra  -D_GNU_SOURCE -DFONT_HEADER=\"radeon-font.h\" -DFONT_DEF=radeon_font -O2 -pipe -g -feliminate-unused-debug-types  -MT psplash-psplash.o -MD -MP -MF .deps/psplash-psplash.Tpo -c -o psplash-psplash.o `test -f 'psplash.c' || echo './'`psplash.c
[…]
```

After the build completes, the `psplash` and `psplash-write` files are generated in the source directory.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mm-linux4-14-78-boot-animation/1719372502958_9ec8394a_4b49_4bdd_afcf_ea1fb430e7ec.png)

## 3. Replacing the Factory Logo

Copy the built `psplash` and `psplash-write` files into `/usr/bin` of the factory root filesystem on the development board.

```plain
okmx8mm login:root
Last login: Thu Jun 20 10:00:15 UTC 2019 on tty7
root@okmx8mm:~# cd /usr/bin/
root@okmx8mm:/usr/bin# ls psp*
psplash  psplash-default  psplash-write
root@okmx8mm:/usr/bin# rm psplash
root@okmx8mm:/usr/bin# rm psplash-write
root@okmx8mm:/usr/bin# cp /run/media/sda1/psplash ./
root@okmx8mm:/usr/bin# cp /run/media/sda1/psplash-write ./
root@okmx8mm:/usr/bin# sync
```

Save and reboot; the boot animation has now been replaced. The result is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mm-linux4-14-78-boot-animation/1719372503352_8c75ad42_f798_4d82_b6fc_a8177d0c7fa4.png)
