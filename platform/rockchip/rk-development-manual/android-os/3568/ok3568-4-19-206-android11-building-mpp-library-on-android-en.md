# OK3568 4.19.206 Android 11 Building the MPP Library on the Android Platform

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Downloading the Source Code

```shell
git clone https://github.com/rockchip-linux/mpp.git
```

## 2. Downloading the Build Tools

The MPP source code build script uses CMake and requires version 2.8.12 or later. Version 2.8.12 is recommended; using a higher CMake version may generate more warnings.

```shell
sudo apt update;sudo apt install cmake
```

## 3. Cross-Compiling for the Android Platform

Building Android libraries requires the NDK environment. The default script uses `android-ndk-r10d`. The download path for the r10d NDK can be found in `build/android/ndk_links.md` under the source directory.

```shell
# Download the r11 NDK
wget https://dl.google.com/android/repository/android-ndk-r11-linux-x86_64.zip
mkdir ndk_r11
unzip android-ndk-r11-linux-x86_64.zip -d ./ndk_r11/
```

Extract the downloaded NDK to `/home/pub/ndk/android-ndk-r10d`, or manually modify the `ANDROID_NDK` variable path in the `env_setup.sh` script under `build/android/`.

Modify the `ANDROID_NDK` variable path in `env_setup.sh`.

```diff
#################################################
# Detect ndk path and version
#################################################

NDK_SEARCH_PATH=(
    # My NDK is at this path
+    /mnt/mpp/ndk_r11/
    ~/work/android/ndk/
)
```

Enter the `build/android/arm/` directory, run the `make-Android.bash` script to generate the Makefile for the build, then run `make -j16` to compile.

```plain
./make-Android.bash
```

The following error occurs:

```verilog
...
[ 24%] Building C object mpp/base/CMakeFiles/mpp_base.dir/mpp_bitwrite.c.o
[ 25%] Building C object mpp/base/CMakeFiles/mpp_base.dir/mpp_2str.c.o
[ 25%] Building CXX object mpp/base/CMakeFiles/mpp_base.dir/mpp_cfg.cpp.o
[ 25%] Building C object mpp/base/CMakeFiles/mpp_base.dir/mpp_bitread.c.o
/mnt/mpp/mpp/base/mpp_enc_ref.cpp:440:1: sorry, unimplemented: non-trivial designated initializers not supported
 };
 ^
/mnt/mpp/mpp/base/mpp_enc_ref.cpp:440:1: sorry, unimplemented: non-trivial designated initializers not supported
/mnt/mpp/mpp/base/mpp_enc_ref.cpp:440:1: sorry, unimplemented: non-trivial designated initializers not supported
/mnt/mpp/mpp/base/mpp_enc_ref.cpp:440:1: warning: missing initializer for member 'MppEncRefCfgImpl_t::cpb_info' [-Wmissing-field-initializers]
make[2]: *** [mpp/base/CMakeFiles/mpp_base.dir/build.make:76: mpp/base/CMakeFiles/mpp_base.dir/mpp_enc_ref.cpp.o] Error 1
```

When **non-trivial designated initializers not supported** appears:

C++ does not support out-of-order initialization. To initialize at declaration time, you must initialize members in the order defined in the structure.

Solution:

```diff
Change the initialization of default_ref_cfg to sequential initialization

// static const MppEncRefCfgImpl default_ref_cfg = {
//     .name               = module_name,
//     .ready              = 1,
//     .debug              = 0,
//     .keep_cpb           = 0,
//     .max_lt_cfg         = 0,
//     .max_st_cfg         = 1,
//     .lt_cfg_cnt         = 0,
//     .st_cfg_cnt         = 1,
//     .lt_cfg             = NULL,
//     .st_cfg             = &default_st_ref_cfg,
//     .cpb_info           = { 1, 0, 1, 0, 0, 0, 0 },
// };

+static const MppEncRefCfgImpl default_ref_cfg = {
+    module_name,    // .name
+    1,              // .ready
+    0,              // .debug
+    0,              // .keep_cpb
+    0,              // .max_lt_cfg
+    1,              // .max_st_cfg
+    0,              // .lt_cfg_cnt
+    1,              // .st_cfg_cnt
+    NULL,           // .lt_cfg
+    &default_st_ref_cfg, // .st_cfg
+    { 1, 0, 1, 0, 0, 0, 0 } // .cpb_info
+};

```

Build again:

```plain
./make-Android.bash
```

The following error occurs:

```verilog
/mnt/mpp/mpp/base/mpp_enc_ref.cpp:455:1: error: braces around scalar initializer for type 'MppEncRefStFrmCfg* {aka MppEncRefStFrmCfg_t*}'
 };
 ^
make[2]: *** [mpp/base/CMakeFiles/mpp_base.dir/build.make:76: mpp/base/CMakeFiles/mpp_base.dir/mpp_enc_ref.cpp.o] Error 1
make[1]: *** [CMakeFiles/Makefile2:2666: mpp/base/CMakeFiles/mpp_base.dir/all] Error 2
```

When **error: braces around scalar initializer** appears:

Most likely a value is missing from the initializer inside the structure braces, meaning the initialization values do not match the structure.

Solution:

```c
// MppEncRefCfgImpl_t is defined as follows
typedef struct MppEncRefCfgImpl_t {
    const char          *name;
    RK_S32              ready;
    RK_U32              debug;

    /* config from user */
    RK_S32              keep_cpb;
    RK_S32              max_lt_cfg;
    RK_S32              max_st_cfg;
    RK_S32              lt_cfg_cnt;
    RK_S32              st_cfg_cnt;
    RK_S32              max_tlayers;
    MppEncRefLtFrmCfg   *lt_cfg;
    MppEncRefStFrmCfg   *st_cfg;

    /* generated parameter for MppEncRefs */
    MppEncCpbInfo       cpb_info;
} MppEncRefCfgImpl;
```

