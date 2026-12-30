# OK527 Partition Modification

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK527-C platforms running Linux 5.15. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

Date: 15/10/2024

## Adding a New Partition on FET527

### Introduction

This document describes a method for adding a partition that you can customize for your own scenario.

### Modification Method

The changes for adding a partition on FET527 are as follows:

Locate the partition configuration file `device/config/chips/t527/configs/okt527/buildroot/sys_partition.fex`.

```text
//add a usr partition after the boot partition with a size of 1 GB (1 x 2 x 1024 x 1024 = 2097152 sectors)
[partition]
    name         = usr
    size         = 2097152
    downloadfile = "usr-resource.fex"
    user_type    = 0x8000
```

(Note: partitions larger than 1 GB currently cannot be created, otherwise the image cannot be generated.)

Add a partition configuration file, create a directory, and copy `boot-resource.ini` as `usr-resource.ini`.

```text
mkdir device/config/chips/t527/usr-resource/usr-resource -p
cp device/config/chips/t527/boot-resource/boot-resource.ini device/config/chips/t527/usr-resource/usr-resource.ini
```

Modify the contents of the configuration file.

```text
vi device/config/chips/t527/usr-resource/usr-resource.ini
fsname=.\usr-resource.fex		//rename
size=1048576								//set the size to 1 GB(1x1024x1024=1048576)
root0=.\usr-resource				//rename
```

Modify the packaging program `build/pack`: open line 239 and add the following code block after `boot_resource_list`:

```text
usr_resource_list=(
${LICHEE_CHIP_CONFIG_DIR}/usr-resource/usr-resource:${LICHEE_PACK_OUT_DIR}
${LICHEE_CHIP_CONFIG_DIR}/usr-resource/usr-resource.ini:${LICHEE_PACK_OUT_DIR}
)
```

Then go to line 620 and add the following code:

```text
printf "copying boot resource
"
for file in ${boot_resource_list[@]} ; do
    cp -rf $(echo $file | sed -e 's/:/ /g') 2>/dev/null
done
//add the following code
printf "copying usr resource
"
for file in ${usr_resource_list[@]} ; do
    cp -rf $(echo $file | sed -e 's/:/ /g') 2>/dev/null
done
```

Add the following code after line 716:

```text
sed -i 's/\\boot-resource/\/boot-resource/g' ${LICHEE_PACK_OUT_DIR}/boot-resource.ini
//add the following code
sed -i 's/\\usr-resource/\/usr-resource/g' ${LICHEE_PACK_OUT_DIR}/usr-resource.ini
```

Add the following code after line 1079:

```text
fsbuild      boot-resource.ini  split_xxxx.fex > /dev/null
//add the following code
fsbuild      usr-resource.ini split_xxxx.fex > /dev/null
```

### Test Method

Build and package the image, flash it, and check the partitions with `df -h`; a new 1 GB partition has been added to the development board.

## Expanding a Partition

### Introduction

If the root partition runs out of space, expand it as follows to meet your development needs.

### Modification Method

First check the current space on the board using `df -h` or `fdisk -l`, for example:

```text
root@OK527:/# df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       3.9G  899M  3.0G  23% /
tmpfs           1.9G  608K  1.9G   1% /tmp
tmpfs           1.9G  416K  1.9G   1% /run
devtmpfs        1.9G     0  1.9G   0% /dev
/dev/mmcblk0p1  128M  7.4M  121M   6% /run/media/mmcblk0p1
/dev/mmcblk0p5   25G   24K   23G   1% /run/media/mmcblk0p5
```

The root partition is currently 4 GB; you can allocate the space of `mmcblk0p5` to the root partition.

Modify the root partition size in `device/config/chips/t527/configs/okt527/longan/sys_partition.fex`.

To expand the root partition to 10 GB: 10 x 1024 x 1024 x 2 = 20971520 sectors.

```text
[partition]
    name         = rootfs
;    size         = 8388608
    size         = 20971520		
    downloadfile = "rootfs.fex"
    user_type    = 0x8000
```

### Test Method

After modifying, build and flash the image and check partition sizes; the root partition grows to 10 GB and `mmcblk0p5` shrinks accordingly.

Note: partition configuration file paths differ between systems; choose the appropriate path yourself.

device/config/chips/t527/configs/okt527/buildroot/sys_partition.fex

device/config/chips/t527/configs/okt527/longan/sys_partition.fex

device/config/chips/t527/configs/okt527/debian/sys_partition.fex
