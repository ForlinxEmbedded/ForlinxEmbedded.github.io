# OKMX93xx Linux 6.1.36 USB/OTG

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

> **Note:** Please refer to [Kernel and Device Tree Modification](../kernel-device-tree/okmx9352-linux6-1-36-kernel-and-device-tree-modification.md) to confirm which device tree you are using.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/12/2024 | V1.0 | Initial Version |

## Overview

This document describes how to use the USB/OTG functionality on the OKMX93xx series development board.

## 1. OTG Modes

OKMX93xx series products support three OTG modes: `host`, `peripheral`, and `otg`, corresponding to host mode, device mode, and OTG mode:

- `host`: Host mode, in which the SoM acts as the USB host.
  - Use cases: USB flash drives, Wi-Fi modules, 4G modules, USB-to-serial adapters, mice, keyboards, etc.
- `peripheral`: Device mode, in which the SoM acts as the USB device.
  - Use cases: RNDIS virtual network adapter, virtual serial port, OTG flashing.
- `otg`: OTG mode automatically switches between host and peripheral mode based on the state of the USB ID pin.
  - Use cases: Both device mode for flashing and host mode for connecting USB flash drives via an adapter cable.

The factory default modes of the OKMX93xx series development boards are:

| SoM | Kernel Version | OTG1 | OTG2 |
| --- | --- | --- | --- |
| OKMX93xx-C | Linux 6.1.36 | otg | host |
| ... | ... | ... | ... |

The OTG mode can be specified in the device tree. Find the following location in the device tree to modify it:

```plain
&usbotg1 {
	dr_mode = "peripheral"; // Choose otg, host, or peripheral
  ......
	status = "okay";
};
```

## 2. USB Virtual Network Adapter (RNDIS)

### 2.1 Introduction to RNDIS

#### 2.1.1 What is RNDIS?

`RNDIS` stands for `Remote Network Driver Interface Specification`, a specification for running TCP/IP over USB devices. Simply put, it is a network interface disguised as USB.

#### 2.1.2 Why Use RNDIS?

If the hardware does not include an Ethernet interface but network access is needed, consider using an RNDIS virtual network adapter.

### 2.2 Configure the Kernel

In the kernel source directory, select the following options via the configuration menu:

```plain
$ make menuconfig

> Device Drivers > USB support > USB Gadget Support > USB Gadget precomposed configurations  --->
<M> Ethernet Gadget (with CDC Ethernet support)

> Device Drivers > USB support > USB Gadget Support
[*] RNDIS support
```

> **Note:** These options are already enabled by default in the OKMX9352 series SDK; no changes are needed.

### 2.3 Load the Module and Test

#### 2.3.1 Hardware Connection

Hardware: OKMX9352-C development board, Type-C data cable, Windows PC.

Connect the development board's USB1 interface to the PC with a Type-C data cable, and ensure DIP switch S1-8 is OFF so that USB is in device mode:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx93xx-linux6-1-36-usb-otg/1733981908506_eccca27b_fddd_4fc0_97a5_bf7281728b15.png)

#### 2.3.2 Software Setup

As mentioned above, the relevant driver is built as a module; just load it in the system:

```plain
root@ok-mx93:~# modprobe g_ether
[  671.433275] using random self ethernet address
[  671.437760] using random host ethernet address
[  671.445904] usb0: HOST MAC 66:1b:fe:7b:4f:df
[  671.450286] usb0: MAC 02:e4:f5:37:30:57
[  671.456504] using random self ethernet address
[  671.461031] using random host ethernet address
[  671.465578] g_ether gadget.0: Ethernet Gadget, version: Memorial Day 2008
[  671.472410] g_ether gadget.0: g_ether ready
root@ok-mx93:~# ifconfig usb0 up
```

Configure the network adapter in the same way as native Ethernet. Measured `iperf` throughput is approximately 150–180 Mbps.

## 3. USB Virtual Serial Port

### 3.1 Introduction to the USB Virtual Serial Port

#### 3.1.1 What is a USB Virtual Serial Port?

