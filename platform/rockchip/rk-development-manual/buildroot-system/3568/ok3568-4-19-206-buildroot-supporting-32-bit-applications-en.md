# OK3568 4.19.206 Buildroot Supporting 32-Bit Applications

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Compatibility Method for 32-bit Applications

The 3568 is a 64-bit processor, and the cross-compiler provided is also 64-bit. Therefore, if you intend to compile 32-bit applications, you must already have your own cross-compilation toolchains. 

    gcc-linaro-7.5.0-2019.12-x86_64_arm-linux-gnueabihf

Taking cross-compilation tools as an example, this describes how to use a 32-bit cross-compiler to compile 32-bit applications for running on the 3568 platform.

The 3568 kernel, as shipped by default, already supports EL0, so no additional kernel configuration is required.

Currently, the only missing component is the 32-bit runtime library. Follow these steps to set it up:

    Package the lib directory under the libc directory in the cross-compilation tool chain
    
    	gcc-linaro-7.5.0-2019.12-x86_64_arm-linux-gnueabihf/arm-linux-gnueabihf/libc

Manually create a /lib32 folder in the root directory of the development board.

```text
cp ./* /lib32/ -rf					//Place the packaged library file in the development board root directory/lib32 as the runtime library.
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/lib32 //Add an environment variable to add lib32 to the lookup path	
ln -s /lib32/ld-linux-armhf.so.3 /lib 						//Create a soft connection
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Compatibility_Method_for_32_bit_Applications/1719646087203_a31d8858_e0e4_4049_9291_7628e9643ec8.png)

Use ld-linux- armhf. so. 3 --list as the ldd command to detect the library files required by test. It is found that all the library files exist. Execute the test executable file successfully.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Compatibility_Method_for_32_bit_Applications/1719646087367_2184fde5_7862_42a2_a607_196124d3202a.png)

In the development environment, check that the test is 32-bit ELF

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Compatibility_Method_for_32_bit_Applications/1719646087556_8232b693_551a_4c4b_a487_5ca96edc3fa5.png)



**Note: The glibc version used in the cross-compilation tool chain found by yourself must meet the glibc version required by the application, otherwise it cannot run normally.**

Tip: You can also manually specify the location of libraries in/lib/ld-linux-armhf. So. 3 --library-path/lib32 --list/home/forlinx/test.
