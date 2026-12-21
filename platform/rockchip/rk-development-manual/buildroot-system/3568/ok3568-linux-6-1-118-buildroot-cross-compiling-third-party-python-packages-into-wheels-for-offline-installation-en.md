# OK3568 Linux 6.1.118 Buildroot Cross-Compiling Third-Party Python Packages into Wheels for Offline Installation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 15/12/2025 | V1.0 | Initial release |

## 1. Overview
This document describes how to cross-compile third-party Python packages into aarch64 wheels on an x86 virtual machine, copy them to an OK3568 development board, and install them offline with `pip3 install --no-index`. This is intended for boards without network access. Python 3 must be installed on the board in advance.

## 2. Principles
Python packages fall into two categories:

| Type | Examples | Description |
| --- | --- | --- |
| Pure Python packages | pyserial, requests | No C code; can be built or downloaded directly on x86 |
| Packages with C extensions | numpy, cffi, pycryptodome | Must be cross-compiled with the aarch64 toolchain; otherwise, import fails on the board |

Cross-compilation uses `crossenv`, which builds wheels based on the Buildroot host Python (the same 3.11.8 version as on the board) and the Buildroot cross toolchain (`buildroot/output/rockchip_ok3568-c/host/`). The build machine needs access to pypi.org; the board does not need network access at any stage.

## 3. Setting Up the Cross-Compilation Environment
The scripts in the following directory encapsulate all steps (see the Appendix at the end of this document):

```text
forlinx@ubuntu:~$ cd /home/forlinx/xhdl_debug/wheel_build
forlinx@ubuntu:~/xhdl_debug/wheel_build$ ./setup_env.sh
...
=== Environment ready. Use: . ./cross311/bin/activate && export PKG_CONFIG_PATH=/home/forlinx/xhdl_debug/wheel_build/ffi-fix && cross-pip3 wheel <package> -w wheels/
platform: linux-aarch64
```

![Environment setup](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-cross-compiling-third-party-python-packages-into-wheels-for-offline-installation-en/1797383748775_70cba1f4_4e55_46b8_bcf7_3d0b4ee4b33c.png)

The core steps of the script are shown below. If the environment path differs, only change the `BR=` variable.

```text
BR=<SDK>/buildroot/output/rockchip_ok3568-c
SYS=$BR/host/aarch64-buildroot-linux-gnu/sysroot

# 1. Create a venv with the Buildroot host Python, bootstrap pip, and install crossenv
$BR/host/bin/python3 -m venv --without-pip pybase311
./pybase311/bin/python3 -m ensurepip
./pybase311/bin/python3 -m pip install crossenv

# 2. Create the aarch64 cross environment.
#    --machine aarch64 is required; otherwise the wheel platform tag is incorrectly set to x86_64
./pybase311/bin/python3 -m crossenv --machine aarch64 \
    --cc $BR/host/bin/aarch64-buildroot-linux-gnu-gcc \
    --cxx $BR/host/bin/aarch64-buildroot-linux-gnu-g++ \
    --sysroot $SYS \
    $BR/host/bin/python3 cross311

# 3. Upgrade setuptools on both the build and cross sides
#    (older versions do not recognize the new pyproject license format)
. ./cross311/bin/activate
build-pip3 install -U 'setuptools>=77' wheel
cross-pip3 install -U 'setuptools>=77' wheel
```

## 4. Building Wheels

### 4.1 Pure Python Packages

```text
forlinx@ubuntu:~/xhdl_debug/wheel_build$ . ./cross311/bin/activate
(cross311) forlinx@ubuntu:~/xhdl_debug/wheel_build$ export PKG_CONFIG_PATH=$PWD/ffi-fix
(cross311) forlinx@ubuntu:~/xhdl_debug/wheel_build$ cross-pip3 wheel --no-deps pyserial -w wheels/
Successfully built pyserial
```

### 4.2 Packages with C Extensions

```text
(cross311) forlinx@ubuntu:~/xhdl_debug/wheel_build$ cross-pip3 wheel --no-deps cffi -w wheels/
Successfully built cffi
(cross311) forlinx@ubuntu:~/xhdl_debug/wheel_build$ cross-pip3 wheel --no-deps pycryptodome -w wheels/
Successfully built pycryptodome
```

