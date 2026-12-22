# OK3588 Buildroot 5.10.209 Creating a Qt Auto-Start Application and Displaying It

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/12/2026 | V1.0 | Initial release |

## Overview

OK3588 Buildroot 5.10.209: creating a Qt auto-start application and displaying it.

## Generating the Qt Application File

Generate the binary executable on the virtual machine.

```bash
cd ~/aarch64-buildroot-linux-gnu_sdk-buildroot
```

```bash
forlinx@ubuntu:~/aarch64-buildroot-linux-gnu_sdk-buildroot$ cd ~/qtcreator-4.7.0/bin
forlinx@ubuntu:~/qtcreator-4.7.0/bin$ ./qtcreator &
```

Create a new project.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240691534_4373a4d5_9d2f_4e2a_958d_d451ab7f68a4.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240676489_732e1eef_e143_4027_966d_6f949208c121.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240655906_6a0f10db_b202_4759_8e61_8ad51334ff9d.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240634287_0b299d57_f12b_4266_bead_28a13cb0daf5.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240614750_05a5a532_01a5_47a7_ac61_725a056bbddf.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240594606_8b2849e9_3dff_44cb_8004_9a0c06b102ca.png)

After finishing, a project file named `qt_test` is generated.

At this point, the code in `mainwindow.cpp` and `main.cpp` generates a blank screen. If it is only for debugging, no modification is needed.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240571599_2033fa79_59ae_4e2a_98b5_dcf240031a18.png)

Then follow the image order and select Build -> Run qmake -> Build All.

A binary file can then be generated.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240553894_12c8f01a_23e4_43a8_bc8b_86b2790ffa1c.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240527441_377fef70_165c_460f_8efb_f21d86b7a952.png)

Transfer the `qt_test` file to the development board.

```bash
scp qt_test root@192.168.0.232:/usr/bin
```

To generate a simple Qt application, such as one displaying "helloworld" in the center of the interface, modify `mainwindow.cpp`. Example:

```bash
#include "mainwindow.h"
#include "ui_mainwindow.h"
#include <QLabel>

MainWindow::MainWindow(QWidget *parent) :
    QMainWindow(parent),
    ui(new Ui::MainWindow)
{
    ui->setupUi(this);
    QLabel *label = new QLabel("Hello World", this);
        this->setCentralWidget(label);
        label->setStyleSheet("font-size:24px;");
        label->setAlignment(Qt::AlignCenter);
}

MainWindow::~MainWindow()
{
    delete ui;
}
```

Select Build -> Run qmake -> Build All.

Generated example:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240500860_dfc2b53e_5852_4763_9b43_d5875d5734e4.png)

## Displaying with the wayland-egl Plugin

Create an auto-start file on the board.

OK3588 5.10.209 Buildroot enables Weston by default. When using the `wayland-egl` and `wayland` plugins, they must run on top of Weston.

```bash
vi /etc/init.d/S99aotu.sh
```

```bash
#!/bin/sh
sleep 3
chmod 0700 /run
export QT_QPA_PLATFORM=wayland-egl
export XDG_RUNTIME_DIR=/run
/usr/bin/qt_auto_test &

```

Save and add permissions. The project name actually used is `qt_auto_test` (modify according to your own).

```bash
chmod +x /etc/init.d/S99aotu.sh
chmod +x /usr/bin/qt_auto_test  // modify according to your actual file path
```

Connect the screen.

Before actually rebooting, you can test in the terminal to see whether a blank window pops up on the screen.

```bash
/etc/init.d/S99aotu.sh
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240717330_9bbf13b5_b9c0_4998_84bc_ea9e7c45701d.png)

A pop-up window proves the test is normal. At this point you can run `reboot` to check whether it auto-starts at boot; normally it matches the image above.

**Tip:** If it crashes on startup, remove the `&` background symbol from the script and run the script directly to see the console error.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240744039_2622c982_922f_4e0c_9d14_83c53c4210fc.png)

According to the terminal, the available plugin types are:

Available plugins: `eglfs, minimal, minimalegl, offscreen, vnc, wayland-egl, wayland`

The script above uses `wayland-egl`, which works normally; a connected mouse can also be clicked and used normally.

## Displaying with the eglfs Plugin

The following attempts to use the EGLFS plugin.

```bash
#!/bin/sh
sleep 3
export QT_QPA_PLATFORM=eglfs
/usr/bin/qt_auto_test &

