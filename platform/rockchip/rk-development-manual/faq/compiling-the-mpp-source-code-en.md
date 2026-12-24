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

![Running make-Makefiles.bash](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/compiling-the-mpp-source-code-en/1781753350389_b00083da_f1c8_4407_aa29_05e8b847d4a7.png)

This generates a `Makefile`.

Before compilation:

![Directory before compilation](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/compiling-the-mpp-source-code-en/1781753365028_e1352744_d38a_432e_9848_0bb0d2163beb.png)

After compilation:

![Directory after compilation](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/compiling-the-mpp-source-code-en/1781753371445_68876755_3e0d_46f3_8687_2f0f144e6813.png)

### 2.3 Build with make

Once the `Makefile` exists, run `make -j4` to complete the build:

![Running make -j4](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/compiling-the-mpp-source-code-en/1781753385729_6f646548_52a4_43ce_94d5_e2a2f82d0f09.png)

When progress reaches 100%, the build is complete. A `test` directory is created in the current directory containing the compiled tools:

![Compiled tools in the test directory](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/compiling-the-mpp-source-code-en/1781753410115_8da3ed8d_8e54_4042_b2cc_1ce4fc7c1e1c.png)

For tool usage, refer to `Rockchip_Developer_Guide_MPP_CN.pdf`.

## Appendix: Checking the MPP Library Version

Inspect `rockchip_mpp.pc.cmake` under `external/mpp/pkgconfig`:

![rockchip_mpp.pc.cmake](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/compiling-the-mpp-source-code-en/1781753533528_4845c56c_3300_424f_b9f7_7fe1e9facdcd.png)

There is also a VPU file in the same directory: `rockchip_vpu.pc.cmake`:

![rockchip_vpu.pc.cmake](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/compiling-the-mpp-source-code-en/1781753576988_5d84d0e0_e129_49fd_a484_433a15bd69e7.png)

## OK1126B MPP Source Compilation Issue

When building the MPP package from the OK1126B source tree, the following issue has been observed:

1. Follow the steps above to modify the cross-compiler in `arm.linux.cross.cmake`, then run `make-Makefiles.bash`; an error occurs:

![make-Makefiles.bash error on OK1126B](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/compiling-the-mpp-source-code-en/1784256482995_23240f23_1e7e_4ee2_abd8_ec17154c10dc.png)

2. Modify the command as prompted:

![Suggested command line](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/compiling-the-mpp-source-code-en/1784256497394_1c0a6bd6_2ed9_4827_b50a_849db107194a.png)

Add the `--toolchain` argument:

```text
forlinx@ubuntu:~/35xx-nas/1126b/OK1126B-linux-source/external/mpp/build/linux/aarch64$ ./make-Makefiles.bash --toolchain /home/forlinx/35xx-nas/1126b/OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/host/bin/aarch64-linux-
```text
The build then completes normally:

![Successful Makefile generation](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/compiling-the-mpp-source-code-en/1784256531572_74b2a9cc_c08e_4a28_8c8f_4d2fac92db8f.png)

Once the `Makefile` has been generated, continue with the steps above.
