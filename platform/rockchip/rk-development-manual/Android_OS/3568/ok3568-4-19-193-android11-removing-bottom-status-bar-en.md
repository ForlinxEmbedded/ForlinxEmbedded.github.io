# OK3568 4.19.193 Android 11 Removing the Bottom Status Bar

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Scope

This guide applies mainly to the OKT3568-C platform running Android 11. Other platforms can also use it as a reference, but differences exist between platforms, so customers need to adapt the steps to their own use.

## Removing the Bottom Status Bar

Set the status bar height to 0.

Open `frameworks/base/core/res/res/values/dimens.xml` and set `status_bar_height` to `0dp`.
![dimens.xml](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-removing-bottom-status-bar-en/1719474011663_039bf620_ea0b_4792_a679_151a81890ccf.png)
