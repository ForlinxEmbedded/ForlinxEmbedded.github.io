# OK3588 Buildroot 5.10.209 Launching a Qt Application Directly Without the Native Desktop

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/12/2026 | V1.0 | Initial release |

## 1. Overview

Based on the OK3588 Buildroot system, this manual adapts the Weston Wayland desktop environment to achieve **automatic startup of a Qt application at boot and hiding of the native desktop**.

## 2. Procedure

### 2.1 Application Auto-Start Service Script

The script path is `/etc/init.d/S99matrix-browser`. Modify the level of the `matrix-browser` file so that the Qt application runs after the Weston service starts, replacing the native browser and launching a custom business program.

```bash
mv S5omatrix-browser S99matrix-browser
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-launch-qt-app-without-desktop-en/1790240388768_af2a4f63_547e_4f4a_9b16_13528327bf45.png)

```bash
vi /etc/init.d/S99matrix-browser
```

```bash
#!/bin/sh
#
# Start linux matrix...
#

# Load default env variables from profiles(e.g. /etc/profile.d/weston.sh)
. /etc/profile

case "$1" in
  start)
                printf "Starting matrix: "
                export LC_ALL='zh_CN.utf8'

                ifconfig lo 127.0.0.1
                # Uncomment to disable mirror mode
                # unset WESTON_DRM_MIRROR

                export XDG_RUNTIME_DIR=${XDG_RUNTIME_DIR:-/var/run}
                export QT_QPA_PLATFORM=${QT_QPA_PLATFORM:-wayland}

                {
                        # Wait for weston ready
                        while [ ! -e ${XDG_RUNTIME_DIR}/wayland-0 ]; do
                                sleep .1
                        done
                        /usr/bin/qt_auto_test &     # add the Qt application path and disable the native desktop
                        #/usr/bin/matrix-browser -no-sandbox --disable-gpu 127.0.0.1 >> /dev/null &

                }&
        ;;
  stop)
                killall matrix-browser
                printf "stop finished"
        ;;
  *)
        echo "Usage: $0 {start|stop}"
        exit 1
        ;;
esac
exit 0

```

As shown in the figure:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-launch-qt-app-without-desktop-en/1790240365941_0f05bbfc_ac14_4bc9_9bb5_9e12bb3308fa.png)

## 2.2 Weston Boot Service Script

```bash
vi /etc/init.d/S49weston
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-launch-qt-app-without-desktop-en/1790240338950_f5e4c5e6_3c60_480e_9825_91ee70143a16.png)

## 2.3 Custom Auto-Start Script

Auto-start script:

```bash
#!/bin/sh
sleep 3

export QT_QPA_PLATFORM=wayland-egl
export XDG_RUNTIME_DIR=/run
/usr/bin/qt_auto_test &

```

As shown in the figure:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-launch-qt-app-without-desktop-en/1790240411039_fa45d7e2_4a4f_4875_921e_6512c755241c.png)

Add executable permission to the script and the Qt executable.

```bash
chmod +x /etc/init.d/S99aotu.sh
chmod +x /usr/bin/qt_auto_test  // modify according to your actual file path
```

To avoid repeated debugging across reboots, you can test in the terminal before actually rebooting to see whether a blank window pops up on the screen (the test Qt application is a blank screen). In actual testing, you can observe whether the Qt application under test starts normally.

```bash
/etc/init.d/S99aotu.sh
```

After the window pops up normally, you can reboot the board to check whether the native desktop is hidden and the Qt application starts automatically.

Test log output:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-launch-qt-app-without-desktop-en/1790240430840_bfae978e_20a9_4e8b_a2d1_47802faf5c7c.png)
