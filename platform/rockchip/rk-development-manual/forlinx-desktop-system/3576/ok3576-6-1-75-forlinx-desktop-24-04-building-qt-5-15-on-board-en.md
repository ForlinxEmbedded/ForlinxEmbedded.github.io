# OK3576 6.1.75 Forlinx Desktop 24.04 Building Qt 5.15 On-Board (Non-VM Environment)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2025/09/22 | V1.0 | Initial release |

## Overview

OK3576 6.1.75 Forlinx Desktop 24.04: Building Qt 5.15 On-Board (Non-VM Environment)

The Forlinx development board includes an integrated development environment, so there are two build methods. If you already have a project such as `watchdog`, you can build it directly; otherwise, you need to download the IDE first before development.

## 1. Environment Installation
```shell
sudo apt-get install -y qt5-qmake
sudo apt-get install build-essential
sudo apt-get install qtbase5-dev qtchooser qt5-qmake qtbase5-dev-tools
```

### 2. Building Directly from the Command Line
The system image includes a `watchdog` example for reference, as follows:

```shell
root@localhost:~/app/qt/watchdog# qmake .
root@localhost:~/app/qt/watchdog# make
g++ -Wl,-O1 -o fltest_qt_watchdog main.o mainwindow.o moc_mainwindow.o   /usr/lib/aarch64-linux-gnu/libQt5Widgets.so /usr/lib/aarch64-linux-gnu/libQt5Gui.so /usr/lib/aarch64-linux-gnu/libQt5Core.so -lGL -lpthread
root@localhost:~/app/qt/watchdog# ls
Makefile  fltest_qt_watchdog  main.o          mainwindow.h  mainwindow.ui       moc_mainwindow.o  ui_mainwindow.h  watchdog.pro.user
build     main.cpp            mainwindow.cpp  mainwindow.o  moc_mainwindow.cpp  moc_predefs.h     watchdog.pro
root@localhost:~/app/qt/watchdog# ls -ll
total 192
-rw-r--r-- 1 root root 23696 Oct 28 08:14 Makefile
drwxr-xr-x 3 root root  4096 Oct 28 07:59 build
-rwxr-xr-x 1 root root 81048 Oct 28 08:14 fltest_qt_watchdog
-rw-rw-r-- 1 1000 1000   283 Oct 22 10:09 main.cpp
-rw-r--r-- 1 root root  3128 Oct 28 07:41 main.o
-rw-rw-r-- 1 1000 1000  1828 Oct 22 10:09 mainwindow.cpp
-rw-rw-r-- 1 1000 1000   505 Oct 22 10:09 mainwindow.h
-rw-r--r-- 1 root root 23856 Oct 28 07:41 mainwindow.o
-rw-rw-r-- 1 1000 1000  3549 Oct 22 10:09 mainwindow.ui
-rw-r--r-- 1 root root  3453 Oct 28 07:41 moc_mainwindow.cpp
-rw-r--r-- 1 root root 10320 Oct 28 07:41 moc_mainwindow.o
-rw-r--r-- 1 root root 17753 Oct 28 07:41 moc_predefs.h
-rw-r--r-- 1 root root  5637 Oct 28 07:41 ui_mainwindow.h
-rw-rw-r-- 1 1000 1000   448 Oct 22 10:09 watchdog.pro
-rw-r--r-- 1 root root 19018 Oct 28 08:07 watchdog.pro.user
root@localhost:~/app/qt/watchdog# ./fltest_qt_watchdog
```

### 3. Building with the Qt Creator GUI
First make sure the device has Internet access.

