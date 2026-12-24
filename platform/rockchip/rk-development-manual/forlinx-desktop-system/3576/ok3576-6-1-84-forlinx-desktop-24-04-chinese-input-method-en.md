# OK3576 6.1.84 Forlinx Desktop 24.04 Chinese Input Method

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/08/2025 | V1.0 | Initial release |


## Overview

Install a Chinese input method on Ubuntu.

> **Note:** Verified on OK3576-C Forlinx Desktop 24.04 User Documentation R2.

## 1. Install the Chinese Language Pack

```text
sudo apt-get update
sudo apt-get install language-pack-zh-hans
```text
## 2. Configure the Locale

```text
sudo dpkg-reconfigure locales
```text
In the interactive interface, select `zh_CN.UTF-8` (select it twice).

Edit `~/.profile` and set the locale environment variables:

```text
vim ~/.profile
```text
Add the following lines at the end of the file:

```text
export LANG=zh_CN.UTF-8
export LANGUAGE=zh_CN:zh
export LC_ALL=zh_CN.UTF-8
```text
Apply the changes immediately:

```text
source ~/.profile
```text
Check the settings with the following commands. If all output `zh_CN.UTF-8`, the configuration has taken effect. Reboot the system to ensure all applications and settings are updated:

```text
echo $LANG
echo $LANGUAGE
echo $LC_ALL
```text
## 3. Install the Input Method

```text
sudo apt-get update
sudo apt-get install ibus ibus-libpinyin
```text
## 4. Verification

Reboot, open a terminal, and switch input methods with **Win + Space** to test.
