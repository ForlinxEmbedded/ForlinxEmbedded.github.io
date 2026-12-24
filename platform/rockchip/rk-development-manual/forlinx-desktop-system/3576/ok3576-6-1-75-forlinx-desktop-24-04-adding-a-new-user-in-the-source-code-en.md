# OK3576 6.1.75 Forlinx Desktop 24.04 Adding a New User in the Source Code

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/07/2026 | V1.0 | Initial release |


## Overview

This manual describes how to add a new user in the source code for the OK3576 platform running Ubuntu 24.04. Other platforms can use it as a reference.

## 1. Modification Method

### 1.1 Install the chroot Tool

Install the tool in the VM development environment and mount the file system image:

```text
forlinx@ubuntu:~$ sudo apt install qemu-user-static -y
forlinx@ubuntu:~$ sudo apt-get install git ssh make gcc libssl-dev liblz4-tool
forlinx@ubuntu20:~/3576/ubuntu24/OK3576-linux6.1.84-source/ubuntu$ mkdir rootfs
forlinx@ubuntu20:~/3576/ubuntu24/OK3576-linux6.1.84-source/ubuntu$ sudo mount noble-rootfs.img rootfs/
[sudo] password for forlinx:
forlinx@ubuntu20:~/3576/ubuntu24/OK3576-linux6.1.84-source/ubuntu$ cd rootfs/
```text
### 1.2 Create the New User

Use `chroot` to mount the file system image into the local VM environment:

```text
forlinx@ubuntu20:~/nas/3576/ubuntu24/OK3576-linux6.1.84-source/ubuntu/rootfs$ sudo chroot ./
root@ubuntu20:/# ls
bin                boot  dev  home  lib.usr-is-merged  media  opt      overlay-firmware  rktoolkit  run   sbin.usr-is-merged  srv  tmp  var
bin.usr-is-merged  data  etc  lib   lost+found         mnt    overlay  proc              root       sbin  snap                sys  usr
root@ubuntu20:/#

# Add the new user after entering the system
root@ubuntu20:/# adduser csh
perl: warning: Setting locale failed.
perl: warning: Please check that your locale settings:
        LANGUAGE = (unset),
        LC_ALL = (unset),
        LC_NUMERIC = "zh_CN.UTF-8",
        LC_TIME = "zh_CN.UTF-8",
        LC_MEASUREMENT = "zh_CN.UTF-8",
        LC_TELEPHONE = "zh_CN.UTF-8",
        LC_IDENTIFICATION = "zh_CN.UTF-8",
        LC_PAPER = "zh_CN.UTF-8",
        LC_MONETARY = "zh_CN.UTF-8",
        LC_NAME = "zh_CN.UTF-8",
        LC_ADDRESS = "zh_CN.UTF-8",
        LANG = "en_US.UTF-8"
    are supported and installed on your system.
perl: warning: Falling back to the standard locale ("C").
info: Adding user `csh' ...
info: Selecting UID/GID from range 1000 to 59999 ...
info: Adding new group `csh' (1001) ...
info: Adding new user `csh' (1001) with group `csh (1001)' ...
info: Creating home directory `/home/csh' ...
info: Copying files from `/etc/skel' ...
New password:
Retype new password:
Sorry, passwords do not match.
passwd: Authentication token manipulation error
passwd: password unchanged
Try again? [y/N] y
New password:
Retype new password:
passwd: password updated successfully
Changing the user information for csh
Enter the new value, or press ENTER for the default
        Full Name []:
        Room Number []:
        Work Phone []:
        Home Phone []:
        Other []:
Is the information correct? [Y/n] y
info: Adding new user `csh' to supplemental / extra groups `users' ...
info: Adding user `csh' to group `users' ...
```text
### 1.3 Verify in the Source

```text
# Switch to the new user in the current environment for a test
root@ubuntu20:/# su csh
csh@ubuntu20:/$ ls

# Press Ctrl+D to exit chroot, then unmount rootfs and perform a full build
forlinx@ubuntu20:~/nas/3576/ubuntu24/OK3576-linux6.1.84-source/ubuntu/rootfs$ cd ..
forlinx@ubuntu20:~/nas/3576/ubuntu24/OK3576-linux6.1.84-source/ubuntu$ sudo umount rootfs
```text
## 2. Verification on the Development Board

Flash the system and enter the login screen. After entering the account and password, the command-line user name changes to `csh`, indicating the change succeeded.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-75-forlinx-desktop-24-04-adding-a-new-user-in-the-source-code-en/1785460186017_d0b87448_0824_4425_8055_b6ecef0979df.png)
