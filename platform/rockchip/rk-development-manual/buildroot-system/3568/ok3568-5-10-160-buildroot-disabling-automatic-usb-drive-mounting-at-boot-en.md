# OK3568 5.10.160 Buildroot Disabling Automatic USB Drive Mounting at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/12/2024 | V1.0 | Initial release |

## 1. Overview
This document describes how to disable automatic mounting of USB drives at boot while still allowing manual mounting.

## 2. Modification Method
Two files need to be modified.

### 2.1 Comment Out the Code in the automount Configuration File

```text
vi etc/udev/rules.d/automount.rules
```

![Automount rules](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-disabling-automatic-usb-drive-mounting-at-boot-en/1734593396573_200e0b95_39f7_489c_b3ea_c404f497b03f.png)
![Automount rules after editing](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-disabling-automatic-usb-drive-mounting-at-boot-en/1734593414843_8bc26e0e_f127_4c71_88d5_9b5311e05e28.png)

### 2.2 Change the Variable in the usbmount Configuration File

```text
vi etc/usbmount/usbmount.conf
```

![usbmount configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-disabling-automatic-usb-drive-mounting-at-boot-en/1734593450311_f7fe4db5_9da0_4495_bd3b_dc91862254cc.png)
![usbmount configuration after editing](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-disabling-automatic-usb-drive-mounting-at-boot-en/1734593455580_47a33dd8_5e41_4722_a2fe_e0f01f2e6687.png)

After both changes are made, USB drives will no longer be mounted automatically.

## 3. Verifying Manual Mounting
Manual mounting of a USB drive was verified to work normally.

![Manual mount result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-disabling-automatic-usb-drive-mounting-at-boot-en/1734593487204_10161ce1_e692_47a4_a9c5_626c43414836.png)
