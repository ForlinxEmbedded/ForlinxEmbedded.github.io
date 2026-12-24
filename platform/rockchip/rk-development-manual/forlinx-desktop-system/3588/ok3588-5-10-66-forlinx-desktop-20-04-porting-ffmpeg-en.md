# OK3588 5.10.66 Forlinx Desktop 20.04 Porting FFmpeg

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

Porting FFmpeg to OK3588 5.10.66 Forlinx Desktop 20.04.

Target platform: OK3588 Desktop 20.04

### Build Directory Layout

First, download the source code from three GitHub projects:

```text
git clone -b jellyfin-mpp --depth=1 https://github.com/nyanmisaka/mpp.git rkmpp
git clone -b jellyfin-rga --depth=1 https://github.com/nyanmisaka/rk-mirrors.git rkrga
git clone --depth=1 https://github.com/nyanmisaka/ffmpeg-rockchip.git ffmpeg
```text
Then copy them to the development board:

```text
root@ok3588:~# tree -d -L 1
.
├── ffmpeg
├── rkrga
└── rkmpp
```text
Extract the accompanying source code into the `root` directory of the development board. All operations in this manual are performed in `/root/`.

### Reference Links

[Compilation · nyanmisaka/ffmpeg-rockchip Wiki (github.com)](https://github.com/nyanmisaka/ffmpeg-rockchip/wiki/Compilation)

[nyanmisaka (Nyanmisaka) (github.com)](https://github.com/nyanmisaka)

[jellyfin/jellyfin-ffmpeg: FFmpeg for Jellyfin (github.com)](https://github.com/jellyfin/jellyfin-ffmpeg)

---

### Building

`apt-get install libdrm-dev` installs the DRM library dependency of FFmpeg.

```text
# Native compilation on ARM/ARM64 host
apt-get install libdrm-dev
nproc=16
TOPDIR="$(pwd)"
# Build MPP
git clone -b jellyfin-mpp --depth=1 https://github.com/nyanmisaka/mpp.git rkmpp
cd rkmpp
mkdir rkmpp_build
cd rkmpp_build
cmake     -DCMAKE_INSTALL_PREFIX=/usr     -DCMAKE_BUILD_TYPE=Release     -DBUILD_SHARED_LIBS=ON     -DBUILD_TEST=OFF     ..
make -j $(nproc)
make install
cd $TOPDIR

# Build RGA
git clone -b jellyfin-rga --depth=1 https://github.com/nyanmisaka/rk-mirrors.git rkrga
meson setup rkrga rkrga_build     --prefix=/usr     --libdir=lib     --buildtype=release     --default-library=shared     -Dcpp_args=-fpermissive     -Dlibdrm=false     -Dlibrga_demo=false
meson configure rkrga_build
ninja -C rkrga_build install
cd $TOPDIR

# Build the minimal FFmpeg (You can customize the configure and install prefix)
git clone --depth=1 https://github.com/nyanmisaka/ffmpeg-rockchip.git ffmpeg
cd ffmpeg
./configure --prefix=/usr --enable-gpl --enable-version3 --enable-libdrm --enable-rkmpp --enable-rkrga
make -j $(nproc)

# Try the compiled FFmpeg without installation
./ffmpeg -decoders | grep rkmpp
./ffmpeg -encoders | grep rkmpp
./ffmpeg -filters | grep rkrga

# Install FFmpeg to the prefix path
make install
cd $TOPDIR
```text
