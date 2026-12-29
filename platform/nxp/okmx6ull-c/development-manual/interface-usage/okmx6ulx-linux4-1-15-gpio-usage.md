# OKMX6ULx Linux 4.1.15 GPIO Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial Version |
| 30/11/2022 | V1.1 | 1. Added the method of creating a /dev/gpio node;<br />2. Improved the GPIO interrupt mode and added the gpio-input.c driver. |
| 16/05/2024 | V2.0 | Restructured chapters, added C language examples, and added device tree modification instructions |

## Overview

This document describes how to use GPIO on the OKMX6ULx series development board. Users can follow this document to perform the operations.

> **Note:** Please refer to the *Kernel and Device Tree Modification* section to confirm which device tree you are using.

## 1. GPIO Introduction

GPIO, short for General-Purpose Input/Output, is a general-purpose pin that can be controlled by software. All GPIO pins default to input mode after power-on and can be configured as input or output by software. The following describes GPIO usage on the i.MX6ULL.

The i.MX6ULx series has five GPIO groups: GPIO1, GPIO2, GPIO3, GPIO4, and GPIO5. Each group has 32 pins, numbered GPIOX-IO00 to GPIOX-IO31. Many pins on the i.MX6UL series CPU are named after their primary functions, such as LCD_DATA23 and CSI_MCLK; most of these pins can be multiplexed as GPIO. The pin multiplexing method is described below.

This document provides two methods for using GPIO:

+ Operating GPIO through sysfs;
+ Using the driver provided by Forlinx.

> **Note:** The CSI pins are used as GPIO in this document. On the OKMX6UL-C and OKMX6ULL-S development boards, the entire CSI pin group is in the 2.8 V voltage domain, while on the OKMX6ULL-C development board it is in the 3.3 V voltage domain. For details, refer to the [Hardware Manual](https://forlinx-book.yuque.com/okypkp/okmx6ull-s/xkm4r1qt24er07cx).

## 2. GPIO Multiplexing Parameter Description

This section uses OKMX6ULL-C as an example to explain the meaning of the GPIO multiplexing parameters and how to adjust them as needed.

First, open the device tree for OKMX6ULL-C. You can refer to [Kernel and Device Tree Modification](https://forlinx-book.yuque.com/okypkp/okmx6ull-s/mnpbcfqz3qd0aehm) to confirm the device tree in use. The device tree used by OKMX6ULL-C is as follows:

```text
arch/arm/boot/dts/okmx6ull-c-emmc.dts
```

Find the following content under the `&iomuxc` node:

```text
pinctrl_hog_1: hoggrp-1 {
  fsl,pins = <
    ......
    MX6UL_PAD_GPIO1_IO09__GPIO1_IO09       0x17059
    ......
```

First, look at the string **MX6UL_PAD_GPIO1_IO09__GPIO1_IO09**, which is a macro definition found in the following file:

```text
arch/arm/boot/dts/imx6ul-pinfunc.h
```

> **Note:** All pins of the i.MX6UL series can be found in this file. The i.MX6ULL series includes this header file and adds additional macro definitions in two other header files (`imx6ull-pinfunc-snvs.h` and `imx6ull-pinfunc.h`).

The following content can be found in `imx6ul-pinfunc.h`:

```text
#define MX6UL_PAD_GPIO1_IO09__PWM2_OUT                            0x0080 0x030C 0x0000 0x0 0x0
#define MX6UL_PAD_GPIO1_IO09__WDOG1_WDOG_ANY                      0x0080 0x030C 0x0000 0x1 0x0
#define MX6UL_PAD_GPIO1_IO09__SPDIF_IN                            0x0080 0x030C 0x0618 0x2 0x0
#define MX6UL_PAD_GPIO1_IO09__CSI_HSYNC                           0x0080 0x030C 0x0524 0x3 0x1
#define MX6UL_PAD_GPIO1_IO09__USDHC2_RESET_B                      0x0080 0x030C 0x0000 0x4 0x0
#define MX6UL_PAD_GPIO1_IO09__GPIO1_IO09                          0x0080 0x030C 0x0000 0x5 0x0
#define MX6UL_PAD_GPIO1_IO09__USDHC1_RESET_B                      0x0080 0x030C 0x0000 0x6 0x0
#define MX6UL_PAD_GPIO1_IO09__UART5_DCE_CTS                       0x0080 0x030C 0x0000 0x8 0x0
#define MX6UL_PAD_GPIO1_IO09__UART5_DTE_RTS                       0x0080 0x030C 0x0640 0x8 0x2
```

There are eight macro definitions starting with `MX6UL_PAD_GPIO1_IO09`, corresponding to the functions to which this pin can be multiplexed. Each macro definition is followed by five parameters; together with `0x17059` configured under the `&iomuxc` node, there are six parameters in total, corresponding to:

| mux_ctrl_ofs | pad_ctrl_ofs | sel_input_ofs | mux_mode | sel_input | pad_ctrl |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 0x0080 | 0x030C | 0x000 | 0x5 | 0x00 | 0x17059 |

+ `mux_ctrl_ofs`: MUX register offset address
+ `pad_ctrl_ofs`: PAD register offset address
+ `sel_input_ofs`: input selection register offset address
+ `mux_mode`: MUX register value
+ `sel_input`: input selection register value
+ `pad_ctrl`: PAD register value

The six parameters above correspond to the offset addresses and values of three registers. Descriptions of these registers can be found in the CPU Reference Manual (RM):

## 1. MUX Register

The MUX register, named `SW_MUX_CTL_PAD_CSI_DATA01 SW MUX Control Register`, is the GPIO multiplexing register. A detailed description can be found in Chapter 32 of `IMX6ULLRM.pdf`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1723624006993_878225c1_d0e0_41ec_8748_3455b31b5045.png)

The register offset address is `80h`, corresponding to the first parameter of the macro definition. Bits 0–3 of this register set the pin multiplexing function; `0x5` corresponds to multiplexing the pin as GPIO.

## 2. PAD Register

The PAD register, named `SW_PAD_CTL_PAD_GPIO1_IO09`, configures the electrical parameters of the GPIO pin. This register is the focus here: the MUX register mentioned earlier and the input selection register to be introduced below already have macro definitions in the kernel source that can be used directly, whereas the value of this PAD register must be set according to your requirements. A detailed description can be found in Chapter 32 of `IMX6ULLRM.pdf`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1723624303269_840f612b_e3a7_4f41_9a55_d3223f80e97d.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1723624330776_15f1488f_6945_4d7e_a9d5_92865785b220.png)

