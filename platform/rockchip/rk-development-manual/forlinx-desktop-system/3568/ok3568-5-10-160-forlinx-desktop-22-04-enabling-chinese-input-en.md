# OK3568 5.10.160 Forlinx Desktop 22.04 Enabling Chinese Input

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/12/2025 | V1.0 | Initial release |


## Overview

Some customers want Chinese input support. This document describes the procedure.

## Procedure

Install the Chinese input method packages:

```text
DEBIAN_FRONTEND=noninteractive apt install -y \
    ibus \
    ibus-data \
    ibus-gtk \
    ibus-gtk3 \
    ibus-gtk4 \
    ibus-libpinyin \
    im-config \
    fonts-noto-cjk
```text
Chinese input does not require the system UI to be in Chinese:

```text
cat >/etc/default/locale <<'EOF'
LANG=en_US.UTF-8
LANGUAGE=en_US:en
EOF
```text
Set the default language to English:

```text
update-locale \
    LANG=en_US.UTF-8 \
    LANGUAGE=en_US:en
```text
Set the system default input method framework to IBus:

```text
cat >/etc/X11/xinit/xinputrc <<'EOF'
run_im ibus
EOF
```text
Reboot; Chinese input will then be available.

![Chinese input method running](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-enabling-chinese-input-en/1784789881387_dc0c50eb_7954_4b45_bf99_6b4ac42339aa.jpeg)
