# OK3568 4.19.206 Buildroot Disabling Automatic Serial Login

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Serial Port Automatic Login Cancellation

Modify the/etc/inittab file to add the following command:

Startup system. 

::sysinit:/bin/mount -t proc proc /proc

::sysinit:/bin/mount -o remount,rw /

::sysinit:/bin/mkdir -p /dev/pts

::sysinit:/bin/mkdir -p /dev/shm

::sysinit:/bin/mount -a 2>/dev/null

::sysinit:/bin/hostname -F /etc/hostname

Now run any rc scripts.

<font style="color:#FF0000;">::respawn:-/bin/login</font>

<font style="color:#FF0000;">#::respawn:-/bin/sh</font>

::sysinit:/etc/init.d/rcS

Comment out: respawn:-/bin/sh and add: respawn:-/bin/login.