#### 3.1 Installing Qt Creator
```text
apt-get update
apt install qtcreator

...
Setting up libqt6quickcontrols2-6:arm64 (6.4.2+dfsg-4build3) ...
Setting up qt6-l10n-tools (6.4.2-3build3) ...#########################################################################################################.................................]
Setting up liblitehtml0t64:arm64 (0.6-1.2ubuntu2) ...##################################################################################################................................]
Setting up libqt6help6:arm64 (6.4.2-3build3) ...
Setting up qt6-documentation-tools (6.4.2-3build3) ...###################################################################################################..............................]
Setting up qdbus-qt6 (6.4.2-3build3) ...
Setting up libqt6designer6:arm64 (6.4.2-3build3) ...#######################################################################################################............................]
Setting up libobjc4:arm64 (14.2.0-4ubuntu2~24.04) ...#######################################################################################################...........................]
Setting up qml6-module-qtqml-workerscript:arm64 (6.4.2+dfsg-4build3) ...
  Setting up linguist-qt6 (6.4.2-3build3) ...###################################################################################################################.........................]
  Setting up libxml2-dev:arm64 (2.9.14+dfsg-1.3ubuntu3) ...
  Setting up libqt6languageserver6:arm64 (6.4.2-2build2) ...######################################################################################################.......................]
  Setting up libgrpc29t64:arm64 (1.51.1-4.1build5) ...#############################################################################################################......................]
  Setting up llvm-18-linker-tools (1:18.1.3-1ubuntu1) ...
  Setting up assistant-qt6 (6.4.2-3build3) ...#######################################################################################################################....................]
  Setting up qml6-module-qtquick-controls:arm64 (6.4.2+dfsg-4build3) ...
    Setting up llvm-18-runtime (1:18.1.3-1ubuntu1) ...###################################################################################################################..................]
    Setting up libclang-cpp18 (1:18.1.3-1ubuntu1) ...#####################################################################################################################.................]
    Setting up libobjc-13-dev:arm64 (13.2.0-23ubuntu4) ...
    Setting up libqt6designercomponents6:arm64 (6.4.2-3build3) ...##########################################################################################################...............]
    Setting up libgrpc++1.51t64:arm64 (1.51.1-4.1build5) ...
    Setting up clang-18 (1:18.1.3-1ubuntu1) ...###############################################################################################################################.............]
    Setting up clang-tools-18 (1:18.1.3-1ubuntu1) ...##########################################################################################################################............]
    Setting up clang-tidy-18 (1:18.1.3-1ubuntu1) ...
Setting up qt6-declarative-dev-tools (6.4.2+dfsg-4build3) ...################################################################################################################..........]
Setting up designer-qt6 (6.4.2-3build3) ...
Setting up llvm-18 (1:18.1.3-1ubuntu1) ...#####################################################################################################################################........]
Setting up qt6-tools-dev-tools (6.4.2-3build3) ...##############################################################################################################################.......]
Setting up clangd-18 (1:18.1.3-1ubuntu1) ...
Setting up llvm-18-dev (1:18.1.3-1ubuntu1) ...####################################################################################################################################.....]
Setting up clang-tidy (1:18.0-59~exp2) ...
Setting up clangd:arm64 (1:18.0-59~exp2) ...########################################################################################################################################...]
Setting up qtcreator (13.0.0-1) ...##################################################################################################################################################..]
Processing triggers for desktop-file-utils (0.27-2build1) ...
Processing triggers for hicolor-icon-theme (0.17-2) ...
Processing triggers for gnome-menus (3.36.0-1.1ubuntu3) ...
Processing triggers for libc-bin (2.39-0ubuntu8.3) ...
Processing triggers for systemd (255.4-1ubuntu8.4) ...
Processing triggers for man-db (2.12.0-4build2) ...
/usr/bin/mandb: can't write to /var/cache/man/4889: No space left on device
/usr/bin/mandb: can't create index cache /var/cache/man/4889: No space left on device
Processing triggers for shared-mime-info (2.4-4) ...
```

Installation takes some time; please wait patiently.

After installation succeeds, launch Qt Creator from the command line.

```shell
./qtcreator
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-75-forlinx-desktop-24-04-building-qt-5-15-on-board-en/d15_img001.png)

When the IDE opens, click Tools → External → Configure

Then click Kits in the left list, find the GCC 13 toolchain (C, C++) in the Compiler list on the right, confirm the options as shown, and click Apply and then OK.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-75-forlinx-desktop-24-04-building-qt-5-15-on-board-en/d15_img002.png)

Once configured, click the green arrow in the lower-left corner to start building.
