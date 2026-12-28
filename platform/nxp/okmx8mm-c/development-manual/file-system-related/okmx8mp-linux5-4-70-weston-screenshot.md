# OKMX8MP Linux 5.4.70 Taking Screenshots with Weston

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
| 06/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to take screenshots using Weston on the OKMX8MP Linux 5.4.70 system.

1. Modify `weston@.service`.

```plain
root@OK8MP:~# vi /lib/systemd/system/weston@.service
[…]
# Weston does not successfully change VT, nor does systemd place us on

# the VT it just activated for us. Switch manually:

ExecStartPre=/usr/bin/chvt 7
ExecStart=/usr/bin/weston --log=${XDG_RUNTIME_DIR}/weston.log $OPTARGS

IgnoreSIGPIPE=no

#[Install]
#Alias=multi-user.target.wants/weston.service
```

Change line 32:

```plain
ExecStart=/usr/bin/weston --debug --log=${XDG_RUNTIME_DIR}/weston.log $OPTARGS
```

2. Save the modification and reboot the development board.

```plain
root@OK8MP:~# sync
root@OK8MP:~# reboot
```

3. After reboot, navigate on the screen to the interface you want to capture and run the following command:

```plain
root@OK8MP:~# weston-screenshooter
```

The generated screenshot image will now appear in the current directory.

```plain
root@OK8MP:~# ls
wayland-screenshot-2021-07-13_21-53-01.png
```

```plain

```
