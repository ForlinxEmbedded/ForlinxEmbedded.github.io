# OK1012A-C Ubuntu 18.04 Packaging the File System for Bulk Images

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx LS1012 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/03/2024 | V1.0 | Initial Version |

## **1.1 Background**

To modify the file system and then flash the modified image in bulk, follow the procedure below.

## **1.2 Mounting the File System Image**

This example mounts and modifies `ubuntu.img` from FCU2201 for bulk flashing.

1. Copy `ubuntu.img` to the virtual machine and convert it into a mountable raw `.img` file.

```text

root@ubuntu:~# mkdir ubuntu                                           //create a folder
root@ubuntu:~# cp /mnt/hgfs/images/Ubuntu_images/ubuntu.img ./ubuntu/   //copy the contents of the shared folder into the ubuntu folder
root@ubuntu:~# ls ./ubuntu/
ubuntu.img
root@ubuntu:~/ubuntu# simg2img ubuntu.img ubuntu_raw.img              //convert to raw img format
root@ubuntu:~/ubuntu# ls
ubuntu.img  ubuntu_raw.img

```

Note: If the `simg2img` and `img2simg` commands are not available, install them with `sudo apt-get install simg2img img2simg`.

2. Mount the image with the `mount` command

```text

root@ubuntu:~# mkdir modify_ubuntu                                   //create the mount directory
root@ubuntu:~# sudo mount ubuntu/ubuntu_raw.img modify_ubuntu
root@ubuntu:~# cd modify_ubuntu/
root@ubuntu:~/modify_ubuntu# ls
bin  boot  dev  etc  home  include  lib  lost+found  media  mnt  opt  proc  root  run  sbin  share  srv  sys  tmp  usr  var

```

3. Set `modify_ubuntu` as the root directory and modify the network interface IP file.

```text

root@ubuntu:~/modify_ubuntu# chroot ./    //set this directory as the root directory
root@ubuntu:/# ls
bin  boot  dev	etc  home  include  lib  lost+found  media  mnt  opt  proc  root  run  sbin  share  srv  sys  tmp  usr	var
root@ubuntu:/# vi /etc/systemd/network/eth0.network

/*****************************modify to the following content***********************************/
[Match]
Name=eth0
KernelCommandLine=!root=/dev/nfs

[Network]
#Bridge=br0
Address=172.16.0.245/16
Gateway=172.16.0.1
/********************************************************************************/

```

4. Exit with the `exit` command, then convert `ubuntu_raw.img` back to sparse image format.

```text

root@ubuntu:/# exit
root@ubuntu:~# sudo umount /home/forlinx/modify_ubuntu   //unmount
root@ubuntu:~# ls modify_ubuntu/
root@ubuntu:~# cd ubuntu/
root@ubuntu:~/ubuntu# img2simg ubuntu_raw.img ubuntu_ok.img
root@ubuntu:~/ubuntu# ls
ubuntu.img  ubuntu_ok.img  ubuntu_raw.img

```

5. Copy `ubuntu_ok.img` to the flashing image directory and flash it to check the result.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1012A_C/Ubuntu18_04/ok1012a-c-ubuntu18-04-packaging-file-system-for-bulk-images/1721983986312_e03313c2_a968_434f_a03e_b8cb4c715db9.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1012A_C/Ubuntu18_04/ok1012a-c-ubuntu18-04-packaging-file-system-for-bulk-images/1721984013310_c0c77ea4_6fc1_458f_9846_70c9cc8fb7f3.png)
