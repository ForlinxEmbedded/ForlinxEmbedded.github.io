# OK1126B 6.1.141 Buildroot Adding a New User

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/04/2026 | V1.0 | Initial release |

## Overview

This article describes how to add a new user on OK1126B Buildroot. It applies to the OK1126B Linux 6.1.141 R1 materials. Other platforms may use this as a reference, but differences exist between platforms and customers should adapt the steps to their own use.

## 1. Background

During development, some customers need to create a new user for their own use.

## 2. Modification Method

1. Create the `buildroot/system/user.txt` file:

```plain
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source$ vi buildroot/system/user.txt
```

Contents of `user.txt`:

```plain
test 2000 test 2000 =testtest /home/test /bin/sh -
```

Parameter description:

- `test`: user name
- `2000`: UID
- `test`: user group
- `2000`: GID
- `=testtest`: login password is `testtest`
- `/home/test`: home directory is `/home/test`
- `/bin/sh`: shell
- `-`: not set

2. Open the Buildroot configuration:

```plain
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source$ ./build.sh bconfig
```

> System configuration

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-adding-a-new-user-en/e15_03_img005.png)

Under **System configuration**, locate **Path to the users tables**, enter `system/user.txt`, and save the configuration.

3. Rebuild the image:

```plain
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source$ ./build.sh rootfs
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source$ ./build.sh updateimg
```

You can flash `rootfs.ext2` individually or flash `update.img` directly.
