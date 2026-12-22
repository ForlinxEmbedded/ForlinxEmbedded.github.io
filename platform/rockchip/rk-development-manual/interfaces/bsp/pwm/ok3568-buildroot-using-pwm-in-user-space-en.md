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

![Image](https://cdn.nlark.com/yuque/0/2024/png/45387297/1719739737208-55cdb67e-54fd-4eca-8fe3-910ec1d65345.png)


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
![Image](https://cdn.nlark.com/yuque/0/2024/png/45387297/1719739744617-0be5f809-4f24-4662-b2a1-2edc9d7d181d.png)

Comment out PWM14 used for LVDS backlight, then execute build.sh kernel, compile the kernel separately, and flash boot.img in a single step.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45387297/1719739753450-31269c64-b46e-4b88-b579-d9adc747b5c7.png)

It can be seen that fe700020.pwm is no longer occupied.

Check the pwmchip nodes according to the original manufacturer's manual. There are three of them, and the one used by LVDS is pwmchip2.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45387297/1719739759454-3b60602c-59e7-4d5f-a85a-a250e5f7c972.png)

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


![Image](https://cdn.nlark.com/yuque/0/2024/png/45387297/1719739725832-009b26fc-f6ec-49c1-b76c-13d3ae41cbda.png)

Actual measured waveform:

![Image](https://cdn.nlark.com/yuque/0/2024/png/45387297/1719739720542-24b27c94-268d-4eda-8a02-a1973159ae90.png)
