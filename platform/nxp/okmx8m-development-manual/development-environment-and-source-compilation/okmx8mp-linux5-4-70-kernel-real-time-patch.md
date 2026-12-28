# OKMX8MP Linux 5.4.70 Applying the Kernel Real-Time Patch

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to apply the Linux RT real-time patch on the OKMX8MP Linux 5.4.70 system.

## 1.1 Downloading the Official Patch for the Kernel Version

### 1.1.1 Kernel Version

1. URL: [https://mirrors.edge.kernel.org/pub/linux/kernel/projects/rt/](https://mirrors.edge.kernel.org/pub/linux/kernel/projects/rt/)

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719449670982-3ec858fa-430e-4bc8-97e1-1b4719722dbd.png)

Because the i.MX8MP kernel version is 5.4.70, enter `5.4/`.

2. Enter `older/` and look for it:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719449671183-47cbdfe2-e0cd-460e-80b0-3c645b5258b2.png)

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719449671413-9e43d39b-0be3-4572-a0c4-210944052ab5.png)

3. Once you find the matching version, download the `patches.gz` package (the file provided here contains the 5.4.70 kernel patch for i.MX8MP).

### 1.1.2 Extracting the Patch

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ tar -xvf patches-5.4.70-rt40.tar.gz
```

### 1.1.3 Creating a Script

1. Create the `test` script:

```plain
forlinx@ubuntu:~$ cd /home/forlinx/work/OK8MP-linux-sdk/OK8MP-linux-kernel
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ vi test
```

Script content:

```plain
#!/bin/sh
cat ./patches/series | while read line
do
    patch -p1 < ./patches/$line
done
```

2. Run the following command to grant permissions:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ chmod 777 test
```

## 2.2 Applying the Patch

### 2.2.1 Running the Patch

Run the `test` script written in section 2.3:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ ./test
```

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719449671653-066f3cb4-544c-4737-b984-23851e10fd85.png)

### 2.2.2 Cleaning Intermediate Build Files

**Note: `.o` files appear in the kernel when applying the patch; remove them first:**

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ make mrproper
```

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719449671939-72d8e4ef-fb3a-4d75-92c2-94d38ff934c7.png)

## 2.3 make menuconfig Configuration and Flashing

1. Enter `make menuconfig` in the kernel directory:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ make menuconfig
```

If `make menuconfig` cannot open the graphical interface, refer to **[Using menuconfig](https://forlinx-book.yuque.com/okypkp/rca4it/b0087213768d47b541c53fa7b1cbf4f1)**.

2. Enter **General setup** and select **Configure standard kernel features (expert users)**

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719449672184-66343834-5bd0-4a76-806e-24583dc84a7e.png)

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719449672519-2a7e8c92-8b35-471d-bb07-29e188f37877.png)

3. Enter **General setup** and select **Fully Preemptible Kernel (Real-Time)** under **Preemption Model**:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719449672829-c46476f0-0cc8-45a7-b04b-17c25603658c.png)

4. Go back one level, enter **Device Drivers**, and deselect **Staging drivers**: (as needed)

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719449673132-ed8f12b9-8cff-4f92-a058-78867999a4be.png)

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719449673467-ed441447-b41a-47df-bc81-2df8c4095903.png)

5. Save and exit.
6. Enter the command below to see the modified `.config` settings:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ ls -la
```

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719449673756-6301bd47-9602-4a2f-9818-e2e3e42a1c1b.png)

7. Copy `.config` to overwrite `OK8MP-linux-kernel/arch/arm64/configs/OK8MP-C_defconfig`:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ cp .config ./arch/arm64/configs/
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ cd arch/arm64/configs/
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/arch/arm64/configs$ mv OK8MP-C_defconfig deconfig.bak
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/arch/arm64/configs$ mv .config OK8MP-C_defconfig
```

8. Return to the SDK directory and build:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk$ . environment-setup-aarch64-poky-linux
forlinx@ubuntu:~/work/OK8MP-linux-sdk$ ./build.sh all
```

9. Flash and check the kernel version:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719449674021-ed0ca7a9-40ef-4d1e-9dd9-d848807be5ea.png)

10. Verify on the development board:

```plain
root@OK8MP:~# cat /proc/config.gz | gzip -d | grep CONFIG_PREEMPT_RT

```
