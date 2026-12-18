# OK3588 5.10.209 Buildroot Auto-Starting a Qt Application

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/10/2025 | V1.0 | Initial release |

## Overview

This manual describes how to auto-start a Qt application on OK3588 5.10.209 Buildroot.

## Requirements

A customer created a startup script in `/etc/init.d` to auto-start a Qt application, but the application disappears after moving the mouse.

## 1. Creating the Startup File

Run `vi /etc/init.d/S99aotu.sh`.

```shell
#!/bin/sh
sleep 3
/untitled_test1 &
```

Add executable permission to the startup script.

```shell
root@ok3588-buildroot:/# chmod 777 /etc/init.d/S99aotu.sh   # set permissions as needed
root@ok3588-buildroot:/# sync
root@ok3588-buildroot:/# reboot
```

Moving the mouse produces the error shown below.

![](https://cdn.nlark.com/yuque/0/2025/png/45411062/1761815468451-14335c7a-f005-48f2-b728-10d0243e9467.png)

## 2. Solution

This error occurs because EGLFS prints information, so the relevant configuration file must be added.

Run `vi /root/kms.conf`.

```shell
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

Modify the startup script.

```shell
#!/bin/sh
sleep 3
export QT_QPA_EGLFS_KMS_ATOMIC=1
export QT_QPA_EGLFS_ALWAYS_SET_MODE='1'

export QT_QPA_EGLFS_KMS_CONFIG="/root/kms.conf"
/untitled_test1 &
```

Disable Weston.

```shell
root@ok3588-buildroot:/# vi /etc/init.d/S49weston
```

![](https://cdn.nlark.com/yuque/0/2025/png/45411062/1761816694286-02241146-db5e-4d03-beb3-158732e92eb0.png)

After running `sync` and rebooting, the mouse moves normally.