The meaning of each bit in this register is as follows:

`HYS` (bit 16): enables the hysteresis comparator; effective when the IO is used as an input. Enabling the hysteresis comparator filters out some interference. `0` disables it; `1` enables it.

`PUS` (bits 15:14): sets the pull-up/pull-down resistor. Four options are available:

| 00 | 100 kΩ pull-down |
| --- | --- |
| 01 | 47 kΩ pull-up |
| 10 | 100 kΩ pull-up |
| 11 | 22 kΩ pull-up |

`PUE` (bit 13): when the IO is used as an input, this bit selects between pull-up/pull-down and a keeper. `0` selects the keeper; `1` selects pull-up/pull-down. The keeper is useful only for input IOs: as its name suggests, it holds the previous state of the IO after the external circuit is powered off.

`PKE` (bit 12): enables or disables the pull-up/pull-down or keeper function. `0` disables it; `1` enables pull-up/pull-down and the keeper.

`ODE` (bit 11): open-drain enable; when the IO is used as an output, this bit disables or enables open-drain output. `0` disables it; `1` enables it.

`SPEED` (bits 7:6): when the IO is used as an output, these bits set the IO speed.

| 00 | 50M |
| --- | --- |
| 01 | 100M |
| 10 | 100M |
| 11 | 200M |

`DSE` (bits 5:3): when the IO is used as an output, these bits set the drive strength, which can be understood as the series resistance on the IO pin: the smaller the resistance, the stronger the drive. Eight options are available:

