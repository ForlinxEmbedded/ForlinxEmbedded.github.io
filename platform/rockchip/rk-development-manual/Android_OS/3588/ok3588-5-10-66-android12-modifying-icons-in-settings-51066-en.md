# OK3588 5.10.66 Android 12 Modifying Icons in Settings

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/03/2026 | V1.0 | Initial release |

## Overview

This guide provides a method to modify the icons in Settings.

The icons in Settings are shown below, using Network as an example.

![Settings icons with Network as an example](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-5-10-66-android12-modifying-icons-in-settings-51066-en/1769823368421_15a83992_6870_49cb_bc7e_496abe51b008.png)

You can first search for the text to find the relevant string file.

```plain
source build/envsetup.sh
resgrep "Ethernet 0"
```

The text location is shown below.

![Location of the text in the string file](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-5-10-66-android12-modifying-icons-in-settings-51066-en/1769823904334_8f4fdbd2_f1ae_4925_a0b4_9f2f70c39090.png)

Search to find where the title file is referenced.

```plain
resgrep "ethernet_settings_title"
```

![Location where the title file is referenced](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-5-10-66-android12-modifying-icons-in-settings-51066-en/1769824621392_4c7468a7_72ae_4f36_bf4e_b079efc43890.png)

You can look for the relevant XML. The one found here is `./packages/apps/Settings/res/xml/network_and_internet.xml`.

The relevant icon is located as shown below.

![Icon definition in the network settings XML](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-5-10-66-android12-modifying-icons-in-settings-51066-en/1769824830139_e6674e7b_68e3_4910_937f_46e2922ac1ff.png)

```plain
vi packages/apps/Settings/res/drawable/ic_ethernet.xml
```

After modification, you can build it separately.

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

PNG to SVG: [convertio.co](https://convertio.co/zh/download/edf9ea5f14401c26a9d8a7b7d3f72e98966ca9/)

For converting SVG to XML, see the Android Studio conversion in [this Forlinx guide](https://forlinx-book.yuque.com/rh74yu/rkword/oq1ggrg4lp1lukkr), or use the online converter [lzltool.cn/svg2android](https://lzltool.cn/svg2android).

The final result is shown below.

![Final result of the modified Settings icon](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-5-10-66-android12-modifying-icons-in-settings-51066-en/1769825369754_05ef1792_50c6_4ccb_a678_dfc188bcbf47.png)
