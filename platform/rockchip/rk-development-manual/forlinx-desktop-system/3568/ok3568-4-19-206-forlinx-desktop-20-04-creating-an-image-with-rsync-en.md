# OK3568 4.19.206 Forlinx Desktop 20.04 Creating an Image with rsync

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## Scope

This manual applies primarily to the Forlinx OK3568-C platform running Linux 4.19.206. Other platforms may use it as a reference, but details differ between platforms and customers should adapt the steps accordingly.

## Creating an Image with rsync

**Note:** If a customer application is very large, the `target` directory may not have enough space to hold it.

If your changes are extensive, the mounted image may be too small to accommodate the replacement root file system. To enlarge the image (perform the following in the virtual machine), use two commands:

```text
sudo fsck.ext3 -f ubuntu.img
sudo resize2fs ubuntu.img SIZE
```text
The first command checks the current size and directory structure of the image; only after it completes can the image be resized. `SIZE` is the number of 4 KB blocks (for example, `SIZE=783770` gives about 3.2 GB and `SIZE=1250000` gives about 5 GB).

This manual describes synchronizing file system contents between two systems with `rsync` for real-time updates. `rsync` synchronizes files between a local host and a remote host (local-to-remote push and remote-to-local pull).

The example uses an OK3568 development board and an Ubuntu PC virtual machine to synchronize `cutecom` (a graphical serial debugging tool for Ubuntu) installed on the board into `3568-desktop-release/rootfs/ubuntu.img`.

Ubuntu development environment IP: `172.16.0.174`

OK3568 development board IP: `172.16.0.169`

Make sure both hosts can ping each other and can both reach the internet.

### Development Environment

1. Set a root password with `sudo passwd root`.
2. Edit `/etc/ssh/sshd_config` to allow SSH remote login:

```text
sudo vi /etc/ssh/sshd_config
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719546934790-265dd1ff-8a0b-4ae9-82bf-6461fefd3e05.png)

3. Restart the sshd service: `service sshd restart`.
4. Mount `ubuntu.img` from the source (mount it to `target` in the same directory), in `OK3568-desktop-release/ubuntu-20.04-release/`:

```text
sudo mount ubuntu.img ./target
```text
### Development Board

1. Update the package index:

```text
sudo apt-get update
```text
2. Install rsync:

```text
sudo apt-get install rsync
```text
3. If the file system has already been modified, skip this step. Here no changes have been made yet, so install `cutecom` as a test:

```text
sudo apt-get install cutecom
```text
4. Synchronize the development board's file system to the development environment. The target path is:

```text
/home/forlinx/ubuntu-3568/OK3568-linux-source/ubuntu-20.04-release/target
```text
Run on the development board:

```text
forlinx@ok3568:~$ sudo rsync -avx --delete --exclude="rootfs" / root@172.16.0.174:/home/forlinx/ubuntu-3568/OK3568-linux-source/ubuntu-20.04-release/target
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719546935024-0ee890ef-193e-4154-905a-0559e61bd938.png)

On the first run, enter `yes` to confirm the host key. The `forlinx` password is `forlinx`, and the `root` password is `root`.

5. Check in the development environment whether `cutecom` is present:

![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719546935337-99f1f3b9-959e-44d4-aeba-a3b0fb76b98b.png)

`cutecom` installed on the board has now been synchronized into `ubuntu.img`. Next, unmount `ubuntu.img` (`sudo umount target`) and run the build script in `OK3568-linux-source`:

```text
forlinx@ubuntu: ~/3568/OK3568-linux-source$ ln -rsf ubuntu-20.04-release/parameter.txt rockdev/parameter.txt
forlinx@ubuntu: ~/3568/OK3568-linux-source$ ln -rsf ubuntu-20.04-release/ubuntu.img rockdev/rootfs.img
forlinx@ubuntu: ~/3568/OK3568-linux-source$ ./build.sh updateimg
```text
Flash the resulting image to the board and verify that `cutecom` is present and runs normally.

![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719546935570-5f40a371-9483-471d-9147-682a0f3347c2.png)

![](https://cdn.nlark.com/yuque/0/2024/jpeg/45781369/1719546935772-a1a211de-4999-46c0-ba5e-fdc650782d7f.jpeg)
