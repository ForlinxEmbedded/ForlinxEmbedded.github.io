# OKMX6ULx Linux 4.1.15 Setting Up Common Network Services

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | :---: |
| 20/02/2022 | V1.0 | Initial Version |

## Overview

This document describes how to set up common network services on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. Setting Up a TFTP Server

1.1 Install the server, client, and daemon

```text
forlinx@ubuntu:~$ sudo apt-get install tftp-hpa tftpd-hpa xinetd
```

1.2 Server configuration

First, create a `tftpboot` directory under the root directory and set its permissions to readable and writable by all users:

```text
forlinx@ubuntu:~$ cd /
forlinx@ubuntu:~$ sudo mkdir tftpboot
forlinx@ubuntu:~$ sudo chmod 777 tftpboot
```

Then enter the `/etc/xinetd.d/` directory, create a new file named `tftp`, and add the specified content to it:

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

Finally, modify the configuration file `/etc/default/tftpd-hpa`:

```text
forlinx@ubuntu:~$ sudo vim /etc/default/tftpd-hpa
```

Modify it to:

```text
TFTP_USERNAME="tftp"
TFTP_DIRECTORY="/tftpboot"
TFTP_ADDRESS="0.0.0.0:69"
TFTP_OPTIONS="--secure -l -c -s"
```

Note: Change `TFTP_DIRECTORY` to the path of the newly created `tftpboot` directory.

1.3 Restart the service

```text
forlinx@ubuntu:~$ sudo /etc/init.d/xinetd reload
forlinx@ubuntu:~$ sudo /etc/init.d/xinetd restart
forlinx@ubuntu:~$ sudo /etc/init.d/tftpd-hpa restart
```

1.4 Test the server

Create a new file in the `/tftpboot` folder for testing:

```text
forlinx@ubuntu:/tftpboot$ sudo touch abc
```

Enter another folder:

```text
forlinx@ubuntu:/tftpboot$ cd /home/
forlinx@ubuntu:/home$ sudo tftp 192.168.2.51
tftp> get abc
tftp> quit
forlinx@ubuntu:/home$ ls
abc
```

If the file can be downloaded, the server has been installed successfully. After connecting the development board to the PC with an Ethernet cable, you can use TFTP to download files.

```text
bootz ${loadaddr} - ${fdt_addr};
```

## 2. Setting Up an NFS Server

1. The method to set up an NFS server on Ubuntu is as follows:

Install the software:

```text
forlinx@ubuntu:~# sudo apt-get install nfs-kernel-server nfs-common portmap
```

Create an `nfs` directory and extract the file system into it (taking `rootfs.tar.bz2` as an example, with the current directory as the root directory):

```text
forlinx@ubuntu:~# cd /
forlinx@ubuntu:/# sudo mkdir nfs_rootfs
forlinx@ubuntu:/# sudo tar -xvf rootfs.tar.bz2 -C /nfs_rootfs/
```

Modify the configuration file:

```text
forlinx@ubuntu:/# sudo vim /etc/exports
```

Add the following configuration to the file:

```text
/nfs_rootfs *(rw,sync,no_root_squash,no_subtree_check)
```

Restart the configuration file and the service:

```text
forlinx@ubuntu:/# sudo exportfs -rv
forlinx@ubuntu:/# sudo /etc/init.d/rpcbind restart
forlinx@ubuntu:/# sudo /etc/init.d/nfs-kernel-server restart
```

2. Verify the NFS server on the development board. After running the following command, the NFS server is mounted to `/mnt` on the board:

```text
root@imx6ulevk:~# mount -t nfs4 -o vers=4 192.168.0.57:/nfs_rootfs /mnt
```

After mounting succeeds, check the `/mnt` directory to see the extracted file system.

```text
root@imx6ulevk:~# ls /mnt/
```

**Note:** `192.168.0.57` is the IP address of the Ubuntu NFS server host. Ubuntu must be configured in bridged networking mode and on the same subnet as the development board.

## 3. Setting Up an SSH Server

1. Install SSH:

Enter the following command in the Ubuntu (Linux host) terminal to install the SSH service:

```text
forlinx@ubuntu:/$ sudo apt-get install ssh
```

2. Start the SSH service:

```text
forlinx@ubuntu:/$ sudo service ssh start
```

3. Check the status of the SSH service:

```text
forlinx@ubuntu:/$ sudo service ssh status
● ssh.service - OpenBSD Secure Shell server
   Loaded: loaded (/lib/systemd/system/ssh.service; enabled; vendor preset: enabled)
   Active: active (running) since Mon 2021-08-23 17:19:57 CST; 45s ago
 Main PID: 7383 (sshd)
    Tasks: 1 (limit: 2292)
   CGroup: /system.slice/ssh.service
           └─7383 /usr/sbin/sshd -D
8
8
8
8
```

4. Stop the SSH service:

```text
forlinx@ubuntu:/$ sudo service ssh stop
```

5. Test method:

Refer to the SSH server and SSH client tests in the Software User Manual.
