# OK62xx-C GPIO Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK62xx platforms running Linux 6.1.33. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## 1. GPIO Multiplexing

### 1.1 Description of 62xx GPIO Signals

Refer to the CPU manual `SPRSP58_AM62x_DS_AI_2_16_2022`,

section **6.3.10 GPIO**, which states the following:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpio-usage/1718323649128_0996141c_6275_4821_af99_f255c1001f3f.png)

The GPIO signals of 6254 are divided into two main groups:

MAIN Domain and MCU Domain.

The MAIN Domain contains the A-core GPIOs, with two groups: GPIO0 (92 pins) and GPIO1 (52 pins).

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpio-usage/1718323649325_2797483e_3acf_4b82_ba1c_c1c3d8a0b4c0.png)

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpio-usage/1718323649524_e1df9779_0dfc_432c_a2bd_2a4b73297be1.png)

The MCU Domain contains the M-core GPIOs, with one group: GPIO0 (24 pins).

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpio-usage/1718323649799_2bb202f2_9d94_464c_b35a_063f969b6bae.png)

**6.2 Pin Attributes**

Describes the PADCONFIG register name and address that control each pin, as well as the attributes of each pin.

For example, pin B13 is named `SPI0_D0`, its register is `PADCONFIG112` at address `0x000F41C0`, and its multiplexed functions are listed below.

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpio-usage/1718323650007_081e7093_1c29_41ec_9a89_374ddbda0159.png)

Use `devmem2` to check the PAD register value.

```text
root@OK62xx:~# devmem2  0x000F41C0
/dev/mem opened.
Memory mapped at address 0xffff91040000.
Read at address  0x000F41C0 (0xffff910401c0): 0x00010007
```

For detailed information about PAD registers, refer to the CPU manual AM62x,

**5.1.2.3 Pad Configuration Register Functional Description**

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpio-usage/1718323650222_fdcf29ac_ad70_43b7_a801_82023f8d6728.png)

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpio-usage/1718323650545_2e6a9330_376c_4abf_853d_07ad32718ab5.png)

### 1.2 Device Tree Configuration

arch/arm64/boot/dts/ti/OK62xx.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpio-usage/1718323650810_83892583_bf03_4e9f_a6b8_e80c2fc48395.png)

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpio-usage/1718323651027_e190d6be_3413_43fe_8680_24cf2c8bb703.png)

Check GPIO usage in Linux:

```text
root@OK62xx:~# cat /sys/kernel/debug/gpio
gpiochip0: GPIOs 0-23, parent: platform/4201000.gpio, 4201000.gpio:
 gpio-16  (                    |MCUGPIO             ) in  hi ACTIVE LOW

gpiochip1: GPIOs 24-115, parent: platform/600000.gpio, 600000.gpio:
gpio-55  (                    |net-5g-rst          ) out lo ACTIVE LOW
gpio-62  (                    |RT9186              ) out lo
gpio-63  (                    |fixed-regulator-lvds) out lo
gpio-66  (                    |heartbeat           ) out lo
gpio-95  (                    |regulator-6         ) out lo

gpiochip2: GPIOs 116-167, parent: platform/601000.gpio, 601000.gpio:
gpio-132 (                    |led1                ) out lo
gpio-133 (                    |led2                ) out lo
gpio-134 (                    |led3                ) out lo
gpio-135 (                    |led4                ) out lo
gpio-138 (                    |fixed-regulator-rgb ) out lo
```

Check the base addresses of the GPIO groups in `arch/arm64/boot/dts/ti/k3-am62-main.dtsi`:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpio-usage/1718323651211_a3e3e749_e74a_4a09_bac3_497da31c1b46.png) The base address of the A-core GPIO0 group is `600000`.

As shown above, the sequence is arranged as follows: `gpiochip0` corresponds to M-core GPIO, `gpiochip1` corresponds to A-core GPIO group 0,

and `gpiochip2` corresponds to A-core GPIO group 1. The number preceding each group is its base address.

### 1.3 Controlling GPIO from User Space

**Method 1:**

Use the kernel `gpio-leds` driver.

```text
root@OK62xx:~# cd /sys/class/leds/
root@OK62xx:/sys/class/leds# ls
heartbeat  led1  led2  led3  led4  mmc0::  mmc1::  mmc2::
root@OK62xx:/sys/class/leds#
```

Enter one of the LEDs, for example `led1`:

```text
root@OK62xx:/sys/class/leds# cd led1/
root@OK62xx:/sys/class/leds/led1# ls
brightness  device  max_brightness  power  subsystem  trigger  uevent
```

By default, the device tree sets `trigger` to `timer`, so the LED blinks periodically.

You can change it to manual control.

```text
root@OK62xx:/sys/class/leds/led1# echo none > trigger  //change the mode to normal
root@OK62xx:/sys/class/leds/led1# echo 1 > brightness  //turn off
root@OK62xx:/sys/class/leds/led1# echo 0 > brightness  //turn on
root@OK62xx:/sys/class/leds/led1#
```

**Method 2:**

**Note: When using this method, configure the GPIO direction as `PIN_INPUT` in the device tree; otherwise, it may not be possible to control the I/O level from user space, and reading `value` with `cat` will always return zero. Configuring the pin as INPUT does not affect its use; set the direction as needed when exporting. This is a known TI vendor bug with no fix available yet.**

Use `/sys/class/gpio`. Note that with this method you do not need to configure an `leds` node in the device tree; configuring the pin is sufficient.

The following configures the `gpmc_ad15` pin as a GPIO:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpio-usage/1718323651402_383112d1_6b79_4952_99de_ae00fa3c6a58.png)

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpio-usage/1718323651596_d50431ee_1bcf_42c6_b2e4_f0405a9e756f.png)

After rebuilding the kernel, replace the corresponding device trees (54, 31, 32).

For the gpiochip calculation formula, refer to the group listing above from **`cat /sys/kernel/debug/gpio`**:

gpiochip0: GPIOs 0-23 gpiochip1: GPIOs 24-115 gpiochip2: GPIOs 116-167

The `MCU_GPIO0` group corresponds to `gpiochip0`.

The `MAIN_GPIO0` group corresponds to `gpiochip1` (`MAIN_GPIO*` is abbreviated as `GPIO0-*`).

The `MAIN_GPIO1` group corresponds to `gpiochip2`.

The `gpmc_ad15` pin is `gpio0_30` in the `MAIN_GPIO0` group, whose chip range is `gpiochip1: GPIOs 24-115`; thus the chip offset is 24 + 30 = 54.

Export the GPIO:

```text
root@OK62xx:~# echo 54 >/sys/class/gpio/export
```

Set the direction:

```text
root@OK62xx:~# echo out >/sys/class/gpio/gpio54/direction
```

Set the high/low level:

```text
root@OK62xx:~# echo 1 >/sys/class/gpio/gpio54/value 		//drive high
root@OK62xx:~# echo 0 >/sys/class/gpio/gpio54/value 		//drive low
```

You can measure the corresponding GPIO state with a multimeter.

## 2. Using M-Core Pins on the A-Core

Device tree configuration:

```text
&mcu_pmx0 {
        mymcugpio1_pins_default: mymcugpio1-pins-default {
                pinctrl-single,pins = <                                         
 		AM62X_MCU_IOPAD(0x004, PIN_INPUT, 7) /* (b8)MCU_SPI0_CS1,MCU_GPIO0_1 */
                >;
        };
};

&mcu_gpio0 {
pinctrl-names = "default";
pinctrl-0 =<&mymcugpio1_pins_default>;
status = "okay";
};
```

The control method is the same as Method 1 and Method 2 above.
