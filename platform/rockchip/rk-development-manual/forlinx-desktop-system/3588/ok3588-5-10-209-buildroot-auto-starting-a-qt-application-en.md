# OK3588 5.10.209 Buildroot Auto-Starting a Qt Application

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2025/10/30 | V1.0 | Initial release |

## Overview

OK3588 5.10.209 Buildroot: Auto-Starting a Qt Application.

## Requirements
+ The customer created an auto-start script in `/etc/init.d` to launch a Qt application; the application disappears when the mouse is moved.

## 1. Creating the Auto-Start File

```shell
vi /etc/init.d/S99aotu.sh
```

```shell
#!/bin/sh
sleep 3
/untitled_test1 &
```

Add executable permission to the auto-start script

```shell
root@ok3588-buildroot:/# chmod 777 /etc/init.d/S99aotu.sh  # grant permissions as needed
root@ok3588-buildroot:/# sync
root@ok3588-buildroot:/# reboot
```

Moving the mouse produces the following error

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-buildroot-auto-starting-a-qt-application-en/d18_img001.png)

## 2. Solution
This is an EGLFS message, so add the relevant configuration file

```shell
vi /root/kms.conf
```

```json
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

Modify the auto-start script

```shell
#!/bin/sh
sleep 3
export QT_QPA_EGLFS_KMS_ATOMIC=1
export QT_QPA_EGLFS_ALWAYS_SET_MODE='1'

export QT_QPA_EGLFS_KMS_CONFIG="/root/kms.conf"
/untitled_test1 &
```

Stop Weston

```shell
root@ok3588-buildroot:/#vi /etc/init.d/S49weston
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-buildroot-auto-starting-a-qt-application-en/d18_img002.png)

Run `sync` and reboot; moving the mouse now works correctly.
