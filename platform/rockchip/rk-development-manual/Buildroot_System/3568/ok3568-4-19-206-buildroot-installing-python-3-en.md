# OK3568 4.19.206 Buildroot Installing Python 3

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/01/2025 | V1.0 | Initial release |

## Python3 Installation

<font style="color:rgb(0,0,0);">Execute the make menuconfig command under the path OK3568-linux-source/buildroot/output/OK3568/.</font>

```text
forlinx@ubuntu18:~/3568.4.19/OK3568-linux-source/buildroot/output/OK3568$ make menuconfig
```

<font style="color:rgb(0,0,0);">Turn on support for wide characters:Target packages-->Libraries-->Text and terminal-->handing-->ncurses</font>

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Python3_Installation/1723443799373_9df69321_e520_48c8_9365_5b1c0938fec5.png)

<font style="color:rgb(0,0,0);">Provide dynamic libraries: -->Build options</font>

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Python3_Installation/1723443860302_0021a157_7c17_4acb_8a6d_4d30fce7760e.png)

Enable python support: Target packages --> Interpreter languages and scripting

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Python3_Installation/1723443992297_71b9abb0_0498_4b09_9ba7_34abc5a322b1.png)

Python3 module format to install options.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Python3_Installation/1723444254315_8e8c8b98_a05e_4d45_b495_1ae4953d8bd7.png)

2\. core python3 modules are Python libraries, which can be added as needed.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Python3_Installation/1723444392554_079d1200_0af2_4c31_9085_02dc4d07d375.png)

External python3 modules are external libraries, which can also be added as needed.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Python3_Installation/1723444410258_ceed9033_736d_4ca8_b96c_85efeac3f158.png)

Then re - compile the file system and perform single - step flashing.

**Note: When configuring Python library support again after compiling and generating the file system, sometimes the added libraries may not take effect. In this case, you can choose to execute the command to regenerate the packages.**
