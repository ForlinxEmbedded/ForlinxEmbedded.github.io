# OK3506 6.1.99 Buildroot Enabling the ACM Virtual Serial Port on the OTG Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/02/2026 | V1.0 | Initial release |

## Method

1. Before the modification, verify that no corresponding ACM node exists.

![No ACM node before modification](https://cdn.nlark.com/yuque/0/2026/png/60079601/1770877100428-8a021385-1ad4-456a-8184-9b8bbae9f8ac.png)

![USB gadget configuration before modification](https://cdn.nlark.com/yuque/0/2026/png/60079601/1770877105460-60a7d0d4-5fec-4ef5-bacc-7f37f10fb524.png)

2. Open the OK3506 kernel configuration interface, enable the configuration shown below, save it, compile the kernel, and flash the image.

![Kernel configuration for USB ACM](https://cdn.nlark.com/yuque/0/2026/png/60079601/1770877195931-dde38807-c392-402b-8389-7341180a14b6.png)

3. Run the following on the development board:

```text
echo usb_acm_en > /tmp/.usb_config
```

```text
/etc/init.d/S50usbdevice.sh restart
```

![ACM gadget enabled](https://cdn.nlark.com/yuque/0/2026/png/60079601/1770877358486-e4605a30-db38-436e-bd0f-3db109c487c5.png)

![ACM device enumeration](https://cdn.nlark.com/yuque/0/2026/png/60079601/1770877371404-21d5f93e-01a6-48a9-a3f3-4d610a673bfb.png)

Device Manager shows the ACM device successfully with virtual serial port COM24.

## More USB Function Multiplexing

**Note:** If more USB function multiplexing is needed, refer to the original manufacturer's manuals.

**The startup script is `S50usbdevice.sh`.**

![S50usbdevice.sh startup script](https://cdn.nlark.com/yuque/0/2026/png/60079601/1770879280778-66909d7b-7130-41f4-8546-ede0b7ade77a.png)

**Source material: Rockchip Linux USB Gadget Quick Start and Rockchip Linux USB Developer Guide.**

![Rockchip USB developer guide](https://cdn.nlark.com/yuque/0/2026/png/60079601/1770877649338-a76ecfad-b44b-46b0-be1c-1ebfb53f9a31.png)

![USB gadget configuration reference](https://cdn.nlark.com/yuque/0/2026/png/60079601/1770877506297-c5c65628-eedf-4c6c-ba17-77a3bb6d2eea.png)
