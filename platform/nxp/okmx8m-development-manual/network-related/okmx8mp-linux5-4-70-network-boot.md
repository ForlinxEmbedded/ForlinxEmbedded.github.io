# OKMX8MP Linux 5.4.70 Network Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to boot the OKMX8MP Linux 5.4.70 system over the network and how to update the kernel and device tree images over the network in U-Boot.

## 01 Setting Up the NFS Server

### 1.1 Setting Up an NFS Server on Ubuntu

1. Download and install the software:

```plain
forlinx@ubuntu:/$ sudo apt-get install nfs-kernel-server nfs-common portmap
[sudo] password for forlinx
Reading package lists... Done
Building dependency tree
Reading state information... Done
Note, selecting 'rpcbind' instead of 'portmap'
The following additional packages will be installed:
keyutils libnfsidmap2 libtirpc1
Suggested packages:
open-iscsi watchdog
The following NEW packages will be installed:
keyutils libnfsidmap2 libtirpc1 nfs-common nfs-kernel-server rpcbind
0 upgraded, 6 newly installed, 0 to remove and 136 not upgraded.
Need to get 492 kB of archives.
After this operation, 1,708 kB of additional disk space will be used.
Do you want to continue? [Y/n] y
Get:1 http://mirrors.aliyun.com/ubuntu bionic/main amd64 keyutils amd64 1.5.9-9.2ubuntu2 [47.9 kB]
Get:2 http://mirrors.aliyun.com/ubuntu bionic/main amd64 libnfsidmap2 amd64 0.25-5.1 [27.2 kB]
【……】
Creating config file /etc/default/nfs-kernel-server with new version
Processing triggers for systemd (237-3ubuntu10.50) ...
Processing triggers for man-db (2.8.3-2ubuntu0.1) ...
Processing triggers for ureadahead (0.100.0-21) ...
Processing triggers for libc-bin (2.27-3ubuntu1.2) ...
```

2. Create the NFS directory and extract the root filesystem (take the `rootfs` filesystem as an example; the current directory is root):

```plain
forlinx@ubuntu:/$ mkdir nfs_rootfs
forlinx@ubuntu:/$ cp -r /home/forlinx/work/OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/* /nfs_rootfs/
```

3. Modify the configuration file:

```plain
forlinx@ubuntu:/$ sudo vi /etc/exports
```

Add the following configuration to the file:

```plain
/nfs_rootfs *(rw,sync,no_root_squash,no_subtree_check)
```

4. Restart the configuration and service:

```plain
forlinx@ubuntu:/$ sudo exportfs -rv
exportfs: /etc/exports [1]: Neither 'subtree_check' or 'no_subtree_check' specified for export "*:/nfs_rootfs".
Assuming default behaviour ('no_subtree_check').
NOTE: this default has changed since nfs-utils version 1.0.x
exporting *:/nfs_rootfs
forlinx@ubuntu:/$ sudo /etc/init.d/rpcbind restart
[ ok ] Restarting rpcbind (via systemctl): rpcbind.service.
forlinx@ubuntu:/$ sudo /etc/init.d/nfs-kernel-server restart
[ ok ] Restarting nfs-kernel-server (via systemctl): nfs-kernel-server.service.
```

5. Verify the NFS server. After running the following command, check the `/mnt` directory to see the extracted filesystem:

```plain
forlinx@ubuntu:/$ sudo mount -t nfs -o nolock 172.16.0.143:/nfs_rootfs /mnt
forlinx@ubuntu:/$ ls /mnt/
bin   dev  home  media  opt   run   sys  unit_tests  var
boot  etc  lib   mnt    proc  sbin  tmp  usr         www
```

> **Note:** The `mount` command can be executed on another Linux system.

## 1.2 Mounting NFS on the Development Board

**Development board IP: 172.16.0.144**

**Router IP: 172.16.0.143**

**Netmask: 255.255.255.0**

