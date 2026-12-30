# OK1028A-C Real-time Edge V2.2 Jaihouse Function Test

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx OK1028A-C platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/11/2022 | V1.0 | Initial Version |

## 1. Jailhouse Overview

Jailhouse is a Linux-based partitioning hypervisor. It can run bare-metal applications or different operating systems alongside Linux. To achieve this, it configures CPU and device virtualization features so that these domains (called "cells" here) run independently without interfering with one another.

Unlike Linux hypervisors such as KVM or Xen, Jailhouse does not support overcommitment of resources such as CPU and RAM. It performs no scheduling and virtualizes only in software those resources that are essential to the platform and cannot be partitioned in hardware.

Once activated, Jailhouse runs in a bare-metal manner, meaning it has full control of the hardware and requires no external support. However, unlike other bare-metal hypervisors, it is loaded and configured by a normal Linux system, and its management interface is based on Linux infrastructure. Therefore, you must boot Linux first, then enable Jailhouse, and finally split off part of the system resources and assign them to other cells.

## 2. Modification Procedure

The `fsl-ok1028a-rdb-jailhouse.dtb` file is required during configuration; copy it to the OK1028A-C development board in advance.

Jailhouse device tree path: User Materials / Application Notes / 1028_Jaihouse_Test / fsl-ok1028a-rdb-jailhouse.dtb

## **2.1 Replacing the Device Tree**

Replace with the Jailhouse device tree:

```text

//copy the device tree
root@ls1028ardb:/ cp /run/media/sda1/fsl-ok1028a-rdb-jailhouse.dtb /run/media/mmcblk1p2/
//back up the original device tree
root@ls1028ardb:/ run/media/mmcblk1p2# cp fsl-ok1028a-85be-c.dtb fsl-ok1028a-85be-c.dtb.bak
//replace the device tree
root@ls1028ardb:/ run/media/mmcblk1p2# mv fsl-ok1028a-rdb-jailhouse.dtb fsl-ok1028a-85be-c.dtb

```

Reboot the board after replacement

## **2.2 Configuring Jailhouse**

### 2.2.1 Mounting mmcblk1p2 under /boot

```text

root@ls1028ardb:~# mount /dev/mmcblk1p2 /boot/

```

### 2.2.2 Modifying linux-demo-ls1028ardb.sh

Open the `/usr/share/jailhouse/scripts/linux-demo-ls1028ardb.sh` file.

```text

#!/bin/bash

./init_jailhouse_env.sh

#cp /run/media/mmcblk0p1/Image /usr/share/jailhouse/inmates/kernel/  //comment out this line
cp /boot/Image /usr/share/jailhouse/inmates/kernel/    //change to this content

../tools/jailhouse disable;

../tools/jailhouse enable ../cells/ls1028a-rdb.cell;
../tools/jailhouse cell linux ../cells/ls1028a-rdb-linux-demo.cell -i ../inmates/rootfs/rootfs.cpio ../inmates/kernel/Image -d ../inmates/dtb/inmate-ls1028

```

Go to the `/usr/share/jailhouse/scripts/` directory and run `linux-demo-ls1028ardb.sh`.

```text

root@ls1028ardb:~# cd /usr/share/jailhouse/scripts/
root@ls1028ardb:/usr/share/jailhouse/scripts# ls
gic-demo-imx8mp.sh      init_jailhouse_env.sh       ivshmem-demo-ls1046ardb.sh      linux-demo-ls1043ardb-dpaa.sh  uart-demo-imx8mp.sh
gic-demo-ls1028ardb.sh  ivshmem-demo-imx8mp.sh      linux-demo-imx8mp.sh            linux-demo-ls1043ardb.sh       uart-demo-ls1028ardb.sh
gic-demo-ls1043ardb.sh  ivshmem-demo-ls1028ardb.sh  linux-demo-ls1028ardb-enetc.sh  linux-demo-ls1046ardb-dpaa.sh  uart-demo-ls1043ardb.sh
gic-demo-ls1046ardb.sh  ivshmem-demo-ls1043ardb.sh  linux-demo-ls1028ardb.sh        linux-demo-ls1046ardb.sh       uart-demo-ls1046ardb.sh
root@ls1028ardb:/usr/share/jailhouse/scripts# ./linux-demo-ls1028ardb.sh

Initializing Jailhouse hypervisor v0.12 (81-g9bd24e99-dirty) on CPU 1
Code location: 0x0000ffffc0200800
Page pool usage after early setup: mem 31/992, remap 0/131072
Initializing processors:
CPU 1... OK
CPU 0... OK
Initializing unit: irqchip
Initializing unit: ARM SMMU v3
Initializing unit: ARM SMMU
No SMMU
Initializing unit: PVU IOMMU
Initializing unit: PCI
Adding virtual PCI device 00:00.0 to cell "ls1028a"
Adding virtual PCI device 00:01.0 to cell "ls1028a"
Page pool usage after late setup: mem 65/992, remap 80/131072
Activating hypervisor
JAILHOUSE_DISABLE: Invalid argument
Adding virtual PCI device 00:00.0 to cell "linux-inmate-demo"
Shared memory connection established, peer cells:
"ls1028a"
Adding virtual PCI device 00:01.0 to cell "linux-inmate-demo"
Shared memory connection established, peer cells:
"ls1028a"
Created cell "linux-inmate-demo"
Page pool usage after cell creation: mem 82/992, remap 80/131072
Cell "linux-inmate-demo" can be loaded
Started cell "linux-inmate-demo"

```

