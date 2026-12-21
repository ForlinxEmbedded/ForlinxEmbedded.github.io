# OK3568 5.10.160 Buildroot Changing the Hostname

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Overview
Two methods are available for changing the hostname:

1. Change it directly on the board.
2. Modify the hostname-related files on the host VM, then rebuild and flash the image.

## 2. Method 1: Change the Hostname on the Board
The following steps use `abc` as the new hostname.

1. Run `vi /etc/hostname` and replace the old hostname with the new one.

   ![Edit /etc/hostname](https://cdn.nlark.com/yuque/0/2025/png/58711201/1756341943975-6b68e50f-8dcf-4c57-bea1-55c69883bc75.png)

2. Run `vi /etc/hosts` and replace the old hostname with the new one.

   > If the hostname is `root`, this step is not required.

   ![Edit /etc/hosts](https://cdn.nlark.com/yuque/0/2025/png/58711201/1756341952872-8ee4a561-6c99-4c5d-83eb-086d57986876.png)

3. Run `sync` to save the changes, then run `reboot`. The hostname will be updated after the reboot.

   ![New hostname](https://cdn.nlark.com/yuque/0/2025/png/58711201/1756341968272-786faf5f-929a-4ec2-920c-a4b9f84077d2.png)

## 3. Method 2: Change the Hostname in the Source Code
1. Modify `device/rockchip/common/post-hooks/01-hostname.sh`.

   ![01-hostname.sh](https://cdn.nlark.com/yuque/0/2025/png/58711201/1756342021732-54f3ff90-8374-4090-a675-4b20d8aa280e.png)
   ![Modified script](https://cdn.nlark.com/yuque/0/2025/png/58711201/1756342029785-24c5604e-6732-4682-a0fd-1a2cf1ebccb0.png)

2. Modify `buildroot/output/OK3568/target/etc/hostname`.

   ![Modified hostname file](https://cdn.nlark.com/yuque/0/2025/png/58711201/1756342037335-106f9bfd-99dd-40a3-aff8-2c715272d571.png)

3. Run `./build.sh buildroot`, flash the image to the board, and verify that the hostname has changed.

   ![Verification result](https://cdn.nlark.com/yuque/0/2025/png/58711201/1756342043861-f8949cbf-a7d6-47f2-a5ee-bf405c84f1d0.png)
