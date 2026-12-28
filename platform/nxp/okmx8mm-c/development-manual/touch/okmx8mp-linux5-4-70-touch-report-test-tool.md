# OKMX8MP Linux 5.4.70 Touch Report Test Tool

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
| 14/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to test touch reporting on the OKMX8MP Linux 5.4.70 system.

**Note:**

+ **The touch node name for the LVDS panel on the development board is `Goodix Capacitive TouchScreen`.**
+ **The touch node name for the MIPI panel on the development board is `generic ft5x06 (79)`.**
+ **For a touch chip ported by the user, select the corresponding name.**

When touch input is inaccurate or unresponsive, use the built-in `evtest` tool to inspect the reported coordinates and determine the cause of the touch issue:

```plain
root@OK8MP:~# evtest
No device specified, trying to scan all of /dev/input/event*
Available devices:
/dev/input/event0:      30370000.snvs:snvs-powerkey
/dev/input/event1:      keys
/dev/input/event2:      generic ft5x06 (79)
Select the device event number [0-2]: 2
Input driver version is 1.0.1
Input device ID: bus 0x18 vendor 0x0 product 0x0 version 0x0
Input device name: "generic ft5x06 (79)"
Supported events:
  Event type 0 (EV_SYN)
  Event type 1 (EV_KEY)
    Event code 330 (BTN_TOUCH)
  Event type 3 (EV_ABS)
    Event code 0 (ABS_X)
      Value      0
      Min        0
      Max     1023
    Event code 1 (ABS_Y)
      Value      0
      Min        0
      Max      599
    Event code 47 (ABS_MT_SLOT)
      Value      0
      Min        0
      Max        4
Event code 53 (ABS_MT_POSITION_X)
      Value      0
      Min        0
      Max     1023
    Event code 54 (ABS_MT_POSITION_Y)
      Value      0
      Min        0
      Max      599
    Event code 57 (ABS_MT_TRACKING_ID)
      Value      0
      Min        0
      Max    65535
Properties:
  Property type 1 (INPUT_PROP_DIRECT)
Testing ... (interrupt to exit)
```

+ The following is a complete set of reported touch information:

```plain
Event: time 1657158199.464546, type 3 (EV_ABS), code 57 (ABS_MT_TRACKING_ID), value 15
Event: time 1657158199.464546, type 3 (EV_ABS), code 53 (ABS_MT_POSITION_X), value 510
Event: time 1657158199.464546, type 3 (EV_ABS), code 54 (ABS_MT_POSITION_Y), value 299
Event: time 1657158199.464546, type 1 (EV_KEY), code 330 (BTN_TOUCH), value 1
Event: time 1657158199.464546, type 3 (EV_ABS), code 0 (ABS_X), value 510
Event: time 1657158199.464546, type 3 (EV_ABS), code 1 (ABS_Y), value 299
Event: time 1657158199.464546, -------------- SYN_REPORT ------------
Event: time 1657158199.496828, type 3 (EV_ABS), code 57 (ABS_MT_TRACKING_ID), value -1
Event: time 1657158199.496828, type 1 (EV_KEY), code 330 (BTN_TOUCH), value 0
Event: time 1657158199.496828, -------------- SYN_REPORT ------------
```

+ The following is the reported information after tapping and sliding:

```plain
Event: time 1657158361.500053, type 3 (EV_ABS), code 57 (ABS_MT_TRACKING_ID), value 17
Event: time 1657158361.500053, type 3 (EV_ABS), code 53 (ABS_MT_POSITION_X), value 493
Event: time 1657158361.500053, type 3 (EV_ABS), code 54 (ABS_MT_POSITION_Y), value 430
Event: time 1657158361.500053, type 1 (EV_KEY), code 330 (BTN_TOUCH), value 1
Event: time 1657158361.816936, type 3 (EV_ABS), code 0 (ABS_X), value 534
Event: time 1657158361.816936, type 3 (EV_ABS), code 1 (ABS_Y), value 428
Event: time 1657158361.816936, -------------- SYN_REPORT ------------
Event: time 1657158361.835746, type 3 (EV_ABS), code 53 (ABS_MT_POSITION_X), value 541
Event: time 1657158361.835746, type 3 (EV_ABS), code 54 (ABS_MT_POSITION_Y), value 429
Event: time 1657158361.835746, type 3 (EV_ABS), code 0 (ABS_X), value 541
Event: time 1657158361.835746, type 3 (EV_ABS), code 1 (ABS_Y), value 429
Event: time 1657158361.835746, -------------- SYN_REPORT ------------
Event: time 1657158361.852112, type 3 (EV_ABS), code 53 (ABS_MT_POSITION_X), value 543
Event: time 1657158361.852112, type 3 (EV_ABS), code 0 (ABS_X), value 543
Event: time 1657158361.852112, -------------- SYN_REPORT ------------
Event: time 1657158361.905899, type 3 (EV_ABS), code 57 (ABS_MT_TRACKING_ID), value -1
Event: time 1657158361.905899, type 1 (EV_KEY), code 330 (BTN_TOUCH), value 0
Event: time 1657158361.905899, -------------- SYN_REPORT ------------
```

During the sliding process, the following can be observed:

```plain
Event: time 1657158361.835746, -------------- SYN_REPORT ------------
[…]
Event: time 1657158361.852112, -------------- SYN_REPORT ------------
```
