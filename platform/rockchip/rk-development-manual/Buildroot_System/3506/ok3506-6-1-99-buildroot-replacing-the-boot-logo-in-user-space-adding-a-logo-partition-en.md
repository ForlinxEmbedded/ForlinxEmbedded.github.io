# OK3506 6.1.99 Buildroot Replacing the Boot Logo in User Space (Adding a Logo Partition)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 04/02/2026 | V1.0 | Initial release |

## 1. Introduction

This solution adds a dedicated LOGO partition. Afterwards the logo image can be replaced directly on the development board without modifying the source, rebuilding, or reflashing.

## 2. Modification Method

### 2.1 Add the LOGO Partition

```text
forlinx@ubuntu:~/work/3562/OK3562-linux-source$ vi device/rockchip/.chips/ok3506/parameter-emmc.txt
[...]
// Add the logo partition: 0x00100000@0x00CA8000(logo); modify the userdata partition: -@0x00DA8000(userdata:grow)
CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(misc),0x00020000@0x00008000(boot),0x00040000@0x00028000(recovery),0x00C00000@0x00068000(rootfs),0x00040000@0x00C68000(oem),0x00100000@0x00CA8000(logo),-@0x00DA8000(userdata:grow)
[...]
```

Note: modify the appropriate partition file depending on whether the SoM uses NAND or eMMC; the NAND partition file is `parameter-nand.txt`. The LOGO partition size here is set to `0x00100000` (512 MB); adjust it to your needs.

### 2.2 Modify U-Boot

Because the U-Boot source for OK3506 is not open, a pre-modified `uboot.img` is provided:

[uboot.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/45201767/1770185195430-2a6ddee3-0d22-437a-9a6c-d459f564bb60.rar)

📖 **Note:** This `uboot.img` is based on the "OK3506-S & OK3506-C Linux 6.1.99 User Materials R3" release. When a new version is released, re-verify on the new version.

Place `uboot.img` in `OK3506-linux-source/u-boot`, replacing the original file. Then run a full build and flash the image.

**After flashing, boot the development board and run `fdisk -l`; the LOGO partition is visible:**

![LOGO partition shown by fdisk](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-replacing-the-boot-logo-in-user-space-adding-a-logo-partition-en/1770185474691_e1872abb_4289_4e9a_a133_eb15cb39a533.png)

## 3. Verification: Updating the Logo

### 3.1 Automatic Update from a USB Drive

Create a folder named `Forlinx_logo` on a USB drive and place `logo.bmp` and `logo_kernel.bmp` in it.

Add the logo update script `logo.sh` on the development board:

```text
root@ok3506-buildroot:/# vi logo.sh
#!/bin/bash
 
check_sdcard(){ 
        while true; do
                if [[ -d "/run/media/sda1/Forlinx_logo" ]]; then
                        cd "/run/media/sda1/Forlinx_logo"                          
                if [[ -f "Forlinx_logo_flag" ]]; then            
                        echo "Forlinx_logo_flag file.Exiting."
                        break
                else
                        if [[ -f "/run/media/sda1/Forlinx_logo/logo.bmp" && -f "/run/media/sda1/Forlinx_logo/logo_kernel.bmp" ]]; then
                                cat "logo.bmp" > "logo.img"                                                            
                                truncate -s %512 "logo.img"                               
                                cat "logo_kernel.bmp" >> "logo.img"    
                                dd if="logo.img" of="/dev/block/by-name/logo"    
                                                                                                                                           
                                echo "Logo files copied and written to /dev/block/by-name/logo."    
                                touch "Forlinx_logo_flag"    
                                break;                                               
                                                                                     
                        else                                                         
                                echo "Missing logo.bmp or logo_kernel.bmp files."
                        fi
                fi   
        fi         
                   
        sleep 5
        done
}

check_sdcard &
```

Make `logo.sh` start automatically at boot:

![Boot auto-start configuration for logo.sh](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-replacing-the-boot-logo-in-user-space-adding-a-logo-partition-en/1730337064828_251bc6cb_f11e_48f1_b59b_048498c8216d.webp)

```text
root@ok3506-buildroot:/# cat /etc/autorun.sh 
#! /bin/sh
# env

./logo.sh		// Run logo.sh
sync

exit 0
```

The update runs automatically at boot and creates a `Forlinx_logo_flag` file in the `Forlinx_logo` directory on the USB drive. On the next boot, the script sees this file and does not update the logo again. To update once more, delete `Forlinx_logo_flag` from the USB drive and reboot.

### 3.2 Manual Logo Update

Copy `logo.bmp` and `logo_kernel.bmp` to the development board and run:

```text
root@ok3506-buildroot:/# cat logo.bmp > logo.img && truncate -s %512 logo.img && cat logo_kernel.bmp >> logo.img		// Align both logos to 512 bytes and pack them into logo.img
root@ok3506-buildroot:/# dd if=logo.img of=/dev/block/by-name/logo
7201+1 records in
7201+1 records out
3686966 bytes (3.7 MB, 3.5 MiB) copied, 0.826446 s, 4.5 MB/s
root@ok3506-buildroot:/# sync
```

Reboot to complete the replacement.
