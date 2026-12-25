# Expanding Virtual Machine Disk Space

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to the Ubuntu virtual machine development environment used with Forlinx platforms. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Overview

This document describes how to expand the disk space of the Ubuntu virtual machine.

## 1. When Expansion Is Needed

If the error shown below occurs, the virtual machine is out of space and needs to be expanded:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/faq/expanding-virtual-machine-disk/1724748504212_14a9b75d_4692_41c1_8e68_f9bf5389a079.png)

## 2. Expansion Procedure

### 2.1 Modify VMware Settings

First, power off the virtual machine. In VMware's virtual machine settings, select Hard Disk and click Expand; here it is set to 200 GB:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/faq/expanding-virtual-machine-disk/1724748510229_fb931e27_b827_4544_b146_3915622fb051.png)

Then power on the virtual machine. At this point, the virtual machine only has an unallocated space that must be extended into the root directory.

### 2.2 Extend the Partition in the Virtual Machine

Check the partition corresponding to the root directory; here the root directory is `/dev/sda3`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/faq/expanding-virtual-machine-disk/1724748524009_bd2db069_e722_4da1_881c_81408756aece.png)

Install and open the partition tool:

```plain
forlinx@ubuntu:~/test/OKMX93-linux-sdk$ sudo apt install gparted
forlinx@ubuntu:~/test/OKMX93-linux-sdk$ sudo gparted &
```

You can see that `sda3` is running low on space and there is a 120 GB unallocated area:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/faq/expanding-virtual-machine-disk/1724748533168_fc7aeff7_35b7_430f_8266_e10b9948cd3c.png)

Select Resize/Move:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/faq/expanding-virtual-machine-disk/1724748538592_b60c2736_e6ac_427c_9ca3_0cd4f995c9e6.png)

However, direct resizing will fail because `/dev/sda3` is mounted read-only:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/faq/expanding-virtual-machine-disk/1724748544332_d5b1727c_9582_4293_834f_2e8612a67266.png)

Check the information for `sda3`: it is mounted at two paths, `/` and `/var/snap/firefox/common/host-hunspell`. Remount them in the terminal:

```plain
forlinx@ubuntu:~$ sudo mount -o remount -rw /
forlinx@ubuntu:~$ sudo mount -o remount -rw /var/snap/firefox/common/host-hunspell
```

Refresh the devices in GParted:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/faq/expanding-virtual-machine-disk/1724748552215_a4d1c6b5_77ba_46df_a875_d0425fe0d577.png)

Adjust the partition again:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/faq/expanding-virtual-machine-disk/1724748558215_f231f119_d0d7_4cd4_8d3f_878e4cbbab0b.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/faq/expanding-virtual-machine-disk/1724748562959_e19d5401_fe6d_412c_b994_4383b2c676e6.png)

Click Apply in the upper right corner:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/faq/expanding-virtual-machine-disk/1724748568107_cd7d1358_b54e_436f_8cd9_dc4bcaab5078.png)
