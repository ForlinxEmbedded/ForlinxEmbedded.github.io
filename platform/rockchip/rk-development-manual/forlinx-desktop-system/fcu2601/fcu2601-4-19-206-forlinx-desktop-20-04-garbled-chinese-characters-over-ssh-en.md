# FCU2601 4.19.206 Forlinx Desktop 20.04 Garbled Chinese Characters over SSH

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |


## Overview

Chinese characters are displayed as garbled text when logging in over SSH on FCU2601 4.19.206 Forlinx Desktop 20.04.

## Cause

The system encoding does not match the terminal encoding. This system image does not include the usual Chinese locale `zh_CN.UTF-8`, so it must be installed separately.

## Procedure

1. Update the package list:

```text
apt-get update
```text
2. Install `locales`:

```text
apt-get install locales
```text
3. Configure the Chinese locale:

```text
dpkg-reconfigure locales
```text
After installing `locales`, run this command, scroll to the bottom of the list, select `zh_CN.UTF-8 UTF-8` with the Space key, and press Enter to install it automatically.

![Selecting zh_CN.UTF-8 in dpkg-reconfigure](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-garbled-chinese-characters-over-ssh-en/1725603395805_33eab277_006e_43ac_afa1_9eb16affc480.png)

After installation, reboot. The locale is applied automatically, and Chinese file names display correctly over SSH.