1. Mount in U-Boot:

Press Space before the boot countdown reaches zero to enter U-Boot, press `0` to enter the command line, and run the following command:

```plain
forlinx=> setenv ipaddr 172.16.0.144
forlinx=> setenv serverip 172.16.0.143
forlinx=> setenv image Image
forlinx=> setenv fdt_file OK8MP-C.dtb
forlinx=> setenv netargs setenv bootargs console=ttymxc0,115200 root=/dev/nfs rw ip=172.16.0.144:172.16.0.143:172.16.0.1:255.255.255.0::eth0:off nfsroot=172.16.0.143:/nfs_rootfs,v3,tcp
forlinx=> setenv netboot ‘run netargs; tftpboot ${loadaddr} ${image}; tftpboot ${fdt_addr} ${fdt_file}; booti ${loadaddr} - ${fdt_addr}’
forlinx=> saveenv
forlinx=> run netboot
```

2. Mount from the filesystem:

Verify the NFS server on the development board. Run the following command to mount the NFS server to `/mnt` on the board:

```plain
root@OK8MP:~# mount -t nfs4 -o vers=4 172.16.0.143:/nfs_rootfs /mnt
```

After the mount succeeds, check `/mnt` to see the extracted filesystem:

```plain
root@OK8MP:~# ls /mnt/
```

## 02 Setting Up the TFTP Server

### 2.1 Installing the TFTP Server

```plain
forlinx@ubuntu:~$ sudo apt-get install tftp-hpa tftpd-hpa xinetd
```

### 2.2 Server Configuration

First, create a `tftpboot` directory under the root directory and set it readable and writable by any user:

```plain
forlinx@ubuntu:~$ cd /
forlinx@ubuntu:~$ sudo mkdir tftpboot
forlinx@ubuntu:~$ sudo chmod 777 tftpboot
```

Then enter `/etc/xinetd.d/`, create a new file named `tftp`, and add the specified content to it:

```plain
forlinx@ubuntu:~$ cd /etc/xinetd.d/
forlinx@ubuntu:~$ sudo vi tftp
```

Add the following content to the `tftp` file:

```plain
service tftp
{
disable = no 138
socket_type = dgram
protocol = udp
wait = yes
user = root
server = /usr/sbin/in.tftpd
server_args = -s /tftpboot -c
per_source = 11
cps = 100 2
}
```

Finally, modify the configuration file `/etc/default/tftpd-hpa`:

```plain
forlinx@ubuntu:~$ sudo vi /etc/default/tftpd-hpa
```

Change it to:

```plain
TFTP_USERNAME="tftp"
TFTP_DIRECTORY="/tftpboot"
TFTP_ADDRESS="0.0.0.0:69"
TFTP_OPTIONS="--secure -l -c -s"
```

Make sure to change `TFTP_DIRECTORY` to the path of the newly created `tftpboot` directory.

## 2.3 Restarting the Service

```plain
forlinx@ubuntu:/etc/xinetd.d$ sudo /etc/init.d/xinetd reload
[ ok ] Reloading xinetd configuration (via systemctl): xinetd.service.
forlinx@ubuntu:/etc/xinetd.d$ sudo /etc/init.d/xinetd restart
[ ok ] Restarting xinetd (via systemctl): xinetd.service.
forlinx@ubuntu:/etc/xinetd.d$ sudo /etc/init.d/tftpd-hpa restart
[ ok ] Restarting tftpd-hpa (via systemctl): tftpd-hpa.service.
```

## 2.4 Testing the Server

Create a new test file under `/tftpboot`:

```plain
forlinx@ubuntu:/tftpboot$ sudo touch abc
```

Enter another folder:

```plain
forlinx@ubuntu:/tftpboot$ cd /home/
forlinx@ubuntu:/home$ sudo tftp 172.16.0.143
tftp> get abc
tftp> quit
forlinx@ubuntu:/home$ ls
abc
```

