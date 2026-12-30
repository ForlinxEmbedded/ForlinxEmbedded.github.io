# OKA40i GPIO Interface Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 17/03/2021 | V1.0 | Initial Version |
| 30/08/2022 | V1.1 | Added the GPIO key configuration method. |
| 21/08/2023 | V1.2 | Corrected the description of the GPIO number calculation formula. |
| 01/07/2024 | V1.3 | Deleted Method 3. |
| 13/11/2024 | V1.4 | Added the method for dynamically configuring GPIO. |

## Overview

This document introduces how to use GPIO on the OKA40i-C development board; users can refer to it for operation.

## GPIO Multiplexing Control

There are two methods for GPIO multiplexing in the kernel stage: operating GPIO through sysfs, and using the GPIO driver.

Both methods require modifying the `.fex` configuration file: select the appropriate `.fex` file according to the image flashed on the board and the board model.

Under `lichee/tools/pack/chips/sun8iw11p1/configs/OKA40i-c` there are many `.fex` configuration files. Select one according to the image and board model, for example `sys_config1024x600.fex`.

### Method 1:

First, operating GPIO through sysfs: with this method no pin configuration is applied, and the system uses unconfigured pins as GPIOs by default.

Take PI21 as an example. First determine where PI21 is configured; searching the `.fex` file shows that `uart7` uses PI21. Remove the `uart7` configuration so that PI21 is left unconfigured, as shown by disabling `uart7`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-gpio-interface/1719538843987_90f51cab_74d0_4546_99b7_ea1ce949fc55.png)

At this point PI21 has no configuration; you can package the image directly from the compiled source to test, exporting and controlling this GPIO in the system.

When using this method to control GPIO, check whether the account has permission to operate the relevant files; you can configure file permissions with `chmod`.

Test:

GPIO pin value = (n - 1) * 32 + x (n is the letter index: A = 1, B = 2, and so on, I = 9; x is the index within the bank). So PI21 corresponds to (9 - 1) x 32 + 21 = 277.

```text
PI21set as output:
# echo 277 > /sys/class/gpio/export
# echo out > /sys/class/gpio/gpio277/direction //set to output mode
# echo 1 > /sys/class/gpio/gpio277/value 			 //measure the voltage of PI21 with a multimeter; it should be high
# echo 0 > /sys/class/gpio/gpio277/value 			 //measure the voltage of PI21 with a multimeter; it should be low
PI21set as input:
# echo 277 > /sys/class/gpio/export
# echo in > /sys/class/gpio/gpio277/direction  //set to input mode
unexport from the system
# echo 277 > /sys/class/gpio/unexport
```

### Method 2:

Using the GPIO driver to control PI21: still taking PI21 as an example, remove its original configuration and configure it as a GPIO. As above, remove the `uart7` configuration and add `gpioPI21` under `gpio_para`.

As shown in the figure, increment `gpio_num` by one and add `gpioPI21`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-gpio-interface/1719538898022_394b23de_e71b_49fd_b06c_da24f92138a6.png)

The pin parameter definitions are as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-gpio-interface/1719538887037_fa46da68_c3cd_4ac8_a982_8d00a86d261a.png)

Port PI, index 21 within the bank; the function assignment specifies input or output, the internal resistor state specifies pull-up/pull-down, drive strength is the pin drive capability, and the output level state is the level when the pin acts as an output.

When the image is generated this way, PI21 appears under `gpio_sw`, and the driver multiplexes PI21 as a GPIO pin.

Test

```text
# cd /sys/class/ gpio_sw/
# ls
PB10  PB5  PB8  PH24  PH25  PH27  PH8  PI14  PI21
# cd PI21
# echo 1 > cfg      control the state of cfg: 1 means output, 0 means input
# echo 1 >data     measure the voltage of PI21 with a multimeter; it should be high.
# echo 0 >data      measure the voltage of PI21 with a multimeter; it should be low
```

### Method 3:

The Allwinner platform provides dynamic GPIO debugging under the `debug` directory, as follows:

```text
# mount the debug interface
# mount -t debugfs debug /proc/sys/debug

# Enter the mounted path
# cd /proc/sys/debug/sunxi_pinctrl

# For example, to modify PH8, write PH 8 to sunxi_pin
# echo PH8 > sunxi_pin

# To modify the parameters of PH8, write the desired parameter to the corresponding node
# echo PH8 1 > pull     # pull up
# echo PH8 2 > dlevel   # change drive strength to 2
# echo PH8 3 > function # change function to 3
```

## GPIO Keys

To add a GPIO key, register the key in the device tree and add/modify the key driver, as described below.

1. First configure the driver, either by directly editing the configuration file or using the graphical configuration interface.

Open `linux-3.10/arch/arm/configs/sun8iw11p1smp_oka40i_c_defconfig` and find the driver configuration at line 1538; replace `# CONFIG_KEYBOARD_GPIO is not set` with `CONFIG_KEYBOARD_GPIO=y`. You can also run `make menuconfig ARCH=arm` in `linux-3.10`, press `/` to search for `KEYBOARD_GPIO`, then press 1 to enter the option and select GPIO Buttons to build it.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-gpio-interface/1719538923063_3c407a98_9117_4a63_a295_7e44a3a1a762.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-gpio-interface/1719538932758_11919fbf_44e2_4dd7_bb87_65a514c5a53d.png)

2. Modify the driver configuration: a forced type conversion is required for the driver to recognize the GPIO in the device tree.

Open `linux-3.10/drivers/input/keyboard/gpio_keys.c`, add a header include, and add `#include <linux/sys_config.h>` around line 26.

Add `struct gpio_config config;` around line 579.

Around line 614, find `gpio = of_get_gpio_flags(pp, 0, &flags);` and replace it with `gpio = of_get_gpio_flags(pp, 0, (enum of_gpio_flags *)&config);`.

3. Modify the device tree to add the key registration.

Open `linux-3.10/arch/arm/boot/dts/sun8iw11p1-OKA40i_C.dts` and add the following at line 11. Here a key `key1` is registered using interrupt pin PI15 (LED6 on the baseboard, which is a GPIO with no multiplexed function; pay attention to pin multiplexing when choosing your own GPIO), with key code 1 corresponding to `KEY_ESC` (defined in `linux-3.10/include/uapi/linux/input.h`; see that file for other key codes).

```text
key_gpio: keygpio {
  compatible = "gpio-keys";
  key1: key1{
    status = "okay";
    label = "GPIO Key Power";
    gpios = <&pio PI 15 6 1 default 1>;
    gpio-key,wakeup;
    linux,code = <1>;
  };
};
```

4. Compile and test.

Compile, package, and flash according to the manual. After boot, the new node `/dev/input/event5` appears. Test with `evtest`: disconnect the resistor at LED6 on the baseboard and wire a key, then run `evtest /dev/input/event5`, which displays the registered keys and reports events when the key is pressed.
