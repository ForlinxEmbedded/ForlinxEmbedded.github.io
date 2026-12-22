# OK3568 4.19.206 Flashing the Filesystem to eMMC via TFTP in the U-Boot Stage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/02/2025 | V1.0 | Initial release |

## Overview

Write the file system to eMMC via TFTP in the U-Boot stage.

# **Procedure**
The environment used for testing in this article is the OK3568-C Linux 4.19.206 standard development environment. The TFTP server runs on Ubuntu, which is bridged to the development board at address 172.16.0.177.

To transfer files via TFTP, first ensure the development board can ping the TFTP server. Place boot.img and rootfs.img on the TFTP server.

1）

First enter U-Boot and set environment variables so the board can ping the virtual machine.

```plain
=> setenv ethaddr aa:bb:cc:dd:ee:ff			// Set the MAC address of the board's eth interface
=> setenv ipaddr  172.16.0.176					// Set the board's IP address
=> setenv gatewayip  172.16.0.218				// Set the gateway address
=> setenv netmask    255.255.0.0				// Set the subnet mask
=> saveenv																	// Save environment variables
Saving Environment to ENV_BLK...				
Writing to mmc(0)... done
=> ping 172.16.0.77													// Ping the host machine to confirm connectivity
ethernet@fe2a0000 Waiting for PHY auto negotiation to complete. done
Using ethernet@fe2a0000 device
host 172.16.0.77 is alive
=> ping 172.16.0.177											// Ping the Ubuntu virtual machine (if it fails, check VMware bridge settings)
Using ethernet@fe2a0000 device
host 172.16.0.177 is alive
=> setenv serverip 172.16.0.177					// Set the TFTP server address
=> saveenv
Saving Environment to ENV_BLK...
Writing to mmc(0)... done
```

2）

Check the MMC partitions

```plain
=> mmc part

Partition Map for MMC device 0  --   Partition Type: EFI

Part    Start LBA       End LBA         Name
        Attributes
        Type GUID
        Partition GUID
  1     0x00004000      0x00005fff      "uboot"
        attrs:  0x0000000000000000
        type:   0a100000-0000-4478-8000-173000000e22
        guid:   b7030000-0000-4b4f-8000-3f2c000012cf
  2     0x00006000      0x00007fff      "misc"
        attrs:  0x0000000000000000
        type:   420c0000-0000-4253-8000-6b4e0000029b
        guid:   ca5e0000-0000-472a-8000-6dd2000064d3
  3     0x00008000      0x00017fff      "boot"
        attrs:  0x0000000000000000
        type:   aa0c0000-0000-451d-8000-3e3600002904
        guid:   81190000-0000-4b29-8000-0d3700003efb
  4     0x00018000      0x00027fff      "recovery"
        attrs:  0x0000000000000000
        type:   2a050000-0000-460d-8000-51d1000019c4
        guid:   c4620000-0000-415d-8000-594100004dad
  5     0x00028000      0x00037fff      "backup"
        attrs:  0x0000000000000000
        type:   aa600000-0000-4b0f-8000-590500001843
        guid:   7b5d0000-0000-400b-8000-00d900007252
  6     0x00038000      0x00c37fff      "rootfs"
        attrs:  0x0000000000000000
        type:   12770000-0000-4d3f-8000-00bb000022e9
        guid:   614e0000-0000-4b53-8000-1d28000054a9
  7     0x00c38000      0x00c77fff      "oem"
        attrs:  0x0000000000000000
        type:   4a1c0000-0000-4572-8000-62dc0000661e
        guid:   e52f0000-0000-496a-8000-605400000d16
  8     0x00c78000      0x01d59fbf      "userdata"
        attrs:  0x0000000000000000
        type:   3b120000-0000-4a2d-8000-104e0000494a
        guid:   680f0000-0000-4327-8000-3b0700004805
```

Load boot.img into the boot partition via tftpflash

```plain
tftp - download image via network using TFTP protocol

Usage:
tftp [loadAddress] [[hostIPaddr:]bootfilename]
=> tftpflash 0x09400000 boot.img "boot"
Using ethernet@fe2a0000 device
TFTP from server 172.16.0.177; our IP address is 172.16.0.176
Filename 'boot.img'.
Load address: 0x9400000
Loading: #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         ###############################################
         3.1 MiB/s
done
Bytes transferred = 23584256 (167de00 hex)
## TFTP flash boot.img to partititon 'boot' size 0x167de00 ... OK
=> reboot   // Reboot
```

Load rootfs.img into the rootfs partition via tftpflash

```plain
Usage:
tftpflash [loadAddress] [[hostIPaddr:]bootfilename] [partition]
=> tftpflash 0x09400000 rootfs.img  "rootfs"
Using ethernet@fe2a0000 device
TFTP from server 172.16.0.177; our IP address is 172.16.0.176
Filename 'rootfs.img'.
Load address: 0x9400000
Loading: #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         ......(too many lines, omitted here)
         done
Bytes transferred = 1404391424 (53b55000 hex)
## TFTP flash rootfs.img to partititon 'rootfs' size 0x53b55000 ... OK
=> reboot					// Reboot
```
