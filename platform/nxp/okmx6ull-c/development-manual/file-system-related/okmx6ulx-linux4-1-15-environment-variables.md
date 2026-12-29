# OKMX6ULx Linux 4.1.15 Working with Environment Variables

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
| 28/11/2023 | V1.0 | Initial Version |
| 09/12/2024 | V2.0 | Added an introduction to environment variables and the description and usage of the `fw_printenv` tool |

## Overview

This document describes how to work with environment variables on OKMX6ULx series development boards. Users can follow this document to perform the operations.

**Note:**

- **Materials for 6UL-C released after 22/04/2022 support writing environment variables via OTG and SD card;**
- **Materials for 6ULL-S released after 21/07/2023 support writing environment variables via OTG and SD card;**

- **Materials for 6ULL-C R2 and later support writing environment variables via SD card.**

## 1. What Are Environment Variables

### 1.1 Working with Environment Variables in U-Boot

1. View environment variables

```text
=> printenv
baudrate=115200
board_name=EVK
board_rev=14X14
bootcmd=if test ${bootdev} = sd1; then run erase_env;mmc dev 0;if fatload mmc 0:1 83200000 target/env.txt;then echo burn default env from sdcard......;setenv_sdcard mmc 0:1 83200000 target/env.txt;fi;echo update from sd ...;run update_from_sd;else echo boot from nand ...;run nandargs;run bootnand; fi;
bootcmd_mfg=run erase_env;run setenv_mfgtool;run mfgtool_args;bootz ${loadaddr} ${initrd_addr} ${fdt_addr};
bootdelay=1
bootdev=mmc2
bootnand=nand read ${loadaddr} 0xa00000 0x800000;nand read ${fdt_addr} ${nand_addr} 0x40000;bootz ${loadaddr} - ${fdt_addr};
calibrate=y
console=ttymxc0
env_addr=0x83200000
erase_env=nand erase 0x600000 0x100000;
eth1addr=72:d9:26:cf:b7:42
ethaddr=ee:71:d9:26:cf:b7
ethprime=FEC
fdt_addr=0x83000000
fdt_high=0xffffffff
fl_menu1=1
initrd_addr=0x83800000
initrd_high=0xffffffff
loadaddr=0x80800000
mfgtool_args=setenv bootargs console=${console},${baudrate} rdinit=/linuxrc g_mass_storage.stall=0 g_mass_storage.removable=1 g_mass_storage.file=/fat g_mass_storage.ro=1 g_mass_storage.idVendor=0x066F g_mass_storage.idProduct=0x37FF g_mass_storage.iSerialNumber="" clk_ignore_unused
nand_addr=0x780000
nandargs=setenv bootargs console=ttymxc0,115200  cma=64M root=/dev/mtdblock5 rw rootfstype=yaffs2
panel=TFT70AB-1024x600
setenv_mfgtool=setenv_mfgtools ${env_addr} 2000 ;
splashimage=0x83800000
splashpos=m,m
update_from_sd=run update_nand;
update_nand=mmc rescan;fatload mmc 0 ${loadaddr} /sdrun/zImage; fatload mmc 0 ${initrd_addr} /sdrun/ramdisk.img.u; fatload mmc 0 ${fdt_addr} /sdrun/imx6ull-14x14-evk.dtb; setenv bootargs console=${console},${baudrate} rdinit=/linuxrc; bootz ${loadaddr} ${initrd_addr} ${fdt_addr};
```

Note: `printenv` can also be abbreviated as `print`.

2. Set environment variables

```text
=> setenv fl_wdt_en "1"
=> setenv fl_wdt_timeout "60"
=> saveenv
```

## 2. Flashing Environment Variables into the System

| **Location of env.txt** | **Flashing Method** |
| --- | --- |
| target/env.txt | SD card flashing |
| Mfgtools/Profiles/Linux/OS Firmware/files/linux/env.txt | mfgtools OTG flashing |

During flashing, the `env.txt` file is read; if it exists, the environment variables in the file are imported into the system. The following test changes the default screen resolution to 1028x800 using OTG flashing.

