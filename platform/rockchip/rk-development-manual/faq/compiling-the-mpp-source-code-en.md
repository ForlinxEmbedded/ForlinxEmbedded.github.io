# Compiling the MPP Source Code

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/06/2026 | V1.0 | Initial release |


## Overview

The method described here applies to all RK platforms.

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/06/2026 | V1.0 | Initial release |
| 17/07/2026 | V1.1 | Added OK1126B MPP source compilation issue |

## 1. Source Code Location

Under any SDK source tree: `external/mpp`.

## 2. Compilation Method

### 2.1 Modify the compiler configuration

Edit `arm.linux.cross.cmake` in `mpp/build/linux/aarch64`:

```text
cmake_minimum_required( VERSION 2.6.3 )

SET(CMAKE_SYSTEM_NAME Linux)
SET(CMAKE_C_COMPILER "aarch64-linux-gnu-gcc")
SET(CMAKE_CXX_COMPILER "aarch64-linux-gnu-g++")
#SET(CMAKE_SYSTEM_PROCESSOR "armv7-a")
SET(CMAKE_SYSTEM_PROCESSOR "armv8-a")

add_definitions(-fPIC)
add_definitions(-DARMLINUX)
add_definitions(-Dlinux)
```text
Modify `CMAKE_C_COMPILER` and `CMAKE_CXX_COMPILER` to use `aarch64-linux-gcc` and `aarch64-linux-g++` under `buildroot/output/OK35XX/host/bin`.

Using OK3568 as an example, the modified file is:

```text
cmake_minimum_required( VERSION 2.6.3 )

SET(CMAKE_SYSTEM_NAME Linux)
SET(CMAKE_C_COMPILER "/home/forlinx/3568/OK3568-linux-sdk5.10/buildroot/output/OK3568/host/bin/aarch64-linux-gcc")
SET(CMAKE_CXX_COMPILER "/home/forlinx/3568/OK3568-linux-sdk5.10/buildroot/output/OK3568/host/bin/aarch64-linux-g++")
#SET(CMAKE_SYSTEM_PROCESSOR "armv7-a")
SET(CMAKE_SYSTEM_PROCESSOR "armv8-a")

add_definitions(-fPIC)
add_definitions(-DARMLINUX)
add_definitions(-Dlinux)
```text
### 2.2 Generate the Makefile with cmake

After the modification above, run `make-Makefiles.bash` in `mpp/build/linux/aarch64`:

![Running make-Makefiles.bash](https://cdn.nlark.com/yuque/0/2026/png/45444988/1781753350389-b00083da-f1c8-4407-aa29-05e8b847d4a7.png)

This generates a `Makefile`.

Before compilation:

![Directory before compilation](https://cdn.nlark.com/yuque/0/2026/png/45444988/1781753365028-e1352744-d38a-432e-9848-0bb0d2163beb.png)

After compilation:

![Directory after compilation](https://cdn.nlark.com/yuque/0/2026/png/45444988/1781753371445-68876755-3e0d-46f3-8687-2f0f144e6813.png)

### 2.3 Build with make

Once the `Makefile` exists, run `make -j4` to complete the build:

![Running make -j4](https://cdn.nlark.com/yuque/0/2026/png/45444988/1781753385729-6f646548-52a4-43ce-94d5-e2a2f82d0f09.png)

When progress reaches 100%, the build is complete. A `test` directory is created in the current directory containing the compiled tools:

![Compiled tools in the test directory](https://cdn.nlark.com/yuque/0/2026/png/45444988/1781753410115-8da3ed8d-8e54-4042-b2cc-1ce4fc7c1e1c.png)

For tool usage, refer to `Rockchip_Developer_Guide_MPP_CN.pdf`.

## Appendix: Checking the MPP Library Version

Inspect `rockchip_mpp.pc.cmake` under `external/mpp/pkgconfig`:

![rockchip_mpp.pc.cmake](https://cdn.nlark.com/yuque/0/2026/png/45444988/1781753533528-4845c56c-3300-424f-b9f7-7fe1e9facdcd.png)

There is also a VPU file in the same directory: `rockchip_vpu.pc.cmake`:

![rockchip_vpu.pc.cmake](https://cdn.nlark.com/yuque/0/2026/png/45444988/1781753576988-5d84d0e0-e129-49fd-a484-433a15bd69e7.png)

## OK1126B MPP Source Compilation Issue

When building the MPP package from the OK1126B source tree, the following issue has been observed:

1. Follow the steps above to modify the cross-compiler in `arm.linux.cross.cmake`, then run `make-Makefiles.bash`; an error occurs:

![make-Makefiles.bash error on OK1126B](https://cdn.nlark.com/yuque/0/2026/png/45444988/1784256482995-23240f23-1e7e-4ee2-abd8-ec17154c10dc.png)

2. Modify the command as prompted:

![Suggested command line](https://cdn.nlark.com/yuque/0/2026/png/45444988/1784256497394-1c0a6bd6-2ed9-4827-b50a-849db107194a.png)

Add the `--toolchain` argument:

```text
forlinx@ubuntu:~/35xx-nas/1126b/OK1126B-linux-source/external/mpp/build/linux/aarch64$ ./make-Makefiles.bash --toolchain /home/forlinx/35xx-nas/1126b/OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/host/bin/aarch64-linux-
```text
The build then completes normally:

![Successful Makefile generation](https://cdn.nlark.com/yuque/0/2026/png/45444988/1784256531572-74b2a9cc-c08e-4a28-8c8f-4d2fac92db8f.png)

Once the `Makefile` has been generated, continue with the steps above.
