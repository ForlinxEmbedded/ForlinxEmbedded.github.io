# OK1028A-C Ubuntu 18.04 CAN Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx OK1028A-C platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 28/02/2023 | V1.0 | Initial Version |

## 1. CAN Test

The OK1028A-C base board provides two CAN interfaces. This test uses Ubuntu 18.04; Ubuntu 20.04 and Real-time Edge can also refer to it.

This test connects the can1 interface of OK1028A-C to channel 1 of a ZLG CAN analyzer (CANalyst-II USBCAN-2).

## **1.1 Configuring the CAN Interface**

Configure the OK1028A-C CAN interface:

```text

root@forlinx:~# ifconfig can0 down
root@forlinx:~# ip link set can0 up type can bitrate 500000 dbitrate 20000
root@forlinx:~# ifconfig can0 up
root@forlinx:~# ifconfig 
can0: flags=193<UP,RUNNING,NOARP>  mtu 72
unspec 00-00-00-00-00-00-00-00-00-00-00-00-00-00-00-00  txqueuelen
RX packets 0  bytes 0 (0.0 B)
RX errors 0  dropped 0  overruns 0  frame 0
TX packets 0  bytes 0 (0.0 B)
TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0
device interrupt 14

```

Configure the analyzer:

Select the CAN channel number -> Channel 1 (subject to actual connection)

Baud rate -> 500k bps

Leave all other settings at their defaults.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722044513942-adaa540d-2348-460f-b49d-7b54f41895f1.png)

## **1.2 Testing Transmission of a CAN Remote Frame**

The 1028 side acts as the transmitter:

```text

root@forlinx:~# cansend can0 123#R

```

CAN box:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722044555314-ba8fdcf8-50e2-4f02-a815-5a4dc6b88328.png)

When the CAN ID sent by the 1028 is `0x0123`, the CAN analyzer receives a remote frame in standard frame format.

## **1.3 Testing Transmission of a Remote Extended Frame**

The 1028 side acts as the transmitter:

```text

root@forlinx:~# cansend can0 00000123#

```

CAN box:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722044603839-dc228136-5b70-494b-9b51-094cb1f29cee.png)

As shown above, when the CAN ID of the 1028 is `00000123`, it is a remote extended frame.

## **1.4 Testing CAN Reception on the 1028**

The 1028 side acts as the receiver:

```text

root@forlinx:~# candump can0

```

Configure the CAN box:

Frame format -> Standard frame

Frame type -> Remote frame

Data -> 01 02 03 04 05 06

After configuration, click Send; you will see a remote request message with frame ID `002` on the 1028 `can0` interface.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722044669599-9d0b9d21-c16d-483b-b7bb-b69f4be16832.png)

### **1.4.1 Testing a Remote Extended Frame**

The 1028 side acts as the receiver:

```text

root@forlinx:~# candump can0

```

Configure the CAN box:

Frame format -> Extended frame

Frame type -> Remote frame

Data -> 01 02 03 04 05 06

After configuration, click Send; you will see a remote request message with frame ID `0000 0002` on the 1028 `can0` interface.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722044726474-327078a8-ccca-4594-ad6b-6e51cfe3ecf7.png)

### **1.4.2 Testing a Normal Extended Frame**

The 1028 side acts as the receiver:

```text

root@forlinx:~# candump can0

```

Configure the CAN box:

Frame format -> Extended frame

Frame type -> Data frame

Data -> 01 02 03 04 05 06

After configuration, click Send; you will see data with frame ID `0000 0002` on the 1028 `can0` interface, containing six bytes: `01 02 03 04 05 06`.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722044810394-a0c81ff9-b351-45c1-86fc-0e0a62891c09.png)

### **1.4.3 Testing a Normal Standard Frame**

The 1028 side acts as the receiver:

```text

root@forlinx:~# candump can0

```

Configure the CAN box:

Frame format -> Standard frame

Frame type -> Data frame

Data -> 01 02 03 04 05 06

After configuration, click Send; you will see data with frame ID `002` on the 1028 `can0` interface, containing six bytes: `01 02 03 04 05 06`.
