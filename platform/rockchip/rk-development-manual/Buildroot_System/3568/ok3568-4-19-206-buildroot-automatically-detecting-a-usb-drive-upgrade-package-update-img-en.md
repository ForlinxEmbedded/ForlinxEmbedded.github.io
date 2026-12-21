# OK3568 4.19.206 Buildroot Automatically Detecting a USB Drive Upgrade Package (update.img)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/08/2024 | V1.0 | Initial release |

## Automatic Detection of USB Drive Upgrade Packages

This manual describes how to upgrade update via USB disk.

First, prepare a USB drive containing the upgrade package update.img to be flashed. Confirm the USB drive’s auto-mount path. Insert the USB drive.

Take my development board as an example, the default mount path of the USB disk is/run/media/sda1

```text
[root@ok3568:/]$ ls /run/media/sda1
System Volume Information  update.img			//U disk is automatically mounted, and update. img is available in the disk.
```

Now write the boot script in the/etc/init. d path.

```text
[root@ok3568:/]$ vi etc/init.d/S99update.sh
```

The script reads as follows:

```text
#!//bin/sh
        FILE=/run/media/sda1/update.img				//The path is the default mounting path of the USB flash disk.

        if test -f "$FILE";then			//Judge whether there is update. img in the USB flash disk.
                echo"----------------FILE exist----------------"
                cp /run/media/sda1/update.img  /userdata/update.img		
                rm /run/media/sda1/update.img
                update ota /userdata/update.img
        fi
```

The format is as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Automatic_Detection_of_USB_Drive_Upgrade_Packages/1723430547170_0b94b0ea_bea3_4989_9955_86b255a18bb8.png)

Give permission to self-start script execution:

```text
[root@ok3568:/]# chmod +x /etc/init.d/S99update.sh
```

Test:

```text
[  128.540609] FAT-fs (sda1): utf8 is not a recommended IO charset for FAT filesystems, filesystem will be case sensitive!
//The development board can identify the USB flash disk normally.
[root@ok3568:/]# reboot		//Restart the development board
[root@ok3568:/]# ----------------FILE exist----------------		//Successfully entered the automatic upgrade script
update: Rockchip Update Tool
### WriteFwData() Enter
===========================
  update recovery start
m_fwOffset = 0x0006f226
fileBufferSize = 0x01ce3800===========================================

================== Update recovery Success ==============
### CheckFwData() Enter
===========================
  Check recovery start
m_fwOffset = 0x0006f226
fileBufferSize = 0x01ce3800
======================================================================
================== Check recovery Success ==============
find /userdata/update.img
command: --update_package=/userdata/update.img
update: write command to command file: done
update: write command to misc file: done
update: reboot!
```

**Note: After the upgrade is completed, the system will automatically restart twice. The first restart updates some information. The operating user is \[root @ buildroot]. You need to wait patiently. The second restart can be used normally. The operating user is \[root @ ok3568].**
