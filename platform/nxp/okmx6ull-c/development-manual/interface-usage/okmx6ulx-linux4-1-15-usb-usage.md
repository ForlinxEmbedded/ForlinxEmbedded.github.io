# OKMX6ULx Linux 4.1.15 USB Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial Version |
| 12/12/2024 | V2.0 | Added the RNDIS chapter and the USB virtual serial port chapter |

## Overview

This document describes how to use USB on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

This document involves pin multiplexing and requires device tree modification. Refer to [Kernel and Device Tree Modification](https://forlinx-book.yuque.com/okypkp/okmx6ull-s/mnpbcfqz3qd0aehm) to confirm the device tree in use.

## 1. OTG Mode

The OTG interface of the OKMX6ULx series supports three modes: `host`, `peripheral`, and `otg`, corresponding to host mode, peripheral mode, and OTG mode. The differences are as follows:

+ `host`: host mode, in which the SoM acts as the host device.
    - Use cases: USB flash drives, WiFi modules, 4G modules, USB-to-serial adapters, mice, keyboards, etc.
+ `peripheral`: peripheral mode, in which the SoM acts as the peripheral device.
    - Use cases: RNDIS virtual network adapter, virtual serial port, OTG flashing;
+ `otg`: OTG mode automatically switches between host and peripheral modes according to the state of the USB ID pin.
    - Use cases: flashing as a peripheral device and connecting a USB flash drive or other device through an adapter cable

The factory default modes of the OKMX6ULx series development boards are as follows:

| SoM | Kernel Version | OTG1 | OTG2 |
| --- | --- | --- | --- |
| OKMX6UL-C | Linux 4.1.15 | otg | host |
| OKMX6ULL-S | Linux 4.1.15 | otg | host |
| OKMX6ULL-C | Linux 4.1.15 | peripheral | host |

The OTG mode can be specified in the device tree. Find the following location in the device tree to modify it:

```text
&usbotg1 {
	dr_mode = "peripheral";
  ......
	status = "okay";
};
```

## 2. USB Virtual Network Adapter (RNDIS)

### 2.1 Introduction to RNDIS

#### 2.1.1 What Is RNDIS

`RNDIS` stands for `Remote Network Driver Interface Specification`. It is a specification for running TCP/IP over a USB device: it provides a network adapter interface at the application layer while using the USB protocol at the physical layer.

#### 2.1.2 Why Use RNDIS

If the hardware does not include an Ethernet interface but network access is needed, you can use an RNDIS virtual network adapter.

### 2.2 Kernel Configuration

In the kernel source directory, select the following options through the configuration menu:

```text
$ make menuconfig

> Device Drivers > USB support > USB Gadget Support
<M> Ethernet Gadget (with CDC Ethernet support)
[*] RNDIS support
```

> **Note:** These options are already selected by default in the OKMX6ULx kernel source; no changes are required.

### 2.3 Loading Modules and Testing

#### 2.3.1 Hardware Connection

Hardware: OKMX6ULL-S development board, MicroUSB cable, Windows PC

Connect the USB1 port of the development board to the PC with a MicroUSB cable.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-usb-usage/1733982604372_a242b710_eecd_48d2_8a3a_0eb897d7977a.png)

#### 2.3.2 Software Setup

As mentioned above, the relevant drivers are compiled as modules and only need to be loaded in the system. The procedure is as follows:

```text
root@fl-imx6ull:~# modprobe g_ether
using random self ethernet address
using random host ethernet address
usb0: HOST MAC 02:f5:b5:18:3e:59
usb0: MAC 82:0d:7a:90:f1:ed
using random self ethernet address
using random host ethernet address
g_ether gadget: Ethernet Gadget, version: Memorial Day 2008
g_ether gadget: g_ether ready
root@fl-imx6ull:~# IPv6: ADDRCONF(NETDEV_UP): usb0: link is not ready
g_ether gadget: high-speed config #2: RNDIS
IPv6: ADDRCONF(NETDEV_CHANGE): usb0: link becomes ready
```

