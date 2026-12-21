# OK3568 4.19.193 Android 11 Changing the Screen Resolution

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/12/2023 | V1.0 | Initial release |

## Scope

This guide applies mainly to the OKT3568-C platform running the Android 11 operating system. Other platforms can also use it as a reference, but differences exist between platforms, so customers need to adapt the steps to their own use.

## Changing the Screen Resolution

This can be done with a command-line debugging tool.

Check the current screen resolution:

```text
console:/ $ wm size
```

Set the screen resolution to 400x800:

```text
console:/ $ wm size 400x800
```

Reset the screen resolution:

```text
console:/ $ wm size reset
```

![Screen resolution modification result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-changing-screen-resolution-en/1719473976655_eac608f7_065c_43b7_a3a4_bbfcb4d03cb7.png)
