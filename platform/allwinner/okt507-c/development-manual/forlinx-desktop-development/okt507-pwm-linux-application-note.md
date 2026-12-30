# OKT507 PWM (Linux Application Note)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Forlinx Desktop 18.04. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/03/2022 | V1.0 | Initial Version |

## Overview

This document introduces how to use PWM on the OKT507-C development board; users can refer to it for operation.

## I. Adding PWM

### 1.1 Adding PWM

This manual modifies the source code from the user materials released on 19/01/2022 for the v1.0 core board. It takes adding one PWM channel, using the PH3 pin of PWM1 as an example; other channels are similar. This method is for reference only.

1. Enter the source path and open the device tree file `/OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi` to modify it.

The RX (PH3) pin of UART5 is used here as PWM1; add the PWM1 pin configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-pwm-linux-application-note/1719970128016_d37955d5_b543_40da_9996_2ddcd1f47773.png)

*Note: Refer to the table below for the `muxsel` function configuration.

| **GPIO Port** | **Function2** | **Function3** | **Function4** | **Function5** | **Function6** |
| --- | --- | --- | --- | --- | --- |
| PH0 | UART0_TX |  | PWM3 | TWI1_SCK | PH_EINT0 |
| PH1 | UART0_RX |  | PWM4 | TWI1_SDA | PH_EINT1 |
| PH2 | UART5_TX | OWA_CLK | PWM2 | TWI2_SCK | PH_EINT2 |
| PH3 | UART5_RX | OWA_IN | PWM1 | TWI2_SDA | PH_EINT3 |
| PG19 |  | MCSI_MCLK | PWM1 |  | PG_EINT19 |
| PA12 | PWM5 |  | WATCHDOG_SIG |  | PA_EINT12 |
| PD28 | PWM0 |  |  |  | PD_EINT28 |
| PI11 | RGMII_TXCK/RMII_TXCK | UART3_RTS | TS0_D2 | PWM1 | PI_EINT11 |
| PI12 | RGMII_TXCTL/RMII_TXEN | UART3_CTS | TS0_D3 | PWM2 | PI_EINT12 |
| PI13 | RGMII_CLKIN/RMII_NULL | UART4_TX | TS0_D4 | PWM3 | PI_EINT13 |
| PI14 | MDC | UART4_RX | TS0_D5 | PWM4 | PI_EINT14 |

Add the PWM1 configuration and comment out the previous function of the pin, or change its status to `disabled`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-pwm-linux-application-note/1719970128331_b457ce1d_e319_41ed_999d_2f261f13e07c.png)

2. Enter the source path and open the device tree file.

OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi

Add `pwm1 = &pwm1;` under `aliases`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-pwm-linux-application-note/1719970128667_5c11424d_ca26_466b_9954_586f8f652bc9.png)

3. After modifying the device tree file, compile and package it to generate the image. (If you have previously performed a full build, you can compile only the kernel after modifying the device tree file; otherwise, a full build is required.)

- A full build compiles all source code uniformly, including the kernel source, libraries, applications, and file system packaging.

First select the configuration:

```text
forlinx@ubuntu:~$ cd /home/forlinx/work/OKT507-linux-sdk			# enter the source path
forlinx@ubuntu:~/work/OKT507-linux-sdk$ ./build.sh config			# run the configuration command
```

Select 1 linux

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-pwm-linux-application-note/1719970129017_c76fa969_391b_41c8_8a47_9de2c6002e18.png)

Run the build script for a full build:

```text
forlinx@ubuntu:~/work/OKT507-linux-sdk$ ./build.sh
```

After source compilation is complete, generate the image by packaging the compiled files and configuration files.

Run the packaging command to generate the image file:

```text
forlinx@ubuntu:~/work/OKT507-linux-sdk$ ./build.sh pack
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-pwm-linux-application-note/1719970129215_6d5667f1_425a_4dbe_90e5_595aa996e3c2.png)

- Compiling the kernel separately

Compiling the kernel separately builds only the kernel source and affects drivers; it is suitable when only kernel changes have been made.

After selecting the configuration as described above:

```text
forlinx@ubuntu:~$ cd /home/forlinx/work/OKT507-linux-sdk
forlinx@ubuntu:~/work/OKT507-linux-sdk$ ./build.sh kernel			# run the kernel build command
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-pwm-linux-application-note/1719970129487_22f64617_70e4_4790_8b94_33ed66ebe3a1.png)

## II. PWM Test

### 2.1 PWM Test

Export the PWM node in `/sys/class/pwm/pwmchip0`. Since the newly added device is PWM1, export `pwm1`.

```text
echo  1  >/sys/class/pwm/pwmchip0/export 
echo 1000000 > /sys/class/pwm/pwmchip0/pwm1/period
echo 500000 > /sys/class/pwm/pwmchip0/pwm1/duty_cycle
echo 1 > /sys/class/pwm/pwmchip0/pwm1/enable
```

A 1 kHz square wave is measured.
