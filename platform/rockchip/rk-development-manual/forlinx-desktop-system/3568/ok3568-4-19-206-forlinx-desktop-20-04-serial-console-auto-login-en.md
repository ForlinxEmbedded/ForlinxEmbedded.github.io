# OK3568 4.19.206 Forlinx Desktop 20.04 Serial Console Auto-Login

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2023/12/01 | V1.0 | Initial release |

## Overview

This document mainly applies to the Forlinx OK3568-C platform running Linux 4.19.206. Other platforms may also use it as a reference, but differences exist between platforms; customers should make the necessary modifications for their own use.

## 1. Serial Console Auto-Login
```c
sudo vi /lib/systemd/system/serial-getty\@.service
```

Change the user name in the following location (`forlinx` in the example) to the desired user name:

```ini
[Service]
ExecStart=-/sbin/agetty --autologin forlinx --keep-baud 115200,38400,9600 %I $TERM
Type=idle
Restart=always
```

Expected result:

![Image](d07_img001.png)
