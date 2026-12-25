# OK3588 5.10.209 Forlinx Desktop 22.04 Deploying DeepSeek (Alternate)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/02/2025 | V1.0 | Initial release |

## Overview

This document describes only how to deploy DeepSeek on the OK3588 development board; it does not cover installing the `rkllm-toolkit` conversion tool or model conversion.
Use an image with the 5.10.209 kernel whenever possible; otherwise inference may fail due to an incompatible NPU driver version.

## Requirements
+ DeepSeek-R1 is an open-source large language model released by DeepSeek, offering strong reasoning capability and broad task applicability.


:::color2
System version: Ubuntu 22.04 R4

:::

:::color2
Linux kernel version: 5.10.209

:::

## 1. Source Code Sources
+ RKLLM model download address, extraction code: `rkllm`
+ [https://meta.box.lenovo.com/v/link/view/ad7482f6712844b48902f07287ed3359](https://meta.box.lenovo.com/v/link/view/ad7482f6712844b48902f07287ed3359)
+ RKLLM source code and directory structure description
+ [https://github.com/airockchip/rknn-llm.git](https://github.com/airockchip/rknn-llm.git)

## 2. Build Procedure
### Building the test program requires the `cmake` tool, so download `cmake` first
[04_OK3588 Command-Line Tool Application and Testing](https://forlinx-book.yuque.com/rh74yu/ok3588/pm5oxmnuxrm3im3i#MivKD)

Refer to section **4.15 Ethernet Configuration** in the online manual,

add a DNS resolver with `vi /etc/resolv.conf`

```shell
nameserver 114.114.114.114 # add this line
nameserver 127.0.0.53
options edns0 trust-ad
search .
```

Make sure the development board can ping baidu.com.

Run `sudo apt-get update` to update the package list.

Run `sudo apt-get install cmake` to install `cmake`

#### Building the Test Example
Copy the `rknn-llm` folder from the annex to the development board and enter the following path. `build-linux.sh` is the script that generates the Linux executable.

```shell
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy# ls
build-android.sh  build-linux.sh  CMakeLists.txt  src
```

Use `whereis` to determine the compiler path on the development board.

```shell
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy# whereis gcc
gcc: /usr/bin/gcc /usr/lib/gcc /usr/share/gcc /usr/share/man/man1/gcc.1.gz
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy# whereis g++
g++: /usr/bin/g++ /usr/share/man/man1/g++.1.gz
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy# whereis strip
strip: /usr/bin/strip /usr/share/man/man1/strip.1.gz
```

Modify the cross-compiler path in `build-linux.sh`,

```shell
GCC_COMPILER_PATH=/usr/bin/
C_COMPILER=${GCC_COMPILER_PATH}gcc
CXX_COMPILER=${GCC_COMPILER_PATH}g++
STRIP_COMPILER=${GCC_COMPILER_PATH}strip
```

After saving and exiting, grant execute permission to the script and build the program

```shell
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy# chmod 777 build-linux.sh
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy# ./build-linux.sh
```

When it finishes, a `deploy/install/demo_Linux_aarch64` folder is generated containing the executable `llm_demo` and a `lib` folder.

```shell
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy/install/demo_Linux_aarch64# ls
lib  llm_demo
```

##### Obtaining the Model
[Lenovo Filez](https://meta.box.lenovo.com/v/link/view/ad7482f6712844b48902f07287ed3359)

You can download the RKLLM model from the link above and copy it to any path on the development board.

## 3. Testing
Test on the development board

```shell
cd install/demo_Linux_aarch64			# go to the directory of the executable
# export lib path
export LD_LIBRARY_PATH=./lib
./llm_demo /path/to/your/rkllm/model 2048 4096  # test command
```

```shell
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy/install/demo_Linux_aarch64# export LD_LIBRARY_PATH=./lib
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy/install/demo_Linux_aarch64# ./llm_demo /DeepSeek-R1-Distill-Qwen-1.5B_W8A8_RK3588.rkllm 2048 4096
rkllm init start
W rkllm: Warning: Your rknpu driver version is too low, please upgrade to 0.9.7.

I rkllm: rkllm-runtime version: 1.1.4, rknpu driver version: 0.9.6, platform: RK3588

rkllm init success

********************** Enter the number of a question below to get an answer, or type your own question **********************

[0] A cage holds some chickens and rabbits. There are 14 heads and 38 legs in total. How many chickens and how many rabbits are there?
[1] 28 children stand in a row. The 10th child from the left is Xuedou. What position is he from the right?

*************************************************************************


user:
```

## 4. Annex
+ `rknnllm` source files

[rknn-llm.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45535139/1740214681384-e22c9d0a-215d-42ce-89ef-ff342b8a2665.zip)
