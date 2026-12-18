# OK3588 Android 12 Modifying the Icons in Settings

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Overview

The icons in Settings are shown below, using the Network option as an example.

![Network icon in Settings](https://cdn.nlark.com/yuque/0/2026/png/45411062/1769823368421-15a83992-6870-49cb-bc7e-496abe51b008.png)

You can first search for the text to locate the relevant string file.

```plain
source build/envsetup.sh
resgrep "以太网0"
```

## Locating the Icon Resource

The text location is shown below.

![Text location for the icon label](https://cdn.nlark.com/yuque/0/2026/png/45411062/1769823904334-8f4fdbd2-f1ae-4925-a0b4-9f2f70c39090.png)

Search to find where the title file is referenced.

```plain
resgrep "ethernet_settings_title"
```

![Search results for the title reference](https://cdn.nlark.com/yuque/0/2026/png/45411062/1769824621392-4c7468a7-72ae-4f36-bf4e-b079efc43890.png)

Look for the relevant XML file.

The one found here is `./packages/apps/Settings/res/xml/network_and_internet.xml`.

The icon is located as shown below.

![Icon definition in the XML file](https://cdn.nlark.com/yuque/0/2026/png/45411062/1769824830139-e6674e7b-68e3-4910-937f-46e2922ac1ff.png)

```plain
vi packages/apps/Settings/res/drawable/ic_ethernet.xml
```

## Rebuilding and Flashing

After making the changes, you can build the module separately.

```plain
 ./prebuilts/build-tools/linux-x86/bin/ninja -f out/combined-ok3588_c.ninja Settings -j32
```

Push the generated `out/target/product/ok3588_c/system_ext/priv-app/Settings/Settings.apk` to the board.

```plain
adb root
adb remount
adb push Settings.apk /system_ext/priv-app/Settings/Settings.apk
adb reboot
```

## Converting the Icon Image

- PNG to SVG: [https://convertio.co/zh/download/edf9ea5f14401c26a9d8a7b7d3f72e98966ca9/](https://convertio.co/zh/download/edf9ea5f14401c26a9d8a7b7d3f72e98966ca9/)
- For SVG-to-XML conversion, refer to the Android Studio conversion steps in [this guide](https://forlinx-book.yuque.com/rh74yu/rkword/oq1ggrg4lp1lukkr), or use the online converter at [https://lzltool.cn/svg2android](https://lzltool.cn/svg2android).

The final result is shown below.

![Final modified icon in Settings](https://cdn.nlark.com/yuque/0/2026/png/45411062/1769825369754-05ef1792-50c6-4ccb-a678-dfc188bcbf47.png)
