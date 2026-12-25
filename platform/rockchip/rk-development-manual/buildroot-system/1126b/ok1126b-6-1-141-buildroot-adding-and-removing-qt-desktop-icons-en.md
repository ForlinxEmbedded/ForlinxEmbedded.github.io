# OK1126B 6.1.141 Buildroot Adding and Removing Qt Desktop Icons

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 15/05/2026 | V1.0 | Initial release |

## Overview

This article describes how to add or remove Qt desktop icons on OK1126B Buildroot. It applies to the OK1126B Linux 6.1.141 R1 materials. Other platforms may use this as a reference, but differences exist between platforms and customers should adapt the steps to their own use.

## 1. Introduction

By default, OK1126B-S boots into the Weston desktop, whose desktop app is the default test demo provided by Forlinx. If you want to remove the Forlinx app from the desktop and add your own application, refer to the steps below.

## 2. Adding a Qt Desktop Icon

### 2.1 Creating the Desktop Icon

The default icon is a 96x96 PNG image stored in `/usr/bin/matrix-icon/` in the filesystem.

Create your own image as needed and place it in `/usr/bin/matrix-icon/`. This article uses `helloworld.png` as an example.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-adding-and-removing-qt-desktop-icons-en/e15_02_img003.png)

```plain
root@OK1126B-buildroot:~# cp /run/media/sda1/helloworld.png /usr/bin/matrix-icon/
root@OK1126B-buildroot:~# sync
```

`/run/media/sda1` is the USB drive mount path.

### 2.2 Adding the Application

1. Copy your Qt application to `/usr/bin`.

2. Add the corresponding program and `.desktop` file under `/usr/bin/apps/`:

```plain
root@OK1126B-buildroot:~# cp /usr/bin/apps/qt5_rtc/ /usr/bin/apps/qt5_helloworld -r
root@OK1126B-buildroot:~# mv /usr/bin/apps/qt5_helloworld/qt5_rtc.desktop /usr/bin/apps/qt5_helloworld/qt5_helloworld.desktop
root@OK1126B-buildroot:~# vi /usr/bin/apps/qt5_helloworld/qt5_helloworld.desktop
```

File contents:

```ini
#!/usr/bin/env xdg-open
[Desktop Entry]
Name=Helloworld
GenericName=Demo App
Icon=/usr/bin/matrix-icon/helloword.png
Exec=untitled
Type=Application
ProgramType=gui
Name[en_US]=qt5_helloworld.desktop
```

- `Name`: application name shown on the desktop.
- `Icon`: desktop icon path.
- `Exec`: Qt application name.

3. Edit `/usr/bin/apps.ini` to add the Helloworld application:

```ini
[Helloworld]
Exec=untitled
Icon=/usr/bin/matrix-icon/helloworld.png
Name=Helloworld
```

Note: the contents of `apps.ini` must be consistent with the `.desktop` file.

Save the changes, reboot the board with `reboot`, and the Helloworld application will appear on the desktop.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-adding-and-removing-qt-desktop-icons-en/e15_02_img004.png)

## 3. Removing a Desktop Icon

Delete the application entry in `/usr/bin/apps.ini` and the corresponding `.desktop` file under `/usr/bin/apps/`.
