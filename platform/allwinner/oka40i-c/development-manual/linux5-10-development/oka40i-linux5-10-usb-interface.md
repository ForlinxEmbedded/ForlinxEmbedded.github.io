# OKA40I USB Interface Application Note (Linux 5.10)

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
| 25/09/2024 | V1.0 | Initial Version |

## Overview

This document introduces USB interface functions on the OKA40i-C development board; users can refer to it for operation.

## Forcing USB Host to Full-Speed Mode

For USB Host, high-speed, full-speed, and low-speed are handled by two controllers: EHCI and OHCI. The former handles USB 2.0 high speed, while the latter handles USB 1.1 full speed and low speed. In principle, when a device is connected, the USB Host HCD hardware first performs a high-speed handshake with the device; if the handshake fails, OHCI is loaded to communicate with the device, otherwise EHCI is used by default.

If high speed is not desired, do not load the EHCI module. The kernel configurations are `USB_SUNXI_EHCI0` (EHCI hardware controller for USB0), `USB_SUNXI_EHCI1` (EHCI hardware controller for USB1), and `USB_EHCI_HCD` (the general EHCI host controller driver). In this way, regardless of whether the high-speed handshake succeeds, OHCI communicates with the device, keeping communication and debugging at full speed.

For the Linux 5.10 kernel, the graphical configuration method is as follows:

```text
Allwinner BSP  ---> 
    Device Drivers  ---> 
        USB Host Controller Drivers  --->
            <*> Allwinner USB Host Controller
                <*> Allwinner USB HCI
                    < > Allwinner USB EHCI0
                    < > Allwinner USB EHCI1
                    < > Allwinner USB EHCI2
```

Run `./build.sh menuconfig` in the `OKA40i-linux-sdk` directory to open the graphical configuration interface and check the relevant options in the screens below.

```text
Device Drivers ---> 
		[ * ] USB support ---> 
			<*> USB Gadget Support --->
				[ * ]  Ethernet Control Model (CDC ECM)
				[ * ]  RNDIS
```
