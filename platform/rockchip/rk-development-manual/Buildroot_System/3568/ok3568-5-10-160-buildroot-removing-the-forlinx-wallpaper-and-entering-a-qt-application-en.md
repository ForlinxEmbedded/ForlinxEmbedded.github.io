# OK3568 5.10.160 Buildroot Removing the Forlinx Wallpaper and Entering a Qt Application

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/07/2025 | V1.0 | Initial release |

## 1. Overview
This document describes how to skip the Forlinx wallpaper and launch a Qt application directly on the OK3568 5.10 Buildroot system.

## 2. Modification Method
In `/etc/init.d/S99matrix-browser`, replace the highlighted content with the Qt application to be launched.

![S99matrix-browser script](https://cdn.nlark.com/yuque/0/2026/png/58711201/1774399346165-b429e57e-d3e4-4ff3-a6d2-253a74108749.png)

Modify `/etc/init.d/S49weston` as shown below:

```text
start_weston()
{
        #/usr/bin/weston&
        export WESTON_FREEZE_DISPLAY=/tmp/.weston_freeze
        touch /tmp/.weston_freeze
        /usr/bin/weston -B=drm-backend.so --idle-time=0&
        sleep 2 && rm /tmp/.weston_freeze&

}
```

![Modified S49weston](https://cdn.nlark.com/yuque/0/2026/png/58711201/1774399391742-b5289535-7721-47f3-9d40-9b5f97b80413.png)

> If the system does not respond within two seconds after `sleep 2`, increase the sleep time.
