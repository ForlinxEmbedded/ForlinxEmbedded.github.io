# OK62xx-C Updating Images over the Network via NFS and TFTP

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK62xx platforms running Linux 6.1.33. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This document describes how to update images over the network via NFS and TFTP on OK62xx series development boards; users can refer to it for operation.

## 1. Updating Images over the Network via NFS and TFTP

### 1.1 Setting Up the NFS Service

1) The following describes how to set up an NFS server on Ubuntu:

Download and install the software.

```text
forlinx@ubuntu:~# sudo apt-get install nfs-kernel-server nfs-common portmap
```

Create the NFS directory and extract the file system (taking `rootfs.tar.bz2` as an example; the current directory is the root directory).

```text
forlinx@ubuntu:~# cd /
forlinx@ubuntu:/# sudo mkdir nfs_rootfs
forlinx@ubuntu:/# sudo tar -xvf rootfs.tar.bz2 -C /nfs_rootfs/
```

Modify the configuration file.

```text
forlinx@ubuntu:/# sudo vim /etc/exports
```

Add the following configuration to the file:

```text
/nfs_rootfs *(rw,sync,no_root_squash,no_subtree_check)
```

Restart the configuration and the service.

```text
forlinx@ubuntu:/# sudo exportfs -rv
forlinx@ubuntu:/# sudo /etc/init.d/rpcbind restart
forlinx@ubuntu:/# sudo /etc/init.d/nfs-kernel-server restart
```

2) Verify the NFS server on the development board. After running the following command, the NFS server directory is mounted to `/mnt` on the board,

```text
root@imx6ulevk:~# mount -t nfs4 -o vers=4 192.168.0.57:/nfs_rootfs /mnt
```

After a successful mount, list the `/mnt` directory to see the extracted file system.

```text
root@imx6ulevk:~# ls /mnt/
```

**Note:** `192.168.0.57` is the IP address of the Ubuntu NFS server host. Ubuntu must use bridged networking and be on the same subnet as the development board. Copy the contents of `/OK62xx-linux-fs/rootfs` from the source tree to `/nfs_rootfs`.

As shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/development-environment-and-source-compilation/ok62xx-c-network-image-update-nfs-tftp/1718323693481_c5805cb2_2b16_4add_b723_189b70738fb3.png)

**Testing NFS in the development board's U-Boot stage**

Set environment variables:

=> setenv ipaddr 172.16.0.141 // development board IP

=> setenv serverip 172.16.0.142 // server IP

=> nfs /home/forlinx/nfs_rootfs/bin/tar.tar // download a file via NFS (absolute path here)

link up on port 1, speed 1000, full duplex

Using ethernet@8000000 device

File transfer via NFS from server 172.16.0.141; our IP address is 172.16.0.142

Filename '/nfs_rootfs/bin/tar.tar'.

Load address: 0x82000000

Loading: #################################################################

##############################

done

Bytes transferred = 482272 (75be0 hex)

### 1.2 Setting Up the TFTP Service

1) Install the server, client, and daemon packages.

```text
forlinx@ubuntu:~$ sudo apt-get install tftp-hpa tftpd-hpa xinetd
```

2) Server configuration

First, create a `tftpboot` directory under the root directory and set its permissions to be readable and writable by any user:

```text
forlinx@ubuntu:~$ cd / 
forlinx@ubuntu:~$ sudo mkdir tftpboot  
forlinx@ubuntu:~$ sudo chmod 777 tftpboot
```

Then enter `/etc/xinetd.d/`, create a file named `tftp`, and add the specified content to it:

```text
forlinx@ubuntu:~$ cd /etc/xinetd.d/ 
forlinx@ubuntu:~$ sudo vim tftp
```

Add the following content to the `tftp` file:

```text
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

Finally, modify the configuration file `/etc/default/tftpd-hpa`.

```text
forlinx@ubuntu:~$ sudo vim /etc/default/tftpd-hpa
```

Change it to:

```text
TFTP_USERNAME="tftp"
TFTP_DIRECTORY="/tftpboot"
TFTP_ADDRESS="0.0.0.0: 69"
TFTP_OPTIONS="--secure -l -c -s"
```

Note: change `TFTP_DIRECTORY` to the path of the newly created `tftpboot` directory.

3) Restart the service.

```text
forlinx@ubuntu:~$ sudo /etc/init.d/xinetd reload 
forlinx@ubuntu:~$ sudo /etc/init.d/xinetd restart
forlinx@ubuntu:~$ sudo /etc/init.d/tftpd-hpa restart
```

4) Test the server.

Create a new file in the `/tftpboot` folder for testing.

```text
forlinx@ubuntu:/tftpboot$ sudo touch abc
```

Enter another folder:

```text
forlinx@ubuntu:/tftpboot$ cd /home/
forlinx@ubuntu:/home$ sudo tftp 192.168.2.51 	//192.168.2.51 is the local IP
tftp> get abc 
tftp> quit
forlinx@ubuntu:/home$ ls
abc
```

If the download succeeds, the TFTP server is installed correctly. Connect the development board to the PC with an Ethernet cable and you can then download files via TFTP. Place the AM6254 `Image` and `OK6254-C.dtb` files in the `tftpboot` folder.

**Testing TFTP in the development board's U-Boot stage**

Set environment variables:

=> setenv ipaddr 172.16.0.141 // development board IP

=> setenv serverip 172.16.0.142 // server IP

=> tftpboot Image // download the file via TFTP

link up on port 1, speed 1000, full duplex

Using ethernet@8000000 device

TFTP from server 172.16.0.141; our IP address is 172.16.0.142

Filename 'Image'.

Load address: 0x82000000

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

#################################################################T

#################################################################

#################################################################

#################################################################

#################################################################

############

1.7 MiB/s

done

Bytes transferred = 20206080 (1345200 hex)

## 2. Booting the File System over the Network

=> setenv ipaddr 172.16.0.142 // development board IP

=> setenv serverip 172.16.0.141 // server IP

=> setenv image Image

=> setenv fdt_file OK6254-C.dtb

=> setenv netargs "setenv bootargs console=ttyS2,115200 root=/dev/nfs rw ip=172.16.0.142: 172.16.0.141: 172.16.0.1: 255.255.255.0::eth0: off nfsroot=172.16.0.141:/nfs_rootfs,v3,tcp"

=> setenv netboot "run netargs; tftpboot ${loadaddr} ${image}; tftpboot ${fdtaddr} ${fdt_file}; booti ${loadaddr} - ${fdtaddr}"

=> saveenv

Saving Environment to MMC... Writing to MMC(0)... OK

=> run netboot

## 3. Updating the Kernel Image, Device Tree, and U-Boot Image

After network boot completes, copy the files from the network file system to `mmcblk0p1` and `mmcblk0p2` using the commands below:

```text
cp /boot/Image /run/media/mmcblk0p2/boot/       			//update the kernel image
cp /boot/OK6254-C.dtb /run/media/mmcblk0p2/boot/      //update the device tree
cp /boot/u-boot.img /run/media/mmcblk0p1/     			 	//update the U-Boot image
sync
```

Note: after booting over the network, the board's file system is the one placed in the virtual machine, while the original eMMC file system is mounted at `/run/media/mmcblk0p2/`. Therefore, you only need to copy the images from the network file system to the corresponding locations in the eMMC file system to update them.

## ​
