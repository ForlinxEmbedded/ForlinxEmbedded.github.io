# OK3568 4.19.206 Buildroot Controlling GPIO Pins from the Command Line

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Command Line Control of GPIO Pins

1\. Control GPIO pins through sysfs/sys/class/gpio

<font style="color:#FF0000;">A-D corresponding 1-4：A-1，B-2，C-3，D-4.</font>

<font style="color:#FF0000;">GPIOn_xy =n\*32+(x-1)\*8+y</font>

<font style="color:#FF0000;">GPIO4_C6=4\*32+(3-1)\*8+6=150</font>

2\. Configure gpio as input read state

\[root@rk3568:/]# echo 150 > /sys/class/gpio/export 		//Export GPIO4_C6 pin

\[root@rk3568:/]# echo in > /sys/class/gpio/gpio150/direction	//Set IO input direction

\[root@rk3568:/]# cat /sys/class/gpio/gpio150/value 	//View IO value

\[root@rk3568:/]# echo 150 > /sys/class/gpio/unexport	//Unexport Pin

3\. Configure gpio to set state for output

\[root@rk3568:/]# echo 150 > /sys/class/gpio/export 		//Export GPIO4_C6 pin

\[root@rk3568:/]# echo out > /sys/class/gpio/gpio150/direction	//Set IO output direction

\[root@rk3568:/]# echo 0 > /sys/class/gpio/gpio150/value 	//Set IO output to low level

\[root@rk3568:/]# echo 1 > /sys/class/gpio/gpio150/value	//Set IO output to high level

\[root@rk3568:/]# echo 150 > /sys/class/gpio/unexport	//Unexport Pin