| 000 | Output driver disabled |
| --- | --- |
| 001 | R0 (260 Ω at 3.3 V, 150 Ω at 1.8 V, 240 Ω when connected to DDR) |
| 010 | R0/2 |
| 011 | R0/3 |
| 100 | R0/4 |
| 101 | R0/5 |
| 110 | R0/6 |
| 111 | R0/7 |

`SRE` (bit 0): IO slew rate. `1` gives a faster transition and a steeper waveform; `0` gives a slower transition and a gentler waveform.

## 3. Input Selection Register

This register is used when a peripheral requires selection of an input path, such as UART RX or SPI MISO. It is not involved in this example and will not be described further.

## 3. Operating GPIO Through sysfs

### 3.1 GPIO Multiplexing

1. Check the pin multiplexing table to identify the GPIO.
In the carrier board pin function allocation table in the hardware documentation/user manual, you can find that `CSI_DATA01` can be multiplexed as `GPIO4_IO22`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287376095_2ca505de_1c41_431f_a4d7_943292b9020a.png)

2. Find the macro definition

Since `arch/arm/boot/dts/imx6ull-pinfunc.h` includes `arch/arm/boot/dts/imx6ul-pinfunc.h`, find the corresponding macro in `arch/arm/boot/dts/imx6ul-pinfunc.h` in the kernel source.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287376328_2a86c36d_c30a_4055_94ee_273d074c01f1.png)

The specific parameters here are described in the GPIO parameter section above.

3. Set the pin multiplexing

Add the multiplexed GPIO pin under `iomux` in the device tree as follows:

```text
MX6UL_PAD_CSI_DATA01__GPIO4_IO22        0x1f0b1
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287376571_3748148c_5205_47f3_8d40_8bf0454f8f40.png)

> Note: On the i.MX6ULL, the entire `MX6ULL_PAD_SNVS_TAMPER` pin group must be multiplexed under the `iomuxc_snvs` node.

4. Resolve multiplexing conflicts

Search the device tree for the pin name `MX6UL_PAD_CSI_DATA01` to check whether it is multiplexed for another function elsewhere.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287376798_b482a40a_f35f_4ab9_8a5d_5a654c8c46c9.png)

The pin is also multiplexed as the CSI function, so the CSI function must be disabled.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287377032_f08e630e_ae31_47e8_a076_d26d1b13c412.png)

The `OV9650` node references the `csi` node; disable it as well.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287377284_34a1e29a_f94c_4a37_9f1f_3a2c28e2a1f4.png)

5. Compile the device tree and replace it.

Compile the new device tree and update it on the board.

### 3.2 GPIO Test

#### 3.2.1 Calculating the GPIO Number

Formula for the GPIO number: `GPIOn_IOx = (n-1)*32 + x`

For example, `GPIO4_IO22`: `(4-1)*32 + 22 = 118`.

#### 3.2.2 Shell Command Test

Output test

```text
root@fl-imx6ull:~# echo 118 > /sys/class/gpio/export
root@fl-imx6ull:~# echo "out" > /sys/class/gpio/gpio118/direction
root@fl-imx6ull:~# echo "1" > /sys/class/gpio/gpio118/value
root@fl-imx6ull:~# echo "0" > /sys/class/gpio/gpio118/value
root@fl-imx6ull:~# echo 118  > /sys/class/gpio/unexport
```

Input test

```text
root@fl-imx6ull:~# echo 118 > /sys/class/gpio/export
root@fl-imx6ull:~# echo "in" > /sys/class/gpio/gpio118/direction
root@fl-imx6ull:~# cat /sys/class/gpio/gpio118/value
0
root@fl-imx6ull:~# echo 118  > /sys/class/gpio/unexport
```

#### 3.2.3 C Language Test

GPIO can also be operated by accessing files through C file I/O. Refer to `gpio_test` in the attachment and add the relevant operations to your application. Only usage is described here; for the principle, refer to the source code.

Output test

```text
root@fl-imx6ull:~# ./gpio_test 118 out 1
root@fl-imx6ull:~# ./gpio_test 118 out 0
```

Input test

```text
root@fl-imx6ull:~# ./gpio_test 118 in
1

