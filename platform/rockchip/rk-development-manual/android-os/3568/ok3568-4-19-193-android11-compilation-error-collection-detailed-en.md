# OK3568 4.19.193 Android 11 Compilation Error Collection

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 04/09/2025 | V1.0 | Initial release |

## Overview

This guide describes system compilation errors and their corresponding solutions.

## 1. FAILED: ninja: Unknown Target 'MODULES-IN-packages-apps-PinyinIME'

Error log:

```verilog
...
tools/hooks .git/hooks
[ 99% 284/285] finishing build rules ...
packages/apps/Camera2/Android.mk: warning: "Camera2 (app:platform) should not link against libjni_jpegutil (native:ndk:libc++:stat
/* Key error */
FAILED: ninja: unknown target 'MODULES-IN-packages-apps-PinyinIME'
19:13:06 ninja failed with: exit status 1

#### failed to build some targets (34 seconds) ####
```

Causes:

**1. The `.mk` file in the parent directory does not include the current `PinyinIME` module**, possibly due to a macro condition or another reason.

2. Check whether the build file name is spelled correctly; it is easy to mistakenly write `Andorid.mk`.

Solution: go back to the parent file and add the current module.

## 2. cc1: error: Unrecognized Command Line Option '-Mgeneral-Regs-Only'

Error log:

```verilog
HOSTCC  scripts/mod/mk_elfconfig
HOSTCC  scripts/genksyms/genksyms.o
CC      scripts/mod/empty.o
CC      scripts/mod/devicetable-offsets.s
YACC    scripts/genksyms/parse.tab.c
LEX     scripts/genksyms/lex.lex.c
cc1: error: unrecognized command line option '-mgeneral-regs-only'
cc1: error: unrecognized command line option '-mgeneral-regs-only'
scripts/Makefile.build:131: recipe for target 'scripts/mod/devicetable-offsets.s' failed
  make[2]: *** [scripts/mod/devicetable-offsets.s] Error 1
  make[2]: *** Waiting for unfinished jobs....
    scripts/Makefile.build:333: recipe for target 'scripts/mod/empty.o' failed
      make[2]: *** [scripts/mod/empty.o] Error 1
      scripts/Makefile.build:637: recipe for target 'scripts/mod' failed
        make[1]: *** [scripts/mod] Error 2
        make[1]: *** Waiting for unfinished jobs....
          YACC    scripts/genksyms/parse.tab.h
          HOSTCC  scripts/dtc/srcpos.o
          HOSTCC  scripts/dtc/treesource.o
          #Key error
          cc1: error: unrecognized command line option '-mgeneral-regs-only'
          Kbuild:21: recipe for target 'kernel/bounds.s' failed
            make[1]: *** [kernel/bounds.s] Error 1
            make[1]: *** Waiting for unfinished jobs....
              HOSTCC  scripts/dtc/checks.o
              Makefile:1245: recipe for target 'prepare0' failed
                make: *** [prepare0] Error 2
                make: *** Waiting for unfinished jobs....
                  HOSTCC  scripts/dtc/util.o
                  LEX     scripts/dtc/dtc-lexer.lex.c
                  HOSTCC  scripts/genksyms/parse.tab.o
                  YACC    scripts/dtc/dtc-parser.tab.h
                  YACC    scripts/dtc/dtc-parser.tab.c
                  HOSTCC  scripts/genksyms/lex.lex.o
                  HOSTCC  scripts/dtc/dtc-parser.tab.o
                  HOSTCC  scripts/dtc/dtc-lexer.lex.o
                  HOSTLD  scripts/dtc/dtc
                  HOSTLD  scripts/genksyms/genksyms
                  Makefile:1211: recipe for target 'scripts' failed
                    make: *** [scripts] Error 2

                    #### failed to build some targets (3 seconds) ####

                    Build kernel failed!
```

Cause: **the kernel toolchain was not specified when building the kernel.**

Solution: specify the toolchain.

```verilog
export CROSS_COMPILE=/T_2T/forlinx/ok3568/Android-code-R4/OK3568-android11-source/prebuilts/gcc/linux-x86/aarch64/gcc-linaro-6.3.1-2017.05-x86_64_aarch64-linux-gnu/bin/aarch64-linux-gnu-
```

## 3. Jack-Server Error

