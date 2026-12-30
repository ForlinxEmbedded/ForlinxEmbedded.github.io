# OK536x-C GPIO Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT536-C platforms running Linux 5.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This document introduces how to use GPIO on the OKT536-C development board; users can refer to it for operation.

## I. Configuring GPIO in the Kernel Stage

The pin used in this test is PD1, which can be used as a GPIO after disabling the display function. You may also use other pins using the same method: simply disable the pin's original function.

### 1. Modifying the Device Tree

vi okt536-c/linux-5.10-origin/OKT536-C-Common.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-gpio/1753320264377_6974c594_6b2a_4f4c_be6f_86676fd9b6bb.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-gpio/1755590920989_626c2e3e_04f9_44c6_893c_53c725348125.png)

#### 2. Modifying the Driver

Run `./build.sh menuconfig` in `okt536-linux-sdk` to open the graphical configuration interface, set `CONFIG_DRM` to `N`, then rebuild and package.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-gpio/1755591302142_a38a0dfe_f97b_4fa2_9e48_87038ab840f2.png)

Once the display function is disabled, the pins bound to it are released for use as regular GPIOs. The pins occupied by this interface can be found in `okt536-c/linux-5.10-origin/OKT536-C-Common.dtsi`; all of them can be used for regular GPIO testing.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-gpio/1753320954379_572f6bf1_7340_4ec0_9f1b_fab00156dcff.png)

## II. Test Method

Taking PD1 as an example:

GPIO number = `(n - 1) * 32 + x`

(Let A = 1, B = 2, etc.; in PD, D corresponds to 4, and `x` is 1.)

Therefore PD1 corresponds to `(4 - 1) x 32 + 1 = 97`.

For pins on an expander chip, the formula is: pin number = pin index on the chip + 488.

- **Setting PD1 as output**:

```text
echo 97 > /sys/class/gpio/export
echo out > /sys/class/gpio/gpio97/direction 
echo 1 > /sys/class/gpio/gpio97/value    # measure the voltage of PD1 with a multimeter, should be high
echo 0 > /sys/class/gpio/gpio97/value    # measure the voltage of PD1 with a multimeter, should be low
```

- **Setting PD1 as input**:

```text
echo 97 > /sys/class/gpio/export
echo in > /sys/class/gpio/gpio97/direction 	# set to input mode
```

- **Unexporting the GPIO:**

```text
echo 97 > /sys/class/gpio/unexport
```

## III. Multiplexing PG Group Pins

T536 PG-group pins enter sleep mode by default if no peripheral is connected, so they cannot output a high level.

Add the following modification to the device tree to configure the corresponding power domain `reg_bldo1` to be enabled automatically after boot instead of entering sleep mode.

Modification method:

File path: `okt536-c/linux-5.10-origin/OKT536-C-Common.dtsi`

```text
reg_bldo1: bldo1 {
				regulator-name = "axp2202-bldo1";
				regulator-min-microvolt = <500000>;
				regulator-max-microvolt = <3500000>;
				regulator-enable-ramp-delay = <1000>;
				regulator-always-on;  #add this line
				regulator-boot-on;    #add this line
			};
```
