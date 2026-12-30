# OKA40I Auto-Start on Boot Application Note (Linux 5.10)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 5.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/11/2023 | V1.0 | Initial Version |

## Overview

This document introduces auto-start on boot on the OKA40i-C development board; users can refer to it for operation.

## Boot Auto-Start

## 1. Boot Startup Overview

The first user process executed after the file system starts is `init`.

The `init` process parses `etc/inittab` and executes the child processes listed in it. Open the `inittab` file in the file system:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719472565705-5aa503bc-e314-48ff-8d8e-8972376a0764.png)

On line 29, the `sysinit` process runs first, followed by the `/etc/init.d/rcS` script.

Open `/etc/init.d/rcS` and add the IP modification command.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719472565856-0431417f-bb74-41df-b371-5c793e22dd1d.png)

After reboot, the IP has been changed.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719472566121-4a4ffefd-d10d-42a8-8ad3-3e245b42ec03.png)

## 2. Automatic Login at Boot

The file system currently provided in the user materials requires user login before operation on the board. Some customers want automatic login without manual input. We tested the following method to achieve automatic login.

Modification method: edit the configuration file `/etc/inittab` in the file system.

Modify line 32; after modification:

```text
ttyS0::respawn:/sbin/getty -n -l /bin/autologin.sh ttyS0 115200 vt100
```

Create `/bin/autologin.sh`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719472566356-3350a667-a829-429b-afbd-cc074de35e79.png)

Run `sync` to save, then reboot to achieve login without an account.
