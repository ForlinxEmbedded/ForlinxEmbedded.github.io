# OKT153-S Display Rotation (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT153-C platforms running Linux 5.10.198. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This chapter describes touch debugging on the t153-S.

## Display Rotation

When debugging your own display, you may want to rotate the display, for example from landscape to portrait. This can be done through the Weston service.

Taking the eMMC version as an example, check `/etc/xdg/weston/weston.ini` on the board and append the following at the end:

```text
[output]                                                                    
name=DPI-1                   
transform=rotate-90
```

This rotates the LCD display 90 degrees counterclockwise.

Here `DPI-1` is the LCD panel; check current display nodes with `ls /sys/class/drm/`.

```text
root@OKT153:/# ls /sys/class/drm/
card0  card0-DPI-1  card0-Writeback-1  version
```

You can see that `DPI-1` is the LCD panel. Confirm the name for the display actually used, fill it into `weston.ini`, select the desired angle (90, 180, or 270), and then restart the service and desktop, or reboot the board.

Of course, this is only an initial verification; the final change must be made in the source tree so that it takes effect directly after flashing.

The configuration file in the source tree is `buildroot/buildroot-202205/package/weston/resources/xdg/weston/weston.ini`.

Fill in the verified content above, then remove the compiled Weston service and rebuild.

```text
forlinx@forlinx:~/OK153-linux-sdk$ rm -r out/t153/okt153_emmc/buildroot/buildroot/build/weston-10.0.0/
forlinx@forlinx:~/OK153-linux-sdk$ ./build.sh
```

Note that this change only affects the file-system-level display, not the boot logo. If needed, replace the logo image with one in the corresponding orientation as described in the compilation manual.
