# OK3568 4.19.193 Android 11 Enabling and Disabling SELinux Mode

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Enabling and Disabling SELinux Mode

Modify `/OK3568-android11-source/device/rockchip/common/BoardConfig.mk`:

```makefile
BOARD_SELINUX_ENFORCING ?= false   # disables SELinux mode
BOARD_SELINUX_ENFORCING ?= true    # enables SELinux mode
```
