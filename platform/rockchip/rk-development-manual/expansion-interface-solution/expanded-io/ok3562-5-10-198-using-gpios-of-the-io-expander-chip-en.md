# OK3562 5.10.198 Using GPIOs of the IO Expander Chip

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2026/03/09 | V1.0 | Initial release |

## Overview

Guide to Using GPIOs of the IO Expander Chip on the OK3562 5.10.198

## 1. Chip Information
Chip model: PCAL6524HEAZ

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/expanded-io/ok3562-5-10-198-using-gpios-of-the-io-expander-chip-en/d25_img001.png)

## 2. Device Tree Information
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/expanded-io/ok3562-5-10-198-using-gpios-of-the-io-expander-chip-en/d25_img002.png)

## 3. Usage
System GPIO number = base + chip pin offset

base = 487

The PCAL6524 has 24 pins arranged in logical order:

+ P00 = GPIO 0 → system GPIO 487
+ P01 = GPIO 1 → system GPIO 488
+ P02 = GPIO 2 → system GPIO 489
+ ...
+ P07 = GPIO 7 → system GPIO 494
+ **P10 = GPIO 8 → system GPIO 495**
+ P11 = GPIO 9 → system GPIO 496
+ P12 = GPIO 10 → system GPIO 497
+ ...
+ P17 = GPIO 15 → system GPIO 502
+ P20 = GPIO 16 → system GPIO 503
+ ...
+ P27 = GPIO 23 → system GPIO 510

To control pin P10, use the following method:

```shell
echo 495 > /sys/class/gpio/export
echo out > /sys/class/gpio/gpio495/direction
echo 0 > /sys/class/gpio/gpio495/value
echo 1 > /sys/class/gpio/gpio495/value
```
