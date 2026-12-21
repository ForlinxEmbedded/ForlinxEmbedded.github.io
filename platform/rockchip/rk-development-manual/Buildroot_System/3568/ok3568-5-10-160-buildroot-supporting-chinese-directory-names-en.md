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

```text
forlinx@ubuntu:~$ cd git-3568-linux5.10/OK3568-linux-sdk5.10/device/rockchip/common/scripts
forlinx@ubuntu:~/git-3568-linux5.10/OK3568-linux-sdk5.10/device/rockchip/common/scripts$ vi mk-buildroot.sh
```

Comment out the highlighted lines shown below.

![mk-buildroot.sh modification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-supporting-chinese-directory-names-en/1744766289094_62d09de3_d22c_44af_9382_0b7d6107e01e.png)

## 3. Modifying the BusyBox Configuration

### 3.1 Open the BusyBox Configuration

```text
forlinx@ubuntu:~/git-3568-linux5.10/OK3568-linux-sdk5.10$ cd buildroot/output/OK3568/
forlinx@ubuntu:~/git-3568-linux5.10/OK3568-linux-sdk5.10/buildroot/output/OK3568$ make ARCH=arm64 busybox-menuconfig
```

![BusyBox menuconfig](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-supporting-chinese-directory-names-en/1744769173290_f9c81bc8_4ef6_41d2_8b4c_e6f6980321b3.png)

### 3.2 Select the Unicode Options
In the **Settings** menu, select the Unicode-related options shown below.

![Settings menu](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-supporting-chinese-directory-names-en/1744769413680_d0c051a7_1d0e_4db5_8f51_d6d55690f5cf.png)
![Unicode options](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-supporting-chinese-directory-names-en/1744769520076_14d6a668_c4f4_4adc_a4f9_3e6e4c27538d.png)

## 4. Modifying the Buildroot Configuration

### 4.1 Open the Buildroot Configuration

```text
forlinx@ubuntu:~/git-3568-linux5.10/OK3568-linux-sdk5.10$ cd buildroot/output/OK3568/
forlinx@ubuntu:~/git-3568-linux5.10/OK3568-linux-sdk5.10/buildroot/output/OK3568$ make menuconfig
```

![Buildroot menuconfig](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-supporting-chinese-directory-names-en/1744769743648_e5b10873_4a7e_41ad_8965_0c654c30d06b.png)

### 4.2 System Configuration
Open **System configuration** and change the three options shown below to support Chinese characters.

![System configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-supporting-chinese-directory-names-en/1744769852365_35a6aa51_890b_44cb_9995_3f3d5fbbec1d.png)
![Chinese support options](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-supporting-chinese-directory-names-en/1744769966372_8cc8d855_291b_4560_b79f_16c45107b2cd.png)

### 4.3 Enable vim
Search for `BR2_PACKAGE_VIM` in the filesystem configuration and set it to `y`.

![Search for BR2_PACKAGE_VIM](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-supporting-chinese-directory-names-en/1744786293251_bd0d3028_4e2f_44eb_a9d0_f17f07da3c7b.png)
![Enable vim](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-supporting-chinese-directory-names-en/1744786318594_21098eb8_36ad_42ba_b570_43b358bb7e23.png)

### 4.4 Rebuild the Filesystem
Rebuild the filesystem and flash the generated `rootfs.img` from the `rockdev` directory to the SoM.

> The following operations are performed on the development board.

## 5. Modifying the Board Environment

```text
root@OK3568-buildroot:~# vi /etc/profile
```

![Edit /etc/profile](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-supporting-chinese-directory-names-en/1744772182506_7f0bc158_512b_4a95_9849_cc6e2fca9500.png)

Add the following line at the end of the file:

```text
export LANG=zh_CN.UTF-8
```

![Added locale setting](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-supporting-chinese-directory-names-en/1744772258393_ba2a5e89_37f4_4d7d_b473_6104c39e8bf8.png)

## 6. Verification
Create a directory with a Chinese name:

![Chinese directory](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-supporting-chinese-directory-names-en/1744772528095_d44eae37_ad84_410c_9e20_a9b44c116f1f.png)

Create a `.txt` file with a Chinese name and add content:

![Chinese file](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-supporting-chinese-directory-names-en/1744772775747_b8ae145a_7fe2_48f4_9638_6bdc9fb47991.png)
