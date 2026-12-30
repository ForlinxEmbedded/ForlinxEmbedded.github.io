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

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1735628319478-b89d4e88-b4b5-4ae2-b133-202b18e2445f.png)

2. Modify the flex-builder tool to change the trimmed size of `ubuntu.img`

Tool path: `/OK1028-linux-fs/tools/flex-builder`

Modification:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1735628319679-76bae469-0c9a-477d-918d-91cb4f00d7a5.png)

(Note: the partition space reserved for `ubuntu.img` in the flashing script must be larger than the trimmed size set in this step; otherwise flashing will fail with `error: file_write: write: No space left on device`.)

3. After the modifications, run: `flex-builder -i mkupdate`

Partial output of a successful build:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1735628319925-1b61879e-3158-4d15-9284-f295109386c8.png)

4. Copy the `.itb` file from the path printed on successful flashing to the USB flash drive flashing package, replacing the file with the same name

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1735628320163-b4f7ce8c-f25e-4244-a62b-13b11afbf726.png)

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1735628320374-bb0a4bb7-464d-4858-a0c0-b437d432cf51.png)

5. Reflash the development board from the USB drive (if an error occurs during flashing or on subsequent boot, complete steps 1 and 2, then perform a full build as described in section 4.2.2 of the compilation manual, repackage the image, and reflash)

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1735628320604-ff09501e-3851-4bee-95ec-129b28c13b2f.png)

6. Boot the development board and edit a shell script:

(The purpose of this step is: after flashing an image with the modified partition layout, the system mount script automatically mounts the new partition under `/run/media`; this method allows mounting it to any directory you create.)

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1735628320812-13fed13f-1f83-4388-a08b-d4fd0a5f6713.png)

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

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1735628320979-29297fce-f0f4-42f6-bccd-ca658252141b.png)

8. Enable the auto-start service file and check its status

```text

root@forlinx:~# systemctl enable mmcb.service
root@forlinx:~# systemctl status mmcb.service

```

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1735628321214-6837224f-2182-487d-807d-7774763afd66.png)

9. Reboot the development board and run a command to verify the operation succeeded

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1735628321433-e677beff-ed69-4a77-b8cc-b54d40e54c10.png)
