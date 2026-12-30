# OKT507 PWM Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Linux 4.9.170. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/03/2022 | V1.0 | Initial Version |

## Overview

This document introduces how to use the PWM interface on the OKT507-C development board; users can refer to it for operation.

## I. Adding PWM

### 1.1 Adding PWM

This manual modifies the source code from the user materials released on 19/01/2022 for the v1.0 core board. It takes adding one PWM channel, using the PH3 pin of PWM1 as an example; other channels are similar. This method is for reference only.

1. Enter the source path and open the device tree file `/OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi` to modify it.

The RX (PH3) pin of UART5 is used here as PWM1; add the PWM1 pin configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-pwm/1719970640887_a2333ac9_6930_4b05_a4f1_1d7a47fafa5d.png)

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

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-pwm/1719970641181_00649cd3_1413_41fa_828d_57bddc8f8e6f.png)

2. Enter the source path and open the device tree file.

OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi

Add `pwm1 = &pwm1;` under `aliases`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-pwm/1719970641425_53f889b3_e6a3_45ac_9128_8928bbadba00.png)

3. After modifying the device tree file, compile and package it to generate the image. (If you have previously performed a full build, you can compile only the kernel after modifying the device tree file; otherwise, a full build is required.)

- A full build compiles all source code uniformly, including the kernel source, libraries, applications, and file system packaging.

First select the configuration:

```text
forlinx@ubuntu:~$ cd /home/forlinx/work/OKT507-linux-sdk			# enter the source path
forlinx@ubuntu:~/work/OKT507-linux-sdk$ ./build.sh config			# run the configuration command
```

Select 1 linux

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-pwm/1719970641694_30590add_6302_4fb7_acfc_9d2de1bd5111.png)

Run the build script for a full build:

```text
forlinx@ubuntu:~/work/OKT507-linux-sdk$ ./build.sh
```

After source compilation is complete, generate the image by packaging the compiled files and configuration files.

Run the packaging command to generate the image file:

```text
forlinx@ubuntu:~/work/OKT507-linux-sdk$ ./build.sh pack
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-pwm/1719970641914_81b870d7_dd9b_43a2_971e_647173618eb8.png)

- Compiling the kernel separately

Compiling the kernel separately builds only the kernel source and affects drivers; it is suitable when only kernel changes have been made.

After selecting the configuration as described above:

```text
forlinx@ubuntu:~$ cd /home/forlinx/work/OKT507-linux-sdk
forlinx@ubuntu:~/work/OKT507-linux-sdk$ ./build.sh kernel			# run the kernel build command
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-pwm/1719970642083_7081fdf8_c809_483b_9769_ca66db5aeaa1.png)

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
