# OK3568 4.19.193 Android 11 Tablet Is Starting Prompt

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

## Tablet Is Starting Prompt

### 1. Removing the Tablet Is Starting Prompt at Boot

Modify the file at the following path:
![File path](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-tablet-is-starting-prompt-en/1719473996795_0ba53b15_53b1_4ff3_b1c7_b269bac93dd3.png)

After commenting out the code shown below, the "Tablet is starting" prompt at boot is removed.
![Commenting out the code](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-tablet-is-starting-prompt-en/1719473996988_0e03e73a_061e_4a31_8952_1ccef105d949.png)

### 2. Modifying the Tablet Is Starting Prompt at Boot

Modify `/OK3568-android11-source/frameworks/base/core/res/res/values-zh-rCN/strings.xml`.

At line 1194: `<string name="android_start_title" product="tablet" msgid="4429767260263190344">"Tablet is starting..."</string>`

Simply modify the text.
![Modifying the string](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-tablet-is-starting-prompt-en/1719473997226_fdfb75ca_3fa8_4a88_acbd_5e51a25e7cda.png)