root@fl-imx6ull:~# ./gpio_test 118 in
0
```

Example source code:

[gpio_test.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2024/rar/43558080/1723432548061-ab037ac3-61e6-46f4-80e0-bd67cbd55299.rar)

## 4. Using the GPIO Driver

Refer to the previous section for checking the pin multiplexing table and determining the macro definition; these steps are not repeated here.

### 4.1 Pin Multiplexing

```text
pinctrl_user: usergrp {
            fsl,pins = <
                MX6UL_PAD_CSI_DATA01__GPIO4_IO22        0x100b1
                MX6UL_PAD_CSI_DATA02__GPIO4_IO23        0X100b0
            >;
        };
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287377500_e7b7b74d_af83_4a9f_961b_a0404f8f1c3c.png)

2. Add a device node under the root node of the device tree; it is recommended to add it near the `leds` node

```text
gpios {
        pinctrl-names = "default";
        pinctrl-0 = <&pinctrl_user>;
        compatible = "gpio-user";

        gpio0{
            lable = "DO0";
            gpios = <&gpio4 22 0>;
            default-direction = "out";
        };

        gpio1{
            lable = "DI0";
            gpios = <&gpio4 23 1>;
            default-direction = "in";
        };
    };
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287377866_04dbd0cd_5a74_4349_aa36_b23b6bacf8e5.png)

3. Resolve multiplexing conflicts

Refer to the previous section for resolving multiplexing conflicts; these steps are not repeated here.

### 4.2 Adding the Driver

Add `gpio-user.c` from the attachment to the `drivers/gpio/` directory

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287378092_e0e3c31d_41ae_4386_b7d8_9a8d86b26f07.png)

Modify the `Makefile` in `drivers/gpio/`

```text
obj-$(CONFIG_GPIO_USER_INTF)    += gpio-user.o
```

Modify `Kconfig` in `drivers/gpio/`

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287378350_5d52139b_4cb4_40d9_b91a_56c20c9d8705.png)

```text
config GPIO_USER_INTF
        tristate "gpio user interface"
        ---help---
        this driver for all gpio control
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287378552_03959a78_0d4b_4667_8992_3795ae3789b3.png)

Run `make menuconfig` to open the graphical configuration interface and select to compile `gpio-user.c` into the kernel

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287378787_c643eb2b_a304_486a_b7bf_6e9df5ee4739.png)

4. Compile the kernel and device tree

```text
$ make zImage
$ make dtbs
```

6. Update the kernel and device tree

### 4.3 Testing

Output test, with `gpio0` as the output pin

```text
root@fl-imx6ull:~# ./gpio-test out 0 1
root@fl-imx6ull:~# ./gpio_test out 0 0
```

Input test, with `gpio1` as the input pin

```text
root@fl-imx6ull:~# ./gpio_test in 1
1

root@fl-imx6ull:~# ./gpio_test in 1
0
```

### 4.4 Source Code

[Driver.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2024/zip/22794272/1724916066741-d1e18049-61c8-4172-b79a-2c377ce802e4.zip)

Test application:

[gpios.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2024/zip/43558080/1726213640602-cf702956-86df-4e85-9aee-b7d6d32566d4.zip)

## 5. GPIO Interrupts

### 5.1 Pin Multiplexing

Add the `gpio-input` node to the device tree

```text
 gpio-inputs {
        compatible = "gpio-input";
        pinctrl-names = "defauilt";
        pinctrl-0 = <&pinctrl_gpio_input>;
        status = "okay";

        di1 {
            label = "di1";
            gpios = <&gpio1 20 GPIO_ACTIVE_LOW>;
            debounce_interval = <20>;
        };

        di2 {
            label = "di2";
            gpios = <&gpio1 21 GPIO_ACTIVE_LOW>;
            debounce_interval = <20>;
        };
    };
```

Add the pin definition

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287379080_d942404f_389e_4b1c_9953_a32517cc9f93.png)

