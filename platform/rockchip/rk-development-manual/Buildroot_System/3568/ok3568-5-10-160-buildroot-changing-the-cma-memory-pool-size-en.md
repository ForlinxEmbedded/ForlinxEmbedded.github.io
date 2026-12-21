# OK3568 5.10.160 Buildroot Changing the CMA Memory Pool Size

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/01/2025 | V1.0 | Initial release |

## 1. Overview
The Contiguous Memory Allocator (CMA) is a Linux kernel memory pool that reserves physically contiguous blocks of memory.

Many hardware devices in ARM and embedded systems—such as DMA controllers, camera ISPs, GPUs, codecs, and display controllers—require physically contiguous memory. As the system runs, physical memory becomes fragmented. Although the total amount of free memory may be large, finding one large contiguous region can be difficult. Reserving a contiguous region at boot time avoids allocation failures at runtime. When the hardware does not need the region, the system can still use it for normal application memory, so the reservation is not wasted.

This document describes how to change the CMA pool size on the OK3568 platform. The procedure can be used as a reference for other platforms.

## 2. Checking the Current CMA Usage
Run:

```text
cat /proc/meminfo | grep Cma
```

![CMA information](https://cdn.nlark.com/yuque/0/2026/png/58711201/1777083330660-bff1ac4c-8938-4ea4-a084-cc30ff3b9c2a.png)

- `CmaTotal`: total size of the CMA pool.
- `CmaAllocated`: amount of CMA memory currently in use by hardware devices.
- `CmaReleased`: cumulative amount of CMA memory that has been allocated and then released back to the system.
- `CmaFree`: free CMA memory available for allocation.

## 3. Changing the CMA Pool Size
Enter the U-Boot command line and check the current `bootargs` variable:

```text
printenv bootargs         # display the current bootargs environment variable
```

![Current bootargs](https://cdn.nlark.com/yuque/0/2026/png/58711201/1777083582717-3e3f2c73-6e4c-4c56-9c58-fdce84bdad6f.png)

Append the `cma` parameter. This example uses 64 MB:

```text
setenv bootargs "${bootargs} cma=64M"
```

Check that the parameter was added:

![Updated bootargs](https://cdn.nlark.com/yuque/0/2026/png/58711201/1777083673012-a6f472d2-02cb-4ed5-a9ab-527194396009.png)

Save the environment variable to flash:

```text
saveenv
```

Boot the system:

```text
boot
```

After the system starts, check the CMA information again:

```text
cat /proc/meminfo | grep Cma
```

![CMA information after reboot](https://cdn.nlark.com/yuque/0/2026/png/58711201/1777083743480-920fd431-8183-4f41-afa6-e8082304100d.png)

As shown in the screenshot, the configuration has taken effect and the system has reserved a 64 MB CMA pool.
