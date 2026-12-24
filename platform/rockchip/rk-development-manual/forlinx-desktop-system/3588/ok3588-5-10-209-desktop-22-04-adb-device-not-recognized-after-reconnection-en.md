# OK3588 5.10.209 Desktop 22.04 ADB Device Not Recognized After Reconnection

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/06/2026 | V1.0 | Initial release |


## Overview

On Ubuntu 22 systems, ADB is not recognized after unplugging and reconnecting the Type-C cable. Add a new udev rule to resolve the issue.

## 1. Cause

Ubuntu does not fully handle the ADB service: it configures ADB and starts `adbd` only at boot and ignores subsequent Type-C plug/unplug events.

## 2. Add the udev Rule

Create `/etc/udev/rules.d/99-udc.rules`:

```text
ACTION=="add", SUBSYSTEM=="typec", ENV{DEVTYPE}=="typec_partner", RUN+="/usr/local/bin/adb.sh"
```text
Create `/usr/local/bin/adb.sh`:

```text
#!/bin/bash
sleep 0.3
echo fc000000.usb > /sys/kernel/config/usb_gadget/rockchip/UDC
```text
Set execute permission:

```text
chmod 777 /usr/local/bin/adb.sh
```text
Reboot, or reload the rules with `udevadm control --reload-rules`.

## 3. Quick Workaround

Without creating the udev rule, you can run the following command directly to re-enable ADB recognition:

```text
echo fc000000.usb > /sys/kernel/config/usb_gadget/rockchip/UDC
```text
