# OK3588 5.10.209 Forlinx Desktop 22.04 Deploying DeepSeek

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

This guide describes only how to deploy DeepSeek on the OK3588 development board. It does not cover installation of the conversion tool `rkllm-toolkit` or model conversion.

Use an image with the 5.10.209 kernel whenever possible. Otherwise, inference may fail because of an incompatible NPU driver version.

## Background

DeepSeek-R1 is an open-source large language model released by DeepSeek. It is an efficient model that combines strong reasoning capability with broad task applicability.

System version: Ubuntu 22.04 R4.

Linux kernel version: 5.10.209.

## 1. Source Files

- RKLLM model download address, extraction code: `rkllm`
- [https://meta.box.lenovo.com/v/link/view/ad7482f6712844b48902f07287ed3359](https://meta.box.lenovo.com/v/link/view/ad7482f6712844b48902f07287ed3359)
- RKLLM source code and directory description: [https://github.com/airockchip/rknn-llm.git](https://github.com/airockchip/rknn-llm.git)

## 2. Build Procedure

### Installing CMake

The build process requires CMake. Refer to the following manual first.

[04_OK3588 Command-Line Tool Applications and Tests](https://forlinx-book.yuque.com/rh74yu/ok3588/pm5oxmnuxrm3im3i#MivKD)

In the online manual, refer to section **4.15 Ethernet Configuration** to add a DNS resolver with `vi /etc/resolv.conf`.

```text
nameserver 114.114.114.114 # add this line
nameserver 127.0.0.53
options edns0 trust-ad
search .
```

Make sure the development board can ping `baidu.com`.

Run `sudo apt-get update` to update the package list.

Run `sudo apt-get install cmake` to install CMake.

### Building the Test Routine

Copy the attached `rknn-llm` folder to the development board and go to the following path. `build-linux.sh` is the script that generates the executable for Linux.

```bash
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy# ls
build-android.sh  build-linux.sh  CMakeLists.txt  src
```

Use the `whereis` command to determine the compiler paths on the development board.

```bash
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy# whereis gcc
gcc: /usr/bin/gcc /usr/lib/gcc /usr/share/gcc /usr/share/man/man1/gcc.1.gz
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy# whereis g++
g++: /usr/bin/g++ /usr/share/man/man1/g++.1.gz
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy# whereis strip
strip: /usr/bin/strip /usr/share/man/man1/strip.1.gz
```

Modify the compiler paths in `build-linux.sh`.

```bash
GCC_COMPILER_PATH=/usr/bin/
C_COMPILER=${GCC_COMPILER_PATH}gcc
CXX_COMPILER=${GCC_COMPILER_PATH}g++
STRIP_COMPILER=${GCC_COMPILER_PATH}strip
```

Save and exit, grant execution permission to the script, and then build the program.

```bash
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy# chmod 777 build-linux.sh
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy# ./build-linux.sh
```

After the command finishes, an `install/demo_Linux_aarch64` folder is generated in the `deploy` directory. It contains the executable `llm_demo` and the `lib` directory.

```bash
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy/install/demo_Linux_aarch64# ls
lib  llm_demo
```

### Obtaining the Model

[Lenovo Filez](https://meta.box.lenovo.com/v/link/view/ad7482f6712844b48902f07287ed3359)

Download the RKLLM model from the link above and copy it to any path on the development board.

## 3. Test Procedure

Test on the development board:

```bash
cd install/demo_Linux_aarch64			# enter the directory containing the executable
# export lib path
export LD_LIBRARY_PATH=./lib
./llm_demo /path/to/your/rkllm/model 2048 4096  # test command
```

```text
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy/install/demo_Linux_aarch64# export LD_LIBRARY_PATH=./lib
root@ok3588:/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B_Demo/deploy/install/demo_Linux_aarch64# ./llm_demo /DeepSeek-R1-Distill-Qwen-1.5B_W8A8_RK3588.rkllm 2048 4096
rkllm init start
W rkllm: Warning: Your rknpu driver version is too low, please upgrade to 0.9.7.

I rkllm: rkllm-runtime version: 1.1.4, rknpu driver version: 0.9.6, platform: RK3588

rkllm init success

********************** Enter the number of a question below to get its answer, or enter your own question **********************

[0] A cage contains chickens and rabbits. Counting heads gives 14 and counting legs gives 38. How many chickens and rabbits are there?
[1] There are 28 children lined up in a row. Counting from the left, the 10th child is Xue Dou. What is his position when counted from the right?

*************************************************************************

user:
```

## 4. Attachments

- RKNN LLM source code:

[rknn-llm.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45535139/1740214681384-e22c9d0a-215d-42ce-89ef-ff342b8a2665.zip)
