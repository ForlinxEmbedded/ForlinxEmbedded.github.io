# OK3568 5.10.160 Buildroot Supporting Chinese Directory Names

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 15/04/2025 | V1.0 | Initial release |

## 1. Overview
This document was verified on the OK3568 Linux 5.10.160 system. It describes how to create directories and files with Chinese names from the command line.

> The following operations are performed on the host virtual machine.

## 2. Enabling the Graphical Configuration Interface

```shell
forlinx@ubuntu:~$ cd git-3568-linux5.10/OK3568-linux-sdk5.10/device/rockchip/common/scripts
forlinx@ubuntu:~/git-3568-linux5.10/OK3568-linux-sdk5.10/device/rockchip/common/scripts$ vi mk-buildroot.sh
```

Comment out the highlighted lines shown below.

![mk-buildroot.sh modification](https://cdn.nlark.com/yuque/0/2025/png/45576790/1744766289094-62d09de3-d22c-44af-9382-0b7d6107e01e.png)

## 3. Modifying the BusyBox Configuration

### 3.1 Open the BusyBox Configuration

```shell
forlinx@ubuntu:~/git-3568-linux5.10/OK3568-linux-sdk5.10$ cd buildroot/output/OK3568/
forlinx@ubuntu:~/git-3568-linux5.10/OK3568-linux-sdk5.10/buildroot/output/OK3568$ make ARCH=arm64 busybox-menuconfig
```

![BusyBox menuconfig](https://cdn.nlark.com/yuque/0/2025/png/45576790/1744769173290-f9c81bc8-4ef6-41d2-8b4c-e6f6980321b3.png)

### 3.2 Select the Unicode Options
In the **Settings** menu, select the Unicode-related options shown below.

![Settings menu](https://cdn.nlark.com/yuque/0/2025/png/45576790/1744769413680-d0c051a7-1d0e-4db5-8f51-d6d55690f5cf.png)
![Unicode options](https://cdn.nlark.com/yuque/0/2025/png/45576790/1744769520076-14d6a668-c4f4-4adc-a4f9-3e6e4c27538d.png)

## 4. Modifying the Buildroot Configuration

### 4.1 Open the Buildroot Configuration

```shell
forlinx@ubuntu:~/git-3568-linux5.10/OK3568-linux-sdk5.10$ cd buildroot/output/OK3568/
forlinx@ubuntu:~/git-3568-linux5.10/OK3568-linux-sdk5.10/buildroot/output/OK3568$ make menuconfig
```

![Buildroot menuconfig](https://cdn.nlark.com/yuque/0/2025/png/45576790/1744769743648-e5b10873-4a7e-41ad-8965-0c654c30d06b.png)

### 4.2 System Configuration
Open **System configuration** and change the three options shown below to support Chinese characters.

![System configuration](https://cdn.nlark.com/yuque/0/2025/png/45576790/1744769852365-35a6aa51-890b-44cb-9995-3f3d5fbbec1d.png)
![Chinese support options](https://cdn.nlark.com/yuque/0/2025/png/45576790/1744769966372-8cc8d855-291b-4560-b79f-16c45107b2cd.png)

### 4.3 Enable vim
Search for `BR2_PACKAGE_VIM` in the filesystem configuration and set it to `y`.

![Search for BR2_PACKAGE_VIM](https://cdn.nlark.com/yuque/0/2025/png/45576790/1744786293251-bd0d3028-4e2f-44eb-a9d0-f17f07da3c7b.png)
![Enable vim](https://cdn.nlark.com/yuque/0/2025/png/45576790/1744786318594-21098eb8-36ad-42ba-b570-43b358bb7e23.png)

### 4.4 Rebuild the Filesystem
Rebuild the filesystem and flash the generated `rootfs.img` from the `rockdev` directory to the SoM.

> The following operations are performed on the development board.

## 5. Modifying the Board Environment

```shell
root@OK3568-buildroot:~# vi /etc/profile
```

![Edit /etc/profile](https://cdn.nlark.com/yuque/0/2025/png/45576790/1744772182506-7f0bc158-512b-4a95-9849-cc6e2fca9500.png)

Add the following line at the end of the file:

```text
export LANG=zh_CN.UTF-8
```

![Added locale setting](https://cdn.nlark.com/yuque/0/2025/png/45576790/1744772258393-ba2a5e89-37f4-4d7d-b473-6104c39e8bf8.png)

## 6. Verification
Create a directory with a Chinese name:

![Chinese directory](https://cdn.nlark.com/yuque/0/2025/png/45576790/1744772528095-d44eae37-ad84-410c-9e20-a9b44c116f1f.png)

Create a `.txt` file with a Chinese name and add content:

![Chinese file](https://cdn.nlark.com/yuque/0/2025/png/45576790/1744772775747-b8ae145a-7fe2-48f4-9638-6bdc9fb47991.png)
