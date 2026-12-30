# OK527 Chinese Character Support in the Terminal

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK527 platforms running Linux 5.15. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

Date: 17/10/2024

## **Chinese Support in the Terminal**

### Introduction

The FET527 serial terminal currently does not support Chinese and cannot input or display Chinese characters. A Chinese font must be ported and configuration modified to use Chinese. Follow the method below to add Chinese support.

### Modification Method

An attachment is provided here to enable Chinese display. Extract it to find the `0004-forlinx.patch` file and the `overlay_rootfs` folder.

#### Modifying the BusyBox Configuration

`0004-forlinx.patch` is a patch for the BusyBox source; place it in `buildroot/buildroot-202205/package/busybox/` so it is applied automatically during compilation. It prevents characters greater than `0x7F` from being discarded and displayed as `?`. (V1.3 SDK uses `busybox-1.35.0`; manually update the version in the patch path.)

Then modify the BusyBox configuration by editing line 115 of `busybox.config` as follows:

```text
vi buildroot/buildroot-202205/package/busybox/busybox.config
# CONFIG_FEATURE_EDITING_ASK_TERMINAL is not set
CONFIG_LOCALE_SUPPORT=y							//enable the configuration
CONFIG_UNICODE_SUPPORT=y						//enable the configuration
CONFIG_UNICODE_USING_LOCALE=y				//enable the configuration
# CONFIG_FEATURE_CHECK_UNICODE_IN_ENV is not set
CONFIG_SUBST_WCHAR=65533						//change the configuration to 65533
CONFIG_LAST_SUPPORTED_WCHAR=195102	//change the configuration to 195102
# CONFIG_UNICODE_COMBINING_WCHARS is not set
```

#### Adding Font Files

Place the `overlay_rootfs` folder in `platform/forlinx/`, replacing the existing folder, to add font files and environment variables. (If using SDK 1.3, place the three folders inside `overlay_rootfs` into `buildroot/buildroot-202205/board/forlinx/okt527/fs-overlay/`.)

Here `etc/profile.d/bash.sh` sets environment variables, `root/.inputrc` configures terminal meta-character handling, and `usr` contains font-related files.

#### Modifying the Kernel Configuration

Run `./build.sh menuconfig` to open the graphical configuration interface and enable `CONFIG_FAT_DEFAULT_UTF8` as shown below:

```text
enable the FAT_DEFAULT_UTF8 configuration:
-> File systems 
    -> DOS/FAT/NT Filesystems 
        -> [*]   Enable FAT UTF-8 option by default
```

Run `./build.sh saveconfig` to save the configuration.

### Testing

After modifying, build the file system and image, and flash to the board.

Switch the `ls` command to BusyBox, create a Chinese-named file, and check the result:

```text
root@OK527:/# rm -f /bin/ls
root@OK527:/# ln -s /bin/busybox /bin/ls
root@OK527:/# touch test.txt
root@OK527:/# echo test > test.txt
root@OK527:/# cat test.txt
test
root@OK527:/# ls
test.txt
```

Chinese input and display both work. Copying Chinese-named files between the board and a USB flash drive also produces no garbled characters. (The `ls` command change can be added to a boot auto-start script.)