Configure the network adapter in the same way as a native Ethernet interface. Measured `iperf` throughput is 90–120 Mbps.

## 3. USB Virtual Serial Port

### 3.1 Introduction to the USB Virtual Serial Port

#### 3.1.1 What Is a USB Virtual Serial Port

A Linux USB virtual serial port is a virtual serial device that allows serial data transfer over a USB connection without a physical serial port. Based on USB-to-Serial technology, it maps a USB device to a virtual serial port, emulating a physical serial port. With a Linux USB virtual serial port, users can perform serial communication over USB to exchange data with external devices.

#### 3.1.2 Why Use a USB Virtual Serial Port

If the hardware does not provide a serial port but serial communication is needed, you can use a USB virtual serial port.

### 3.2 Kernel Configuration

In the kernel source directory, select the following options through the configuration menu:

```text
$ make menuconfig

> Device Drivers > USB support > USB Gadget Support
<M>     Serial Gadget (with CDC ACM and CDC OBEX support)
```

> **Note:** These options are already selected by default in the OKMX6ULx kernel source; no changes are required.

### 3.3 Loading Modules and Testing

#### 3.3.1 Hardware Connection

Hardware: OKMX6ULL-S development board, MicroUSB cable, Windows PC

Connect the USB1 port of the development board to the PC with a MicroUSB cable.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-usb-usage/1733982755089_3508a987_d500_4e3a_905c_a318c5319130.png)

#### 3.3.2 Software Setup

As mentioned above, the relevant drivers are compiled as modules and only need to be loaded in the system. The procedure is as follows:

```text
root@fl-imx6ull:~# modprobe g_serial
g_serial gadget: Gadget Serial v2.4
g_serial gadget: g_serial ready
root@fl-imx6ull:~# g_serial gadget: high-speed config #2: CDC ACM config
```

You can see the corresponding serial device generated under `/dev`.

```text
root@fl-imx6ull:~# ls /dev/ttyGS0
/dev/ttyGS0
```

At this point, the corresponding COM port can be found on the PC.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-usb-usage/1733982762104_c4b723fb_ff81_48a6_92f9_dd070f1b1786.png)

## 4. FAQ

### 4.1 PC Does Not Recognize the RNDIS Network Adapter

#### 4.1.1 Symptom

The terminal shows that `usb0` has been created.

```text
root@ok-mx93:~# ifconfig usb0
usb0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet6 fe80::e4:f5ff:fe37:3057  prefixlen 64  scopeid 0x20<link>
        ether 02:e4:f5:37:30:57  txqueuelen 1000  (Ethernet)
        RX packets 0  bytes 0 (0.0 B)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 0  bytes 0 (0.0 B)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0
```

However, on a Windows 10 PC, a serial device is detected instead of a network adapter.

#### 4.1.2 Solution

1. Extract the driver from the attachment.

2. Open Device Manager, find the corresponding device, right-click the USB Serial Device, and open Properties.

3. Open the Driver tab and select "Update Driver".

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-usb-usage/1733982012631_13ab18ae_d875_465a_9466_ac59851c8e5b.png)

4. Select "Browse my computer for drivers".

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-usb-usage/1733982020209_b94eef86_e893_4334_af44_9a716ec03978.png)

5. Click "Browse" and select the extracted driver path.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-usb-usage/1733982029747_f7fbf64a_36ce_42a8_8c14_bacee2977c14.png)

6. The driver is then updated successfully.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-usb-usage/1733982035639_b5b435bc_c47e_4c42_a3d5_6ba0eab88e5b.png)

### Attachments

Attachment 1: RNDIS driver

[Ethernet_RNDIS_drivers_20220808.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2024/zip/43558080/1733983115987-c30b563e-9783-4ca3-bdf8-5d4d6ebd47cd.zip)
