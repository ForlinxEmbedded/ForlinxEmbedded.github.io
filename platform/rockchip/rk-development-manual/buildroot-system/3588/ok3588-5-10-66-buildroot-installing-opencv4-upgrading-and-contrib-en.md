# OK3588 5.10.66 Buildroot Installing OpenCV4, Upgrading OpenCV4, and Compiling the OpenCV contrib Library

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/03/2025 | V1.0 | Initial release |

## Overview

This manual applies to the OK3588 5.10.66 Buildroot system for **installing OpenCV4, upgrading OpenCV4, and compiling the OpenCV third-party library contrib**.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/03/2025 | V1.0 | Initial release |

## Requirements

For application development, the customer needs OpenCV 4.10.0 and the third-party library contrib 4.5.4.

## 1. Source Code Sources

- [https://github.com/opencv/opencv_contrib](https://github.com/opencv/opencv_contrib) — the contrib Git repository.

## 2. Build Flow

Buildroot system: configure OpenCV 4.5.4 >>> upgrade to OpenCV 4.10.0 >>> compile contrib based on OpenCV 4.10.0.

## 3. Build Procedure

### 3.1 Configuring OpenCV 4.5.4 in the Buildroot System

Reference: [buildroot+qt+qcamrea+opencv camera capture, recording, and saving (CSDN blog)](https://blog.csdn.net/qq853728579/article/details/120160277)

1. Because the Linux 5.10.66 + Qt 5.15.2 system does not compile Buildroot by default, you must first compile Buildroot once on the virtual machine. See the attachment *OK3588-C-Compiling Buildroot Application Note V1.0*.
2. In the Buildroot system of the 3588 Linux 5.10.66 kernel, the default OpenCV version is 4.5.4.

Select **Target packages --> Libraries ---> Graphics ---> opencv4**, place the cursor on `opencv4`, and press the `y` key to select it.

Press **Enter** to enter `opencv4` and select the options as shown below (just match the red-box selections):

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-installing-opencv4-upgrading-and-contrib-en/1742799816593_189ccba7_31a6_4303_bf01_1e6256d56f40.png)

After compilation,

Under `OK3588-linux-fs/buildroot/output/OK3588/host/aarch64-buildroot-linux-gnu/sysroot/usr/` there will be an `include` directory and a `lib` directory, where the compiled OpenCV library headers and library files are placed.

### How to Determine Whether OpenCV4 Was Compiled Successfully?

If you can find the `opencv4` directory in `include` and all OpenCV library files starting with `libopencv_*` in `lib`, OpenCV has been added to the Buildroot system.

### 3.2 Upgrading to OpenCV 4.10.0

Reference: [OK3588 5.10.66 Buildroot Package Analysis and Example of Adding the RKMPP Plugin to FFmpeg](https://forlinx-book.yuque.com/rh74yu/rkword/csxyamf4qsu045qc)

Modify `OK3588-linux-fs/buildroot/package/opencv4/openc4.mk`.

Change the version to 4.10.0 and add OpenCL support.

```shell
# just change the version, then modify the build options for different versions
#OPENCV4_VERSION = 4.5.4
OPENCV4_VERSION = 4.10.0
OPENCV4_SITE = $(call github,opencv,opencv,$(OPENCV4_VERSION))
OPENCV4_INSTALL_STAGING = YES
OPENCV4_LICENSE = Apache-2.0
OPENCV4_LICENSE_FILES = LICENSE
OPENCV4_CPE_ID_VENDOR = opencv
OPENCV4_CPE_ID_PRODUCT = opencv
OPENCV4_SUPPORTS_IN_SOURCE_BUILD = NO

# Disabled features (mostly because they are not available in Buildroot), but
# - eigen: OpenCV does not use it, not take any benefit from it.
OPENCV4_CONF_OPTS += \
        -DWITH_1394=OFF \
        -DWITH_CLP=OFF \
        -DWITH_EIGEN=OFF \
        -DWITH_GDAL=OFF \
        -DWITH_GPHOTO2=OFF \
        -DWITH_GSTREAMER_0_10=OFF \
        -DWITH_LAPACK=OFF \
        -DWITH_MATLAB=OFF \
        # -DWITH_OPENCL=OFF
        -DWITH_OPENCL=ON \  # enable OpenCL support
        -DWITH_OPENCL_SVM=OFF \
        -DWITH_OPENEXR=OFF \
        -DWITH_OPENNI2=OFF \
        -DWITH_OPENNI=OFF \
        -DWITH_UNICAP=OFF \
        -DWITH_VA=OFF \
        -DWITH_VA_INTEL=OFF \
        -DWITH_VTK=OFF \
        -DWITH_XINE=OFF
```

After modification, run the Buildroot compile command; it will automatically download the OpenCV 4.10.0 archive to `OK3588-linux-fs/buildroot/dl/opencv4/`.

#### 3.2.1 Compilation Exits with a Hash Value Error

Modify `OK3588-linux-fs/buildroot/package/opencv4/openc4.hash` and add the hash value of the `opencv4-4.10.0.tar.gz` archive.

Install the SHA verification tool on the virtual machine:

```shell
sudo apt-get install hashalot
```

SHA verification command to obtain the hash value:

```shell
sha256sum  opencv4-4.10.0.tar.gz
```

#### 3.2.2 Compilation Exits with a Patch Problem — Delete It

Delete the patch files under `OK3588-linux-fs/buildroot/package/opencv4/` and recompile Buildroot.

## 3. Adding the OpenCV Third-Party Library contrib

What is in contrib?

[Introduction to OpenCV4 and OpenCV-Contrib Modules (CSDN blog)](https://blog.csdn.net/weixin_43162015/article/details/129143223)

For this third-party library, manual compilation is chosen rather than building with Buildroot.

### Reference Documents:

1. [Cross-compiling OpenCV 4.7.0 and OpenCV_contrib source for arm64 (CSDN blog)](https://blog.csdn.net/baidu_16271159/article/details/131442974)
2. `OK3588-linux-fs/buildroot/output/OK3588/build/opencv4-contrib-4.5.5/README.md`

### Procedure

1. First confirm that OpenCV4 is installed and that an `opencv4` folder exists under `OK3588-linux-fs/buildroot/output/OK3588/build/`.
2. Extract the attached `opencv4-contrib-4.5.5` archive to `OK3588-linux-fs/buildroot/output/OK3588/build/`.
3. Configure the CMake tool.

```shell
sudo apt-get install cmake 
```

Since Buildroot does not configure the cross-compiler for us, we must configure it ourselves.

Enter `3588_linux_ubuntu20/OK3588-linux-fs/buildroot/output/OK3588/build/opencv4-4.10.0/platforms/linux/` and modify `aarch64-gnu.toolchain.cmake`. Replace the **GNU_MACHINE** path with the **path + prefix** of the cross-compiler bundled with the Buildroot system.

```shell
set(CMAKE_SYSTEM_PROCESSOR aarch64)
set(GCC_COMPILER_VERSION "" CACHE STRING "GCC Compiler version")
set(GNU_MACHINE "/home/forlinx/3588_linux_ubuntu20/OK3588-linux-fs/buildroot/output/OK3588/host/bin/aarch64-buildroot-linux-gnu" CACHE STRING "GNU compiler triple")
include("${CMAKE_CURRENT_LIST_DIR}/arm.toolchain.cmake")
```

4. Enter `3588_linux_ubuntu20/OK3588-linux-fs/buildroot/output/OK3588/build/opencv4-4.10.0/` (the OpenCV4 source directory), create a folder named `build`, and compile the contrib third-party library with the following command.

```shell
cmake .. -D CMAKE_BUILD_TYPE=Release -D CMAKE_INSTALL_PREFIX=../add_contrib_install -DCMAKE_TOOLCHAIN_FILE=/home/forlinx/3588_linux_ubuntu20/OK3588-linux-fs/buildroot/output/OK3588/build/opencv4-4.10.0/platforms/linux/aarch64-gnu.toolchain.cmake -DOPENCV_EXTRA_MODULES_PATH=/home/forlinx/3588_linux_ubuntu20/OK3588-linux-fs/buildroot/output/OK3588/build/opencv4-contrib-4.5.5/modules
```

`CMAKE_INSTALL_PREFIX`: the storage path for the generated `bin` and `libs`.

`DCMAKE_TOOLCHAIN_FILE`: the path of the CMake cross-compiler.

`DOPENCV_EXTRA_MODULES_PATH`: the path of `modules` in the contrib source.

The above compiles only contrib. To compile OpenCV4 together, refer to the command below.

```shell
cmake ..  -D CMAKE_BUILD_TYPE=Release -D CMAKE_INSTALL_PREFIX=../add_contrib_install  -DWITH_CUDA=OFF  -DENABLE_PRECOMPILED_HEADERS=OFF   -DCMAKE_TOOLCHAIN_FILE=/home/forlinx/3588_linux_ubuntu20/OK3588-linux-fs/buildroot/output/OK3588/build/opencv4-4.10.0/platforms/linux/aarch64-gnu.toolchain.cmake  -DENABLE_PROFILING=OFF -DWITH_OPENCL=OFF    -DBUILD_TESTS=OFF  -DINSTALL_PYTHON_EXAMPLES=OFF -DBUILD_EXAMPLES=OFF  -DWITH_FFMPEG=OFF   -DBUILD_opencv_js=OFF -DENABLE_NEON=ON  -DOPENCV_EXTRA_MODULES_PATH=/home/forlinx/3588_linux_ubuntu20/OK3588-linux-fs/buildroot/output/OK3588/build/opencv4-contrib-4.5.5/modules
```

During the build, the following printout indicates that the cross-compiler path configuration is effective.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-installing-opencv4-upgrading-and-contrib-en/1742800489501_d02ef3d2_8c54_4e32_a967_edd40f7cf01d.png)

If the configuration is wrong, the paths in the red box below will be `/usr/bin/gcc` and `/usr/bin/g++`.

After the CMake build completes, the following printout appears.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-installing-opencv4-upgrading-and-contrib-en/1742800498676_4d8928db_ce24_4581_bab6_866160e7eb62.png)

Because some modules failed to compile and the author did not examine them closely, those modules are skipped for now, using the command below.

```shell
cmake .. -D CMAKE_INSTALL_PREFIX=../add_contrib_install -DCMAKE_TOOLCHAIN_FILE=/home/forlinx/3588_linux_ubuntu20/OK3588-linux-fs/buildroot/output/OK3588/build/opencv4-4.10.0/platforms/linux/aarch64-gnu.toolchain.cmake -DOPENCV_EXTRA_MODULES_PATH=/home/forlinx/3588_linux_ubuntu20/OK3588-linux-fs/buildroot/output/OK3588/build/opencv4-contrib-4.5.5/modules -DBUILD_opencv_xphoto=OFF -DBUILD_opencv_rgbd=OFF -DBUILD_opencv_ximgproc=OFF -DBUILD_opencv_xfeatures2d=OFF
```

5. Run `make -jx`.
    1. Run `nproc` to see how many cores the virtual machine has. In this case it returns 6, so run `make -j6`.
6. Run `make install`; the generated `bin` and `lib` will be installed to the `../add_contrib_install` directory specified by the `CMAKE_INSTALL_PREFIX` macro.
7. Copy the files under the `lib` and `include` directories in `add_contrib_install` to the development board.

## 4. Attachments

[opencv-4.10.0.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45535139/1742800146192-ac31607d-73db-41ee-8e0c-54eff19e271b.zip)

[opencv_contrib-4.5.5.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45535139/1742800128504-592e3c46-cb2b-4b3e-9201-0d8a3941e3f0.zip)

[OK3588-C-Compiling Buildroot Application Note V1.0 .pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2025/pdf/45535139/1742799480476-71fde1b6-5d7b-4e1b-bf99-789f6ec864f0.pdf)
