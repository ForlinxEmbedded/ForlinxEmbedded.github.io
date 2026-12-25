# OK3568 Linux 4.19.232 Debian 11 Installing OpenCV 4.5.5 (Alternate)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/02/2025 | V1.0 | Initial release |

## Overview

Alternate edition of the OK3568 Linux 4.19.232 Debian 11 guide to building and installing OpenCV 4.5.5 from source.

## 1. Downloading the OpenCV Package
[OpenCV 4.5.5 Is Now Available! - OpenCV](https://opencv.org/blog/opencv-4-5-5/) (version 4.5.5 is used here as an example)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-installing-opencv-4-5-5-en/d03_img001.png)

## 2. Extracting the Source Code
### After downloading, transfer the archive to the development board:
```plain
root@ok3568:/home/forlinx# ls
opencv-4.5.5.zip  rknn_mobilenet_demo_Linux  rknn_yolov5_demo_Linux
```

### Extract the archive:
```plain
root@ok3568:/home/forlinx# unzip opencv-4.5.5.zip
Archive:  opencv-4.5.5.zip
dad26339a975b49cfb6c7dbe4bd5276c9dcb36e2
   creating: opencv-4.5.5/
  inflating: opencv-4.5.5/.editorconfig
   creating: opencv-4.5.5/3rdparty/
   creating: opencv-4.5.5/3rdparty/carotene/
  inflating: opencv-4.5.5/3rdparty/carotene/CMakeLists.txt
  inflating: opencv-4.5.5/3rdparty/carotene/README.md
   creating: opencv-4.5.5/3rdparty/carotene/hal/
  inflating: opencv-4.5.5/3rdparty/carotene/hal/CMakeLists.txt
  inflating: opencv-4.5.5/3rdparty/carotene/hal/dummy.cpp
  inflating: opencv-4.5.5/3rdparty/carotene/hal/tegra_hal.hpp
```

## 3. Building the Source Code
### Install dependencies:
```plain
root@ok3568:/home/forlinx# apt install cmake build-essential libgtk2.0-dev libavcodec-dev libavformat-dev libjpeg-dev libswscale-dev libtiff5-dev libgtk2.0-dev pkg-config mlocate
```

### Create the `Makefile` and build:
```plain
root@ok3568:/home/forlinx/opencv-4.5.5# mkdir build
root@ok3568:/home/forlinx/opencv-4.5.5# cd build/
root@ok3568:/home/forlinx/opencv-4.5.5/build# cmake -D WITH_TBB=ON -D WITH_EIGEN=ON -D OPENCV_GENERATE_PKGCONFIG=ON  -D BUILD_DOCS=ON -D BUILD_TESTS=OFF -D BUILD_PERF_TESTS=OFF -D BUILD_EXAMPLES=OFF  -D WITH_OPENCL=OFF -D WITH_CUDA=OFF -D BUILD_opencv_gpu=OFF -D BUILD_opencv_gpuarithm=OFF -D BUILD_opencv_gpubgsegm=O -D CMAKE_BUILD_TYPE=RELEASE -D CMAKE_INSTALL_PREFIX=/usr/local ..
root@ok3568:/home/forlinx/opencv-4.5.5/build# make install
```

## 4. Environment Configuration
### Configuring Dynamic Libraries
Create and edit the `opencv.conf` configuration file:

```plain
root@ok3568:/# vi /etc/ld.so.conf.d/opencv.conf
```

Add the following content:

```plain
/usr/local/lib
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-installing-opencv-4-5-5-en/d03_img002.png)

```plain
root@ok3568:/# ldconfig
```

### Updating `PKG_CONFIG_PATH`
```plain
root@ok3568:/# vi /etc/bash.bashrc
```

Add the following at the end:

```plain
PKG_CONFIG_PATH=$PKG_CONFIG_PATH:/usr/local/lib/pkgconfig
export PKG_CONFIG_PATH
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-installing-opencv-4-5-5-en/d03_img003.png)

## 5. Verifying the Installation
Check the version:

```plain
root@ok3568:/# pkg-config --modversion opencv4
4.5.5
```
