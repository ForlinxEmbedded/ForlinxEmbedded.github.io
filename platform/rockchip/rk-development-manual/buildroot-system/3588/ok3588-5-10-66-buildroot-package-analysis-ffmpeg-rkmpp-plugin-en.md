# OK3588 5.10.66 Buildroot Package Analysis and Example of Adding the RKMPP Plugin to FFmpeg

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |

## Overview

Buildroot fundamentals.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |

Target platform: OK3588

Obtaining the source code:

```bash
git clone -b jellyfin-mpp --depth=1 https://github.com/nyanmisaka/mpp.git rkmpp
git clone -b jellyfin-rga --depth=1 https://github.com/nyanmisaka/rk-mirrors.git rkrga
git clone --depth=1 https://github.com/nyanmisaka/ffmpeg-rockchip.git ffmpeg
```

Reference: [Compilation · nyanmisaka/ffmpeg-rockchip Wiki (github.com)](https://github.com/nyanmisaka/ffmpeg-rockchip/wiki/Compilation)

Packages modified: `rockchip-mpp`, `rockchip-rga`, `opencv4`, `ffmpeg`.

### 1. Buildroot Fundamentals

Buildroot is a tool that builds a complete Linux system for embedded systems simply and automatically using cross-compilation.

To achieve this, Buildroot can generate a cross-compilation toolchain, a root filesystem, a Linux kernel image, and a bootloader for your system. Buildroot can be used independently with any combination of these options (for example, you can use an existing cross-compilation toolchain and compile only the root filesystem). Buildroot is mainly used by developers working on embedded systems. Embedded systems typically use processors other than the conventional x86 processors used in PCs; they can be PowerPC processors, MIPS processors, ARM processors, and so on.

Original reference: [Buildroot Chinese User Manual (CSDN blog)](https://blog.csdn.net/haimo_free/article/details/107677695)

### 2. Adding a Software Package to Buildroot

Refer to section 17.1 of the Chinese manual. This section modifies `ffmpeg.mk` and `rockchip-mpp.mk` to adapt the FFmpeg RKMPP plugin.

#### 2.1 Adding the rockchip-mpp Package

Enter the Buildroot directory and check `./package/rockchip/`.

```bash
tree -L 1
.
├── Config.in
├── rockchip.mk
```

Config.in

As you can see, the syntax of `Config.in` is almost identical to Kconfig, except that `CONFIG_` becomes `BR2_PACKAGE_`. In fact, this is a naming rule derived by Buildroot through a series of its own tools and scripts, which is described below.

```text
menuconfig BR2_PACKAGE_ROCKCHIP
        bool "Rockchip Platform"

if BR2_PACKAGE_ROCKCHIP

config BR2_PACKAGE_ROCKCHIP_HAS_ISP1
        bool
        help
          Has Rockchip ISP1

config BR2_PACKAGE_ROCKCHIP_HAS_ISP2
        bool
        help
          Has Rockchip ISP2

config BR2_PACKAGE_ROCKCHIP_HAS_ISP3
        bool
        help
          Has Rockchip ISP3

choice
        default BR2_PACKAGE_RK3588
        prompt "Rockchip SoC"

config BR2_PACKAGE_RK3399
        bool "rk3399 chip"
        select BR2_ROCKCHIP_HAS_ISP1
        help
          Use Rockchip's rk3399 SoC

config BR2_PACKAGE_RK356X
        bool "rk356x chip"
        select BR2_ROCKCHIP_HAS_ISP2
        help
          Use Rockchip's rk356x SoC

config BR2_PACKAGE_RK3588
        bool "rk3588"
        select BR2_PACKAGE_ROCKCHIP_HAS_ISP3
        help
          Use Rockchip's rk3588 SoC

endchoice

# Camera Engine packages
```

rockchip.mk

```text
include $(sort $(wildcard package/rockchip/*/*.mk))
```

Next, analyze the configuration of the rockchip-mpp package.

First, the naming rules are introduced.

The relationship between the software package name, the configuration entry name, and the makefile variable prefix:

In Buildroot, the following relationships exist among them:

- The software package name, which is also the package directory name and the `.mk` file name.
- The configuration entry name is the name declared in `Config.in`.
- The makefile variable prefix.

The following rules must be used to ensure consistency among these elements:

- The package directory and `.mk` file name are the package name itself, for example `package/foo-bar_boo/foo-bar_boo.mk`.
- The make directory name is the package name itself, for example `foo-bar_boo`.
- The configuration entry name is the uppercase package name with `-` replaced by `_` and prefixed with `BR2_PACKAGE`, for example `BR2_PACKAGE_FOO_BAR_BOO`.
- The `.mk` file variable prefix is the uppercase package name with `-` replaced by `_`, for example `FOO_BAR_BOO_VERSION`.

```bash
tree -L 1
├── Config.in
├── rockchip-mpp.hash #During the package build, the hash checksum is compared; the build exits if the check fails. It usually stores the sha256 values of the downloaded archive and license
└── rockchip-mpp.mk
```

rockchip-mpp.mk

```text
################################################################################
#
# rockchip-mpp
#
################################################################################

#ROCKCHIP_MPP_SITE = $(TOPDIR)/../external/mpp
ROCKCHIP_MPP_SITE = $(TOPDIR)/../../../tools/rkmpp  #configure the source download path
ROCKCHIP_MPP_VERSION = develop#configure the source version; a rockchip-mpp-$(ROCKCHIP_MPP_VERSION) directory is created under the build directory
ROCKCHIP_MPP_SITE_METHOD = local  #download locally



ROCKCHIP_MPP_LICENSE = Apache-2.0  #license type
ROCKCHIP_MPP_LICENSE_FILES = LICENSE.md  #license file

ROCKCHIP_MPP_CONF_OPTS = "-DRKPLATFORM=ON" #build option; CONF_OPTS is finally added to the build options of tools such as CMake

ROCKCHIP_MPP_DEPENDENCIES += libdrm

ROCKCHIP_MPP_INSTALL_STAGING = YES #whether to install in the staging space; set to YES when the library is needed as a dependency, and it will finally be placed in the staging directory

#Add CMake build options according to the Config.in build options
ifeq ($(BR2_PACKAGE_ROCKCHIP_MPP_ALLOCATOR_DRM),y) 
ROCKCHIP_MPP_CONF_OPTS += "-DHAVE_DRM=ON"
endif

ifeq ($(BR2_PACKAGE_ROCKCHIP_MPP_TESTS),y)
ROCKCHIP_MPP_CONF_OPTS += "-DBUILD_TEST=ON"
endif
# Perform Git repository operations in the rsync stage
define ROCKCHIP_MPP_LINK_GIT  
        rm -rf $(@D)/.git
        ln -s $(SRCDIR)/.git $(@D)/
endef
ROCKCHIP_MPP_POST_RSYNC_HOOKS += ROCKCHIP_MPP_LINK_GIT #add a HOOK operation; see PS below

define ROCKCHIP_MPP_REMOVE_NOISY_LOGS
        sed -i -e "/pp_enable %d/d" \
                $(@D)/mpp/hal/vpu/jpegd/hal_jpegd_vdpu2.c || true
        sed -i -e "/reg size mismatch wr/i    if (0)" \
                $(@D)/osal/driver/vcodec_service.c || true
endef
ROCKCHIP_MPP_POST_RSYNC_HOOKS += ROCKCHIP_MPP_REMOVE_NOISY_LOGS

$(eval $(cmake-package))
```

PS: The HOOK operation is introduced in section 17.22 of the official manual.

The generic infrastructure (and the autotools- and CMake-based infrastructures derived from it) allows a package to specify hooks. These hooks define additional operations to be executed after the corresponding steps. Most hooks are not really useful for generic packages, because the `.mk` file already fully controls what the package does in each step of the build process.

HOOK operations provide space for executing custom commands for all build steps of a package:

DOWNLOAD, EXTRACT, RSYNC, PATCH, CONFIGURE, BUILD, INSTALL, INSTALL_STAGING, INSTALL_TARGET, INSTALL_IMAGES, LEGAL_INFO

#### 2.2 Adding the FFmpeg Package

```bash
tree -L 1 
├── Config.in
├── ffmpeg.hash
├── ffmpeg.mk
└── patch   #These patches were originally in the upper directory, but since the FFmpeg package source and version were modified, they no longer apply and were placed in patch/
    ├── 0001-swscale-x86-yuv2rgb-Fix-build-without-SSSE3.patch
    ├── 0002-avcodec-vaapi_h264-skip-decode-if-pic-has-no-slices.patch
    ├── 0003-libavutil-Fix-mips-build.patch
    └── 0004-configure-add-extralibs-to-extralibs_xxx.patch
```

ffmpeg.mk

```text
#FFMPEG_VERSION = 4.4.1
#FFMPEG_SOURCE = ffmpeg-$(FFMPEG_VERSION).tar.xz
#FFMPEG_SITE = http://ffmpeg.org/releases
FFMPEG_SITE = $(TOPDIR)/../../../tools/ffmpeg-rockchip-master
FFMPEG_VERSION = master
FFMPEG_SITE_METHOD = local
FFMPEG_INSTALL_STAGING = YES
···
ifeq ($(BR2_PACKAGE_ROCKCHIP_MPP),y)
FFMPEG_CONF_OPTS += --enable-rkmpp --enable-version3
FFMPEG_DEPENDENCIES += rockchip-mpp
endif
···
# Override FFMPEG_CONFIGURE_CMDS: FFmpeg does not support --target and others
#A variable named <stage>_CMDS overrides the operations of that stage; here the CONFIGURE stage commands execute the operations defined below
define FFMPEG_CONFIGURE_CMDS
        (cd $(FFMPEG_SRCDIR) && rm -rf config.cache && \
        $(TARGET_CONFIGURE_OPTS) \
        $(TARGET_CONFIGURE_ARGS) \
        $(FFMPEG_CONF_ENV) \ # operations to be performed on the build environment before compilation
        ./configure \
                --enable-cross-compile \
                --cross-prefix=$(TARGET_CROSS) \
                --sysroot=$(STAGING_DIR) \
                --host-cc="$(HOSTCC)" \
                --arch=$(BR2_ARCH) \
                --target-os="linux" \
                --disable-stripping \
                --pkg-config="$(PKG_CONFIG_HOST_BINARY)" \
                $(SHARED_STATIC_LIBS_OPTS) \
                $(FFMPEG_CONF_OPTS) \
        )
endef

define FFMPEG_REMOVE_EXAMPLE_SRC_FILES
        rm -rf $(TARGET_DIR)/usr/share/ffmpeg/examples
endef
FFMPEG_POST_INSTALL_TARGET_HOOKS += FFMPEG_REMOVE_EXAMPLE_SRC_FILES

$(eval $(autotools-package))
```

#### 2.3 Upgrading the OpenCV Package

In Buildroot, version upgrades and adaptation of any third-party tool package must be handled with care. After changing the configuration of the above packages, we may encounter many incompatibilities in software versions based on FFmpeg, which is also why we do not cross-compile and then port directly to the board.

The videoio module of OpenCV 4.5.4 fails to compile because it lacks the `AVCodec codec` structure provided by FFmpeg 4.4.1's AVStream. In fact, it is not surprising that FFmpeg-based tools have problems, because we are using FFmpeg version 6.1.

Fortunately, by comparing the FFmpeg source code with different versions of OpenCV source code, we can find that version 4.7.0 provides a compatibility solution for this FFmpeg change.

```c
// AVStream.codec deprecated in favor of AVStream.codecpar
// https://github.com/FFmpeg/FFmpeg/blob/b6af56c034759b81985f8ea094e41cbd5f7fecfb/doc/APIchanges#L1039-L1040
#if LIBAVFORMAT_BUILD >= CALC_FFMPEG_VERSION(59, 16, 100)
//#if LIBAVFORMAT_BUILD >= CALC_FFMPEG_VERSION(57, 33, 100)
#  define CV_FFMPEG_CODECPAR
#  define CV_FFMPEG_CODEC_FIELD codecpar #codec in 4.1.1 became codecpar in 6.1
#else
#  define CV_FFMPEG_CODEC_FIELD codec
#endif
```

Next, just upgrade to OpenCV 4.7.0.

```text
#just change the version, then modify the build options for different versions
#OPENCV4_VERSION = 4.5.4
OPENCV4_VERSION = 4.7.0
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
        -DWITH_OPENCL=ON \  #enable OpenCL support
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