```text
 pinctrl_gpio_input: inputgrp {
            fsl,pins = <
                MX6UL_PAD_UART2_TX_DATA__GPIO1_IO20     0x17059
                MX6UL_PAD_UART2_RX_DATA__GPIO1_IO21     0x17059
            >;
        };
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287379304_4baf5cf8_511e_4590_997f_583858972c0d.png)

Remove the conflicting pin function configuration

Change `okay` in `status` to `disabled` as shown in the red box below to disable the function that conflicts with `gpio-input`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287379492_b25c81df_bddc_4427_be4a_dca5d2afc0b3.png)

At this point, the device tree modification is complete.

### 5.2 Adding the Driver

```text
obj-y                          += gpio-input.o
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287379707_877af9c6_711e_4376_87f5_1cd1e5d0632f.png)

Compile the driver into the kernel.

3. Recompile the kernel and device tree

Flash the kernel and device tree to the development board.

### 5.3 Testing

```text
root@fl-imx6ull:~# ls /dev/gpio*
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287379885_7d2ab2ca_ddc1_48a9_b98d_324a4a6760a4.png)

Check the interrupt number, the number of CPU interrupts, and the device name

```text
root@fl-imx6ull:~# cat /proc/interrupts
```

Test with the application

```text
root@fl-imx6ull:~# ./gpiotest /dev/gpio_input_0

read /dev/gpio_input_0 value is 0.

read /dev/gpio_input_0 value is 1.
```

### 5.4 Source Code

[gpio-input.c](https://forlinx-book.yuque.com/attachments/yuque/0/2024/c/43558080/1726213823010-8ba28db4-97e0-4e5e-b6bb-ab034e3d0469.c)

Application:

[gpiotest.c](https://forlinx-book.yuque.com/attachments/yuque/0/2024/c/43558080/1726213877204-e5cf53c6-09a4-42b7-9888-8985fff9da97.c)

## 6. Operating Expanded GPIO

The OKMX6UL-C and OKMX6ULL-S baseboards include a 74HC595 chip for expanding GPIO. The operation method is as follows:

Check the corresponding GPIO numbers

```text
root@fl-imx6ull:~# cat /sys/kernel/debug/gpio
GPIOs 0-31, platform/209c000.gpio, 209c000.gpio:
 gpio-3   (xnur                ) in  lo
 gpio-9   (?                   ) out lo
 gpio-19  (cd                  ) in  hi

GPIOs 32-63, platform/20a0000.gpio, 20a0000.gpio:

GPIOs 64-95, platform/20a4000.gpio, 20a4000.gpio:
 gpio-66  (usb_otg1_vbus       ) out lo

GPIOs 96-127, platform/20a8000.gpio, 20a8000.gpio:

GPIOs 128-159, platform/20ac000.gpio, 20ac000.gpio:
 gpio-128 (GTP RST PORT        ) in  hi
 gpio-129 (GTP INT IRQ         ) in  hi
 gpio-131 (?                   ) out lo
 gpio-133 (?                   ) out lo
 gpio-135 (spi32766.0          ) out lo
 gpio-136 (?                   ) out lo
 gpio-137 (?                   ) out lo
 gpio-138 (spi4                ) out lo
 gpio-139 (spi4                ) out lo

GPIOs 504-511, spi/spi32766.0, 74hc595, can sleep:
```

As shown, GPIO504–GPIO511 correspond to the eight expanded I/Os of the 74HC595.

Because the 74HC595 supports output only, these GPIOs do not require direction configuration; after exporting them, directly set the output to 0 or 1, as shown below:

```text
root@fl-imx6ull:~# echo 504 > /sys/class/gpio/export
root@fl-imx6ull:~# echo 1 > /sys/class/gpio/gpio504/value
```

## 7. FAQ

### 7.1 How to Read the State of a GPIO Configured as Output

When a GPIO is configured as an output, reading its level is not supported by default. To read the current level of a GPIO used as an output, modify the following location:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-gpio-usage/1716287381209_2413f813_17ff_4cd7_9036_0baa9acb9a2c.png)

> **Note:** This method applies only to pins in GPIO1–GPIO4, not to the entire GPIO5 (SNVS_TAMPER) pin group.
