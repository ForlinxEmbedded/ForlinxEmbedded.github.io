# OK527 Fast Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK527-C platforms running Linux 5.15. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

Date: 15/10/2024

## OK527 Fast Boot Method

### Introduction

OK527 fast boot generally involves modifying U-Boot environment variables, the kernel, and other parts to reduce boot time and achieve fast startup.

### Modification Method

**(1) U-Boot Fast Boot Optimization**

Modify the U-Boot environment variable and change `bootdelay` to 0 seconds to eliminate the U-Boot menu wait time. Open `device/config/chips/t527/configs/okt527/longan/env.cfg`. (For SDK 1.3 Linux, modify `device/config/chips/t527/configs/okt527/buildroot/env.cfg`.)

Find `bootdelay=1` and change it to `bootdelay=0`.

```text
#uboot system env config
bootdelay=0					//default delay is 1 s, change to 0
```

Disable boot0 debug message output by modifying the following file:

device/config/chips/t527/configs/okt527/sys_config.fex

Change `debug_mode` to `0`.

```text
[product]
version = "527"
machine = "okt527"

[platform]
eraseflag   = 0
debug_mode  = 0			// default is 1; change to 0
```

**(2) Kernel Fast Boot Optimization**

Reduce kernel log collection by opening the following file:

kernel/linux-5.15/drivers/char/random.c

Change `CRNG_READY` on the last line of the code below to `CRNG_EMPTY`.

```text
static enum {
        CRNG_EMPTY = 0, /* Little to no entropy collected */
        CRNG_EARLY = 1, /* At least POOL_EARLY_BITS collected */
        CRNG_READY = 2  /* Fully initialized with POOL_READY_BITS collected */
} crng_init __read_mostly = CRNG_EMPTY;
#define crng_ready() (likely(crng_init >= CRNG_EMPTY))	//the default is CRNG_READY; change it to CRNG_EMPTY
```

Modify the serial console log level by opening `device/config/chips/t527/configs/okt527/longan/env.cfg`. (For SDK 1.3 Linux, modify `device/config/chips/t527/configs/okt527/buildroot/env.cfg`.)

Change `loglevel` to `0`.

```text
init=/init
loglevel=0			//the default is 8; change it to 0
selinux=0
```

**(3) File System Startup Optimization**

Trim unnecessary boot auto-start services to reduce boot time.

Delete the `/etc/preinit` service (not needed for SDK 1.3).

Open `buildroot/buildroot-202205/package/allwinner/post_build.sh` and comment out the following 7 lines.

```text
add_preinit_to_inittab(){
        if [ -e ${TARGET_DIR}/etc/inittab ]; then
                #insert preinit
##               grep "::sysinit:/etc/preinit" ${TARGET_DIR}/etc/inittab >/dev/null
##                if [ $? -eq 0 ]; then
##                        echo "preinit is already in inittab!"
##                else
##                        echo "preinit is not in inittab, add it!"
##                        sed -i '/Startup the system/a ::sysinit:/etc/preinit' ${TARGET_DIR}/etc/inittab
##                fi		*/
                #commented ttyS0, insert /bin/sh
```

You can also delete other services, such as the Bluetooth service: delete `platform/forlinx/overlay_rootfs/etc/init.d/S40nxp` (for SDK 1.3, `buildroot/buildroot-202205/board/forlinx/okt527/fs-overlay/etc/init.d/S50nxp`) or rename it to `40nxp` (removing the leading `S`) so the service does not start.

### Test Method

After completing the modifications, save and exit, perform a full build, package the image, and flash it to the board. With the above changes, boot time is approximately 7–8 seconds.
