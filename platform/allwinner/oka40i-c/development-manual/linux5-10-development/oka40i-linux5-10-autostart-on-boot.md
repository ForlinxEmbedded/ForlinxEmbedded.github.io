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

### 1. Boot Startup Overview

The first user process executed after the file system starts is `init`.

The `init` process parses `etc/inittab` and executes the child processes listed in it. Open the `inittab` file in the file system:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-autostart-on-boot/1719472565705_5aa503bc_e314_48ff_8d8e_8972376a0764.png)

On line 29, the `sysinit` process runs first, followed by the `/etc/init.d/rcS` script.

Open `/etc/init.d/rcS` and add the IP modification command.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-autostart-on-boot/1719472565856_0431417f_bb74_41df_b371_5c793e22dd1d.png)

After reboot, the IP has been changed.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-autostart-on-boot/1719472566121_4a4ffefd_d10d_42a8_8ad3_3e245b42ec03.png)

### 2. Automatic Login at Boot

The file system currently provided in the user materials requires user login before operation on the board. Some customers want automatic login without manual input. We tested the following method to achieve automatic login.

Modification method: edit the configuration file `/etc/inittab` in the file system.

Modify line 32; after modification:

```text
ttyS0::respawn:/sbin/getty -n -l /bin/autologin.sh ttyS0 115200 vt100
```

Create `/bin/autologin.sh`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-autostart-on-boot/1719472566356_3350a667_a829_429b_afbd_cc074de35e79.png)

Run `sync` to save, then reboot to achieve login without an account.
