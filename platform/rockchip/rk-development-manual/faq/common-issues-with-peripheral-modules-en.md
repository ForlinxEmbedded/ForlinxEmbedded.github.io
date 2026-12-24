# Common Issues with Peripheral Modules

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## Overview

This document describes common issues with peripheral modules.

### Q: When a GPIO pin of the TCA6424 I2C IO expander is configured as an input, a high input is read correctly, but when pulled low the input alternates between 0 and 1.

A: According to the TCA6424 datasheet and driver, the chip does not have internal pull-up or pull-down resistors (see below). Forlinx carrier boards use the TCA6524 by default, which does support configurable internal pull-ups and pull-downs. The updated schematic applies to V1.4 Beta and later versions.

![TCA6424 internal circuit](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/common-issues-with-peripheral-modules-en/1790561631958_ff7da8e1_fcab_453f_9567_716dc030e970.png)

![TCA6424 datasheet detail](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/common-issues-with-peripheral-modules-en/1790565305281_3ac24d68_f4c3_4510_b304_9b0d92726850.png)

![Carrier board IO expander schematic](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/common-issues-with-peripheral-modules-en/1790565415626_4f9683cd_c237_4b5b_bf5e_4c289c95907e.png)
