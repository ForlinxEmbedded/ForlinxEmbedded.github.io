# OK3588 Ubuntu 22.04 PWM Capture Test

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/05/2025 | V1.0 | Initial release |

## Overview

This article mainly tests the PWM capture function of the system with kernel version 5.10.209. Intended Use This article is based on tests conducted on Ubuntu 22.04 system versions R4 and later, and it also applies to other systems with kernel version 5.10.209.

Main reference: "Rockchip_Developer_Guide_Linux_PWM_CN.pdf" [Rockchip_Developer_Guide_Linux_PWM_CN.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2025/pdf/34340616/1747722516968-7491ec78-af2e-45ce-a08f-71f75d059b01.pdf)

In the low-level driver of the PWM in the 5.10.209 kernel, pwm_ops has ops with capture, so the pwm_capture of the core layer of the PWM can be called.

Then the pwm_show of the sysfs interface can read the period and duty cycle of the input PWM signal.


## PWM Capture Usage
### 1. The kernel and device tree have been modified as follows
#### DTS Modification
Turn on the two PWM controllers and do not register them as other PWM devices, for example:

```c
····
&pwm13 {
    pinctrl-0 = <&pwm13m2_pins>;
    status = "okay";
};

&pwm15 {
    pinctrl-0 = <&pwm15m3_pins>;
    status = "okay";
};
····
```

#### Kernel Modifications
The kernel supports the following configurations

```plain
...
CONFIG_PWM_ROCKCHIP_ONESHOT
...
```

### 2. The PWM capture test is as follows
View all PWM devices:

```c
root@ok3588:~# ls /sys/class/pwm/pwmchip*/device
/sys/class/pwm/pwmchip0/device:
consumer:platform:pwm-fan  modalias  pwm                        uevent
driver                     of_node   subsystem
driver_override            power     supplier:platform:pinctrl

/sys/class/pwm/pwmchip1/device:
consumer:platform:backlight-edp1  of_node    supplier:platform:pinctrl
driver                            power      uevent
driver_override                   pwm
modalias                          subsystem

/sys/class/pwm/pwmchip2/device:
consumer:platform:backlight-dsi0  of_node    supplier:platform:pinctrl
driver                            power      uevent
driver_override                   pwm
modalias                          subsystem

/sys/class/pwm/pwmchip3/device:
consumer:platform:backlight-dsi1  of_node    supplier:platform:pinctrl
driver                            power      uevent
driver_override                   pwm
modalias                          subsystem

/sys/class/pwm/pwmchip4/device:
driver           modalias  power  subsystem                  uevent
driver_override  of_node   pwm    supplier:platform:pinctrl

/sys/class/pwm/pwmchip5/device:
driver           modalias  power  subsystem                  uevent
driver_override  of_node   pwm    supplier:platform:pinctrl
```

It can be seen that pwmchip4 and pwmchip5 are two PWMs that are turned on.

Short-circuit PWM4 and PWM5 together

PWM4 as output

```shell
cd /sys/class/pwm/pwmchip4/
echo 0 > export
cd pwm0
echo 10000 > period
echo 5000 > duty_cycle
echo normal > polarity
echo 1 > enable
```

PWM5 as Capture

```shell
cd /sys/class/pwm/pwmchip5/
echo 0 > export
cd pwm0
cat capture
10000 5000
```
