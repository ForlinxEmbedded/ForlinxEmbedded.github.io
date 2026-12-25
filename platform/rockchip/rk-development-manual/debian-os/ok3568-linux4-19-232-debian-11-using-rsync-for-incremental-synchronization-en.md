# OK3568 Linux 4.19.232 Debian 11 Using rsync for Incremental Synchronization (Alternate)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/02/2025 | V1.0 | Initial release |

## Overview

Alternate edition of the OK3568 Linux 4.19.232 Debian 11 guide to using rsync for incremental synchronization and repackaging the update image.

## 1. Preparation
### 1.1 Downloading the rsync Tool
On the development board console:

```plain
root@ok3568:/home/forlinx# sudo apt update && sudo apt upgrade
root@ok3568:/home/forlinx# sudo apt install rsync
```

### 1.2 Enabling root SSH Login to the Virtual Machine
```plain
forlinx@ubuntu22:~$ sudo vi /etc/ssh/sshd_config
```

Around line 33:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-using-rsync-for-incremental-synchronization-en/d01_img001.png)

### 1.3 Restarting the SSH Service
```plain
forlinx@ubuntu22:~$ sudo service ssh restart
```

### 1.4 Setting the Virtual Machine Network to Bridged Mode so the Development Board Can Ping the Virtual Machine
```plain
root@ok3568:/home/forlinx# ping 172.20.2.103		// IP address of the virtual machine
PING 172.20.2.103 (172.20.2.103) 56(84) bytes of data.
64 bytes from 172.20.2.103: icmp_seq=1 ttl=64 time=0.774 ms
64 bytes from 172.20.2.103: icmp_seq=2 ttl=64 time=0.934 ms
64 bytes from 172.20.2.103: icmp_seq=3 ttl=64 time=0.915 ms
64 bytes from 172.20.2.103: icmp_seq=4 ttl=64 time=0.687 ms
root@ok3568:/home/forlinx# ssh root@172.20.2.103   // log in to the board over SSH
The authenticity of host '172.20.2.103 (172.20.2.103)' can't be established.
ECDSA key fingerprint is SHA256:outvZ6zRnZVIQVzk93Ms/LEQ023wlowFLyOCmOMx2Sg.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes		// enter yes and press Enter
root@172.20.2.103's password:								// enter the password (no echo); the output below means the configuration is correct
Welcome to Ubuntu 22.04.5 LTS (GNU/Linux 5.15.153.1-microsoft-standard-WSL2 x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 * Strictly confined Kubernetes makes edge and IoT secure. Learn how MicroK8s
   just raised the bar for easy, resilient and secure K8s cluster deployment.

   https://ubuntu.com/engage/secure-kubernetes-at-the-edge

Expanded Security Maintenance for Applications is not enabled.

2 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

11 additional security updates can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm

Last login: Wed Sep 11 15:54:46 2024 from 172.20.2.104
-bash: warning: setlocale: LC_ALL: cannot change locale (zh_CN.UTF-8)
root@ubuntu22:~#exit		// enter exit to quit
```

## 2. Incremental Synchronization and Image Packaging
### 2.1 Mounting the Debian File System
```plain
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source$ cd debian/
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian$ ls		// the bold entry is the root file system in the image, which is what we need to synchronize
apps                                    linaro-bullseye-arm64.tar.gz    mk-base-debian.sh  mk-rootfs-bullseye-forlinx.sh  overlay           packages          readme.md
binary                                  linaro-bullseye-forlinx.tar.gz  mk-image.sh        mk-rootfs-bullseye.sh          overlay-debug     packages-patches  scripts
linaro-bullseye-alip-20230831-1.tar.gz  linaro-rootfs.img               mk-iso-debian.sh   mk-rootfs.sh                   overlay-firmware  post-build.sh     ubuntu-build-service
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian$ mkdir 3568-debian-rootfs
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian$ sudo mount linaro-rootfs.img  3568-debian-rootfs/
[sudo] password for forlinx:
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian$ cd 3568-debian-rootfs/
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian/3568-debian-rootfs$ pwd
/home/forlinx/3568-debian/OK3568-linux4.19.232-source/debian/3568-debian-rootfs					// copy this file system mount path; it is used later
```