Check the result on the UART console:

```text

[    1.836808] printk: console [ttyS0] enabled
[    1.845378] printk: bootconsole [uart8250] disabled
[    1.845378] printk: bootconsole [uart8250] disabled
[    1.856118] SuperH (H)SCI(F) driver initialized
[    1.861222] msm_serial: driver initialized
[    1.884096] brd: module loaded
[    1.900405] loop: module loaded
...
...
...
no interfaces have a carrier
forked to background, child pid 178
[    5.986590] random: dhcpcd: uninitialized urandom read (112 bytes read)
[    8.625440] random: crng init done
Generating a new set of ssh keys.
/etc/ssh/ssh_host_rsa_key...
/etc/ssh/ssh_host_dsa_key...
/etc/ssh/ssh_host_ecdsa_key...
/etc/ssh/ssh_host_ed25519_key...
Starting sshd: OK
COLUMNS=140;LINES=34;export COLUMNS LINES;

[root@real-time-edge ~] #

```

### 2.2.3 Testing Jailhouse Functions

Check CPU usage (UART):

```text

[root@real-time-edge ~] # cat /proc/cpuinfo 
processor	: 0
BogoMIPS	: 50.00
Features	: fp asimd evtstrm crc32 cpuid
CPU implementer	: 0x41
CPU architecture: 8
CPU variant	: 0x0
CPU part	: 0xd08
CPU revision	: 3

```

Check memory usage (UART):

```text

[root@real-time-edge ~] # free -m
total        used        free      shared  buff/cache   available
Mem:        768          32         675          59          59         673
Swap:         0           0           0

```

Test the Execute GIC demo:

```text

root@ls1028ardb:~# cd /usr/share/jailhouse/scripts/
root@ls1028ardb:/usr/share/jailhouse/scripts# ./gic-demo-ls1028ardb.sh 
Initializing Jailhouse hypervisor v0.12 (81-g9bd24e99-dirty) on CPU 0
Code location: 0x0000ffffc0200800
Page pool usage after early setup: mem 31/992, remap 0/131072
Initializing processors:
CPU 0... OK
CPU 1... OK
Initializing unit: irqchip
Initializing unit: ARM SMMU v3
Initializing unit: ARM SMMU
No SMMU
Initializing unit: PVU IOMMU
Initializing unit: PCI
Adding virtual PCI device 00:00.0 to cell "ls1028a"
Adding virtual PCI device 00:01.0 to cell "ls1028a"
Page pool usage after late setup: mem 65/992, remap 80/131072
Activating hypervisor
JAILHOUSE_DISABLE: Invalid argument
Adding virtual PCI device 00:00.0 to cell "inmate-demo"
Shared memory connection established, peer cells:
"ls1028a"
Created cell "inmate-demo"
Page pool usage afte

r cell creation: mem 79/992, remap 80/131072
Cell "inmate-demo" can be loaded
Started cell "inmate-demo"
root@ls1028ardb:/usr/share/jailhouse/scripts# ../tools/jailhouse disable  //stop the service
Closing cell "inmate-demo"
Page pool usage after cell destruction: mem 65/992, remap 80/131072
Shutting down hypervisor
Releasing CPU 1
Releasing CPU 0

```

UART console output:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/RealTimeEdgeV2_2/ok1028a-c-rt-edge-v2-2-jaihouse-function-test/1722042633661_553a7e57_62a8_48b7_a4c8_4c907e7b60b9.png)

Test the UART demo:

```text

root@ls1028ardb:/usr/share/jailhouse/scripts# ./uart-demo-ls1028ardb.sh
insmod: ERROR: c
Initializing Jailhouse hypervisor v0.12 (81-g9bd24e99-dirty) on CPU 0
Code location: 0x0000ffffc0200800
Page pool usage after early setup: mem 31/992, remap 0/131072
Initializing processors:
CPU 0... OK
CPU 1... OK
Initializing unit: irqchip
Initializing unit: ARM SMMU v3
Initializing unit: ARM SMMU
No SMMU
Initializing unit: PVU IOMMU
Initializing unit: PCI
Adding virtual PCI device 00:00.0 to cell "ls1028a"
Adding virtual PCI device 00:01.0 to cell "ls1028a"
Page pool usage after late setup: mem 65/992, remap 80/131072
Activating hypervisor
ould not insert module ../inmates/kernel/jailhouse.ko: File exists
JAILHOUSE_DISABLE: Invalid argument
Adding virtual PCI device 00:00.0 to cell "inmate-demo"
Shared memory connection established, peer cells:
"ls1028a"
Created cell "inmate-demo"
Page pool usage after cell creation: mem 79/992, remap 80/131072
Cell "inmate-demo" can be loaded
Started cell "inmate-demo"
root@ls1028ardb:/usr/share/jailhouse/scripts# ../tools/jailhouse disable  //stop the test
Closing cell "inmate-demo"
Page pool usage after cell destruction: mem 65/992, remap 80/131072
Shutting down hypervisor
Releasing CPU 1
Releasing CPU 0

```

Test result:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/RealTimeEdgeV2_2/ok1028a-c-rt-edge-v2-2-jaihouse-function-test/1722042674570_6bea1366_5195_48e1_bf80_56f8008c06da.png)
