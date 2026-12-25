# OKMX9352 Linux 6.1.36 Common Network Services Setup

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

> **Note:** Please refer to [Kernel and Device Tree Modification](../kernel-device-tree/okmx9352-linux6-1-36-kernel-and-device-tree-modification.md) to confirm which device tree you are using.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2023 | V1.0 | Initial Version |

## Overview

This document describes how to set up commonly used network services in the OKMX93xx series development environment.

## 1. TFTP Service Setup

### 1.1 Install the Server, Client, and Daemon

```plain
forlinx@ubuntu:~$ sudo apt-get install tftp-hpa tftpd-hpa xinetd
```

### 1.2 Configure the Server

First, create a `tftpboot` directory under the root directory and make it readable and writable by any user:

```plain
forlinx@ubuntu:~$ cd /
forlinx@ubuntu:/$ sudo mkdir tftpboot
forlinx@ubuntu:/$ sudo chmod 777 tftpboot
```

Then enter `/etc/xinetd.d/`, create a file named `tftp`, and add the specified contents:

```plain
forlinx@ubuntu:/$ cd /etc/xinetd.d/
forlinx@ubuntu:/etc/xinetd.d$ sudo vim tftp
```

Add the following to the `tftp` file:

```plain
service tftp
{
disable = no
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
forlinx@ubuntu:/etc/xinetd.d$ cd /
forlinx@ubuntu:/$ sudo vim /etc/default/tftpd-hpa
```

Change it to:

```plain
TFTP_USERNAME="tftp"
TFTP_DIRECTORY="/tftpboot"
TFTP_ADDRESS="0.0.0.0:69"
TFTP_OPTIONS="--secure -l -c -s"
```

> **Note:** Change `TFTP_DIRECTORY` to the path of the newly created `tftpboot` directory.

### 1.3 Restart the Service

```plain
forlinx@ubuntu:/$ sudo /etc/init.d/xinetd reload
forlinx@ubuntu:/$ sudo /etc/init.d/xinetd restart
forlinx@ubuntu:/$ sudo /etc/init.d/tftpd-hpa restart
```

### 1.4 Test the Server

Create a new file in `/tftpboot`:

```plain
forlinx@ubuntu:/$ cd /tftpboot/
forlinx@ubuntu:/tftpboot$ sudo touch abc
```

Enter another directory:

```plain
forlinx@ubuntu:/tftpboot$ cd /home/
forlinx@ubuntu:/home$ sudo tftp 192.168.2.57   // 192.168.2.57 is the local IP
tftp> get abc
tftp> quit
forlinx@ubuntu:/home$ ls
abc
```

If the file can be downloaded, the server has been installed successfully. Connect the development board to the PC with an Ethernet cable, and you can then use TFTP to download files.

```plain
bootz ${loadaddr} - ${fdt_addr};
```

## 2. NFS Service Setup

1. Set up the NFS server on Ubuntu:

   Install the software:

```plain
forlinx@ubuntu:~# sudo apt-get install nfs-kernel-server nfs-common portmap
```

   Create the NFS directory and extract the root file system (taking `rootfs.tar.bz2` as an example, with the current directory as root):

```plain
forlinx@ubuntu:~# cd /
forlinx@ubuntu:/# sudo mkdir nfs_rootfs
forlinx@ubuntu:/# sudo tar -xvf rootfs.tar.bz2 -C /nfs_rootfs/
```

   Modify the configuration file:

```plain
forlinx@ubuntu:/# sudo vim /etc/exports
```

   Add the following configuration:

```plain
/nfs_rootfs *(rw,sync,no_root_squash,no_subtree_check)
```

   Reload the configuration and restart the services:

```plain
forlinx@ubuntu:/# sudo exportfs -rv
forlinx@ubuntu:/# sudo /etc/init.d/rpcbind restart
forlinx@ubuntu:/# sudo /etc/init.d/nfs-kernel-server restart
```

2. Verify the NFS server on the development board. Run the following command to mount the NFS share to `/mnt` on the board:

```plain
root@ok-mx93:~# mount -t nfs4 -o vers=4 192.168.0.57:/nfs_rootfs /mnt
```

   After mounting succeeds, list `/mnt` to see the extracted root file system:

```plain
root@ok-mx93:~# ls /mnt/
```

> **Note:** `192.168.0.57` is the IP of the Ubuntu NFS server host. Ubuntu's network must be set to bridged mode and be on the same subnet as the development board.

## 3. SSH Service Setup

1. Install SSH.

   In the Ubuntu (Linux host) terminal, enter the following command to install the SSH service:

```plain
forlinx@ubuntu:/$ sudo apt-get install ssh
```

2. Start the SSH service:

```plain
forlinx@ubuntu:/$ sudo service ssh start
```

3. Check the status of the SSH service:

```plain
forlinx@ubuntu:/$ sudo service ssh status
● ssh.service - OpenBSD Secure Shell server
   Loaded: loaded (/lib/systemd/system/ssh.service; enabled; vendor preset: enabled)
   Active: active (running) since Mon 2021-08-23 17:19:57 CST; 45s ago
 Main PID: 7383 (sshd)
    Tasks: 1 (limit: 2292)
   CGroup: /system.slice/ssh.service
           └─7383 /usr/sbin/sshd -D
Aug 23 17:19:57 ubuntu systemd[1]: Starting OpenBSD Secure Shell server...
Aug 23 17:19:57 ubuntu sshd[7383]: Server listening on 0.0.0.0 port 22.
Aug 23 17:19:57 ubuntu sshd[7383]: Server listening on :: port 22.
Aug 23 17:19:57 ubuntu systemd[1]: Started OpenBSD Secure Shell server.
```

4. Stop the SSH service:

```plain
forlinx@ubuntu:/$ sudo service ssh stop
```

5. Test method.

   Access the Linux host from the development board via SSH:

```plain
root@ok-mx93:~# ssh forlinx@192.168.0.57
Host '192.168.0.57' is not in the trusted hosts file.
(ecdsa-sha2-nistp256 fingerprint md5 07:72:76:56:47:e0:da:5e:77:a2:58:b1:b5:9f:cb:2a)
Do you want to continue connecting? (y/n) y           // Confirm on first login, enter y
forlinx@192.168.0.57's password:                    // Enter the forlinx account password
Welcome to Ubuntu 22.04.1 LTS (GNU/Linux 5.15.0-56-generic x86_64)
 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage
0 updates can be applied immediately.
The programs included with the Ubuntu system are free software;
the exact distribution terms for each program are described in the
individual files in /usr/share/doc/*/copyright.
Ubuntu comes with ABSOLUTELY NO WARRANTY, to the extent permitted by
applicable law.
forlinx@ubuntu:~$                       // Confirm successful SSH login by username and hostname
```

   Log in to the development board from the Linux host via SSH:

```plain
forlinx@ubuntu:~$ ssh -oHostKeyAlgorithms=+ssh-rsa root@192.168.0.232
The authenticity of host '192.168.0.232 (192.168.0.232)' can't be established.
RSA key fingerprint is SHA256:fsa3SVdSPDtCMacfd8PjHF1RIPsnXB22gKS97qJpwys.
This key is not known by any other names
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes // Confirm on first login, enter yes
Warning: Permanently added '192.168.0.232' (RSA) to the list of known hosts.
root@ok-mx93:~#                     // Confirm successful SSH login by username and hostname
```