### 2.2 Synchronizing the File System from the Development Board to the Virtual Machine
```plain
forlinx@ok3568:/$ sudo rsync -avx / root@172.20.2.103://home/forlinx/3568-debian/OK3568-linux4.19.232-source/debian/3568-debian-rootfs
The authenticity of host '172.20.2.103 (172.20.2.103)' can't be established.
ECDSA key fingerprint is SHA256:outvZ6zRnZVIQVzk93Ms/LEQ023wlowFLyOCmOMx2Sg.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '172.20.2.103' (ECDSA) to the list of known hosts.
root@172.20.2.103's password:root
sending incremental file list
.resized
boot/grub/
boot/grub/grub.cfg
dev/
rsync: [sender] opendir "/etc/polkit-1/localauthority" failed: Permission denied (13)
etc/
etc/adjtime
etc/apg.conf
etc/appstream.conf
etc/dnsmasq.conf
rsync: [receiver] write failed on "/home/forlinx/3568-debian/OK3568-linux4.19.232-source/debian/3568-debian-rootfs/usr/lib/aarch64-linux-gnu/libmutter-7.so.0.0.0": No space left on device (28)
rsync error: error in file IO (code 11) at receiver.c(380) [receiver=3.2.7]
rsync: [sender] write error: Broken pipe (32)					// an error occurred because the file system image in the virtual machine is full
```

### 2.3 Expanding the Debian File System in the Virtual Machine
```plain
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian/3568-debian-rootfs$ df -h			// see the bold part; it is already full
Filesystem      Size  Used Avail Use% Mounted on
none            7.8G     0  7.8G   0% /mnt/wsl
drivers         265G  109G  157G  41% /usr/lib/wsl/drivers
none            7.8G     0  7.8G   0% /usr/lib/modules
none            7.8G     0  7.8G   0% /usr/lib/modules/5.15.153.1-microsoft-standard-WSL2
/dev/sdc       1007G  448G  508G  47% /
none            7.8G  364K  7.8G   1% /mnt/wslg
none            7.8G     0  7.8G   0% /usr/lib/wsl/lib
rootfs          7.8G  2.1M  7.8G   1% /init
none            7.8G  992K  7.8G   1% /run
none            7.8G     0  7.8G   0% /run/lock
none            7.8G     0  7.8G   0% /run/shm
tmpfs           4.0M     0  4.0M   0% /sys/fs/cgroup
none            7.8G   76K  7.8G   1% /mnt/wslg/versions.txt
none            7.8G   76K  7.8G   1% /mnt/wslg/doc
C:\             265G  109G  157G  41% /mnt/c
D:\             887G  551G  337G  63% /mnt/d
E:\             465G  863M  464G   1% /mnt/e
F:\             512G   64G  449G  13% /mnt/f
G:\             840G  443G  397G  53% /mnt/g
H:\             1.0T  844G  181G  83% /mnt/h
J:\             200G   26G  175G  13% /mnt/j
snapfuse        128K  128K     0 100% /snap/bare/5
snapfuse        272M  272M     0 100% /snap/firefox/4848
snapfuse         64M   64M     0 100% /snap/core20/2379
snapfuse         41M   41M     0 100% /snap/snapd/20290
snapfuse         64M   64M     0 100% /snap/core20/2318
snapfuse         75M   75M     0 100% /snap/core22/1612
snapfuse         92M   92M     0 100% /snap/gtk-common-themes/1535
snapfuse        272M  272M     0 100% /snap/firefox/4955
snapfuse         39M   39M     0 100% /snap/snapd/21759
snapfuse        506M  506M     0 100% /snap/gnome-42-2204/176
snapfuse         75M   75M     0 100% /snap/core22/1586
snapfuse        132M  132M     0 100% /snap/ubuntu-desktop-installer/1276
snapfuse        132M  132M     0 100% /snap/ubuntu-desktop-installer/1286
/dev/loop0      3.3G  3.2G     0 100% /home/forlinx/3568-debian/OK3568-linux4.19.232-source/debian/3568-debian-rootfs
```

