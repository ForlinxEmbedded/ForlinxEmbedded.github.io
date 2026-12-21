# OK3506 6.1.99 Buildroot Resistive Touch Screen Issues

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Introduction

This document summarizes the debugging work carried out while handling touch-screen problems with the tsc2007 chip in a support ticket.

## Issue

The resistive touch screen is unresponsive with noticeable lag; continuous touches lose points or fail to register.

## Cause Analysis

Qt obtains touch events mainly in three ways: `libinput`, `tslib`, and `evdev`. Because a resistive touch screen is used, `tslib` must perform calibration and then report data to Qt. The suspicion was that Qt was not receiving the data reported by `tslib`, but was using another event source instead.

Add the following environment variable and run the application again to see which event source is being used:

```text
export QT_LOGGING_RULES="qt.qpa.input.debug=true"
```

![Qt input debug output showing evdev](https://cdn.nlark.com/yuque/0/2026/png/58711201/1778310403326-416aa582-d7b0-4539-86f2-7f457f6d4c32.png) ![Second Qt input debug output](https://cdn.nlark.com/yuque/0/2026/png/58711201/1778310420909-16873e24-d4a6-4a90-8d10-5caee5d56844.png)

The TSLIB environment variable was set, but events were still reported by `evdev`. The cause is therefore that the coordinate points reported by `tslib` were not being obtained.

Add the following environment variables to redefine touch input:

```text
export QT_QPA_FB_DISABLE_INPUT=1
export  QT_QPA_GENERIC_PLUGINS=TsLib
```

Run the Qt application again; the tslib plugin is now in use.

![Qt input debug output showing tslib](https://cdn.nlark.com/yuque/0/2026/png/58711201/1778310460191-0c7c7a33-1366-4ae8-876e-e1918faf084e.png)

There was also a touch inversion problem: the customer uses a portrait screen, but the Qt interface was rotated 270 degrees through the following environment variable.

```text
export QT_QPA_PLATFORM="linuxfb:fb=/dev/fb0:size=800x1280:mmsize=175x270:offset=0x0:rotation=270"
```

The touch input must therefore also be rotated 270 degrees. With tslib, touch rotation is performed during calibration; use the following commands to rotate the reported coordinate points.

```text
ts_calibrate -r 0    // Normal
ts_calibrate -r 1    // 90 degrees
ts_calibrate -r 2    // 180 degrees
ts_calibrate -r 3    // 270 degrees
```

## Solution

1. Set the following environment variables:

```text
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$PWD
export QT_QPA_PLATFORM='linuxfb:fb=/dev/fb0:size=800x1280:mmsize=175x270:offset=0x0:rotation=270'
export QT_QPA_FB_DISABLE_INPUT=1
export  QT_QPA_GENERIC_PLUGINS=TsLib
export QT_QPA_FB_TSLIB=1
export QT_QPA_PLATFORM_PLUGIN_PATH=/usr/lib/qt/plugins
export TSLIB_TSDEVICE=/dev/input/event0
export TSLIB_CALIBFILE=/etc/pointercal
export TSLIB_PLUGINDIR=/usr/lib/ts
export TSLIB_FBDEVICE=/dev/fb0
export TSLIB_CONFFILE=/etc/ts.conf
export TSLIB_CONSOLEDEVICE=none
```

2. Rotate the touch calibration:

```text
ts_calibrate -r 3
```
