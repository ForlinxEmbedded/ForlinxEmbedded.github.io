# OKMX6ULx Linux 4.1.15 ADC Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial Version |
| 27/12/2023 | V1.1 | Added introduction, method for enabling 10 ADC channels, and notes on multiplexing specific pins as ADC |
| 19/09/2024 | V1.2 | Restructured the document |

## Overview

This document describes how to use ADC on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. Using ADC

The i.MX6ULL supports 10 ADC channels with 12-bit resolution; the read value ranges from 0 to 4095, corresponding to 0 to 3.3 V. This document uses the four ADC channels for resistive touch as an example to describe ADC multiplexing and testing.

### 1.1 ADC Multiplexing

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042093204-b9f76bdb-6fa6-449b-9e3d-ca96bdfd609c.png)

As shown in the table above, the 6UL/6ULL platform supports 10 ADC functions, corresponding to `GPIO1_IO00` – `GPIO1_IO09`.

2. Add the `&adc1` node in the corresponding device tree

```text
&adc1 {
  pinctrl-names = "default";
  pinctrl-0 = <&pinctrl_adc1>;
  vref-supply = <&reg_vref_3v3>;
  status = "okay";
};
```

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1726732406736-6735e80c-ad2c-463f-ace1-650003ccbc49.png)

3. `pinctrl_adc1` is already configured in the default device tree

```text
pinctrl_adc1: adc1grp {
  fsl,pins = <
    MX6UL_PAD_GPIO1_IO01__GPIO1_IO01   0xb0
    MX6UL_PAD_GPIO1_IO02__GPIO1_IO02   0xb0
    MX6UL_PAD_GPIO1_IO03__GPIO1_IO03   0xb0
    MX6UL_PAD_GPIO1_IO04__GPIO1_IO04   0xb0
  >;
};
```

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1726732136706-fe40a008-3bb5-4efd-ad4f-c203391a1332.png)

4. Remove or disable other configurations that multiplex `GPIO1_IO01` – `GPIO1_IO04`

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1726732217298-602f510e-dbdc-40a9-80b9-a93bd3349f28.png)

5. Recompile the device tree and replace it.

### 1.2 ADC Test

2. Under `/sys/bus/iio/devices/iio:device0/`, `in_voltage0_raw` to `in_voltage9_raw` are generated, corresponding to `GPIO1_IO01` to `GPIO1_IO09`.

3. The command to read ADC data is as follows:

```text
root@fl-imx6ull:~# cat /sys/bus/iio/devices/iio\:device0/in_voltage1_raw
```

## 2. FAQ

### 2.1 Multiplexing Issues with GPIO1_IO08 and GPIO1_IO09

In addition, multiplexing the two pins `GPIO1_IO08` and `GPIO1_IO09` as ADC may cause problems: a value of 4095 is read when the pins are left floating. It is recommended to use other pins. If these two pins must be used, configure them using one of the following two methods:

Method 1:

When configuring `pinctrl_ADC1`, change the parameter to `0x80` to disable the GPIO output function

```text
MX6UL_PAD_GPIO1_IO08__GPIO1_IO08   0x80
```

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1726732787196-1da77d36-5240-425d-a586-756ba3dd37ac.png)

Method 2:

After configuring the ADC, set the corresponding GPIO to input mode at the command line. Taking `GPIO1_IO08` as an example, refer to the GPIO multiplexing application note for details; only the operation is described here:

```text
root@fl-imx6ull:~# echo 8 > /sys/class/gpio/export
root@fl-imx6ull:~# echo "in" > /sys/class/gpio/gpio8/direction
```

After setting the GPIO to input mode, the ADC function works normally when read again.

### 2.2 Changing the Number of ADC Channels

The i.MX6ULL supports 10 ADC channels, with 9 enabled by default, as found in the `.dtsi` file.

For OKMX6UL-C, open `imx6ul.dtsi`; for OKMX6ULL-S / OKMX6ULL-C, open `imx6ull.dtsi`. Under the `adc1` node you can find:

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1726733090361-b5725fd5-e3ea-40dd-bf9c-9d44be7244fa.png)

To increase the number of ADC channels to the maximum of 10, add one line in the device tree as follows:

```text
&adc1 {
  pinctrl-names = "default";
  pinctrl-0 = <&pinctrl_adc1>;
  num-channels = <10>;
  vref-supply = <&reg_adc1_vref>;
  status = "okay";
};
```