If the file can be downloaded, the server has been installed successfully. After connecting the development board to the PC with an Ethernet cable, you can use TFTP to download files.

## 03 Booting Linux over the Network

1. Connect the host and the development board Ethernet port with a network cable, and copy the built kernel image `Image` and device tree file into the `tftpboot` directory.
2. Enter U-Boot, modify the environment variables, and save:

```plain
forlinx=> setenv ipaddr 172.16.0.144
forlinx=> setenv serverip 172.16.0.143
forlinx=> setenv image Image
forlinx=> setenv fdt_file OK8MP-C.dtb
forlinx=> setenv netargs setenv bootargs console=ttymxc0,115200 root=/dev/nfs rw ip=172.16.0.144:172.16.0.143:172.16.0.1:255.255.255.0::eth0:off nfsroot=172.16.0.143:/nfs_rootfs,v3,tcp
forlinx=> setenv netboot 'run netargs; tftpboot ${loadaddr} ${image}; tftpboot ${fdt_addr} ${fdt_file}; booti ${loadaddr} - ${fdt_addr}'
forlinx=> saveenv
forlinx=> run netboot
```

> **Note:** The device tree and kernel are loaded from `tftpboot` by default, so if the virtual machine directory contains no subdirectories, `Image` can be written directly, whereas the filesystem must be specified from the root directory.
>
> **When execution reaches `Starting kernel ...`, it may pause for a while while loading the kernel with no output. Once the kernel starts, the login prompt will appear and you can continue.**

## 04 Updating Images in U-Boot

The image files have been downloaded over the network into the development board's memory. Now write the images from memory to the corresponding locations in eMMC to update them.

First boot the board and check the current kernel version:

```plain
root@OK8MP:/# uname -a
Linux OK8MP 5.4.70-2.3.0 #2 SMP PREEMPT Fri Aug 5 22:38:53 PDT 2022 aarch64 aarch64 aarch64 GNU/Linux
```

After rebooting, download the images to the board as described above, then run the following command:

```plain
forlinx=> setenv ipaddr 172.16.0.144
forlinx=> setenv serverip 172.16.0.143
forlinx=> setenv image Image
forlinx=> setenv fdt_file OK8MP-C.dtb
forlinx=> setenv netargs setenv bootargs console=ttymxc0,115200 root=/dev/nfs rw ip=172.16.0.144:172.16.0.143:172.16.0.1:255.255.255.0::eth0:off nfsroot=172.16.0.143:/nfs_rootfs,v3,tcp
forlinx=> run netargs; tftpboot ${loadaddr} ${image}; tftpboot ${fdt_addr} ${fdt_file}
Using ethernet@30be0000 device
TFTP from server 172.16.0.143; our IP address is 172.16.0.144
Filename 'Image'.
Load address: 0x40480000
Loading: #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################################################
     #################################
     3.2 MiB/s
done
Bytes transferred = 28150272 (1ad8a00 hex)
Using ethernet@30be0000 device
TFTP from server 172.16.0.143; our IP address is 172.16.0.144
Filename 'OK8MP-C.dtb'.
Load address: 0x43000000
Loading: #####
     4.3 MiB/s
done
Bytes transferred = 67111 (10627 hex)
```

Next, use the `fatwrite` command to write the images in memory into eMMC:

```plain
forlinx=> fatwrite mmc 2:1 0x40480000 Image 0x1ad8a00
28150272 bytes written
forlinx=> fatwrite mmc 2:1 0x43000000 OK8MP-C.dtb 10627
67111 bytes written
forlinx=> reset
```

After rebooting, check the kernel version again; it should now be updated to the new version:

```plain
root@OK8MP:~# uname -a
Linux OK8MP 5.4.70-2.3.0 #1 SMP PREEMPT Tue Jun 21 20:09:50 PDT 2022 aarch64 aarch64 aarch64 GNU/Linux
```
