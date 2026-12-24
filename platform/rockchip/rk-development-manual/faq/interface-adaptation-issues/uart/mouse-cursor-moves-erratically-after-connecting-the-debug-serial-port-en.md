# Mouse Cursor Moves Erratically After Connecting the Debug Serial Port

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/02/2025 | V1.0 | Initial release |


## Cause

The mouse cursor moves erratically because the PC misidentifies the debug serial signal as mouse input.

## Solution

While the cursor is moving erratically, **power off only the development board; do not unplug the debug cable.**

Open Device Manager on the PC. An additional mouse device appears:

![Extra mouse device in Device Manager](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/mouse-cursor-moves-erratically-after-connecting-the-debug-serial-port-en/1740367215783_b1946759_cf88_4017_a634_3c5c039ef880.png)

Right-click it and open Properties. The port of the newly added mouse device corresponds to the COM port of the development board:

![Mouse device properties showing COM port](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/mouse-cursor-moves-erratically-after-connecting-the-debug-serial-port-en/1740367248649_34d316ab_904c_4d9b_ab26_ab4163c478e8.png)

Disable this device, then power the development board back on. The mouse cursor will no longer move erratically.

![Disabling the virtual mouse device](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/mouse-cursor-moves-erratically-after-connecting-the-debug-serial-port-en/1740367446278_12a61916_33c6_4afa_aaaa_c7a15bae6692.png)
