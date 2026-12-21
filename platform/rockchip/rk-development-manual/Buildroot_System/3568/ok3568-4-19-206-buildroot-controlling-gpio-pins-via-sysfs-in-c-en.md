# OK3568 4.19.206 Buildroot Controlling GPIO Pins via Sysfs in C

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Controlling GPIO Pins via Sysfs in C Language

1\. Write GPIO control program, reference source files can be found in the folder:

gpiotest-read(gpio3_a5)

gpiotest-write(gpio3_b0)

2\. Import environment variables (set the red font part according to the specific path):

export PATH=$PATH:<font style="color:#FF0000;">/home/forlinx/ubuntu-/</font>OK3568-linux-source/prebuilts/gcc/linux-x86/aarch64/gcc-linaro-6.3.1-2017.05-x86_64_aarch64-linux-gnu/bin

3\. Compile the gpiotest-write.c file

aarch64-linux-gnu-gcc -o gpiotest gpiotest-write.c

4\. Copy the gpiotest executable file to the development board to run

5\. You can see that the green LED lights are on and off at intervals of 1 second.
