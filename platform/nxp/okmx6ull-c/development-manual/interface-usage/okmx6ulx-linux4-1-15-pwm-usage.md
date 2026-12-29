# OKMX6ULx Linux 4.1.15 PWM Usage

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

## Overview

This document describes how to use PWM on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. PWM Multiplexing

The CPU can output up to eight PWM channels by default. PWM1 is used for the backlight by default. Here `GPIO1_IO04` is multiplexed as PWM3 to out-

put a 2.4 kHz square wave.

The driver is loaded by default; its path is `drivers/pwm/pwm-imx.c`.

Modify the top-level device tree file `imx6ull.dtsi`, mainly to change the clock source

```text
pwm3: pwm@02088000 {
compatible = "fsl,imx6ul-pwm", "fsl,imx27-pwm";
reg = <0x02088000 0x4000>;
interrupts = <GIC_SPI 85 IRQ_TYPE_LEVEL_HIGH>;
clocks = <&clks IMX6UL_CLK_DUMMY>,
<&clks IMX6UL_CLK_DUMMY>;
clock-names = "ipg", "per";
#pwm-cells = <2>;
};
```

to:

```text
pwm3: pwm@02088000 {
compatible = "fsl,imx6ul-pwm", "fsl,imx27-pwm";
reg = <0x02088000 0x4000>;
interrupts = <GIC_SPI 85 IRQ_TYPE_LEVEL_HIGH>;
clocks = <&clks IMX6UL_CLK_PWM3>,
<&clks IMX6UL_CLK_PWM3>;
clock-names = "ipg", "per";
#pwm-cells = <2>;
};
```

This document involves pin multiplexing and requires device tree modification. Refer to [Kernel and Device Tree Modification](https://forlinx-book.yuque.com/okypkp/okmx6ull-s/mnpbcfqz3qd0aehm) to confirm the device tree in use.

```text
&pwm3 {
    pinctrl-names = "default";
    pinctrl-0 = <&pinctrl_pwm3>;
    status = "okay";
};
```

Add a node under `iomux`:

```text
pinctrl_pwm3: pwm3grp {
      fsl,pins = <
            MX6UL_PAD_GPIO1_IO04__PWM3_OUT  0x110b0
            >;
}
```

Remove or comment out other multiplexing configurations of `GPIO1_IO04`.

```text
tsc
```

Compile the device tree, replace the device tree on the development board, and select this device tree.

After the board boots, enter the following at the command line:

```text
root@imx6ulevk:~#  echo 0 > /sys/class/pwm/pwmchip2/export
root@imx6ulevk:~#  echo 1 >/sys/class/pwm/pwmchip2/pwm0/enable
root@imx6ulevk:~#  echo 416667 > /sys/class/pwm/pwmchip2/pwm0/period
root@imx6ulevk:~#  echo 208333 > /sys/class/pwm/pwmchip2/pwm0/duty_cycle
```

At this point, `GPIO1_IO04` outputs a 2.4 kHz square wave.

To output a 1 kHz square wave, use the following command:

```text
root@imx6ulevk:~# echo 1000000 > /sys/class/pwm/pwmchip2/pwm0/period
root@imx6ulevk:~# echo 500000 > /sys/class/pwm/pwmchip2/pwm0/duty_cycle
```

Test method:

Locate the `GPIO1_IO04` pin on the SoM; its pin number is 66.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-pwm-usage/1722043024792_12d33ef8_62ef_488e_8f6a_812bb490a74b.png)

Find where pin 66 is routed on the baseboard and measure it with an oscilloscope to check the PWM frequency.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-pwm-usage/1722043054594_82428775_db94_41a6_aecd_1e9158d27362.png)

On the Forlinx 6ULL-S baseboard, this pin is routed to pin 1 of `P16`.
