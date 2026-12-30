# OK3588 Using the fw_setenv and fw_printenv Tools

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/12/2026 | V1.0 | Initial release |

## Overview

The U-Boot menu function in the OK3588 SDK is implemented through `fw_setenv`. This article describes how to obtain and use `fw_printenv` and `fw_setenv`.

## 1. Obtaining the Tools

On Ubuntu, install the tools with `apt-get install u-boot-tools`. Most images already include them.

## 2. Using the Tools

Running `fw_printenv` directly may report a configuration error:

```shell
root@ok3588:~# fw_printenv
Configuration file wrong or corrupted
```

Create a `/etc/fw_env.config` file first. Check the existing `fw_env.config` on a Linux system for reference:

```shell
root@ok3588:/etc# cat fw_env.config
# Configuration file for fw_(printenv/setenv) utility.
# Up to two entries are valid, in this case the redundant
# environment sector is assumed present.
# Notice, that the "Number of sectors" is not required on NOR and SPI-dataflash.
# Futhermore, if the Flash sector size is omitted, this value is assumed to
# be the same as the Environment size, which is valid for NOR and SPI-dataflash
# Device offset must be prefixed with 0x to be parsed as a hexadecimal value.

# NOR example
# MTD device name       Device offset   Env. size       Flash sector size       Number of sectors
/dev/mmcblk0            0x3f8000                0x8000
```

Run `fw_printenv` to read all environment variables.

Use `fw_setenv` to modify environment variables. The example below changes the kernel log level:

```shell
fw_setenv bootargs 'storagemedia=emmc androidboot.storagemedia=emmc androidboot.mode=normal loglevel=7 '
```
