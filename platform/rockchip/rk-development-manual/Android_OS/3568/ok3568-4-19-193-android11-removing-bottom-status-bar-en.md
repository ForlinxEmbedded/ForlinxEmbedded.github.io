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
![dimens.xml](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719474011663-039bf620-ea0b-4792-a679-151a81890ccf.png)
