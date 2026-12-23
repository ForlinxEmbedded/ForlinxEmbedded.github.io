# Using the GPS Function of 4G Modules Such as EC20, EC25, and EM05

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/09/2024 | V1.0 | Initial release |

## Overview

This article mainly introduces the use of the GPS function in 4G modules such as EC20, EC25, and EM05.

Using the GPS function requires a GNSS base on the EC20 module and a GPS antenna placed in a location with good signal.

## 1. Hardware Connections

Simply connect the GPS antenna and place the end of the antenna in an open, outdoor environment.

> **Note:**
>
> - **EC20 and EC25 modules require an active antenna;**
> - **EM05 requires the use of a passive antenna. For testing, the antenna used for 4G connectivity can be used as the GPS antenna;**
> - **The type of antenna used is related to the module design and cannot be mixed.**

## 2. Software Control

Use the command below to connect to the input interface first, then use the AT command to obtain location information.

Connect to the AT command test interface:

```shell
busybox microcom -s 9600 /dev/ttyUSB2
```

Enable GPS function:

```text
AT+QGPS=1
```

Return GPS information in the test interface:

```text
AT+QGPSLOC=0
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/4g5g/using-the-gps-function-of-4g-modules-such-as-ec20-ec25-and-em05-en/1721957209531_bf0760ff_5b7f_4ee0_9c3e_8a0cf9ec497a.png)

> **Note:** This method uses GNSS cold start positioning. Even with a strong signal, it takes over 30 seconds to obtain a position. If the signal is weak, the time required will be longer, or positioning may not be possible.
