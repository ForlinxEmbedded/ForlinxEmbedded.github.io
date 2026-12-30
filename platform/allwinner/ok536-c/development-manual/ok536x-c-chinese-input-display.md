# OK536x-C Chinese Input and Display Support

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ok536 platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/03/2026 | V1.0 | Document Created |

## Overview

Chinese input and display support is implemented based on Linux 5.10.198 R2; other versions or platforms may also refer to it.

## 1. Issue

T536 Linux 5.10.198 does not support Chinese input or display by default. When unsupported, Chinese input is interpreted as other commands or it is impossible to tell whether the input was entered correctly.

## 2. Adaptation Method

### 2.1 Kernel Modifications

Enable the following features in the kernel configuration.

```text
CONFIG_FAT_DEFAULT_IOCHARSET="utf8"

CONFIG_NLS_DEFAULT="utf8"

CONFIG_NLS_UTF8=y

CONFIG_NLS_UTF8
```

### 2.2 Buildroot Modifications

#### Enabling Buildroot Configuration

```text
BR2_PACKAGE_VIM=y
```

#### 2.2.1 Adding the inputrc File

Path: `okt536-linux-sdk/buildroot/package/auto/forlinx/root/etc/inputrc`. File content:

```text
# /etc/inputrc - global inputrc for libreadline
# See readline(3readline) and `info readline' for more information.

# Be 8 bit clean.
set meta-flag on    # add this line
set input-meta on
set output-meta on
set bell-style visible

# disable stripping of the 8th (highest) bit
set convert-meta off   # add this line

# To allow the use of 8bit-characters like the german umlauts, comment out
# the line below. However this makes the meta key not work as a meta key,
# which is annoying to those which don't need to type in 8-bit characters.

# set convert-meta off

"\e0d": backward-word
"\e0c": forward-word
"\e[h": beginning-of-line
"\e[f": end-of-line
"\e[1~": beginning-of-line
"\e[4~": end-of-line
#"\e[5~": beginning-of-history
#"\e[6~": end-of-history
"\e[3~": delete-char
"\e[2~": quoted-insert

# Common standard keypad and cursor
# (codes courtsey Werner Fink, <werner@suse.de>)
#"\e[1~": history-search-backward
"\e[2~": yank
"\e[3~": delete-char
#"\e[4~": set-mark
"\e[5~": history-search-backward
"\e[6~": history-search-forward
# Normal keypad and cursor of xterm
"\e[F": end-of-line
"\e[H": beginning-of-line
# Application keypad and cursor of xterm
"\eOA": previous-history
"\eOC": forward-char
"\eOB": next-history
"\eOD": backward-char
"\eOF": end-of-line
"\eOH": beginning-of-line
```

#### 2.2.2 Adding the .vimrc File

Path: `okt536-linux-sdk/buildroot/package/auto/forlinx/root/`. Create the `root` folder and grant permission 755.

```text
$ mkdir root
$ chmod 755 root/
```

Create `.vimrc` in the newly created `root` folder.

```text
set fileencodings=utf-8,gb2312,gbk,gb18030        #add this line
set termencoding=utf-8                                          #add this line
set encoding=utf8                                                   #add this line
```

#### 2.2.3 Adding the ls Symbolic Link

Path: `okt536-linux-sdk/buildroot/package/auto/forlinx/root/bin`

```text
$ ln -s busybox ls
```

#### 2.2.4 BusyBox 1.35.0 Modification

Path: `okt536-linux-sdk/out/t536/OKT536-C/buildroot/buildroot/build/busybox-1.35.0/`. This step appears only after the source tree has actually been built.

##### 2.2.4.1 menuconfig Modification

Run `make menuconfig ARCH=arm` to enter the BusyBox graphical configuration interface.

```text
CONFIG_LOCALE_SUPPORT
CONFIG_UNICODE_USING_LOCALE
CONFIG_SUBST_WCHAR=65533
CONFIG_LAST_SUPPORTED_WCHAR=195102
```

##### 2.2.4.2 Source Code Modification

Source path: `okt536-linux-sdk/out/t536/OKT536-C/buildroot/buildroot/build/busybox-1.35.0/libbb/printable_string.c`

Search for `0x7f` and delete those two lines.

```text
-if (c >= 0x7f)
-break;
```

Change this line to:

```text
-if (c < ' ' || c >= 0x7f)
+if (c < ' ')
```

Source path: `okt536-linux-sdk/out/t536/OKT536-C/buildroot/buildroot/build/busybox-1.35.0/libbb/printable_string.c`

First find this block: `static char* FAST_FUNC`

```text
*d++ = (c >= ' ' && c < 0x7f) ? c : '?';     change to *d++ = (c >= ' ') ? c : '?';
if (c < ' ' || c >= 0x7f)                           change toif (c < ' ')
```

Finally delete the `.stamp_built` and `.stamp_target_installed` files.

Refer to the compilation manual for the build method.

### 3. Test Result

Finally rebuild the source tree and test: ![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-chinese-input-display/1756891278682_f5e53c16_7050_4a09_ae21_2c9efc03bda7.png) Viewing Chinese files, displaying file contents, and entering Chinese all work without issues.
