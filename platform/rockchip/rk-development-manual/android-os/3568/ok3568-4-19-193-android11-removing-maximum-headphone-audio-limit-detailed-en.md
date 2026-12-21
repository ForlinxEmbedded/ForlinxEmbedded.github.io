# OK3568 4.19.193 Android 11 Removing the Maximum Headphone Audio Limit

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/11/2024 | V1.0 | Initial release |

## Overview

This guide describes how to remove the maximum headphone audio limit on Android.

The maximum headphone audio limit and safety warning function on Android are defined in `config.xml` under `OK3568-android11-source/frameworks/base/core/res/res/values`:

```plain
forlinx@ubuntu18:~/3568-anroid/OK3568-android11-source$ cd frameworks/base/core/res/res/values/
forlinx@ubuntu18:~/3568-anroid/OK3568-android11-source/frameworks/base/core/res/res/values$ vi config.xml
```

Approximately lines 2422 to 2426.

```plain
2422     <!-- Whether safe headphone volume is enabled or not (country specific). -->		//safe-volume feature
2423     <bool name="config_safe_media_volume_enabled">false</bool>					//Change the Boolean value from true to false
2424
2425     <!-- Whether safe headphone volume warning dialog is disabled on Vol+ (operator specific). -->		//safe-volume dialog
2426     <bool name="config_safe_media_disable_on_volume_up">false</bool>		//Change the Boolean value from true to false
```

The result after modification is shown below.
![Modified configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-removing-maximum-headphone-audio-limit-detailed-en/1725502334499_f280b798_42ff_46d3_92ed_712650e39e7b.png)

Save and exit, perform a full build, and flash the generated `update.img` to the development board.