```plain
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian/3568-debian-rootfs$ cd ..
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian$ sudo umount 3568-debian-rootfs
[sudo] password for forlinx:
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian$ sudo fsck.ext4 -f linaro-rootfs.img
e2fsck 1.46.5 (30-Dec-2021)
Pass 1: Checking inodes, blocks, and sizes
Pass 2: Checking directory structure
Pass 3: Checking directory connectivity
Pass 3A: Optimizing directories
Pass 4: Checking reference counts
Pass 5: Checking group summary information

linaro-rootfs.img: ***** FILE SYSTEM WAS MODIFIED *****
linaro-rootfs.img: 78963/219456 files (0.1% non-contiguous), 872056/876544 blocks
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian$ sudo resize2fs linaro-rootfs.img 1250000
resize2fs 1.46.5 (30-Dec-2021)
Resizing the filesystem on linaro-rootfs.img to 1250000 (4k) blocks.
The filesystem on linaro-rootfs.img is now 1250000 (4k) blocks long.
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian$ sudo mount linaro-rootfs.img  3568-debian-rootfs/
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian$ df -h
Filesystem      Size  Used Avail Use% Mounted on
none            7.8G     0  7.8G   0% /mnt/wsl
drivers         265G  109G  157G  41% /usr/lib/wsl/drivers
none            7.8G     0  7.8G   0% /usr/lib/modules
none            7.8G     0  7.8G   0% /usr/lib/modules/5.15.153.1-microsoft-standard-WSL2
/dev/sdc       1007G  448G  508G  47% /
none            7.8G  364K  7.8G   1% /mnt/wslg
none            7.8G     0  7.8G   0% /usr/lib/wsl/lib
rootfs          7.8G  2.1M  7.8G   1% /init
none            7.8G 1000K  7.8G   1% /run
none            7.8G     0  7.8G   0% /run/lock
none            7.8G     0  7.8G   0% /run/shm
tmpfs           4.0M     0  4.0M   0% /sys/fs/cgroup
none            7.8G   76K  7.8G   1% /mnt/wslg/versions.txt
none            7.8G   76K  7.8G   1% /mnt/wslg/doc
C:\             265G  109G  157G  41% /mnt/c
D:\             887G  551G  337G  63% /mnt/d
E:\             465G  863M  464G   1% /mnt/e
F:\             512G   64G  449G  13% /mnt/f
G:\             840G  443G  397G  53% /mnt/g
H:\             1.0T  844G  181G  83% /mnt/h
J:\             200G   26G  175G  13% /mnt/j
snapfuse        128K  128K     0 100% /snap/bare/5
snapfuse        272M  272M     0 100% /snap/firefox/4848
snapfuse         64M   64M     0 100% /snap/core20/2379
snapfuse         41M   41M     0 100% /snap/snapd/20290
snapfuse         64M   64M     0 100% /snap/core20/2318
snapfuse         75M   75M     0 100% /snap/core22/1612
snapfuse         92M   92M     0 100% /snap/gtk-common-themes/1535
snapfuse        272M  272M     0 100% /snap/firefox/4955
snapfuse         39M   39M     0 100% /snap/snapd/21759
snapfuse        506M  506M     0 100% /snap/gnome-42-2204/176
snapfuse         75M   75M     0 100% /snap/core22/1586
snapfuse        132M  132M     0 100% /snap/ubuntu-desktop-installer/1276
snapfuse        132M  132M     0 100% /snap/ubuntu-desktop-installer/1286
/dev/loop0      4.7G  3.3G  1.2G  74% /home/forlinx/3568-debian/OK3568-linux4.19.232-source/debian/3568-debian-rootfs
```

### 2.4 Re-synchronizing the File System from the Development Board
```plain
forlinx@ok3568:~$ sudo rsync -avx / root@172.20.2.103://home/forlinx/3568-debian/OK3568-linux4.19.232-source/debian/3568-debian-rootfs
```

The following message indicates a successful synchronization:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-using-rsync-for-incremental-synchronization-en/d01_img002.png)

### 2.5 Unmounting the File System in the Virtual Machine
```plain
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian$ sudo umount 3568-debian-rootfs
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source/debian$ cd ..
```

## 3. Repackaging the Image
### 3.1 Packaging the Image in the Virtual Machine
```plain
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source$ ./build.sh updateimg			// pack the firmware image
forlinx@ubuntu22:~/3568-debian/OK3568-linux4.19.232-source$ ls rockdev/update.img
rockdev/update.img							// flash it in a single step
```

## Reference Links
Expansion reference: [Modifying the File System of a 3399 Ubuntu System in a PC Virtual Machine (Using QEMU to Emulate the Development Board Environment) - Powered by Discuz! (witech.com.cn)](http://bbs.witech.com.cn/portal.php?mod=view&aid=605)

Partition modification reference: [How to Modify Partition Sizes under 3399 Linux - Powered by Discuz! (witech.com.cn)](http://bbs.witech.com.cn/portal.php?mod=view&aid=410)
