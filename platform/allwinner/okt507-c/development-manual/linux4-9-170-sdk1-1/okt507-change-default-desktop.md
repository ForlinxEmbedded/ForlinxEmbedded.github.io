# OKT507 Changing the Default Desktop Display (Linux Application Note)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Linux 4.9.170. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/06/2022 | V1.0 | Initial Version |
| 20/06/2023 | V1.1 | Added the method for updating the logo online. |
| 26/04/2024 | V1.2 | Added the method for changing the root username and password. |

## Overview

This document describes how to change the default desktop display on the OKT507-C development board; users can refer to it for operation.

## I. Changing the Logo in the Source Code

To change the boot logo, simply replace the corresponding file.

OKT507-linux-sdk/device/config/chips/t507/boot-resource/boot-resource/bootlogo.bmp

If the logo is smaller than the screen, the remaining area is filled with a black background. To avoid image scaling distortion or black borders, choose a logo image with the same dimensions as the screen, or modify the device tree to set the background fill color.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-change-default-desktop/1719816783970_f9abb2c7_66a1_40e0_8337_8e069722e37b.png)

After replacing the boot logo, rebuild the kernel and flash `t507_linux_okt507_uart0.img`.

Note: The logo dimensions must not exceed the `fbX_width` and `fbX_height` property values in the device tree.

## II. Changing the Logo Online

1. Create a folder named `boot-resource` under `/root`, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-change-default-desktop/1719816784430_fef5578e_788e_4a20_9823_e89c8d6786fd.png)

2. `mmcblk0p1` is the boot resource partition where the boot logo is stored, so mount this partition, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-change-default-desktop/1719816784963_36488306_f3f2_4b44_93c2_69e9bf4e39e1.png)

The figure above shows the location of the logo after mounting the partition. Replace this BMP image, run `sync`, and reboot the development board.

Note: the BMP image must be named `bootlogo.bmp`.

## III. Modifying the root Username and Password

Taking the `sshd` service as an example, before using it you need to set the board's RTC time and then change (or add) the password. The modified user and password information is stored in the `shadow` and `passwd` files under `/etc`.

The `/etc/shadow` file is, as its name suggests, a shadow of the `passwd` file: each record line in `/etc/shadow` corresponds one-to-one with a line in `/etc/passwd`, and it is generated automatically by the `pwconv` command from the data in `/etc/passwd`. However, only the system administrator can modify and view `/etc/shadow`. The contents of these two files are analyzed below.

### 1. Meaning of Fields in `/etc/passwd`

In the Linux `/etc/passwd` file, each user has a corresponding record line that stores basic attributes of the user. The username is identified by UID and GID, and `/etc/passwd` defines the relationship between usernames and UID/GID. System administrators frequently modify this file to manage users. Let's look at the contents of `/etc/passwd`:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-change-default-desktop/1719816785291_e8729ac6_25e4_4385_b69c_31749de08432.png)

Each record line corresponds to one user and is divided by colons (`: `) into 7 fields, whose format and meanings are as follows:

```text
root: x: 0: 0: root:/root:/bin/sh
Username : Password : UID : GID : Comment : Home Directory : Login Shell
```

### 2. Meaning of Fields in `/etc/shadow`

This file stores the password of each user.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-change-default-desktop/1719816785718_a5a89267_82b4_424a_a309_9395fb8671ca.png)

Like `/etc/passwd`, each line in this file represents one user, with the first line configuring the root user's password. We use this line to explain the meaning of each field:

```text
root:$1$mexlnQ30$aXri8wo4VGwRHcR7nVYX5.:19363: 0: 99999: 7:::
```

It uses `: ` as a delimiter, dividing user information into 9 fields. The meaning of each field is as follows:

| Username : Encrypted Password : Last Password Change Date : Minimum Days Between Changes : Password Validity Period : Warning Days Before Expiration : Grace Days After Expiration : Account Expiration Date : Reserved Field |
| --- |

Some of these fields are explained below:

#### 2.1 Encrypted Password

The Encrypted Password field is separated by `$`:

```text
$1$mexlnQ30$aXri8wo4VGwRHcR7nVYX5.
```

The first part is the encryption algorithm: 1: MD5; 5: SHA-256; 6: SHA-512.

The second part is a random serial number, the salt value.

The third part is the string obtained by encrypting the random salt together with the password. If empty, password login to the system is not allowed.

#### 2.2 Last Password Change Date

`19363` indicates the date when the password was last changed.

Linux counts dates starting from 01/01/1970, adding 1 day at a time; by 01/01/1971 the count is 366 days. The value 19363 means the root account's password was last changed on day 19363 after 01/01/1970. You can use the following command to calculate the exact date:

```text
forlinx@ubuntu:~$ date -d "1970-01-01 19363 days"
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-change-default-desktop/1719816785982_6de5f568_92a6_4ac5_9890_67606f6cdd85.png)

#### 2.3 Minimum Days Between Changes

`0`: This field specifies how long after the date in field 3 (last password change) the password cannot be changed. If 0, the password can be changed at any time; if 10, the password cannot be changed again within 10 days after being changed. This field is designed to prevent users from changing account passwords too frequently.

#### 2.4 Password Validity Period

`99999`: If users are required to change their passwords periodically, this field specifies the period from field 3 (last password change) within which the password must be changed again; otherwise the account password enters the expired phase.

The default value is 99999, i.e. 273 years, which can be considered permanent. If changed to 90, the password must be changed again 90 days after modification or the user account will expire. When managing servers, this field can be used to force users to change passwords regularly.

### 3. Password Login Configuration

#### 3.1 Changing the Password

You can use `passwd` to change a user's password.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-change-default-desktop/1719816786175_d8a735c5_18ea_4c5a_a1d7_0484b65dde32.png)

Removing a user's password.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-change-default-desktop/1719816786634_420640f9_5c89_450e_904a_baf88e4c1e79.png)

#### 3.2 Disabling Password-Free Login in Linux

The Linux 4.9 + Qt 5.12 system allows password-free login for `root` by default; make the following modification in `/etc/inittab`:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-change-default-desktop/1719816786837_b51a5395_0dc6_4463_b184_03355cabcea5.png)

After modification, a username and password are required to log in.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-change-default-desktop/1719816788360_d252149c_4af0_4d0d_9f88_51aeaeb1ee0b.png)

#### 3.3 Changing the Username

You can directly modify the username information in the `passwd` and `shadow` files, for example changing the `root` user's name to `Forlinx`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-change-default-desktop/1719816788609_55477015_5346_48a9_9123_8f8a7e6ccac5.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-change-default-desktop/1719816790333_599363a1_bd30_4864_ba6d_b48d444d9fed.png)

Save and exit, then reboot after configuring password login; the modification is successful as shown in the figure.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-change-default-desktop/1719816790786_f99e2409_12a9_47bf_b212_255df88c53c1.png)
