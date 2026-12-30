# OK527 UART Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK527 platforms running Linux 5.15. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

Date: 25/09/2025

## UART Multiplexing

This test is based on the OK527-C&OK527N-C Linux 5.15.147 + Qt 5.15.8 user documentation.

### Introduction

In the serial test chapter of the user manual, only two UARTs are enabled by default. This document briefly describes how to reconfigure SPI pins as UARTs.

### Modification Method

As mentioned in the manual, check the pin multiplexing table in the hardware documentation. The pins used by the two UARTs, PJ20, PJ21, PJ22, and PJ23, are already used by `spi0`.

Open the device tree `kernel/linux-5.15/arch/arm64/boot/dts/allwinner/OKT527-C-Common.dtsi` and check the `uart2` and `uart3` pin configurations below:

```text
uart2_pins_a: uart2_pins@0 {
        pins = "PJ21", "PJ20";
        function = "uart2";
};

uart2_pins_b: uart2_pins@1 {
pins = "PJ21", "PJ20";
function = "gpio_in";
};

uart3_pins_a: uart3_pins@0 {
pins = "PJ22", "PJ23";
function = "uart3";
};

uart3_pins_b: uart3_pins@1 {
pins = "PJ22", "PJ23";
function = "gpio_in";
};
```

We have already added the UART2 and UART3 pins according to the pin multiplexing table, and `uart2` and `uart3` are also registered.

```text
&uart2 {
        pinctrl-names = "default", "sleep";
        pinctrl-0 = <&uart2_pins_a>;
        pinctrl-1 = <&uart2_pins_b>;
        status = "disabled";
};

&uart3 {
pinctrl-names = "default", "sleep";
pinctrl-0 = <&uart3_pins_a>;
pinctrl-1 = <&uart3_pins_b>;
status = "disabled";
};
```

Change the `status` of both UARTs from `disabled` to `okay` to enable them.

In addition, because these pins are already used by `spi0`, disable `spi0` so that each pin is multiplexed to only one function. Find the `spi0` registration:

```text
&spi0 {
    pinctrl-names = "default", "sleep";
    pinctrl-0 = <&spi0_pins_a>;
    pinctrl-1 = <&spi0_pins_b>;

// slave config
//sunxi,spi-bus-mode = <SUNXI_SPI_BUS_SLAVE>;
//sunxi,spi-cs-mode = <SUNXI_SPI_CS_AUTO>;
//sunxi,spi-num-cs = <1>;

status = "okay";
```

Change the `status` of `spi0` from `okay` to `disabled`; the pins will no longer be claimed by `spi0`.

Build the image and flash it; the UARTs can then be tested as TTL serial ports on P29 of the base board.