```c
// The error occurs because only 11 variables were initialized; add one more
static const MppEncRefCfgImpl default_ref_cfg = {
    module_name,    // .name
    1,              // .ready
    0,              // .debug
    0,              // .keep_cpb
    0,              // .max_lt_cfg
    1,              // .max_st_cfg
    0,              // .lt_cfg_cnt
    1,              // .st_cfg_cnt
+   0,				// .max_tlayers
    NULL,           // .lt_cfg
    &default_st_ref_cfg, // .st_cfg
    { 1, 0, 1, 0, 0, 0, 0 } // .cpb_info
};
```

Build again and it should pass:

```verilog
...
97%] Built target iep2_test
[ 98%] Building C object test/CMakeFiles/mpi_dec_multi_test.dir/mpp_event_trigger.c.o
[ 98%] Building C object test/CMakeFiles/mpi_dec_multi_test.dir/mpi_dec_multi_test.c.o
[ 98%] Building CXX object test/CMakeFiles/mpi_enc_mt_test.dir/mpi_enc_mt_test.cpp.o
[ 98%] Built target mpi_dec_test
[ 99%] Building C object test/CMakeFiles/mpi_enc_mt_test.dir/mpp_event_trigger.c.o
[100%] Building C object test/CMakeFiles/mpi_dec_nt_test.dir/mpi_dec_nt_test.c.o
[100%] Building C object test/CMakeFiles/mpi_enc_mt_test.dir/mpp_parse_cfg.c.o
[100%] Built target mpp_task_test
[100%] Building C object test/CMakeFiles/mpi_dec_multi_test.dir/mpp_parse_cfg.c.o
[100%] Building C object test/CMakeFiles/mpi_dec_nt_test.dir/mpp_parse_cfg.c.o
[100%] Building C object test/CMakeFiles/mpi_dec_nt_test.dir/mpp_event_trigger.c.o
[100%] Built target mpp_info_test
[100%] Built target iep_test
[100%] Built target vdpp_test
[100%] Linking CXX executable mpi_enc_test
[100%] Linking CXX executable mpi_dec_multi_test
[100%] Linking CXX executable mpi_dec_nt_test
[100%] Built target mpi_enc_test
[100%] Built target mpi_dec_multi_test
[100%] Built target mpi_dec_nt_test
[100%] Linking CXX executable mpi_rc2_test
[100%] Linking CXX executable mpi_enc_mt_test
[100%] Built target mpi_rc2_test
[100%] Built target mpi_enc_mt_test
[100%] Linking CXX shared library libvpu.so
[100%] Built target vpu
```

Finally, run `make` once more.

```plain
make -j16
```

An application is now available for use.

```plain
root@812fd45ab5b9:/mnt/mpp/build/android/arm/test# ls
CMakeFiles  cmake_install.cmake  mpi_dec_multi_test  mpi_dec_test     mpi_enc_test  mpp_info_test
Makefile    mpi_dec_mt_test      mpi_dec_nt_test     mpi_enc_mt_test  mpi_rc2_test  vpu_api_test
```

## 4. Testing

```plain
In the mpi_enc_test command parameters, image width (w), image height (h), and stream type (t) are mandatory,
while other parameters such as input file (i), output file (o), and number of frames to encode (n) are optional.
If no input file is specified, mpi_enc_test generates a default color-bar image for encoding.
The following example encodes 10 frames of /sdcard/soccer_720x480_30fps.yuv to illustrate the demo and output.

The command run is:
mpi_enc_test -w 720 -h 480 -t 7 -i /sdcard/soccer_720x480_30fps.yuv -o /sdcard/out.h264 -n 10

In the mpi_dec_test command parameters, input file (i) and stream type (t) are mandatory, while other parameters
such as output file (o), image width (w), image height (h), and number of frames to decode (n) are optional and have little effect.
The output below lists the coding formats supported by the MPP library: decoding of MPEG2/4, H.263/4/5, and VP8/9 is supported; the number after id is the parameter value for the corresponding -t option.
The parameter values come from the OMX definitions; note that the format values for HEVC and AVS differ considerably from the others.
The following example decodes 10 frames of /sdcard/tennis200.h264 to illustrate the demo and output.

The command run is:
mpi_dec_test -t 7 -i /sdcard/tennis200.h264 -n 10
-t 7 indicates an H.264 stream, -i specifies the input file, and -n 10 decodes 10 frames
```

## 5. Problems Encountered

### 5.1 Running mpi_enc_test Reports a Symbolic Link Error

The error is as follows:

```shell
255|ok3588_c:/data/test # ./mpi_enc_test
CANNOT LINK EXECUTABLE "./mpi_enc_test": cannot locate symbol "mpp_buffer_sync_begin_f" referenced by "/data/test/mpi_enc_test"...
```

Use the `readelf` command to find which library the `mpp_buffer_sync_begin_f` function is compiled from.

```shell
root@b4ebaa6dfef0:/mnt/mpp/build/android/arm/mpp# readelf -Ws libmpp.so | grep mpp_buffer_sync_begin_f
    64: 00057f78   160 FUNC    GLOBAL DEFAULT   11 mpp_buffer_sync_begin_f
 11267: 00057f78   160 FUNC    GLOBAL DEFAULT   11 mpp_buffer_sync_begin_f
```

It is compiled from `libmpp.so`, so replace the `libmpp.so` library.

Replace the board's `libmpp.so` with `mpp/build/android/arm/mpp/libmpp.so`.

```shell
adb push .\libmpp.so /system/lib/libmpp.so
adb push .\libmpp.so /vendor/lib/libmpp.so
```
