# T507 Linux eMMC Partition Issues

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Linux 4.9. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This document introduces how to use unused storage space on the OKT507-C development board; users can refer to it for operation.

## 1. Problem Overview

A customer previously purchased 2+8 GB core boards and developed products based on that batch, with some finished units already sold. Later they purchased 2+32 GB core boards. Because development was originally based on 2+8 GB, flashing the previously built image onto the new boards leaves a large amount of space unused. The customer wants to use that space for their application.

![](https://cdn.nlark.com/yuque/0/2024/png/45414972/1721265856831-241e495f-867a-423d-b9fe-9c2635b9e545.png)

## 2. Background

Product: T507

Hardware configuration: 2+32 GB

Software configuration: Linux 4.9 + Qt 5.12

## 3. Approach

A two-step approach:

1. Modify the partition configuration in the SDK and rebuild the image following the partition modification method in the application note.

2. Write a partition script that first checks for unpartitioned space and allocates all free space to the application.

## 4. Solution

Option 1: for products not yet sold

Modify the partition: allocate the unused 26.7 GB to the file system. The original partition is 2 GB and the unused space is 26.7 GB, totaling 28.7 GB ![](https://cdn.nlark.com/yuque/0/2024/png/45414972/1721285704936-fb060547-31ae-44e3-b875-5c1ed980b48d.png)

![](https://cdn.nlark.com/yuque/0/2024/png/45414972/1721271648510-25eeefe6-6dfc-4068-be26-66a7daa8584a.png)

![](https://cdn.nlark.com/yuque/0/2024/png/45414972/1721271660457-1aa16ede-2c15-485f-b3a5-343cb9df693f.png)

Because the sector count cannot be fractional, the trailing 0.8 MB was trimmed.

![](https://cdn.nlark.com/yuque/0/2024/png/45414972/1721286101179-556901a5-1397-4172-838c-b7e6bc8d69a3.png)

![](https://cdn.nlark.com/yuque/0/2024/png/45414972/1721286170346-6c805685-5635-4bfd-b08d-0ae9088f2ba5.png)

![](https://cdn.nlark.com/yuque/0/2024/png/45414972/1721286290610-d34f7e68-68b0-4921-8e3b-e6bc0528b2e2.png)

Symptom:

![](https://cdn.nlark.com/yuque/0/2024/png/45414972/1721271697199-71be85a2-98c4-4e6d-977f-4d5236a999aa.png)

The image built after modifying the partition size runs, but the debug serial console outputs an `EXT4-fs error` and the file system becomes read-only.

![](https://cdn.nlark.com/yuque/0/2024/png/45414972/1721271723590-c46bd6e2-fcf9-4902-a7ba-66e344686e06.png)

Known constraint: the sector count cannot be fractional, and the partition size should preferably be an integer multiple of 16 MB.

![](https://cdn.nlark.com/yuque/0/2024/png/45414972/1721287031188-00730997-d2e7-4172-a732-b4d20fcac119.png)

Finally, 28.5 GB of disk space was allocated to the file system.

How was this value determined?

The maximum allocatable space is 28.7 GB = 29388.8 MB, corresponding to 60188262.4 sectors, which is not an integer multiple of 16 MB.

The largest value below 29388 MB that is a multiple of 16 MB is 29376 MB = 28.6875 GB. `fdisk -l` reports 28.6 GB, but the file system is read-only. Partition tools may introduce non-integer sizes or non-standard configurations when resizing, which can cause the file system to enter protection mode.

Adjusting to 28.6 GB = 29286.4 MB does not satisfy the 16 MB multiple requirement.

- 28.5 GB = 29184 MB, sector count = 59768832

![](https://cdn.nlark.com/yuque/0/2024/png/45414972/1721288482635-963d941a-5f8a-4ce6-bdd2-433db858a18e.png)

Conclusion: the sector count cannot be fractional; the partition size should be an integer multiple of 16 MB, and the file system partition must be accurate to one decimal place in GB.

### Inspection and Resolution Steps

Option 2: for products already sold

![](https://cdn.nlark.com/yuque/0/2024/png/45414972/1721288937515-cc570e91-820e-4af5-bf2c-8bdc3f0c9d59.png)

```text
#!/bin/bash

# Define the partition and new mount point
PARTITION="/dev/mmcblk0p6"
NEW_MOUNT_POINT="/root/apps"

# Check whether the partition is already mounted
if mount | grep -q "$PARTITION"; then
echo "Partition $PARTITION is mounted."

# Get the current mount point
CURRENT_MOUNT_POINT=$(mount | grep "$PARTITION" | awk '{print $3}')
echo "Partition $PARTITION is currently mounted at $CURRENT_MOUNT_POINT."

# Unmount the current mount point
echo "Unmounting $CURRENT_MOUNT_POINT..."
umount "$CURRENT_MOUNT_POINT"
else
echo "Partition $PARTITION is not mounted."
fi

# Create a new mount point
if [ ! -d "$NEW_MOUNT_POINT" ]; then
echo "Creating new mount point: $NEW_MOUNT_POINT"
mkdir -p "$NEW_MOUNT_POINT"
fi

# Mount the partition at the new mount point
echo "Mounting partition $PARTITION at $NEW_MOUNT_POINT"
mount "$PARTITION" "$NEW_MOUNT_POINT"

echo "Partition $PARTITION has been mounted at $NEW_MOUNT_POINT."
```