```verilog
FAILED: /bin/bash -c "(rm -f out/target/common/obj/APPS/FeatureSplit1_intermediates/with-local/classes.dex ) && (rm -f out/target/common/obj/APPS/FeatureSplit1_intermediates/classes.jack ) && (rm -rf out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc ) && (mkdir -p out/target/common/obj/APPS/FeatureSplit1_intermediates/with-local/ ) && (mkdir -p out/target/common/obj/APPS/FeatureSplit1_intermediates/ ) && (mkdir -p out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc ) && (rm -f out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc/java-source-list ) && (touch out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc/java-source-list ) && (echo -n 'frameworks/base/tests/FeatureSplit/feature1/src/com/android/test/split/feature/one/One.java ' >> out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc/java-source-list ) && (if [ -d \"out/target/common/obj/APPS/FeatureSplit1_intermediates/src\" ]; then find out/target/common/obj/APPS/FeatureSplit1_intermediates/src -name '*.java' >> out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc/java-source-list; fi ) && (tr ' ' '\\n' < out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc/java-source-list | build/tools/normalize_path.py | sort -u > out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc/java-source-list-uniq ) && (echo -basedirectory /T_2T/forlinx/3399/android_3399/OK3399-android7-source > out/target/common/obj/APPS/FeatureSplit1_intermediates/with-local/classes.dex.flags; echo -forceprocessing -include build/core/proguard.flags -include build/core/proguard_tests.flags -dontshrink  -dontobfuscate -dontoptimize -printmapping out/target/common/obj/APPS/FeatureSplit1_intermediates/jack_dictionary -include out/target/common/obj/APPS/FeatureSplit1_intermediates/proguard_options -include out/target/common/obj/APPS/FeatureSplit1_intermediates/proguard_options   >> out/target/common/obj/APPS/FeatureSplit1_intermediates/with-local/classes.dex.flags ) && (if [ -s out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc/java-source-list-uniq ] ; then export tmpEcjArg=\"@out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc/java-source-list-uniq\"; else export tmpEcjArg=\"\"; fi;  JACK_VERSION=3.36.CANDIDATE out/host/linux-x86/bin/jack @build/core/jack-default.args --verbose error -g -D jack.java.source.version=1.8    --classpath out/target/common/obj/JAVA_LIBRARIES/core-oj_intermediates/classes.jack:out/target/common/obj/JAVA_LIBRARIES/core-libart_intermediates/classes.jack:out/target/common/obj/JAVA_LIBRARIES/core-junit_intermediates/classes.jack:out/target/common/obj/JAVA_LIBRARIES/core-libart_intermediates/classes.jack:out/target/common/obj/JAVA_LIBRARIES/core-oj_intermediates/classes.jack:out/target/common/obj/JAVA_LIBRARIES/ext_intermediates/classes.jack:out/target/common/obj/JAVA_LIBRARIES/framework_intermediates/classes.jack:out/target/common/obj/JAVA_LIBRARIES/okhttp_intermediates/classes.jack:out/target/common/obj/APPS/FeatureSplitBase_intermediates/classes.jack   -D jack.android.min-api-level=25 -D jack.import.resource.policy=keep-first -D jack.import.type.policy=keep-first --output-jack out/target/common/obj/APPS/FeatureSplit1_intermediates/classes.jack  --output-dex out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc  --config-proguard out/target/common/obj/APPS/FeatureSplit1_intermediates/with-local/classes.dex.flags \$tmpEcjArg || ( rm -rf out/target/common/obj/APPS/FeatureSplit1_intermediates/classes.jack; exit 41 ) ) && (mv out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc/classes*.dex out/target/common/obj/APPS/FeatureSplit1_intermediates/with-local/ ) && (rm -f out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc/java-source-list ) && (mv out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc/java-source-list-uniq out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc.java-source-list )"
1 error during configuration. Try --help-properties for help.
##############Heretoout/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rscdoes not containWritepermissions
  Property 'jack.dex.output.dir' (in Options): directory 'out/target/common/obj/APPS/FeatureSplit1_intermediates/jack-rsc' is not writable (required because 'jack.dex.output.container' (defined in Options) is set to 'dir')
[ 97% 4056/4160] Construct recovery from boot
failed to reconstruct target deflate chunk 1 [(null)]; treating as normal
chunk 0: type 0 start 0 len 18382858
chunk 1: type 2 start 18382858 len 5390336
chunk 2: type 0 start 20792614 len 15066
Construct patches for 3 chunks...
patch   0 is 211 bytes (of 18382858)
patch   1 is 5320664 bytes (of 2409756)
patch   2 is 163 bytes (of 15066)
chunk   0: normal   (         0,   18382858)         211
chunk   1: deflate  (  18382858,    8103361)     5320664  (null)
chunk   2: normal   (  26486219,       6709)         163
[ 97% 4056/4160] target Package: Settings (out/target/product/rk3399_all/obj/APPS/Settings_intermediates/package.apk)
warning: ignoring flag -c mdpi-v4. Use --preferred-density instead.
```

Cause: the `out` directory contains files that require administrator privileges.

Solution:

1. Do not use `sudo` when extracting the source code or when performing a full build.
2. If there are files owned by root like the one below, use `chown` to change the ownership back to a normal user.

```verilog
OK3399-android7-source/kernel$ ls -ll
...
total 20660
-rw-rw-r--   1 forlinx forlinx    18693 Jan  4  2022 COPYING
-rw-rw-r--   1 forlinx forlinx    97181 Jan  4  2022 CREDITS
drwxrwxr-x 113 forlinx forlinx    12288 Jan  5  2022 Documentation
-rw-rw-r--   1 forlinx forlinx     1992 Jan  4  2022 Kbuild
-rw-rw-r--   1 root root      252 Jan  4  2022 Kconfig
-rw-rw-r--   1 forlinx forlinx   339111 Jan  4  2022 MAINTAINERS
-rw-rw-r--   1 forlinx forlinx    58807 Jan  4  2022 Makefile
-rw-rw-r--   1 forlinx forlinx   515879 May  7 17:35 Module.symvers
-rw-rw-r--   1 forlinx forlinx    18599 Jan  4  2022 README
...
OK3399-android7-source/kernel$sudo chown forlinx:forlinx ./* -R
```
