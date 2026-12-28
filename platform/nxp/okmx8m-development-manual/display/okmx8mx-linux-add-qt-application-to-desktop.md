# OKMX8MX Linux Adding a Qt Application to the Desktop

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MX platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to add a Qt application to the Weston desktop on the OKMX8MX Linux system.

**Note: During development, some customers need to add their own Qt application to the Weston desktop. This chapter uses the `helloworld` application as an example.**

**OKMX8MP platform:**

1. Place the `helloworld` executable in `/usr/bin` and name it `fltest_qt_helloworld`; place its icon in `/www/pages/matrix-gui-2.0/apps/images/forlinx/` and name it `helloworld-icon.png`.

**OKMX8MM platform:**

1. Place the `HelloWorld` executable in `/usr/bin/qt5`; place its icon in `/usr/share/matrix-gui-2.0/apps/images/forlinx/` and name it `helloworld-icon.png`.
2. Enter `/www/pages/matrix-gui-2.0/` to view the existing Qt application desktop configurations:

```plain
root@OK8MP:~# cd /www/pages/matrix-gui-2.0/
root@OK8MP:/www/pages/matrix-gui-2.0# ls
LICENSE              apps             css                  generate.php          images      json.txt     patches         submenu.php
Makefile             cache            execute-command.php  helper_functions.php  index.php   lock         php.ini         supported_resolutions.txt
app_description.php  coming_soon.php  execute_command.sh   html-apps             javascript  menubar.php  run_script.php  tmp
root@OK8MP:/www/pages/matrix-gui-2.0# cd apps/
root@OK8MP:/www/pages/matrix-gui-2.0/apps# ls
cryptos_submenu                       multimedia_submenu     qml_submenu        qt5_keypad       qt5_terminal     settings_network      vpu_h264_dec
dhrystone                             nbench                 qt5_4g             qt5_musicplayer  qt5_videoplayer  settings_submenu      vpu_h265_dec
images                                opencv                 qt5_audiorecorder  qt5_network      qt5_watchdog     settings_system_info  vpu_vp8_dec
linpack                               pm_ondemand_governor   qt5_backlight      qt5_opengl       qt5_wifi         settings_task_info    vpu_vp9_dec
machinevision_barcode_roi             pm_userspace_governor  qt5_books          qt5_ping         refresh_matrix   shutdown              whetstone
machinevision_dlp_3d_scanner          posix_smp              qt5_browser        qt5_rtc          set_frequency    shutdown_matrix
machinevision_simple_people_tracking  power_submenu          qt5_camera         qt5_spi          settings_memory  terminal
```

3. Open any Qt directory to inspect its file format, taking the 4G entry as an example:

```plain
root@OK8MP:/www/pages/matrix-gui-2.0/apps# cd qt5_4g/
root@OK8MP:/www/pages/matrix-gui-2.0/apps/qt5_4g# ls
qt5_4g.desktop
root@OK8MP:/www/pages/matrix-gui-2.0/apps/qt5_4g# vi qt5_4g.desktop
#!/usr/bin/env xdg-open
[Desktop Entry]
Name=4G
GenericName=Demo App
Icon=/www/pages/matrix-gui-2.0/apps/images/forlinx/4g-icon.png
Exec=fltest_qt_4g
Type=Application
ProgramType=gui
Name[en_US]=qt5_4g.desktop
```

4. Add the `helloworld` application following the same format:

```plain
root@OK8MP:/www/pages/matrix-gui-2.0/apps/qt5_4g# cd ..
root@OK8MP:/www/pages/matrix-gui-2.0/apps# mkdir qt5_helloworld
root@OK8MP:/www/pages/matrix-gui-2.0/apps# cd qt5_helloworld/
root@OK8MP:/www/pages/matrix-gui-2.0/apps/qt5_helloworld# vi qt5_helloworld.desktop
```

5. Write the following content:

```plain
#!/usr/bin/env xdg-open
[Desktop Entry]
Name=HelloWorld
GenericName=Demo App
Icon=/www/pages/matrix-gui-2.0/apps/images/forlinx/helloworld-icon.png
Exec=fltest_qt_helloworld
Type=Application
ProgramType=gui
Name[en_US]=qt5_helloworld.desktop
```

**Notes:**

+ **`Name=HelloWorld`: the name of the Qt application shown on the desktop.**
+ **`Icon=/www/pages/matrix-gui-2.0/apps/images/forlinx/helloworld-icon.png`: the icon image path of the Qt application.**
+ **`Exec=fltest_qt_helloworld`: the name of the Qt executable under `/usr/bin/` launched by this icon.**
+ **`Name[en_US]=qt5_helloworld.desktop`: the name of this configuration file.**

6. Delete the `json.txt` file under `/usr/share/matrix-gui-2.0/` and run `sync` to save:

```plain
root@OK8MP:/www/pages/matrix-gui-2.0/apps/qt5_helloworld# cd ../../
root@OK8MP:/www/pages/matrix-gui-2.0# rm -rf json.txt
root@OK8MP:/www/pages/matrix-gui-2.0# sync
```

7. Modify the `index.php` file:

```plain
root@OK8MP:/www/pages/matrix-gui-2.0# vi index.php
```

Line 42:

```plain
system("php generate.php");
```

Change to:

```plain
include 'generate.php';
//system("php generate.php");
```

After completing the above modifications, run `sync` and reboot. The new Qt application icon will appear on the desktop:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mx-linux-add-qt-application-to-desktop/1719454919123_888c6726_4734_4596_8dd2_d2609a8bcd38.png)

Click the icon to launch the application:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mx-linux-add-qt-application-to-desktop/1719454919444_c8e65e16_2c58_4c55_8a20_0ef299cb3d98.jpeg)

> **Note: If `index.php` is not modified, the desktop will not appear after boot and the error `json.txt file is empty or doesn't exist` will be shown on screen; a new `json.txt` will also not be generated under `/www/pages/matrix-gui-2.0/`.**
