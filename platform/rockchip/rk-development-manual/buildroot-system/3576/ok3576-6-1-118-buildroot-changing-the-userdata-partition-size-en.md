# OK3576 6.1.118 Buildroot Changing the userdata Partition Size

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/11/2026 | V1.0 | Initial release |

## Overview
In practical use, a local or network upgrade requires the firmware to be placed under the `userdata` path. The 6.1.118 system allocates about 2 GB to the `userdata` partition by default, and only about 1.7 GB is actually available. Because a firmware image is usually larger than the free space, the firmware cannot be stored and the local or network upgrade cannot be performed. Therefore, the `userdata` partition must be enlarged.

## Partition Table
```text
forlinx@OK3576:~/3576-6.1.118/OK3576-linux-source/device/rockchip/rk3576$ cat parameter.txt
FIRMWARE_VER: 1.0
MACHINE_MODEL: RK3576
MACHINE_ID: 007
MANUFACTURER: RK3576
MAGIC: 0x5041524B
ATAG: 0x00200800
MACHINE: 0xffffffff
CHECK_MASK: 0x80
PWR_HLD: 0,0,A,0,1
TYPE: GPT
GROW_ALIGN: 0
CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(env),0x00002000@0x00008000(misc),0x00020000@0x0000a000(boot),0x00080000@0x0002a000(recovery),0x00010000@0x000aa000(logo),0x00400000@0x000ba000(userdata),-@0x004ba000(rootfs:grow)
uuid:rootfs=614e0000-0000-4b53-8000-1d28000054a9
uuid:boot=7A3F0000-0000-446A-8000-702F00006273
```

Notes:

1. The format is: partition size + @ + start address.
2. When changing a partition size, you must also change the start address of the following partition, and so on.
3. The start address of the following partition equals the start address of the previous partition plus its size.

The `rootfs` partition is the root partition; the value after `@` is the start address, and the value before `@` is the partition size. Note that the start address of `userdata` is the start address of the `oem` partition plus its size.

Each partition block is 512 bytes. For example, for `uboot`:

```text
0x00002000 * 512 bytes = 8192 * 512 bytes = 4,194,304 bytes
4,194,304 / 1024 = 4096 KB
4096 / 1024 = 4 MB
```

So the `uboot` size is 4 MB.

## Expanding the userdata Partition
Based on the partition start address and the calculation rules:

The current `userdata` entry is `0x00400000@0x000ba000(userdata)`:

```text
0x00400000 * 512 bytes = 4,194,304 * 512 bytes = 2,147,483,648 bytes
2,147,483,648 / 1024 / 1024 = 2048 MB
```

The current `userdata` partition size is 2 GB. To expand it to 3 GB, calculate the new size:

```text
3072 * 1024 * 1024 = 3,221,225,472 bytes
3,221,225,472 / 512 = 6,291,456 = 0x00600000
```

Therefore, change `0x00400000@0x000ba000(userdata)` in `parameter.txt` to `0x00600000@0x000ba000(userdata)`.

When changing `userdata`, also change `-@0x004ba000(rootfs:grow)` to `-@0x006ba000(rootfs:grow)`.

```text
forlinx@OK3576:~/3576-6.1.118/OK3576-linux-source/device/rockchip/rk3576$ cat parameter.txt
FIRMWARE_VER: 1.0
MACHINE_MODEL: RK3576
MACHINE_ID: 007
MANUFACTURER: RK3576
MAGIC: 0x5041524B
ATAG: 0x00200800
MACHINE: 0xffffffff
CHECK_MASK: 0x80
PWR_HLD: 0,0,A,0,1
TYPE: GPT
GROW_ALIGN: 0
CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(env),0x00002000@0x00008000(misc),0x00020000@0x0000a000(boot),0x00080000@0x0002a000(recovery),0x00010000@0x000aa000(logo),0x00600000@0x000ba000(userdata),-@0x006ba000(rootfs:grow)
uuid:rootfs=614e0000-0000-4b53-8000-1d28000054a9
uuid:boot=7A3F0000-0000-446A-8000-702F00006273
```

After the change, run a full build with `./build.sh`. After flashing `update.img`, the `userdata` partition size is reported as about 3 GB.

![userdata partition size after the change](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-118-buildroot-changing-the-userdata-partition-size-en/1791616223774_b7e420cc_3357_4d9c_9cbd_d489e59621ff.png)
