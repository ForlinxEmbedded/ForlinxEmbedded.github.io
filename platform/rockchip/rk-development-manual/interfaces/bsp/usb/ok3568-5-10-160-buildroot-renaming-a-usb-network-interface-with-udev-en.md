# OK3568 5.10.160 Buildroot Renaming a USB Network Interface with udev

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/01/2025 | V1.0 | Initial release |

## Overview

Applicable to modifying network interface names; provides an idea for fixing device naming.

1. Introduction
Method 1 performs renaming by querying registered eth* keys. If hardware is missing or the initialization order changes, an interface that should have been registered as eth2 may be registered under another name, causing Method 1 to fail; therefore Method 2 is provided.

# 2. Modification Method
## 2.1 Verified on 4.19.206: Method of Matching Keys Queried from the Kernel.
```plain
[root@ok3568:/sys/class/net]# ls												// Find the network interface to rename under /sys/class/net/
can0  can1  eth0  eth1  eth2  lo  mlan0  p2p0  uap0
[root@ok3568:/sys/class/net]# udevadm info --attribute-walk --path=$(udevadm inf
o --query=path --path=/sys/class/net/eth2)							// Check network interface information

Udevadm info starts with the device specified by the devpath and then
walks up the chain of parent devices. It prints for every device
found, all possible attributes in the udev rules key format.
A rule to match, can be composed by the attributes of the device
and the attributes from one single parent device.

  looking at device '/devices/platform/fd880000.usb/usb2/2-1/2-1:1.0/net/eth2':
    KERNEL=="eth2"										// The bold part is useful below
    SUBSYSTEM=="net"
    DRIVER==""
    ATTR{carrier_changes}=="0"
    ATTR{dev_id}=="0x0"
    ATTR{carrier_down_count}=="0"
    ATTR{proto_down}=="0"
    ATTR{address}=="56:fe:b1:61:b5:81"
    ATTR{operstate}=="down"
    ATTR{link_mode}=="0"
    ATTR{mtu}=="1500"
    ATTR{gro_flush_timeout}=="0"
    ATTR{carrier_up_count}=="0"
    ATTR{ifalias}==""
    ATTR{netdev_group}=="0"
    ATTR{ifindex}=="6"
    ATTR{broadcast}=="ff:ff:ff:ff:ff:ff"
    ATTR{type}=="1"
    ATTR{dev_port}=="0"
    ATTR{addr_assign_type}=="1"
    ATTR{addr_len}=="6"
    ATTR{tx_queue_len}=="1000"
    ATTR{iflink}=="6"
    ATTR{flags}=="0x1002"
```

Create the naming rule file

```plain
[root@ok3568:/sys/class/net]# vi /etc/udev/rules.d/99net-rename.rules
```

Add the following content; the matching key is the bold printout from above.

![Image](https://cdn.nlark.com/yuque/0/2024/png/46863139/1730422973414-b1150c84-8035-402f-9cb0-173363834924.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_30%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

Save and exit, then reboot the development board to verify whether the renaming succeeded.

![Image](https://cdn.nlark.com/yuque/0/2024/png/46863139/1730423060196-9ee57e99-b750-41da-b432-11255e366046.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_26%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

![Image](https://cdn.nlark.com/yuque/0/2024/png/46863139/1730423100048-d89b3ed4-1147-4ecf-a625-651394e6a2e8.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_14%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

## 2.2 Renaming a Network Interface by Matching the USB Adapter ID
Query the device ID:

```plain
root@OK3568-buildroot:/etc/udev/rules.d# lsusb
Bus 005 Device 001: ID 1d6b:0002
Bus 003 Device 001: ID 1d6b:0001
Bus 001 Device 001: ID 1d6b:0002
Bus 008 Device 001: ID 1d6b:0003
Bus 006 Device 001: ID 1d6b:0003
Bus 004 Device 001: ID 1d6b:0001
Bus 002 Device 001: ID 1d6b:0002
Bus 007 Device 001: ID 1d6b:0002
Bus 006 Device 002: ID 0bda:8153
```

Create the naming rule file:

```plain
root@OK3568-buildroot:~# vi /etc/udev/rules.d/91-usb-forlinx.rules		// Any filename can be used
```

The file content is as follows:

Just replace the ID with your own USB ID.

```plain
SUBSYSTEM=="net", ACTION=="add", ATTRS{idVendor}=="0bda", ATTRS{idProduct}=="8153", KERNEL=="eth*", NAME="usbeth1"
```

Reboot to verify:

![Image](https://cdn.nlark.com/yuque/0/2025/png/46863139/1736739130202-05ea5b62-7902-48c0-b2c3-1bd61960141b.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_33%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)
