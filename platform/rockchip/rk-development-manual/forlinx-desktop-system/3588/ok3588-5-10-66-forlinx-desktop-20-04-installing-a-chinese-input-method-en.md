# OK3588 5.10.66 Forlinx Desktop 20.04 Installing a Chinese Input Method

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/04/2026 | V1.0 | Initial release |


## Overview

Manually install a Chinese input method on OK3588 5.10.66 Forlinx Desktop 20.04 using an external display.

## Procedure

### 1. Network Connection

Connect the board to the network; this example uses Ethernet:

```text
root@ok3588:~# vi /etc/network/interfaces.d/eth0
root@ok3588:~# ip addr flush dev eth0
root@ok3588:~# systemctl restart networking.service
```text
### 2. Display Operations

![Screen step 1](https://cdn.nlark.com/yuque/0/2026/png/60079601/1777538669494-5aa04a71-4283-4483-a6c3-c840087c190e.png)

![Screen step 2](https://cdn.nlark.com/yuque/0/2026/png/60079601/1777538706555-a2e37911-8dc1-476f-9599-31409990daf7.png)

![Screen step 3](https://cdn.nlark.com/yuque/0/2026/png/60079601/1777538802412-3bd53c99-34a1-4aac-951c-5de8951f1e9d.png)

![Screen step 4](https://cdn.nlark.com/yuque/0/2026/png/60079601/1777538856426-f17f13d1-c147-4a61-8378-a3b02fe5e550.png)

![Screen step 5](https://cdn.nlark.com/yuque/0/2026/png/60079601/1777538897236-10755ea3-7baf-4d68-ba72-de3a024fb9b2.png)

Enter the password `forlinx`:

![Password prompt](https://cdn.nlark.com/yuque/0/2026/png/60079601/1777538933599-26dd9791-86c1-4a7b-a5ad-f69a6dda65c2.png)

Wait for the download to complete:

![Download complete](https://cdn.nlark.com/yuque/0/2026/png/60079601/1777538959735-d3e928ed-3787-4a95-850f-05734d13bfb3.png)

**Reboot the development board!**

![Reboot step](https://cdn.nlark.com/yuque/0/2026/png/60079601/1777539067851-f17ddca4-1035-4450-a417-b09c3ee55513.png)

![Input method installed](https://cdn.nlark.com/yuque/0/2026/png/60079601/1777539116171-65d7e04c-a49f-46ad-a7cf-d37d6dffa158.png)

Installation successful:

![Input method added](https://cdn.nlark.com/yuque/0/2026/png/60079601/1777539128704-82ef5007-5e9b-4a1f-94e8-35df189aa1ba.png)

Select it to enter Chinese text:

![Selecting the Chinese input method](https://cdn.nlark.com/yuque/0/2026/png/60079601/1777539171087-e638e8ef-fd93-4a7a-83ee-6340cb6f2959.png)

> **Note:** An external keyboard is recommended; touch typing automatically generates text and is difficult to control.
