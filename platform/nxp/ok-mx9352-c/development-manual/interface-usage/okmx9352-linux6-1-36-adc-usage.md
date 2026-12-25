# OKMX9352 Linux 6.1.36 ADC Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2023 | V1.0 | Initial Version |

## Overview

This document describes how to use the ADC on the OKMX93xx series development board.

## 1. ADC Usage

Taking ADC0 as an example:

```plain
root@ok-mx93:~# cat /sys/bus/iio/devices/iio\:device0/in_voltage_scale
0.439453125
root@ok-mx93:~# cat /sys/bus/iio/devices/iio\:device0/in_voltage0_raw
3327
```

After entering the commands above, the terminal outputs the value corresponding to ADC channel 0.

`voltage_scale` represents the voltage value per unit of the measured value. On FETMX93 series products, the ADC reference voltage is 1.8 V with 12-bit resolution, that is, 0–4095:

```plain
voltage_scale = 1.8 * 1000 / 4096 = 0.439453125
```

**Formula for the actual voltage: voltage = voltage_scale * voltage_raw**

**0.439453125 * 3327 ≈ 1462 mV**

The test method for the other three ADC channels is the same.
