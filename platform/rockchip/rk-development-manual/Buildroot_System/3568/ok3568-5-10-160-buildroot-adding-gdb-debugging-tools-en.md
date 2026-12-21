# OK3568 5.10.160 Buildroot Adding GDB Debugging Tools

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/07/2025 | V1.0 | Initial release |

## 1. Modification Method
Change to `OK3568-linux-sdk5.10/buildroot/output/OK3568/` and run `make menuconfig` to open the graphical configuration interface.

![Buildroot menuconfig](https://cdn.nlark.com/yuque/0/2026/png/47472596/1772267598868-1bd62f67-1b8e-4f48-8906-aa150f62590f.png)

Select the required option, then save and exit.

## 2. Building and Flashing
By default, changing only `menuconfig` and rebuilding the filesystem separately does not take effect. To apply the new configuration, modify `OK3568-linux-sdk5.10/device/rockchip/common/scripts/mk-buildroot.sh`:

![mk-buildroot.sh](https://cdn.nlark.com/yuque/0/2026/png/47472596/1772267975755-cc6c8578-2c60-48cb-876e-6f2ca74bed49.png)

Comment out the highlighted line, then run `./build.sh buildroot` to rebuild the filesystem separately. Run `./build.sh updateimg` to package the image and then flash it.
