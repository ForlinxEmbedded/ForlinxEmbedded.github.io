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

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1724748504212-14a9b75d-4692-41c1-8e68-f9bf5389a079.png)

## 2. Expansion Procedure

### 2.1 Modify VMware Settings

First, power off the virtual machine. In VMware's virtual machine settings, select Hard Disk and click Expand; here it is set to 200 GB:

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1724748510229-fb931e27-b827-4544-b146-3915622fb051.png)

Then power on the virtual machine. At this point, the virtual machine only has an unallocated space that must be extended into the root directory.

### 2.2 Extend the Partition in the Virtual Machine

Check the partition corresponding to the root directory; here the root directory is `/dev/sda3`:

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1724748524009-bd2db069-e722-4da1-881c-81408756aece.png)

Install and open the partition tool:

```plain
forlinx@ubuntu:~/test/OKMX93-linux-sdk$ sudo apt install gparted
forlinx@ubuntu:~/test/OKMX93-linux-sdk$ sudo gparted &
```

You can see that `sda3` is running low on space and there is a 120 GB unallocated area:

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1724748533168-fc7aeff7-35b7-430f-8266-e10b9948cd3c.png)

Select Resize/Move:

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1724748538592-b60c2736-e6ac-427c-9ca3-0cd4f995c9e6.png)

However, direct resizing will fail because `/dev/sda3` is mounted read-only:

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1724748544332-d5b1727c-9582-4293-834f-2e8612a67266.png)

Check the information for `sda3`: it is mounted at two paths, `/` and `/var/snap/firefox/common/host-hunspell`. Remount them in the terminal:

```plain
forlinx@ubuntu:~$ sudo mount -o remount -rw /
forlinx@ubuntu:~$ sudo mount -o remount -rw /var/snap/firefox/common/host-hunspell
```

Refresh the devices in GParted:

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1724748552215-a4d1c6b5-77ba-46df-a875-d0425fe0d577.png)

Adjust the partition again:

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1724748558215-f231f119-d0d7-4cd4-8d3f-878e4cbbab0b.png)

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1724748562959-e19d5401-fe6d-412c-b994-4383b2c676e6.png)

Click Apply in the upper right corner:

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1724748568107-cd7d1358-b54e-436f-8cd9-dc4bcaab5078.png)
