# OKA40i USB Interface Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/03/2021 | V1.0 | Initial Version |
| 07/11/2023 | V1.1 | Added support for the CH340 USB-to-serial chip. |
| 26/04/2024 | V1.2 | Added common USB issues and solutions. |
| 25/09/2024 | V1.3 | Added the method for forcing USB Host to Full Speed. |

## Overview

This document introduces how to use the USB interface on the OKA40i-C development board; users can refer to it for operation.

## Changing OTG Mode

OTG has two modes: host mode and device mode, which can be switched between.

OTG defaults to device mode. When testing OTG-to-host, it switches to host mode, but the switch is only recognized when the OTG-to-host cable is hot-plugged, because it is interrupt-triggered and requires detecting a falling edge. If the cable is plugged in before power-on, the falling edge is not detected, the interrupt is not triggered, and the mode does not change.

However, having to replug the device at every boot is inconvenient. To solve this, you can change the OTG mode with commands.

Switching OTG to device mode:

```text
# cat /sys/devices/soc.0/usbc0.2/usb_device
```

Switching OTG to host mode:

```text
# cat /sys/devices/soc.0/usbc0.2/usb_host
```

These two commands switch between the two OTG modes.

To avoid running the command after every boot, add it to the boot auto-run script, e.g. `/autorun.sh`, so it executes automatically at startup.

## Adapting the CH340 Chip

CH340 is a USB-to-UART chip mainly used for USB-to-TTL serial conversion, enabling communication between USB and TTL serial devices.

CH341 and CH340 are two serial chips that share the same driver, so the CH341 driver is compatible with the CH340 chip.

1. Check whether the source code includes the CH341 driver: `vi linux-3.10/drivers/usb/serial`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-usb-interface/1719456887880_e02d277c_a985_47d8_98ca_54e7f3691583.png)

2. Use `vi linux-3.10/drivers/usb/serial/Makefile` to check the name corresponding to `ch340.o`: `USB_SERIAL_CH341`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-usb-interface/1719456888181_b9598539_2913_4d4a_8709_d076ad00492b.png)

3. Use `vi linux-3.10/drivers/usb/serial/Kconfig` to find the graphical display name corresponding to `USB_SERIAL_CH341`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-usb-interface/1719456888390_efa0bff9_c9c6_4a86_b817_07f22ddb5e19.png)

4. Run `make menuconfig` in `lichee/linux-3.10` and configure as shown in the figure.

Device Drivers --->

USB support --->

USB Serial Converter support --->

[ * ]USB Winchiphead CH341 Single Port Serial Driver

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-usb-interface/1719456888657_da0975e6_b78b_41ae_8dcb_bf93bfaacd05.png)

5. Compile and package the image.

2. Connect a CH341 (CH340) chip; a `ttyUSB0` node is generated under `/dev`. Test according to the UART test method in the User Manual.

## Possible Issues

1. Fixing USB mouse disconnection/reconnection every 60 seconds

For abnormal devices, register the device in the quirks device list.

Taking this device as an example, a PixArt mouse: register its VID and PID in the special mouse list, add the `HID_QUIRK_ALWAYS_POLL` attribute, and handle this attribute specially to resolve the issue.

The steps are as follows:

(1) Add the vendor ID and device ID in `linux-3.10/drivers/hid/hid-ids.h`.

```text
#define USB_VENDOR_ID_DELL 0x413c
#define USB_DEVICE_ID_DELL_PIXART_USB_OPTICAL_MOUSE 0x301a
```

(2) Add the device to the list in `linux-3.10/drivers/hid/usbhid/hid-quirks.c`.

```text
{ USB_VENDOR_ID_DELL, USB_DEVICE_ID_DELL_PIXART_USB_OPTICAL_MOUSE, HID_QUIRK_ALWAYS_POLL },
```

2. Fixing repeated disconnection/reconnection of some external 4G USB modules

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-usb-interface/1719456888929_ca77cf7a_cb41_406d_8005_49bb786e86c5.png)

With wakeup enabled, the module disconnects and reconnects.

Create a new udev rule file under `/etc/udev/rules.d/`, e.g. `1.rules`, and add the following content:

```text
ACTION=="add",SUBSYSTEM=="usb",ATTR{idVendor}=="YOUR_VENDOR_ID",ATTR{idProduct}=="YOUR_PRODUCT_ID", TEST=="power/wakeup", ATTR{power/wakeup}="disabled"
```

Replace the VID and PID with those of your device.

## Forcing USB HOST to Full-Speed Mode

For USB Host, high-speed, full-speed, and low-speed are handled by two controllers: EHCI and OHCI. The former handles USB 2.0 high speed, while the latter handles USB 1.1 full speed and low speed. In principle, when a device is connected, the USB Host HCD hardware first performs a high-speed handshake with the device; if the handshake fails, OHCI is loaded to communicate with the device, otherwise EHCI is used by default.

If high speed is not desired, do not load the EHCI module. The kernel configurations are `USB_SUNXI_EHCI0` (EHCI hardware controller for USB0), `USB_SUNXI_EHCI1` (EHCI hardware controller for USB1), and `USB_EHCI_HCD` (the general EHCI host controller driver). In this way, regardless of whether the high-speed handshake succeeds, OHCI communicates with the device, keeping communication and debugging at full speed.

The graphical configuration in Linux 3.10 is as follows:

```text
Device Drivers  --->
    [ * ] USB support  --->
        <*> SoftWinner USB Host Controller support
            <*> SoftWinner USB HCI support
                < >  SoftWinner SUNXI USB EHCI0
                < >  SoftWinner SUNXI USB EHCI1
                < >  SoftWinner SUNXI USB EHCI2
```
