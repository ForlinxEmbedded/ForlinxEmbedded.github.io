# OKMX6ULx Linux 4.1.15 Displaying Chinese Characters in the Command Line

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial Version |

## Overview

This document describes how to display Chinese characters in the command line on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

Since BusyBox 1.17.0, Chinese characters cannot be displayed in the command line without modification, because versions after 1.17.0 restrict Chinese support. The following describes how to enable Chinese support in BusyBox 1.17.0 and later.

## 1. Modifying the BusyBox 1.20.2 Source Code

forlinx@ubuntu:~$ tar zxvf busybox-1.20.2.tar.gz

1. Enter the extracted `busybox-1.20.2` directory.
2. Keep the default configuration.

forlinx@ubuntu:~$ make defconfig

3. Open the graphical configuration interface.

forlinx@ubuntu:~$ make menuconfig

The graphical interface appears for selecting features to compile into BusyBox.

①Busybox Settings  --->General Configuration  --->[*] Don't use /usr

Find this option and press Space to toggle it; `*` means built-in.

This ensures installation into the specified directory (default `./_install`). This option must be selected; otherwise `make install` installs BusyBox into `/usr` of the host system and overwrites existing commands. With this option selected, `make install` creates an `_install` directory under the BusyBox directory containing `busybox` and links to it.

BusyboxSettings--->BuildOptions--->(/opt/fsl-imx-x11/4.1.15-2.0.0/sysroots/x86_64-pokysdk-linux/usr/bin/arm-poky-linux-gnueabi/arm-poky-linux-gnueabi-) Cross Compiler prefix

(/opt/fsl-imx-x11/4.1.15-2.0.0/sysroots/cortexa7hf-neon-poky-linux-gnueabi)sysroot

		(-mfloat-abi=hard)extra cflags

		()extra ldflags

		(-L/opt/fsl-imx-x11/4.1.15-2.0.0/sysroots/x86_64-pokysdk-linux/usr/lib/)extra ldlibs

(Modify the cross-compiler path according to your own directory.)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-chinese-command-line-display/1722045870474_841048ec_1b5c_4f5a_bd98_5e463b66124d.jpeg)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-chinese-command-line-display/1722045870755_89a0f2cf_c697_4282_823a_6a22d07a05b3.jpeg)

② Add locale support in BusyBox: BusyBox Settings ---> General Configuration ---> [*] Enable locale support (system needs locale for this to work)

[*] Support Unicode

[*]   Use libc routines for Unicode (else uses internal ones)

Change `(63) Character code to substitute unprintable characters with` to `(65533) Character code to substitute unprintable characters with`.

Change `(767) Range of supported Unicode characters` to `(195102) Range of supported Unicode characters`.

Why 195102? The highest Chinese character in Unicode is around U+2FA1D (195101), so a value slightly greater than that was chosen.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-chinese-command-line-display/1722045871104_9a4af269_7e3d_4583_8441_a3a98def2809.jpeg)

③ Leave other options at their defaults, keep pressing Exit, and finally save with Yes.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-chinese-command-line-display/1722045871458_c9c580bd_668a_4884_a602_745abc783601.jpeg)

4. Modify `./libbb/printable_string.c` in the BusyBox source directory. Find the following block:

  if (c < ' ')

 break;

  		 if (c >= 0x7f)

  break;

  s++;

Comment out two lines (lines 34 and 35):

/* if (c >= 0x7f) */

/* break; */

Then find the following block (line 48):

    		unsigned char c = *d;

   		 if (c == '\0')

break;

 		if (c < ' ' || c >= 0x7f)

   		  *d = '?';

  		 d++;

Change `if (c < ' ' || c >= 0x7f)` to `if (c < ' ')`.

5. Modify `/libbb/unicode.c`: find `static char* FAST_FUNC unicode_conv_to_printable2()`.

Change `*d++ = (c >= ' ' && c < 0x7f) ? c : '?';` (line 1002) to `*d++ = (c >= ' ') ? c : '?';`.

*d++ = (c >= ' '/* && c < 0x7f*/) ? c : '?';

Change `if (c < ' ' || c >= 0x7f)` (line 1010) to `if (c < ' ')`.

6. Compile and install.

forlinx@ubuntu:~$ make

`forlinx@ubuntu:~$ make install` (since the installation location was not set earlier, it installs by default into `_install` in the current folder)

7. Port to the file system.

Copy `busybox` from `_install/bin`.

Replace `/bin/busybox` in the file system.

Grant permission: `sudo chmod 777 busybox`

Compress the file system and flash it to the board: `fakeroot tar cvjf rootfs.tar.bz2 *`

Delete `/bin/ls` in the terminal

and create a new link file.

ln -s /bin/busybox /bin/ls

## 2. Modifying the Kernel

Note 1: Materials released after 20/08/2021 already include these kernel changes, so this step can be skipped.

Note 2: A "+" before `CONFIG` means adding that line; "-" means removing that line.

1. Modify the configuration file

```text
forlinx@ubuntu:~$ vim  arch/arm/configs/imx6ull_defconfig
```

The modifications are as follows:

```text
@@ -4109,7 +4109,7 @@ CONFIG_FAT_FS=y
			CONFIG_MSDOS_FS=m
 			CONFIG_VFAT_FS=y
-CONFIG_FAT_DEFAULT_CODEPAGE=437
+CONFIG_FAT_DEFAULT_CODEPAGE=936
-CONFIG_FAT_DEFAULT_IOCHARSET="iso8859-1"
+CONFIG_FAT_DEFAULT_IOCHARSET="utf8"
 			# CONFIG_NTFS_FS is not set
 			#
@@ -4202,7 +4202,7 @@ CONFIG_RPCSEC_GSS_KRB5=y
 			# CONFIG_CODA_FS is not set
 			# CONFIG_AFS_FS is not set
 			CONFIG_NLS=y
-CONFIG_NLS_DEFAULT="cp437"
+CONFIG_NLS_DEFAULT="utf8"
 			CONFIG_NLS_CODEPAGE_437=y
 			# CONFIG_NLS_CODEPAGE_737 is not set
 			# CONFIG_NLS_CODEPAGE_775 is not set
@@ -4218,7 +4218,7 @@ CONFIG_NLS_CODEPAGE_437=y
 			# CONFIG_NLS_CODEPAGE_865 is not set
 			# CONFIG_NLS_CODEPAGE_866 is not set
 			# CONFIG_NLS_CODEPAGE_869 is not set
-# CONFIG_NLS_CODEPAGE_936 is not set
+CONFIG_NLS_CODEPAGE_936=y
 			# CONFIG_NLS_CODEPAGE_950 is not set
 			# CONFIG_NLS_CODEPAGE_932 is not set
 			# CONFIG_NLS_CODEPAGE_949 is not set
```

Recompile to generate `zImage`, replace the image of the same name in the flashing tool, and flash it.

Note: Refer to the manual for compilation and flashing steps.

## 3. Verifying in the File System

Chinese characters are displayed as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-chinese-command-line-display/1722045871688_1c7662a6_8650_4381_812c_788611b47396.png)

Opening a file with `vi` also displays Chinese characters:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-chinese-command-line-display/1722045871897_420c7990_2fc3_455f_a39b_f3dbb15b5ffc.png)

Note: Chinese characters entered in Windows are encoded in GB2312, while Linux terminals display UTF-8. Therefore, text in `.txt` files must be UTF-8 encoded. You can enter Chinese characters into a `.txt` file in Linux and view its content on the embedded development board.
