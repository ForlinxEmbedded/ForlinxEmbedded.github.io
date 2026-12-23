# OK3568 4.19.206 Buildroot Controlling GPIO Pins via sysfs in C

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/12/2026 | V1.0 | Initial release |

# C language sysfs control of GPIO pins


1. Write the GPIO control program; see the attached folder for reference documents.

gpiotest-read(gpio3_a5)

gpiotest-write(gpio3_b0)

Cross-compilation is required in the virtual machine to generate executable files for porting and running on the development board.


Implemented in the following virtual machines:

2. Open the debug serial port to import the environment variables (<font style="color:#FF0000;"> The customer sets the part in red according to the specific path </font>):

export PATH=$PATH:<font style="color:#FF0000;">/home/forlinx/ubuntu-/</font>OK3568-linux-source/prebuilts/gcc/linux-x86/aarch64/gcc-linaro-6.3.1-2017.05-x86_64_aarch64-linux-gnu/bin


3. Compile the gpiotest-write.c file

aarch64-linux-gnu-gcc -o gpiotest gpiotest-write.c


4. Copy the gpiotest executable file to the development board to run


5. You can see that the green LED lights are on and off at intervals of 1 second.

ACCESSORY
[gpiotest-read(gpio3_a5).zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/45534390/1787649846243-a57a7d93-2e98-4b52-a7af-29617905c6e6.zip)
[gpiotest-write(gpio3_b0).zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/45534390/1787649846215-80957bb1-7f17-4c15-9a9f-48037271e0bd.zip)