```

Based on the above `wayland-egl`, if you only change `QT_QPA_PLATFORM=eglfs`, the following error occurs:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240763442_acfb2afb_f6ba_40c0_960d_15d7ad487700.png)

With multiple display connectors, EGLFS tries to set the hardware cursor on all screens; for some output interfaces with no screen connected, the hardware cursor API call returns a -14 error. Do not let EGLFS iterate over all connectors; specify only the HDMI you actually connected. Modify the `kms.conf` file.

```bash
root@ok3588:~# ls /sys/class/drm/
card0  card0-DP-1  card0-DSI-1  card0-DSI-2  card0-HDMI-A-1  card0-Writeback-1  card1  renderD128  renderD129  version
```

```bash
 vi /root/kms.conf
```

```bash
{
  "device": "/dev/dri/card0",
  "hwcursor": false,
  "pbuffers": true,
  "outputs": [
    {
      "name": "HDMI-A-1",
      "mode": "current",
      "primary": true
    }
  ]
}

```

Also modify the execution script.

```bash
#!/bin/sh
sleep 3
export QT_QPA_PLATFORM=eglfs
export QT_QPA_EGLFS_KMS_CONFIG="/root/kms.conf"  # add the file
/usr/bin/qt_auto_test &

```

At this point, the Qt application starts normally.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240782431_15b367e9_2263_409e_96fe_587d7a779943.png)

When testing with a connected mouse, an error occurs.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240806325_ac79eaa8_48ea_4a5a_8cbf_38bb25cb85c9.png)

This is because Weston was not disabled.

EGLFS and Weston cannot run at the same time, because both need exclusive access to `/dev/dri/card0`.

Modify the file.

```bash
vi /etc/init.d/S49weston
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240832155_fcff5759_417d_479f_8f3e_944f409a5757.png)

If you test the mouse again, there will be no error and it runs normally.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240851844_28b95035_2d57_467b_a61f_5a645028efba.png)

## Device Tree Rotation Not Taking Effect

**Problem:** After disabling the Weston service by modifying `/etc/init.d/S49weston`, the screen rotation configured in the device tree does not take effect. You can modify as follows; the example rotates the screen 90 degrees.

**Cause:** The device tree rotation configuration is passed to Weston/Wayland, so after disabling the Weston service, the device tree rotation configuration does not take effect.

**Modification:**

1. Check the `event` corresponding to the touch screen.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240872070_f4ddcef2_faf8_492b_aa85_089a9ff3b3c9.png)

2. Modify the `kms.conf` file and add the `inputs` configuration to prevent touch coordinates from not rotating after the screen rotates.

```bash
{
    "device": "/dev/dri/card0",
    "hwcursor": false,
    "pbuffers": true,
    "inputs": [
        {
            "device": "/dev/input/event1",
            "rotate": 90     // touch rotation 90; if the orientation is wrong, try 270 (rotate left/right)
        }
    ],
    "outputs": [
        {
            "name": "DSI-1",
            "mode": "current",
            "primary": true
        }
    ]
}
```

3. The device tree rotation configuration is passed to Weston/Wayland. Therefore, after disabling the Weston service, when using the EGLFS plugin, you must add the EGLFS plugin rotation variable `QT_QPA_EGLFS_ROTATION` and the `QT_QPA_EVDEV_TOUCHSCREEN_*` variables in the script, as shown below.

```bash
#!/bin/sh
sleep 3
export QT_QPA_PLATFORM=eglfs
export QT_QPA_EGLFS_KMS_CONFIG="/root/kms.conf"
export QT_QPA_EGLFS_ROTATION=90    # touch rotation 90; if the orientation is wrong, try -90 (rotate left/right)
export QT_QPA_EVDEV_TOUCHSCREEN_DEVICE=/dev/input/event1  # touch settings, same as kms.conf
export QT_QPA_EVDEV_TOUCHSCREEN_TRANSFORM=270
/usr/bin/qt_helloworld &

```

4. After modification, add permissions.

```bash
 chmod +x /etc/init.d/S99aotu.sh
```

5. After modification, test whether the script changes take effect without rebooting.

```bash
/etc/init.d/S99aotu.sh
```

Test result after reboot:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-qt-autostart-application-en/1790240906190_8499bc0c_9548_42f3_a2e4_02318a7c87ec.png)

## Important

- **EGLFS** and **Weston**: the two **cannot run at the same time**, because both need exclusive access to `/dev/dri/card0`.
- **wayland-** series: must **depend on Weston**; Weston starts first and takes the graphics card, and the Qt application connects as a client.
- **Other no-output plugins** (minimal/offscreen/vnc): can **coexist** with Weston, because they do not seize the display device.
