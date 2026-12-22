# OK3568 Buildroot Using PWM in User Space

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/08/2024 | V1.0 | Initial release |

## Overview

This article mainly introduces the use of PWM user space on the OK3568.

REFERENCES
OK3568-linux-source/kernel/Documentation/pwm.txt

OK3568-linux-source/docs/Common/PWM/Rockchip_Developer_Guide_Linux_PWM_CN.pdf


Change File

OK3568-linux-source/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi


Commands that may be used:
cat /sys/kernel/debug/pwm

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pwm/ok3568-buildroot-using-pwm-in-user-space-en/1719739737208_55cdb67e_54fd_4eca_8fe3_910ec1d65345.png)


The method of using PWM as described in the file Rockchip_Developer_Guide_Linux_PWM_CN.pdf.

```c
cd /sys/class/pwm/pwmchip1/ 
echo 0 > export 
cd pwm0 
echo 250000 > period 
echo 125000 > duty_cycle 
echo normal > polarity 
echo 1 > enable
```


In summary, taking the PWM used by LVDS as an example:
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pwm/ok3568-buildroot-using-pwm-in-user-space-en/1719739744617_0be5f809_4f24_4662_b2a1_2edc9d7d181d.png)

Comment out PWM14 used for LVDS backlight, then execute build.sh kernel, compile the kernel separately, and flash boot.img in a single step.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pwm/ok3568-buildroot-using-pwm-in-user-space-en/1719739753450_31269c64_b46e_4b88_b579_d9adc747b5c7.png)

It can be seen that fe700020.pwm is no longer occupied.

Check the pwmchip nodes according to the original manufacturer's manual. There are three of them, and the one used by LVDS is pwmchip2.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pwm/ok3568-buildroot-using-pwm-in-user-space-en/1719739759454_3b60602c_59e7_4d5f_a85a_a250e5f7c972.png)

After switching to pwmchip2 with the cd command, you can see that its actual node is fe700020 under the platform directory, which is indeed the PWM node previously used by LVDS. Execute the command

```c
echo 0 > export 
cd pwm0 
echo 10000 > period 			//Set the PWM period, in ns
echo 5000 > duty_cycle 		//Set the PWM duty cycle, in ns
echo normal > polarity 		// Pin level normal or inverted
echo 1 > enable				// Enable PWM
echo 0 > enable				// Disable PWM
```


![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pwm/ok3568-buildroot-using-pwm-in-user-space-en/1719739725832_009b26fc_f6ec_49c1_b76c_13d3ae41cbda.png)

Actual measured waveform:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pwm/ok3568-buildroot-using-pwm-in-user-space-en/1719739720542_24b27c94_268d_4eda_8a02_a1973159ae90.png)