A Linux USB virtual serial port is a virtual COM port that enables serial data transfer over USB without a physical serial port. Based on USB-to-Serial technology, it maps a USB device to a virtual serial port, emulating a physical serial port.

#### 3.1.2 Why Use a USB Virtual Serial Port?

If the hardware does not include a serial port but serial communication is needed, consider using a USB virtual serial port.

### 3.2 Configure the Kernel

In the kernel source directory, select the following option via the configuration menu:

```plain
$ make menuconfig

> Device Drivers > USB support > USB Gadget Support > USB Gadget precomposed configurations  --->
<M>     Serial Gadget (with CDC ACM and CDC OBEX support)
```

> **Note:** This option is already enabled by default in the OKMX9352 series SDK; no changes are needed.

### 3.3 Load the Module and Test

#### 3.3.1 Hardware Connection

Hardware: OKMX9352-C development board, Type-C data cable, Windows PC.

Connect the development board's USB1 interface to the PC with a Type-C data cable, and ensure DIP switch S1-8 is OFF so that USB is in device mode:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx93xx-linux6-1-36-usb-otg/1733981908506_eccca27b_fddd_4fc0_97a5_bf7281728b15.png)

#### 3.3.2 Software Setup

As mentioned above, the relevant driver is built as a module; just load it in the system:

```plain
root@ok-mx93:~# modprobe g_serial
[   33.965190] g_serial gadget.0: Gadget Serial v2.4
[   33.970027] g_serial gadget.0: g_serial ready
```

You can see that the corresponding serial device is created under `/dev`:

```plain
root@ok-mx93:~# ls /dev/ttyGS0
/dev/ttyGS0
```

At this point, the corresponding COM port can be found on the PC:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx93xx-linux6-1-36-usb-otg/1733982338890_93476001_b616_4ce6_bae7_32d126a9eef5.png)

## 4. FAQ

### 4.1 The PC Does Not Recognize the RNDIS Network Adapter

#### 4.1.1 Symptom

The terminal shows that `usb0` has been created:

```plain
root@ok-mx93:~# ifconfig usb0
usb0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet6 fe80::e4:f5ff:fe37:3057  prefixlen 64  scopeid 0x20<link>
        ether 02:e4:f5:37:30:57  txqueuelen 1000  (Ethernet)
        RX packets 0  bytes 0 (0.0 B)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 0  bytes 0 (0.0 B)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0
```

However, on a Windows 10 PC, it is recognized as a serial device rather than a network interface.

#### 4.1.2 Solution

1. Extract the driver from the attachments.

2. Open Device Manager, find the corresponding device, right-click the USB Serial Device, and open Properties:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx93xx-linux6-1-36-usb-otg/1733981997181_0aebf44d_cce8_420c_aa93_4268b8ac4583.png)

3. Open the Driver tab and select "Update Driver".

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx93xx-linux6-1-36-usb-otg/1733982012631_13ab18ae_d875_465a_9466_ac59851c8e5b.png)

4. Select "Browse my computer for drivers".

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx93xx-linux6-1-36-usb-otg/1733982020209_b94eef86_e893_4334_af44_9a716ec03978.png)

5. Click "Browse" and select the extracted driver path:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx93xx-linux6-1-36-usb-otg/1733982029747_f7fbf64a_36ce_42a8_8c14_bacee2977c14.png)

6. The driver update will complete:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx93xx-linux6-1-36-usb-otg/1733982035639_b5b435bc_c47e_4c42_a3d5_6ba0eab88e5b.png)

7. Under "Network adapters" in Device Manager, you will see `RNDIS/Ethernet Gadget`. The driver is now installed successfully:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx93xx-linux6-1-36-usb-otg/1733982041994_58c2aa1d_7a27_47ae_ac25_3cebbfb6a71e.png)

## 5. Attachments

Attachment 1: RNDIS driver

[Ethernet_RNDIS_drivers_20220808.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2024/zip/43558080/1733983076377-98ae0f70-5082-4fb1-b1e5-3d0530941aa2.zip)
