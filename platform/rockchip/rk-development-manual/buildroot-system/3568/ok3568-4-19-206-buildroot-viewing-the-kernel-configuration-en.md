# OK3568 4.19.206 Buildroot Viewing the Kernel Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Kernel Configuration View

The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

Open the development board debugging tool and enter the following command

```text
[master@ok3568:/]# zcat /proc/config.gz  | grep CONFIG_BONDING		//Check whether the kernel is configuredBONDING
[master@ok3568:/]# zcat /proc/config.gz  | grep NETDEVICES				//Check whether the kernel is configuredNETDEVICES
CONFIG_NETDEVICES=y								//Already configured
```
