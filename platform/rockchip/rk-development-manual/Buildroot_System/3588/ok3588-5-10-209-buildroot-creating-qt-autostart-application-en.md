# OK3588 Buildroot 5.10.209 Creating a Qt Auto-Start Application and Displaying It

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/08/2026 | V1.0 | Initial release |
| 19/08/2026 | V1.1 | Set screen rotation when using the EGLFS plugin |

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

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240691534-4373a4d5-9d2f-4e2a-958d-d451ab7f68a4.png)

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240676489-732e1eef-e143-4027-966d-6f949208c121.png)

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240655906-6a0f10db-b202-4759-8e61-8ad51334ff9d.png)

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240634287-0b299d57-f12b-4266-bead-28a13cb0daf5.png)

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240614750-05a5a532-01a5-47a7-ac61-725a056bbddf.png)

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240594606-8b2849e9-3dff-44cb-8004-9a0c06b102ca.png)

After finishing, a project file named `qt_test` is generated.

At this point, the code in `mainwindow.cpp` and `main.cpp` generates a blank screen. If it is only for debugging, no modification is needed.

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240571599-2033fa79-59ae-4e2a-98b5-dcf240031a18.png)

Then follow the image order and select Build -> Run qmake -> Build All.

A binary file can then be generated.

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240553894-12c8f01a-23e4-43a8-bc8b-86b2790ffa1c.png)

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240527441-377fef70-165c-460f-8efb-f21d86b7a952.png)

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

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240500860-dfc2b53e-5852-4763-9b43-d5875d5734e4.png)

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

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240717330-9bbf13b5-b9c0-4998-84bc-ea9e7c45701d.png)

A pop-up window proves the test is normal. At this point you can run `reboot` to check whether it auto-starts at boot; normally it matches the image above.

**Tip:** If it crashes on startup, remove the `&` background symbol from the script and run the script directly to see the console error.

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240744039-2622c982-922f-4e0c-9d14-83c53c4210fc.png)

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

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240763442-acfb2afb-f6ba-40c0-960d-15d7ad487700.png)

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

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240782431-15b367e9-2263-409e-96fe-587d7a779943.png)

When testing with a connected mouse, an error occurs.

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240806325-ac79eaa8-48ea-4a5a-8cbf-38bb25cb85c9.png)

This is because Weston was not disabled.

EGLFS and Weston cannot run at the same time, because both need exclusive access to `/dev/dri/card0`.

Modify the file.

```bash
vi /etc/init.d/S49weston
```

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240832155-fcff5759-417d-479f-8f3e-944f409a5757.png)

If you test the mouse again, there will be no error and it runs normally.

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240851844-28b95035-2d57-467b-a61f-5a645028efba.png)

## Device Tree Rotation Not Taking Effect

**Problem:** After disabling the Weston service by modifying `/etc/init.d/S49weston`, the screen rotation configured in the device tree does not take effect. You can modify as follows; the example rotates the screen 90 degrees.

**Cause:** The device tree rotation configuration is passed to Weston/Wayland, so after disabling the Weston service, the device tree rotation configuration does not take effect.

**Modification:**

1. Check the `event` corresponding to the touch screen.

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240872070-f4ddcef2-faf8-492b-aa85-089a9ff3b3c9.png)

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

![](https://cdn.nlark.com/yuque/0/2026/png/60826624/1790240906190-8499bc0c-9548-42f3-a2e4-02318a7c87ec.png)

## Important

- **EGLFS** and **Weston**: the two **cannot run at the same time**, because both need exclusive access to `/dev/dri/card0`.
- **wayland-** series: must **depend on Weston**; Weston starts first and takes the graphics card, and the Qt application connects as a client.
- **Other no-output plugins** (minimal/offscreen/vnc): can **coexist** with Weston, because they do not seize the display device.
