# OK3568 5.10 Buildroot Disabling the Desktop Environment

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Overview
This document describes how to remove an unused desktop environment and its applications from a Linux or Ubuntu system on the development board.

## 2. Linux System
Delete the following file, save the change, and reboot to remove the desktop environment:

![S99matrix-browser location](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-buildroot-disabling-the-desktop-environment-en/1759218469484_08a0fc0d_7b63_456d_b3f1_8b71a5c69e48.png)

```text
rm S99matrix-browser
```

![Removed startup script](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-buildroot-disabling-the-desktop-environment-en/1759218466446_c0da8fa0_e35d_40b6_8b29_26418d47fd1d.png)

After rebooting, the system will no longer enter the desktop environment and will remain on the boot logo screen.

![Boot logo screen](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-buildroot-disabling-the-desktop-environment-en/1759218349242_2545bd29_dfa0_43c9_a79d_aeff45b22730.png)

## 3. Ubuntu System
The display manager can be controlled with the following commands.

Check the current status:

```text
sudo systemctl status display-manager.service
```

![Display manager status](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-buildroot-disabling-the-desktop-environment-en/1759218461982_7bff7f6a_d524_4bf6_8a51_595bec5e0ee8.png)

Stop the running display manager service:

```text
sudo systemctl stop display-manager.service
```

![Display manager stopped](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-buildroot-disabling-the-desktop-environment-en/1759218356052_2fb3289c_0687_4d1e_ae77_fd233c3dbf7e.png)

The desktop environment will close immediately. To prevent it from starting at every boot, disable its autostart service:

```text
sudo systemctl disable lightdm.service
```

![Disabled autostart](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-buildroot-disabling-the-desktop-environment-en/1759218456876_cbbc9477_4633_4efb_868b_f94c81bfa110.png)

Run `sync` to save the changes and then reboot. The graphical interface will no longer start.

![Graphical interface disabled](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-buildroot-disabling-the-desktop-environment-en/1759218361885_b7566470_a51d_472b_8e08_a3d12f2efe22.png)