The `.so` file names inside a built wheel may contain an `x86_64` suffix, which will cause import failures on the board. Rename them with post-processing:

```text
(cross311) forlinx@ubuntu:~/xhdl_debug/wheel_build$ python3 fix_wheel_sonames.py wheels/cffi-2.1.1-cp311-cp311-linux_aarch64.whl
fixed 1 file(s) in cffi-2.1.1-cp311-cp311-linux_aarch64.whl: x86_64-linux-gnu -> aarch64-linux-gnu
```

### 4.3 numpy
numpy 2.3 and later require Python 3.12 or newer. With Python 3.11 on the board, use 2.2.x (this document uses 2.2.6). The numpy Meson build cannot automatically detect cross-compilation, so a cross file must be provided:

```text
forlinx@ubuntu:~/xhdl_debug/wheel_build$ ./build_numpy.sh     # approximately 20-40 minutes
Successfully built numpy
```

Apply the same post-processing to the numpy wheel:

```text
(cross311) forlinx@ubuntu:~/xhdl_debug/wheel_build$ python3 fix_wheel_sonames.py wheels/numpy-2.2.6-cp311-cp311-linux_aarch64.whl
fixed 19 file(s) in numpy-2.2.6-cp311-cp311-linux_aarch64.whl: x86_64-linux-gnu -> aarch64-linux-gnu
```

Cross file:

```text
[binaries]
c = '<SDK>/.../host/bin/aarch64-buildroot-linux-gnu-gcc'
cpp = '<SDK>/.../host/bin/aarch64-buildroot-linux-gnu-g++'
pkg-config = 'pkg-config'
python = '<build directory>/cross311/cross/bin/python3.11'
[host_machine]
system = 'linux'
cpu_family = 'aarch64'
cpu = 'aarch64'
endian = 'little'
[properties]
longdouble_format = 'IEEE_QUAD_LE'   # aarch64 long double format; must be specified
```

Verified build artifacts:

![Build artifacts](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-cross-compiling-third-party-python-packages-into-wheels-for-offline-installation-en/1797384109772_0dd3d6a4_85b8_42ad_9780_e517290a3967.png)

## 5. Offline Installation on the Board

### 5.1 Copying the Wheels
Copy the wheels to `/data/wheels` on the board using a USB drive.

![Wheels on the board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-cross-compiling-third-party-python-packages-into-wheels-for-offline-installation-en/1797384246266_559da5fd_c78b_4e98_a48b_9da0cf4379e6.png)

### 5.2 Offline Installation
Run the following command in the serial terminal on the board:

```text
root@OK3568-C-buildroot:~# pip3 install --no-index --find-links /data/wheels pyserial cffi pycryptodome numpy
Successfully installed cffi-2.1.1 numpy-2.2.6 pycparser-3.11 pycryptodome-4.8.0 pyserial-3.5
```

### 5.3 Verification

```text
root@OK3568-C-buildroot:~# python3 /data/verify.py
pyserial: 3.5
cffi: 2.1.1
pycryptodome: 4.8.0
numpy: 2.2.6
abs(-5) = 5
AES encrypt/decrypt OK
A@A = [[30.0, 36.0, 42.0], [66.0, 81.0, 96.0], [102.0, 126.0, 150.0]]
all tests OK
root@OK3568-C-buildroot:~#
```

![Verification result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-cross-compiling-third-party-python-packages-into-wheels-for-offline-installation-en/1797384376280_1c91ce03_edc4_4ecd_aadc_011086d8dbe7.png)

## Appendix
Verification script `/data/verify.py`:

```text
import serial, cffi, numpy
from Crypto.Cipher import AES
print('pyserial:', serial.__version__)
print('cffi:', cffi.__version__)
print('numpy:', numpy.__version__)
ffi = cffi.FFI()
ffi.cdef('int abs(int);')
print('abs(-5) =', ffi.dlopen(None).abs(-5))
key = b'0123456789abcdef'
data = bytes(range(16))
enc = AES.new(key, AES.MODE_ECB).encrypt(data)
assert AES.new(key, AES.MODE_ECB).decrypt(enc) == data
print('AES encrypt/decrypt OK')
a = numpy.arange(1, 10, dtype=numpy.float64).reshape(3, 3)
print('A@A =', (a @ a).tolist())
print('all tests OK')
```
