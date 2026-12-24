# OK3588 Forlinx Desktop 22.04 Remote Desktop Tool x11-apps

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## Overview

During daily debugging and development, SSH X11 forwarding lets you project the graphical interface of software running on a remote device onto a local PC over the network, so you can view program output without connecting a display.

## 1. Remote Development Board Configuration

Install the required tools:

```text
sudo apt update
sudo apt install xauth x11-apps
```text
Check `/etc/ssh/sshd_config` and ensure it contains:

```text
X11Forwarding yes
```text
Restart the SSH service to apply the change: `sudo systemctl restart ssh`.

## 2. Local PC Configuration and Verification

Log in to the development board over SSH and make sure the X server in the upper-right corner of MobaXterm is enabled.

For detailed instructions, see: [https://forlinx-book.yuque.com/rh74yu/ok3588/hp01ieqanvi4psmi#26dj5](https://forlinx-book.yuque.com/rh74yu/ok3588/hp01ieqanvi4psmi#26dj5)

After logging in, run a GUI application directly:

![GUI application displayed over SSH X11 forwarding](https://cdn.nlark.com/yuque/0/2026/png/27963280/1774679774066-4afed1b1-e838-4860-90d5-3fdf9a89d0a5.png)

> **Note 1:** If you see `unable to connect to forwarded X server` as shown below, the X server is not running; enable it in the upper-right corner of MobaXterm.

![Unable to connect to forwarded X server](https://cdn.nlark.com/yuque/0/2026/png/27963280/1774680498115-76123c86-8c01-4afe-a78d-b735f70baea6.png)

> **Note 2:** If display fails on Ubuntu 20, disable display output during the U-Boot stage as described at [https://forlinx-book.yuque.com/rh74yu/ok3588/cosv6ktm99sx6zum#fQ2uw](https://forlinx-book.yuque.com/rh74yu/ok3588/cosv6ktm99sx6zum#fQ2uw).
