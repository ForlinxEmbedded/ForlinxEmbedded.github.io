# OK536x-C Resizing Partitions

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK536x-C platforms running Linux 5.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Release Version: V1.0.0

Date: 27/05/2025

## Expanding the Root Partition

On the core board, use `df -h` and `fdisk -l` to view the size of each partition. An 8 GB core board is used here as an example:

```text
root@OK536:~# df -h
Filesystem          Size  Used Avail Use% Mounted on
/dev/root           991M  380M  595M  39% /
tmpfs               460M  116K  460M   1% /tmp
tmpfs               460M  396K  460M   1% /run
devtmpfs            458M     0  458M   0% /dev
/dev/mmcblk0p1      128M  5.3M  123M   5% /run/media/mmcblk0p1
/dev/by-name/UDISK  6.1G  4.0K  6.1G   1% /mnt/UDISK
root@OK536:~# fdisk -l
Found valid GPT with protective MBR; using GPT

Disk /dev/mmcblk0: 15269888 sectors, 3360M
Logical sector size: 512
Disk identifier (GUID): ab6f3888-569a-4926-9668-80941dcb40bc
Partition table holds up to 6 entries
First usable sector is 73728, last usable sector is 15269854

Number  Start (sector)    End (sector)  Size Name
1           73728          139263 32.0M boot-resource
2          139264          172031 16.0M env
3          172032          368639 96.0M boot
4          368640          401407 16.0M private
5          401408         2498559 1024M rootfs
6         2498560        15269854 6235M UDISK
```

As you can see, the root partition is allocated 1 GB by default. To expand it, make the following changes.

Open `okt536-c/buildroot/sys_partition.fex` and search for the definition of the `rootfs` partition size:

```text
[partition]
    name         = rootfs
    size         = 2097152
    downloadfile = "rootfs.fex"
    user_type    = 0x8000
```

The `size` parameter specifies the total number of sectors allocated to the partition. Each sector is 512 bytes, so here the actual `rootfs` partition size is 512 Byte * 2097152 = 1,073,741,824 Byte = 1,048,576 KByte = 1024 MByte = 1 GByte, matching the system output.

Change `size` to `4194304` to double the space, then rebuild and flash. The `rootfs` partition is now 2 GB, confirming the change took effect.

```text
root@OK536:~# df -h
Filesystem          Size  Used Avail Use% Mounted on
/dev/root           2.0G  389M  1.6G  20% /
tmpfs               460M  152K  460M   1% /tmp
tmpfs               460M  404K  460M   1% /run
devtmpfs            458M     0  458M   0% /dev
/dev/mmcblk0p1      128M  5.3M  123M   5% /run/media/mmcblk0p1
/dev/by-name/UDISK  5.1G  4.0K  5.1G   1% /mnt/UDISK
root@OK536:~# fdisk -l
Found valid GPT with protective MBR; using GPT

Disk /dev/mmcblk0: 15269888 sectors, 3360M
Logical sector size: 512
Disk identifier (GUID): ab6f3888-569a-4926-9668-80941dcb40bc
Partition table holds up to 6 entries
First usable sector is 73728, last usable sector is 15269854

Number  Start (sector)    End (sector)  Size Name
1           73728          139263 32.0M boot-resource
2          139264          172031 16.0M env
3          172032          368639 96.0M boot
4          368640          401407 16.0M private
5          401408         4595711 2048M rootfs
6         4595712        15269854 5211M UDISK
```

## Adding a New Partition

### Modifying System Configuration Files

Here we describe how to add a new partition to the system for more complex requirements.

First add a new `usr` partition in `okt536-c/buildroot/sys_partition.fex` and allocate 1 GB to it.

```text
[partition]
    name         = usr
    size         = 2097152
    downloadfile = "usr-resource.fex"
    user_type    = 0x8000
```

Run the following command to create the corresponding configuration file.

```text
mkdir device/config/chips/t536/usr-resource/usr-resource -p
cp device/config/chips/t536/boot-resource/boot-resource.ini device/config/chips/t536/usr-resource/usr-resource.ini
```

Open the created `usr-resource.ini` and modify its contents:

```text
fsname=.\usr-resource.fex			(modify the name)
size=1048576									(modify the partition size to match the sys_partition.fex configuration)
root0=.\usr-resource					(fix the name)
```

Modify the packaging script `build/pack` as follows:

```text
usr_resource_list=(
${LICHEE_CHIP_CONFIG_DIR}/usr-resource/usr-resource:${LICHEE_PACK_OUT_DIR}
${LICHEE_CHIP_CONFIG_DIR}/usr-resource/usr-resource.ini:${LICHEE_PACK_OUT_DIR}
)
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-resize-partition/1748400153891_39917f5b_bc4a_4677_9500_6bb0b898f27e.png)

```text
LOGD "copying usr resource
"
for file in ${usr_resource_list[@]} ; do
    cp -rf $(echo $file | sed -e 's/:/ /g') 2>/dev/null
done
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-resize-partition/1748400195943_f6481577_058c_4c7f_bbae_1f7f106e48ef.png)

```text
sed -i 's/\\usr-resource/\/usr-resource/g' ${LICHEE_PACK_OUT_DIR}/usr-resource.ini
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-resize-partition/1748400235893_309dcdd3_1b74_4edf_b9aa_2477bf324829.png)

```text
wrapper_run_logd fsbuild      usr-resource.ini split_xxxx.fex > /dev/null
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-resize-partition/1748400280621_2878387a_c279_4a88_af9c_d7a5f321c13b.png)

### Adding Preinstalled Files

After completing the above changes, you can add files you want to preinstall under `device/config/chips/t536/usr-resource/usr-resource`.

### Verification

After completing the above changes, rebuild and flash. Using `fdisk -l`, you can see that the `usr` partition has been successfully created in the system.

```text
root@OK536:~# fdisk -l
Found valid GPT with protective MBR; using GPT

Disk /dev/mmcblk0: 15269888 sectors, 3360M
Logical sector size: 512
Disk identifier (GUID): ab6f3888-569a-4926-9668-80941dcb40bc
Partition table holds up to 7 entries
First usable sector is 73728, last usable sector is 15269854

Number  Start (sector)    End (sector)  Size Name
1           73728          139263 32.0M boot-resource
2          139264          172031 16.0M env
3          172032          368639 96.0M boot
4          368640          401407 16.0M private
5          401408         4595711 2048M rootfs
6         4595712         6692863 1024M usr
7         6692864        15269854 4187M UDISK
```
