# OKMX9352 Linux 6.1.36 GPIO Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

> **Note:** Please refer to [Kernel and Device Tree Modification](../kernel-device-tree/okmx9352-linux6-1-36-kernel-and-device-tree-modification.md) to confirm which device tree you are using.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2023 | V1.0 | Initial Version |

## Overview

This document describes how to use GPIO on the OKMX93xx series development board, covering native GPIO usage and the expanded GPIO solution.

## 1. Native GPIO Usage

### 1.1 Multiplexing GPIO

1. In this example, `SD2_DATA01` is used as a GPIO.

2. First, search in `OKMX93-linux-kernel/arch/arm64/boot/dts/freescale/imx93-pinfunc.h`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870132797_87f9755f_c355_45f8_80d2_b69323bab593.png)

The specific parameters are not explained here; refer to the corresponding registers in `imx93RM_RevD_alpha_customer.pdf`.

3. Add the multiplexed GPIO pin in `iomux` in the device tree:

Device tree: `OKMX93-linux-sdk/OKMX93-linux-kernel/arch/arm64/boot/dts/freescale/OK-MX93-C.dts`

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870133082_3a08f1a2_cce6_4db0_a65b_10d7ea63335e.png)

4. Add the `pinctrl_gpio1` pin multiplexing configuration:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870133289_ab393787_995c_4578_89f5_6297f9479678.png)

   Also search the device tree for the pin name `MX93_PAD_SD2_DATA1` to check whether it is multiplexed for another function elsewhere:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870133527_12d3b0f9_a306_4da6_a05c_8cf320ae9a0a.png)

   The pin is multiplexed as `USDHC2`. Search for `pinctrl_usdhc2` and mask out the `USDHC2` function:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870133787_f2d55eab_500d_4d99_95a4_6d355c7411fa.png)

5. Compile the device tree, replace the device tree file, and update it.

### 1.2 Operating GPIO

#### 1.2.1 Using the gpiod Tools

1. List all GPIO devices:

```plain
root@ok-mx93:~# gpiodetect
gpiochip0 [43810080.gpio] (32 lines)
gpiochip1 [43820080.gpio] (32 lines)
gpiochip2 [43830080.gpio] (32 lines)
gpiochip3 [47400080.gpio] (32 lines)
```

2. From the device tree pin configuration, the corresponding GPIO is `gpio@43820080` in the device tree, that is, `gpiochip1`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870133976_6e6b74d6_514b_4439_938c_f2b13450e270.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870134168_dde432f0_fc29_403c_9ece_55d2770539e4.png)

The specific mapping is as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870134339_069b9deb_d5bb_41ab_be34_27774a2b6a96.png)

3. Use the following command to see which GPIOs are currently in use:

```plain
root@ok-mx93:~# gpioinfo 1
gpiochip1 - 32 lines:
	line   0:      unnamed       unused   input  active-high
	line   1:      unnamed       unused   input  active-high
	line   2:      unnamed       unused   input  active-high
	line   3:      unnamed       unused   input  active-high
	line   4:      unnamed       unused  output  active-high
	line   5:      unnamed       unused   input  active-high
	line   6:      unnamed       unused   input  active-high
	line   7:      unnamed "regulator-usdhc2" output active-high [used]
	line   8:      unnamed       unused   input  active-high
	line   9:      unnamed       unused   input  active-high
	line  10:      unnamed       unused   input  active-high
	line  11:      unnamed       unused   input  active-high
	line  12:      unnamed       unused   input  active-high
	line  13:      unnamed       unused   input  active-high
	line  14:      unnamed       unused   input  active-high
	line  15:      unnamed       unused   input  active-high
	line  16:      unnamed       unused   input  active-high
	line  17:      unnamed       unused   input  active-high
	line  18:      unnamed       unused   input  active-high
	line  19:      unnamed       unused   input  active-high
	line  20:      unnamed       unused   input  active-high
	line  21:      unnamed       unused   input  active-high
	line  22:      unnamed       unused   input  active-high
	line  23:      unnamed       unused   input  active-high
	line  24:      unnamed       unused  output  active-high
	line  25:      unnamed       unused  output  active-high
	line  26:      unnamed       unused   input  active-high
	line  27:      unnamed       "key1"   input   active-low [used]
	line  28:      unnamed       unused   input  active-high
	line  29:      unnamed       unused   input  active-high
	line  30:      unnamed       unused   input  active-high
	line  31:      unnamed       unused   input  active-high
```

4. Output mode

   Use the following command to set the GPIO high. Measure it with a multimeter; a high level indicates a successful GPIO test:

```plain
root@ok-mx93:~# gpioset gpiochip1 4=1
```

   Use the following command to set the GPIO low. Measure it with a multimeter; a low level indicates a successful GPIO test:

```plain
root@ok-mx93:~# gpioset gpiochip1 4=0
```

   Checking with `gpioinfo` shows that `line 4` is in `output` state:

```plain
root@ok-mx93:~# gpioinfo 1
gpiochip1 - 32 lines:
	........
line   4:      unnamed       unused   output  active-high
    .......
```

5. Input mode

   Use the following command to set the GPIO as input and read its current level:

```plain
root@ok-mx93:~# gpioget gpiochip1 4
0
```

   Checking with `gpioinfo` shows that `line 4` is in `input` state:

