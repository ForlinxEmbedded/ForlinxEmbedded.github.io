# OK3568 4.19.193 Android 11 Changing the Pixel Density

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

## Changing the Pixel Density

This can be done with a command-line debugging tool.

Check the current pixel density:

```text
console:/ $ wm density
```

Set the pixel density to 300 dpi:

```text
console:/ $ wm density 300
```

Reset the pixel density:

```text
console:/ $ wm density reset
```

![Pixel density modification result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-changing-pixel-density-en/1719473971415_462da95a_9863_498d_90b8_3c4644cfa22b.png)
