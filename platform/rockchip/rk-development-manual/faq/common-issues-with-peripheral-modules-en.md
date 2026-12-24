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

![TCA6424 internal circuit](https://cdn.nlark.com/yuque/0/2026/png/34340616/1790561631958-ff7da8e1-fcab-453f-9567-716dc030e970.png)

![TCA6424 datasheet detail](https://cdn.nlark.com/yuque/0/2026/png/34340616/1790565305281-3ac24d68-f4c3-4510-b304-9b0d92726850.png)

![Carrier board IO expander schematic](https://cdn.nlark.com/yuque/0/2026/png/34340616/1790565415626-4f9683cd-c237-4b5b-bf5e-4c289c95907e.png)
