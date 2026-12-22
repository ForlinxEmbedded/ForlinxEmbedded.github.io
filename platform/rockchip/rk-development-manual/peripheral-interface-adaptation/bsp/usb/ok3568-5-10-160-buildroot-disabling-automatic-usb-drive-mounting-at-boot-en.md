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

## Overview

This disables automatic USB drive mounting at boot, but manual mounting is still possible.

1. Introduction
This disables automatic USB drive mounting at boot, but manual mounting is still possible.

# 2. Modification Method
In testing, two places need to be modified:

## 2.1 Commenting Out the Code in the automount Configuration File
```plain
vi etc/udev/rules.d/automount.rules
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/ok3568-5-10-160-buildroot-disabling-automatic-usb-drive-mounting-at-boot-en/1734593396573_200e0b95_39f7_489c_b3ea_c404f497b03f.webp)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/ok3568-5-10-160-buildroot-disabling-automatic-usb-drive-mounting-at-boot-en/1734593414843_8bc26e0e_f127_4c71_88d5_9b5311e05e28.webp)

## 2.2 Modifying Variables in the Configuration File
```plain
vi etc/usbmount/usbmount.conf
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/ok3568-5-10-160-buildroot-disabling-automatic-usb-drive-mounting-at-boot-en/1734593450311_f7fe4db5_9da0_4495_bd3b_dc91862254cc.webp)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/ok3568-5-10-160-buildroot-disabling-automatic-usb-drive-mounting-at-boot-en/1734593455580_47a33dd8_5e41_4722_a2fe_e0f01f2e6687.webp)

After modifying both places above, the USB drive will no longer be mounted automatically.

# 3. Verified: Manual USB Drive Mounting Still Works
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/ok3568-5-10-160-buildroot-disabling-automatic-usb-drive-mounting-at-boot-en/1734593487204_10161ce1_e692_47a4_a9c5_626c43414836.webp)
