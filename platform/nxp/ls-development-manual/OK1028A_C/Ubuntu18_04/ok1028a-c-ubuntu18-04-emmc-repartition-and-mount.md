# OK1028A-C Ubuntu 18.04 eMMC Repartitioning and Mounting

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx LS1028 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/05/2026 | V1.0 | Initial Version |

1. Modify the flashing script to repartition

Flashing script path: `/OK1028-linux-fs/packages/rfs/ramdiskrfs/ramdisk/etc/init.d/update.sh`

Modification:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-emmc-repartition-and-mount/1735628319478_b89d4e88_b4b5_4ae2_b133_202b18e2445f.png)

2. Modify the flex-builder tool to change the trimmed size of `ubuntu.img`

Tool path: `/OK1028-linux-fs/tools/flex-builder`

Modification:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-emmc-repartition-and-mount/1735628319679_76bae469_0c9a_477d_918d_91cb4f00d7a5.png)

(Note: the partition space reserved for `ubuntu.img` in the flashing script must be larger than the trimmed size set in this step; otherwise flashing will fail with `error: file_write: write: No space left on device`.)

3. After the modifications, run: `flex-builder -i mkupdate`

Partial output of a successful build:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-emmc-repartition-and-mount/1735628319925_1b61879e_3158_4d15_9284_f295109386c8.png)

4. Copy the `.itb` file from the path printed on successful flashing to the USB flash drive flashing package, replacing the file with the same name

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-emmc-repartition-and-mount/1735628320163_b4f7ce8c_f25e_4244_a62b_13b11afbf726.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-emmc-repartition-and-mount/1735628320374_bb0a4bb7_464d_4858_a0c0_b437d432cf51.png)

5. Reflash the development board from the USB drive (if an error occurs during flashing or on subsequent boot, complete steps 1 and 2, then perform a full build as described in section 4.2.2 of the compilation manual, repackage the image, and reflash)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-emmc-repartition-and-mount/1735628320604_ff09501e_3851_4bee_95ec_129b28c13b2f.png)

6. Boot the development board and edit a shell script:

(The purpose of this step is: after flashing an image with the modified partition layout, the system mount script automatically mounts the new partition under `/run/media`; this method allows mounting it to any directory you create.)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-emmc-repartition-and-mount/1735628320812_13fed13f_1f83_4388_a08b_d4fd0a5f6713.png)

After editing, remember to grant execute permission to the script with `chmod`

7. Edit the auto-start service file

File contents:

```text

root@forlinx:~# vi /etc/systemd/system/mmcb.service
*
*
*
[Unit]
Description=mmcb
After=basic.service X.service thermal-zone-init.service
[Service]
ExecStart=/root/mmcb.sh
[Install]
WantedBy=multi-user.target

```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-emmc-repartition-and-mount/1735628320979_29297fce_f0f4_42f6_bccd_ca658252141b.png)

8. Enable the auto-start service file and check its status

```text

root@forlinx:~# systemctl enable mmcb.service
root@forlinx:~# systemctl status mmcb.service

```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-emmc-repartition-and-mount/1735628321214_6837224f_2182_487d_807d_7774763afd66.png)

9. Reboot the development board and run a command to verify the operation succeeded

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-emmc-repartition-and-mount/1735628321433_e677beff_ed69_4a77_b8cc_b54d40e54c10.png)