```plain
root@ok-mx93:~# gpioinfo 1
gpiochip1 - 32 lines:
	........
line   4:      unnamed       unused   input  active-high
    .......
```

6. Interrupt mode

   Use the following command to monitor GPIO interrupts:

```plain
root@ok-mx93:~# gpiomon gpiochip1 4
```

   Ground the pin:

```plain
root@ok-mx93:~# event: FALLING EDGE offset: 4 timestamp: [    1506.329421425]
```

   Disconnect the ground:

```plain
root@ok-mx93:~# event:  RISING EDGE offset: 4 timestamp: [    1506.329434716]
```

   Checking with `gpioinfo` shows that `line 4` is in `input` state:

```plain
root@ok-mx93:~# gpioinfo 1
gpiochip1 - 32 lines:
	........
line   4:      unnamed       unused   input  active-high
    .......
```

#### 1.2.2 Using a C Language Example

On i.MX93, the legacy sysfs GPIO interface (`/sys/class/gpio`) has been deprecated and replaced by the GPIO character device API, `libgpiod`.

The following example uses the button (K1) and LED (D6) on the development board.

1. Modify the device tree.

   Path: `OKMX93-linux-sdk/OKMX93-linux-kernel/arch/arm64/boot/dts/freescale/OK-MX93-C.dts`

   First, comment out the default `led-1` and `keys` nodes to avoid conflicts:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870134561_9796033d_f7d7_4a00_a618_898d00111184.png)

   Add the `gpio_key` node below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870134769_3eaa3f39_28fd_4ef8_87bf_4010fff4dfed.png)

   Modify `pinctrl_gpio_key` to add the LED pin multiplexing.

   Pin used by the button: `MX93_PAD_CCM_CLKO2__GPIO3_IO27`

   Pin used by the LED: `MX93_PAD_CCM_CLKO3__GPIO4_IO28`

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870135008_fa2f31da_f2da_4f26_9640_8cd2a9cdf0c7.png)

   Save and exit, then rebuild the device tree. After compilation, re-flash `OK-MX93-C.dtb`.

2. Compile the test source code.

   Copy `gpiotest.c`, `gpio-toggle.c`, and `lib.tar.bz2` from the `Libgpiod` test source directory to the development environment:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870135227_f199e310_6090_43ce_aa60_f4253b7f98fe.png)

   Extract `lib.tar.bz2` in the current directory; it contains `gpiod.h` and the `libgpiod` library files used during compilation:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870135423_4ea584d3_ead5_472a_8615_97e86baeabab.png)

   **Example 1: Toggle the LED on and off every 1 second**

   Cross-compile `gpio-toggle.c`:

   (1) Set the environment variables (note the space after the dot):

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870135672_0ceef33a_1c34_48f0_a0c3_e10591379781.png)

   (2) Cross-compile:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870135884_79068eb8_c169_481a_a158_f98b1df4a511.png)

   (3) Copy the executable `gpio-toggle` to the development board.

   (4) Run it; you can see LED (D6) on for 1 second and off for 1 second:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870136099_1dad1658_7477_4b6a_9b3a_a20418cc086e.png)

   Here the input parameters `2` and `28` mean `gpiochip2 line 28`.

   **Example 2: Button toggles the LED state on each press**

   Cross-compile `gpio-test.c`:

   (1) Set the environment variables (note the space after the dot):

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870136410_df2e4fed_f32c_42ad_ac91_6fd606ea7c3b.png)

   (2) Cross-compile:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870136576_9135540d_6760_4389_a152_cf48b4b6095d.png)

   (3) Copy the executable `gpio-test` to the development board.

   (4) Run it; each press of the button toggles the LED state once:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870136790_78502c13_f6bc_4e58_97b3_7b220d870b84.png)

   Here the input parameters `1` and `27` mean `gpiochip1 line 27`, and `2` and `28` mean `gpiochip2 line 28`.

## 2. Expanded GPIO Solution

The PCAL6524 is a 24-bit general-purpose I/O expander with an I2C interface. For details, refer to `NXP1-PCAL6524HE.pdf`.

The PCAL6524 is not soldered on the default development board; to use this solution, the module must be soldered onto the hardware.

In the following test, the PCAL6524 is connected to `i2c3` and uses `GPIO_IO1` as the interrupt pin (if another pin is selected for the interrupt, make the corresponding adjustment). Configuration and test procedure (path: `OKMX93-linux-sdk/OKMX93-linux-kernel/arch/arm64/boot/dts/freescale/OK-MX93-C.dts`):

1. Add the `pcal6524` node under `i2c3`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870187922_9fe23c8f_9e8b_41c6_b235_5fa8d856dd17.webp)

2. Add `pinctrl_pcal6524` under the `&iomuxc` node:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870188128_d2eddf49_55a9_4ce3_ab6e_4ce093301827.webp)

3. Comment out the previous pin multiplexing to avoid reference conflicts:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870188336_81cbc4e3_05c1_4dde_a4be_22062c21ddcc.webp)

4. Compile the device tree, replace the device tree file, and re-flash.

5. Check the GPIO devices with `gpiodetect`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-gpio-usage/1718870188536_a6cb8d7b_760e_4f62_b27c_1d89397cda4c.webp)

   You can see that `gpiochip4` with 24 lines has been added. For test methods, refer to section "1.1 Multiplexing GPIO".
