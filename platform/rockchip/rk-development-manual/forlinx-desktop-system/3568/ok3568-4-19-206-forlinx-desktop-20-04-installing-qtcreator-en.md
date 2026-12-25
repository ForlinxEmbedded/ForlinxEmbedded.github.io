# OK3568 4.19.206 Forlinx Desktop 20.04 Installing Qt Creator on the Development Board

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/12/2023 | V1.0 | Initial release |

## Scope

This document applies primarily to the Forlinx OK3568-C platform running Linux 4.19.206. Other platforms may use it as a reference, but differences exist and customers should adapt the steps to their own systems.

## Installing Qt Creator

1. Log in as user `forlinx` with password `forlinx`.

2. Modify the package repository:

```bash
sudo vi /etc/apt/sources.list
```

Replace the contents of `/etc/apt/sources.list` with:

```bash
deb http://mirrors.aliyun.com/ubuntu-ports/ focal main restricted universe multiverse
deb-src http://mirrors.aliyun.com/ubuntu-ports/ focal main restricted universe multiverse
deb http://mirrors.aliyun.com/ubuntu-ports/ focal-security main restricted universe multiverse
deb-src http://mirrors.aliyun.com/ubuntu-ports/ focal-security main restricted universe multiverse
deb http://mirrors.aliyun.com/ubuntu-ports/ focal-updates main restricted universe multiverse
deb-src http://mirrors.aliyun.com/ubuntu-ports/ focal-updates main restricted universe multiverse
deb http://mirrors.aliyun.com/ubuntu-ports/ focal-proposed main restricted universe multiverse
deb-src http://mirrors.aliyun.com/ubuntu-ports/ focal-proposed main restricted universe multiverse
deb http://mirrors.aliyun.com/ubuntu-ports/ focal-backports main restricted universe multiverse
deb-src http://mirrors.aliyun.com/ubuntu-ports/ focal-backports main restricted universe multiverse
```

3. Update the package repository:

```bash
sudo apt-get update
```

4. Install Qt Creator:

```bash
sudo apt-get install build-essential
sudo apt-get install qtbase5-dev qtchooser qt5-qmake qtbase5-dev-tools
sudo apt-get install qtcreator
```

![Qt Creator installation](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-qtcreator-en/qtcreator.jpeg)

5. Open the Ubuntu desktop Start menu in the lower-left corner → **Program** → **Qt Creator**.

The cross-compiler and qmake require no manual configuration; keep the defaults. Open a `.pro` project and build it.

6. To add WebEngineWidgets support:

```bash
sudo apt install libqt5webenginewidgets5
sudo apt install qtwebengine5-dev
sudo apt install qtwebengine5-dev-tools
```

```bash
sudo apt-get install libqt5webview5
sudo apt-get install qml-module-qtwebview
```
