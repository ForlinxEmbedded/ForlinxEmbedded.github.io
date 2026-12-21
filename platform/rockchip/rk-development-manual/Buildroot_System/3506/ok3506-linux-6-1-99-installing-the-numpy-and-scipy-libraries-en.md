# OK3506 Linux 6.1.99 Installing the numpy and scipy Libraries

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Issue Background

In the Linux source environment of the Forlinx OK3506 (Rockchip RK3506 platform), running the top-level automated build script (`./build.sh`) to build the rootfs stops at the `python-numpy` (1.25.0) configuration stage, causing the overall image packaging to fail.

Error message:

![Build error during python-numpy configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-installing-the-numpy-and-scipy-libraries-en/1780458075423_f087d81e_e017_415f_a04c_50cc79ae548e.png)

Core error:

```text
output/rockchip_ok3506_emmc/build/python-numpy-1.25.0/numpy/meson.build:203:49: 
ERROR: Could not get pkg-config variable and no default provided for <PkgConfigDependency lapack: True None>
```

## 2. Cause Analysis

**Dependency lookup failure (host isolation):** Although Buildroot has already built the `lapack` and `openblas` libraries successfully (under the `build/` directory), the Meson build system used by `python-numpy` cannot find the corresponding `.pc` description files via `pkg-config` inside the cross-compilation sandbox.

**Hard-coded build script logic:** The file `buildroot/package/python-numpy/python-numpy.mk` contains the following condition:

```text
ifeq ($(BR2_PACKAGE_LAPACK),y)
PYTHON_NUMPY_CONF_OPTS += -Dlapack=lapack
```

As long as LAPACK is enabled globally, this script forcibly passes `-Dlapack=lapack` to Meson, which then performs a mandatory search of the system environment variables. Without path guidance, configuration fails directly.

## 3. Solution

Open `buildroot/package/python-numpy/python-numpy.mk`, delete the original `ifeq ... endif` external library lookup logic, and force both the Target and Host configuration parameters to `none`.

Original configuration:

![Original python-numpy.mk configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-installing-the-numpy-and-scipy-libraries-en/1780456544231_92534c92_ae27_4e63_a930_b8bc4d788ee1.png)

The correct complete file is:

```text
################################################################################
#
# python-numpy
#
################################################################################

PYTHON_NUMPY_VERSION = 1.25.0
PYTHON_NUMPY_SOURCE = numpy-$(PYTHON_NUMPY_VERSION).tar.gz
PYTHON_NUMPY_SITE = https://github.com/numpy/numpy/releases/download/v$(PYTHON_NUMPY_VERSION)
PYTHON_NUMPY_LICENSE = BSD-3-Clause, MIT, Zlib
PYTHON_NUMPY_LICENSE_FILES = \
        LICENSE.txt \
        numpy/core/src/multiarray/dragon4.c \
        numpy/core/include/numpy/libdivide/LICENSE.txt \
        numpy/linalg/lapack_lite/LICENSE.txt \
        tools/npy_tempita/license.txt
PYTHON_NUMPY_CPE_ID_VENDOR = numpy
PYTHON_NUMPY_CPE_ID_PRODUCT = numpy

PYTHON_NUMPY_DEPENDENCIES = host-python-cython python3
HOST_PYTHON_NUMPY_DEPENDENCIES = host-python-cython

PYTHON_NUMPY_CONF_ENV += \
        _PYTHON_SYSCONFIGDATA_NAME=$(PKG_PYTHON_SYSCONFIGDATA_NAME) \
        PYTHONPATH=$(PYTHON3_PATH)


PYTHON_NUMPY_CONF_OPTS = -Dblas=none -Dlapack=none
HOST_PYTHON_NUMPY_CONF_OPTS = -Dblas=none -Dlapack=none


define PYTHON_NUMPY_FIXUP_NPY_PKG_CONFIG_FILES
        $(SED) '/^pkgdir=/d;/^prefix=/i pkgdir=$(PYTHON3_PATH)/site-packages/numpy/core' \
                $(PYTHON3_PATH)/site-packages/numpy/core/lib/npy-pkg-config/npymath.ini
endef
PYTHON_NUMPY_POST_INSTALL_STAGING_HOOKS += PYTHON_NUMPY_FIXUP_NPY_PKG_CONFIG_FILES

PYTHON_NUMPY_INSTALL_STAGING = YES


$(eval $(meson-package))
$(eval $(host-meson-package))
```

After the modification, Buildroot retains a `.stamp_configured` marker for packages that have already been configured, so the stale cache must be cleared manually for the modified `.mk` template to take effect:

```text
# 1. Clear the local python-numpy build cache
make -C buildroot python-numpy-dirclean
```

Then build:

```text
./build.sh buildroot
```
