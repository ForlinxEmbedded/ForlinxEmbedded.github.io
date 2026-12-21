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

![No ACM node before modification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-enabling-the-acm-virtual-serial-port-on-the-otg-interface-en/1770877100428_8a021385_1ad4_456a_8184_9b8bbae9f8ac.png)

![USB gadget configuration before modification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-enabling-the-acm-virtual-serial-port-on-the-otg-interface-en/1770877105460_60a7d0d4_5fec_4ef5_bacc_7f37f10fb524.png)

2. Open the OK3506 kernel configuration interface, enable the configuration shown below, save it, compile the kernel, and flash the image.

![Kernel configuration for USB ACM](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-enabling-the-acm-virtual-serial-port-on-the-otg-interface-en/1770877195931_dde38807_c392_402b_8389_7341180a14b6.png)

3. Run the following on the development board:

```text
echo usb_acm_en > /tmp/.usb_config
```

```text
/etc/init.d/S50usbdevice.sh restart
```

![ACM gadget enabled](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-enabling-the-acm-virtual-serial-port-on-the-otg-interface-en/1770877358486_e4605a30_db38_436e_bd0f_3db109c487c5.png)

![ACM device enumeration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-enabling-the-acm-virtual-serial-port-on-the-otg-interface-en/1770877371404_21d5f93e_01a6_48a9_a3f3_4d610a673bfb.png)

Device Manager shows the ACM device successfully with virtual serial port COM24.

## More USB Function Multiplexing

**Note:** If more USB function multiplexing is needed, refer to the original manufacturer's manuals.

**The startup script is `S50usbdevice.sh`.**

![S50usbdevice.sh startup script](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-enabling-the-acm-virtual-serial-port-on-the-otg-interface-en/1770879280778_66909d7b_7130_41f4_8546_ede0b7ade77a.png)

**Source material: Rockchip Linux USB Gadget Quick Start and Rockchip Linux USB Developer Guide.**

![Rockchip USB developer guide](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-enabling-the-acm-virtual-serial-port-on-the-otg-interface-en/1770877649338_a76ecfad_b44b_46b0_be1c_1ebfb53f9a31.png)

![USB gadget configuration reference](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-enabling-the-acm-virtual-serial-port-on-the-otg-interface-en/1770877506297_c5c65628_eedf_4c6c_ba17_77a3bb6d2eea.png)