**Writing env.txt**

1. Configure using `name=value` key-value pairs, for example to set the LCD display:

panel=TFT101AB-1280x800

The available LCD panel options are:

panel=TFT35AB-320x240

TFT70AB-800x480

TFT56AB-640x480

TFT80AB-800x600

TFT104AB-800x600

TFT43AB-480x272

TFT70AB-1024x600

TFT35AB-320x240

TFT101AB-1280x800

1. Place the configuration items above the `[end]` terminator.

**Completed env.txt**

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-environment-variables/1718863396035_de1148c7_bcf2_4811_897b_6fb6e64e3604.png)

Note: To change several environment variables at once, write each one on a new line immediately below `panel`; one environment variable per line.

## 3. Modifying Environment Variables with the fw_printenv Tool

```text
$ tar -xvf fw_printenv_okmx6ul_emmc.tar -C /
```

Read environment variables:

```text
root@fl-imx6ull:~# fw_printenv
baudrate=115200
board_name=EVK
board_rev=14X14
bootcmd=if test ${bootdev} = sd1; then run erase_env;mmc dev 0;if fatload mmc 0:1 83200000 target/env.txt;then echo burn default env from sdcard......;setenv_sdcard mmc 0:1 83200000 target/env.txt;fi;echo update from sd ...;run update_from_sd;else echo boot from nand ...;run nandargs;run bootnand; fi;
bootcmd_mfg=run erase_env;run setenv_mfgtool;run mfgtool_args;bootz ${loadaddr} ${initrd_addr} ${fdt_addr};
bootdelay=1
bootdev=mmc2
bootnand=nand read ${loadaddr} 0xa00000 0x800000;nand read ${fdt_addr} ${nand_addr} 0x40000;bootz ${loadaddr} - ${fdt_addr};
calibrate=y
console=ttymxc0
env_addr=0x83200000
erase_env=nand erase 0x600000 0x100000;
eth1addr=72:d9:26:cf:b7:42
ethaddr=ee:71:d9:26:cf:b7
ethprime=FEC
fdt_addr=0x83000000
fdt_high=0xffffffff
fl_menu1=1
initrd_addr=0x83800000
initrd_high=0xffffffff
loadaddr=0x80800000
mfgtool_args=setenv bootargs console=${console},${baudrate} rdinit=/linuxrc g_mass_storage.stall=0 g_mass_storage.removable=1 g_mass_storage.file=/fat g_mass_storage.ro=1 g_mass_storage.idVendor=0x066F g_mass_storage.idProduct=0x37FF g_mass_storage.iSerialNumber="" clk_ignore_unused
nand_addr=0x780000
nandargs=setenv bootargs console=ttymxc0,115200  cma=64M root=/dev/mtdblock5 rw rootfstype=yaffs2
panel=TFT70AB-1024x600
setenv_mfgtool=setenv_mfgtools ${env_addr} 2000 ;
splashimage=0x83800000
splashpos=m,m
update_from_sd=run update_nand;
update_nand=mmc rescan;fatload mmc 0 ${loadaddr} /sdrun/zImage; fatload mmc 0 ${initrd_addr} /sdrun/ramdisk.img.u; fatload mmc 0 ${fdt_addr} /sdrun/imx6ull-14x14-evk.dtb; setenv bootargs console=${console},${baudrate} rdinit=/linuxrc; bootz ${loadaddr} ${initrd_addr} ${fdt_addr};
```

Write environment variables:

```text
root@fl-imx6ull:~# fw_setenv panel TFT70AB-800x480
root@fl-imx6ull:~# fw_printenv
baudrate=115200
board_name=EVK
board_rev=14X14
......
panel=TFT70AB-800x480
```

Reboot and check the environment variables in U-Boot.

```text
=> print
baudrate=115200
board_name=EVK
board_rev=14X14
......
panel=TFT70AB-800x480
......
Environment size: 1779/131068 bytes
=>
```

### Attachments

[fw_printenv.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2024/rar/43558080/1733732110689-fc338965-0d6e-4320-a3ab-270261b7af13.rar)
