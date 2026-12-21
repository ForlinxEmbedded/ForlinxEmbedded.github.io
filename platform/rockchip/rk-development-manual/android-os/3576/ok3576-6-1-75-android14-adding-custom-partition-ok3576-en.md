# OK3576 6.1.75 Android 14 Adding a Custom Partition

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/12/2025 | V1.0 | Initial release |

## Overview

This guide describes how to add a custom partition on OK3576 Android 14 for storing data that is not erased after flashing.

## Adding a Configuration Option

Add a configuration option in `device/rockchip/rk3576/ok3576_c/BoardConfig.mk`. Here, adding a 125 MB `test` partition is used as an example; the name can be customized.

```shell
BOARD_WITH_SPECIAL_PARTITIONS := test:125M
```

![Configuration option](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-adding-custom-partition-ok3576-en/1765193467968_9df2df57_06a3_4cf5_ad40_a4396fb59b38.png)

## Rebuilding the Image

```shell
forlinx@ubuntu:~/work/OK3576-android-source$ source build/envsetup.sh
forlinx@ubuntu:~/work/OK3576-android-source$ lunch ok3576_c-userdebug
forlinx@ubuntu:~/work/OK3576-android-source$ ./build.sh -KAuop
```

## Formatting the Partition

After flashing, run the following commands in the system to format and mount the partition. Formatting only needs to be performed once; subsequent operations only need mounting, so that the partition data is not lost.

```shell
mkfs.ext4 /dev/block/by-name/test
mkdir /mnt/test
mount /dev/block/by-name/test /mnt/test
```
