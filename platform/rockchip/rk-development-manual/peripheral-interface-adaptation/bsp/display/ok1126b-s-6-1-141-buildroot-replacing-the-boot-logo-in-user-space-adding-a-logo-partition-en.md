# OK1126B-S 6.1.141 Buildroot Replacing the Boot Logo in User Space (Adding a Logo Partition)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 16/03/2026 | V1.0 | Initial release |

## Overview

This solution allows for the addition of a LOGO partition, enabling subsequent direct replacement of the logo image and desktop background on the development board, without the need for recompilation and reflashing after modifying the source code.

1. Introduction
This solution allows for the addition of a LOGO partition, enabling subsequent logo image changes directly on the development board without the need for source code modifications and recompilation.

# **<font style="color:rgb(34, 34, 34);">2. Modification Method</font>**
## 2.1 Add a logo partition
```bash
forlinx@ubuntu:~/1126/OK1126B-linux-source$ vi device/rockchip/rv1126b/parameter.txt 
// Add logo partition: 0x00100000@0x0047a000(logo)
//Modify rootfs partition: -@0x0057a000(rootfs:grow)
[……]
CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(env),0x00002000@0x00008000(misc),0x00020000@0x0000a000(boot),0x00040000@0x0002a000(recovery),0x00010000@0x0006a000(backup),0x00400000@0x0007a000(userdata),0x00100000@0x0047a000(logo),-@0x0057a000(rootfs:grow)
[……]
```

Here, the size of the logo partition is set to 0x00100000 (512M).


## **2.2 Modify U-Boot**
Since the U-Boot source code for 1126B is not open source, the modified uboot.img is provided.

[uboot.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1773646141019-2f3664ae-74ea-482d-92dc-5c9de9c37d7a.rar)

Note: The above uboot.img is modified based on the "OK1126B-S&OK1126BJ-S_Linux6.1.141_User Information_R1" information. If a new version is released later, it needs to be re-verified on the new version.

Flash uboot.img separately again

<font style="color:#DF2A3F;"> Note: Do not place uboot.img in the source code for compilation. It has been verified that it will not work. </font> must be flashed separately.

After the flashing is complete, start the development board and use the fdisk -l command to view it. You will see the logo partition:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/display/ok1126b-s-6-1-141-buildroot-replacing-the-boot-logo-in-user-space-adding-a-logo-partition-en/1773646013635_072bea0f_c3bc_43e0_bf68_5f1382fbd7ca.png)

# **3. Verification method, update logo**
### **3.1 Automatic Update Using a USB Flash Drive**
Create a folder named "Forlinx_logo" on the USB flash drive, and place logo.bmp, logo_kernel.bmp, and 2-1280x800.png in it.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/display/ok1126b-s-6-1-141-buildroot-replacing-the-boot-logo-in-user-space-adding-a-logo-partition-en/1773646338793_5325e1f1_e751_43aa_9569_61ad952a05a9.png)

<font style="color:rgb(255,0,0);"> Pay attention to the image type and parameters (the image resolution cannot be greater than the screen resolution) </font>

Add the logo update script logo.sh to the development board and set it to start automatically at boot:

```bash
root@OK1126B-buildroot:~# vi /etc/init.d/S99logo
```

```bash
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
                                cp /run/media/sda1/Forlinx_logo/2-1280x800.png /usr/share/weston/2-1280x800.png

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

```bash
root@OK1126B-buildroot:~# chmod +x /etc/init.d/S99logo
```


After performing the above automatic update operation at startup, the Forlinx_logo_flag file will be generated in the Forlinx_logo directory on the USB flash drive. The next time the system starts, the script will recognize this file and will not update the logo again. If you need to update again, delete the Forlinx_logo_flag file from the USB flash drive, and then restart to complete the update.

### **3.2 Manually update the logo**
Place logo.bmp and logo_kernel.bmp on the development board and execute the following commands:

```bash
// Insert the first image (U-Boot Logo)
cat logo.bmp > logo.img 
//512-byte alignment
truncate -s %512 logo.img
// Add the second image (Kernel Logo)
cat logo_kernel.bmp >> logo.img

dd if=logo.img of=/dev/block/by-name/logo
```

Restart to complete the replacement.
