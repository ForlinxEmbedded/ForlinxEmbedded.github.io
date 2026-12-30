# OK1028A-C Ubuntu 18.04 Modifying Touch X/Y Axis with udev Rules

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx **OK1028A-C Ubuntu 18.04** platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2026 | V1.0 | Initial Version |

## 1. Principle

**The mapping from touch coordinates to screen coordinates is described by an affine transformation matrix, which is passed to libinput as a udev device property; libinput reads and uniformly applies it when the device is initialized**

:::info
**Touchscreen hardware
**** │ Raw coordinates
**** ▼
****Kernel input subsystem -> /dev/input/eventX
**** │
**** ▼
****udev rule: set LIBINPUT_CALIBRATION_MATRIX as a device property
**** │
**** ▼
****libinput reads the property
**** │ Affine transform: new X = aX + bY + c, new Y = dX + eY + f
**** ▼
****Weston (receives transformed coordinates)
**** │
**** ▼
****matrix and other applications consume the events; the screen responds**

:::

## 2. Modifying the Formula

The first six numbers in the XY-axis modification formula are a, b, c, d, e, f:

new X = a·X + b·Y + c

new Y = d·X + e·Y + f

Written as a homogeneous matrix:

[ new X ] [ a b c ] [ X ]

[ new Y ] = [ d e f ] · [ Y ]

[ 1 ] [ 0 0 1 ] [ 1 ]

3×3 matrix, so the actual write format is: `a b c d e f 0 0 1`

For example:

Normal: `1 0 0 0 1 0 0 0 1`

Horizontal mirror: `-1 0 1 0 1 0 0 0 1`

Vertical mirror: `1 0 0 0 -1 1 0 0 1`

180° rotation: `-1 0 1 0 -1 1 0 0 1`

Swap X/Y: `0 1 0 1 0 0 0 0 1`

## 3. Modification Procedure

## 3.1 Creating the udev Rule File

Run the following command on the development board

```text

vi /etc/udev/rules.d/99-touch-swap-xy.rules

```

Create the udev rule file and write the following content:

```text

ACTION=="add|change", SUBSYSTEM=="input", ENV{ID_INPUT_TOUCHSCREEN}=="1", ENV{LIBINPUT_CALIBRATION_MATRIX}="0 1 0 1 0 0 0 0 1"

```

## 3.2 Reloading and Triggering udev

Run the following two commands so the system recognizes the newly created rule

Reload the udev rule files

```text

udevadm control --reload-rules

```

Trigger a `change` event for existing input devices so the new rule is applied

```text

udevadm trigger --action=change --subsystem-match=input

```

## 3.3 Verifying That the Rule Took Effect

Run the command

Query the device properties of `/dev/input/event1` and filter for calibration matrix fields

```text

udevadm info --query=property --name=/dev/input/event1 | grep -i calib

```

Check whether they match the rule you added

## 3.4 Restarting the Graphics Stack

Restart the Weston compositor so it re-reads the input device properties

Restart the matrix application so the touch configuration takes effect in the application

```text

systemctl restart weston
systemctl restart matrix

```

## 3.5 Rebooting to Verify Touch Input

## 4. Rollback Procedure

Delete the custom udev rule file

```text

rm /etc/udev/rules.d/99-touch-swap-xy.rules

```

Reload the udev rules

```text

udevadm control --reload-rules

```

Trigger a `change` event again for existing input devices

```text

udevadm trigger --action=change --subsystem-match=input

```

It is recommended to also restart the graphics services so the rollback configuration takes effect

```text

systemctl restart weston
systemctl restart matrix

```
