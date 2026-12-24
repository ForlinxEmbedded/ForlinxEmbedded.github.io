# OK3568 5.10.160 Forlinx Desktop 22.04 Changing the Chinese UI to English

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

Some customers want to change the Chinese system UI to English to produce a fully English system.

## Procedure

Update the package index:

```text
apt update
```text
Install the English language packages:

```text
DEBIAN_FRONTEND=noninteractive apt install -y \
    locales \
    language-pack-en \
    language-pack-gnome-en
```text
Generate the English locale:

```text
locale-gen en_US.UTF-8
```text
Set the default language to English:

```text
update-locale \
    LANG=en_US.UTF-8 \
    LANGUAGE=en_US:en
```text
Remove the forced Chinese configuration:

```text
rm -f /etc/profile.d/zh_CN.sh
```text
Clean `/etc/environment`:

```text
sed -i \
    -e '/^[[:space:]]*LANG=/d' \
    -e '/^[[:space:]]*LANGUAGE=/d' \
    -e '/^[[:space:]]*LC_ALL=/d' \
    /etc/environment
```text
Set `/etc/default/locale`:

```text
cat >/etc/default/locale <<'EOF'
LANG=en_US.UTF-8
LANGUAGE=en_US:en
EOF
```text
Save and reboot; the interface will then be entirely in English.

![English desktop interface](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-changing-the-chinese-ui-to-english-en/1784700663168_dd399256_48e6_4e7b_8201_d791c305c10c.jpeg)
