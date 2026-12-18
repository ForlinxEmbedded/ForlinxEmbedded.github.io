# OK3588 5.10.66 Buildroot Adding a New User

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |

## Overview

OK3588 5.10.66 Buildroot: how to add a new user.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |

1) Create a `user_table.txt` file in the `buildroot/system` path of the source code.

```text
forlinx@ubuntu:~/3568.5.10/OK3568_Linux_fs$ vi buildroot/system/user_table.txt 
```

Add the following content to the file:

```text
username (aka login name) is: foo
uid is computed by Buildroot
main group is: bar
main group gid is computed by Buildroot
clear-text password is: blabla, will be crypt(3)-encoded, and login is disabled.
home is: /home/foo
shell is: /bin/sh
foo is also a member of groups: alpha and bravo
comment is: Foo user
```

2) Modify the Buildroot configuration.

```text
forlinx@ubuntu:~/3568.5.10/OK3568_Linux_fs$ cd buildroot/
forlinx@ubuntu:~/3568.5.10/OK3568_Linux_fs/buildroot$ make menuconfig
```

Find **Path to the users tables** under **System configuration** and enter `system/user_table.txt`.

![](https://cdn.nlark.com/yuque/0/2024/png/46863139/1722997286314-7ca45733-b275-4f4c-a13a-7e2968588400.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_21%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10)

Save and exit.

3) Run `./build.sh` for a full build and flash the generated `update.img` to the development board.

```text
forlinx@ubuntu:~/3568.5.10/OK3568_Linux_fs/buildroot$ cd -
/home/forlinx/3568.5.10/OK3568_Linux_fs
forlinx@ubuntu:~/3568.5.10/OK3568_Linux_fs$ ./build.sh
forlinx@ubuntu:~/3568.5.10/OK3568_Linux_fs$ ls rockdev/update.img 
rockdev/update.img
```
