# OK3576 6.1.84 Forlinx Desktop 24.04 PC Does Not Recognize the Board as an ADB Device

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/06/2026 | V1.0 | Initial release |


## Overview

This method adds ADB functionality based on the customer's Ubuntu file system.

## Requirements

The customer's board is not recognized by the PC as a USB device; running `adb devices` on Windows detects no device.

## Note

In the commands below, `23000000.usb` is the USB controller node for the OK3576 Type-C interface. You can find the USB controller node in `OK3576-linux-source/kernel/arch/arm64/boot/dts/rockchip/rk3576.dtsi`.

## 1. Troubleshooting

### 1.1 Confirm the Current Mode Is Device Mode

Check the USB controller mode:

```text
root@ubuntu:~# cat /sys/kernel/debug/usb/23000000.usb/mode
device
root@ubuntu:~# cat /sys/class/typec/port0/data_role
host [device]   # The value inside [] is the current state
```text
If the output matches the above, continue to the next step. If it shows `host`, modify the device tree or force the Type-C USB controller into device mode:

```text
echo device > /sys/kernel/debug/usb/23000000.usb/mode
```text
### 1.2 Check Whether the adbd Service Is Running

OK3576 Ubuntu 24.04 does not support ADB debugging by default. Follow [this guide](https://forlinx-book.yuque.com/rh74yu/rkword/svppg4e2k3de0sm2) to add the `adbd` tool.

```text
root@ubuntu:~# ps -ef | grep adb
root         672       1  0 21:45 ?        00:00:00 /usr/bin/adbd
root        2776    2514  0 21:50 ttyFIQ0  00:00:00 grep --color=auto adb
```text
If `/usr/bin/adbd` is running, continue to the next step.

### 1.3 Check Whether the USB Gadget Is Created

```text
root@ubuntu:~# ls /sys/kernel/config/usb_gadget/
rockchip  # A return value means the USB gadget has been created; the name may differ, e.g. g1
root@ubuntu:~# ls /sys/kernel/config/usb_gadget/rockchip/   # Check for the UDC node
UDC           bDeviceProtocol  bMaxPacketSize0  bcdUSB   functions  idVendor   os_desc
bDeviceClass  bDeviceSubClass  bcdDevice        configs  idProduct  max_speed  strings
```text
### 1.4 Check Whether UDC Is Bound

Run `cat /sys/kernel/config/usb_gadget/rockchip/UDC` to check whether the USB controller is bound. If the output is empty, it is unbound; run `echo 23000000.usb > /sys/kernel/config/usb_gadget/rockchip/UDC`.

```text
root@ubuntu:~# cat /sys/kernel/config/usb_gadget/rockchip/UDC

root@ubuntu:~# echo 23000000.usb > /sys/kernel/config/usb_gadget/rockchip/UDC
```text
## 2. Verification on Windows

### 2.1 ADB Debugging on the PC

1. Install the ADB debugging tool on the PC.
2. Connect the PC and the development board's Type-C interface with a USB data cable, then open Command Prompt.
3. Power on the development board; the ADB device should be detected and ADB debugging should work.

PC result:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-pc-does-not-recognize-the-board-as-an-adb-device-en/1743493843115_b22aaf06_763e_4073_ac9c_cf3d170476a1.png)

Development board result:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-pc-does-not-recognize-the-board-as-an-adb-device-en/1743493948215_40e4dff0_e5e3_478b_ae14_0f1b46c18d75.png)

### 2.2 Check Device Manager on the PC

Open Device Manager and check whether an Android Device appears when the development board is connected.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-pc-does-not-recognize-the-board-as-an-adb-device-en/1782122601829_e9cc7803_2bd1_4347_afbc_2696c7029072.png)
