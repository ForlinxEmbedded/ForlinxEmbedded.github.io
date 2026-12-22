# Disabling Qt Library Compilation on All RK Platforms

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 14/12/2026 | V1.0 | Initial release |

## Overview

This article describes the methods for disabling QT library compilation and trimming the root file system in the Buildroot system for four models: OK3568 (Linux 5.10), OK3562 (Linux 5.10), OK3506 (Linux 6.1), and OK1126B (Linux 6.1). The operational approach is completely identical for all four platforms: QT is compiled into the root file system through Buildroot configuration. Simply remove the corresponding configuration item in Buildroot's defconfig, then clean and recompile the rootfs. The only differences are that the defconfig file names are different for each platform, and there are two styles for writing QT configurations: OK3562, OK3506: QT configuration items are directly written in defconfig, one item per line. OK3568, OK1126B: The QT configuration introduces the common fragment file via #include "xxx.config". The entire block can be disabled by removing the include line.

Note: After the full compilation of the source code is complete, take a virtual machine snapshot to prevent subsequent operations from causing compilation failures.

# **1. Confirm whether the program depends on QT**
If the self-developed application is itself a QT program, the program will not run after the QT library is closed. You can first confirm this with the following command:

```bash
readelf -d program | grep -o 'libQt5[A-Za-z]*' | sort -u
```

The output is empty. The program does not depend on QT and can be closed as described in this article.

The output is not empty, and only partial cropping is possible. The "Complete Closure" in this article does not apply. For example:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/qt/disabling-qt-library-compilation-on-all-rk-platforms-en/1797228378650_2db5af79_daeb_4e34_abcf_0d210ebc735d.png)

# **II. Comparison Table of Configuration Items for Each Platform**
| Platform | Kernel Version | defconfig File | Content to be Removed | QT Space Occupied | Clean and Recompile Command |
| --- | --- | --- | --- | --- | --- |
| OK3568 | Linux 5.10 | OK3568_defconfig | 3-line QT library configuration include + test program + soft keyboard | Approximately 177MB | ./build.sh cleanall |
| OK3562 | Linux 5.10 | OK3562_Linux_defconfig | QT test program switch + all QT5 library configuration lines | Approximately 147MB | ./build.sh clean:rootfs |
| OK3506 | Linux 6.1 | rockchip_ok3506_emmc_defconfig | QT test program switch + all QT5 library configuration lines | Approximately 36MB | ./build.sh clean-rootfs |
| OK1126B | Linux 6.1 | rockchip_ok1126b-s_defconfig | 2 lines of QT library configuration include | Approximately 266MB | ./build.sh clean-rootfs |


Reference for content removal patches on various platforms

**OK3568**（`buildroot/configs/OK3568_defconfig`）：

```diff
--- a/buildroot/configs/OK3568_defconfig
+++ b/buildroot/configs/OK3568_defconfig
@@ -22,9 +22,6 @@
 #include "powermanager.config"
 #include "test.config"
 #include "weston.config"
-#include "qt/qt5.config"
-#include "qt/qt5webengine.config"
-#include "qt/app.config"
 
 BR2_PACKAGE_UBOOT_TOOLS=y
 
@@ -40,9 +37,7 @@
 BR2_PACKAGE_FORLINX=y
 BR2_PACKAGE_QUECTELCM=y
 BR2_PACKAGE_FLAPP=y
-BR2_PACKAGE_FORLINX_QT=y
 BR2_PACKAGE_FORLINX_CMD=y
-BR2_PACKAGE_DWKEYBOARD=y
 
 BR2_TARGET_SERIAL_SHELL_SH is not set
 BR2_TARGET_SERIAL_SHELL_GETTY=y
```

**OK3562** (`buildroot/configs/OK3562_Linux_defconfig`, full defconfig format; only the deleted lines are listed to save space):

```diff
--- a/buildroot/configs/OK3562_Linux_defconfig
+++ b/buildroot/configs/OK3562_Linux_defconfig
@@ -631,2 +630,0 @@
-BR2_PACKAGE_FORLINX_DWKEYBOARD=y
-BR2_PACKAGE_FORLINX_QT_DEMO=y
@@ -1453,42 +1448,0 @@
-BR2_PACKAGE_QT5_GL_AVAILABLE=y
-BR2_PACKAGE_QT5_JSCORE_AVAILABLE=y
-BR2_PACKAGE_QT5=y
-BR2_PACKAGE_QT5BASE=y
-BR2_PACKAGE_QT5BASE_CUSTOM_CONF_OPTS=""
-BR2_PACKAGE_QT5BASE_CONFIG_FILE=""
-BR2_PACKAGE_QT5BASE_NETWORK=y
-BR2_PACKAGE_QT5BASE_SQL=y
-BR2_PACKAGE_QT5BASE_SQLITE_QT=y
-BR2_PACKAGE_QT5BASE_TEST=y
-BR2_PACKAGE_QT5BASE_XML=y
-BR2_PACKAGE_QT5BASE_GUI=y
-BR2_PACKAGE_QT5BASE_WIDGETS=y
-BR2_PACKAGE_QT5BASE_OPENGL=y
-BR2_PACKAGE_QT5BASE_OPENGL_ES2=y
-BR2_PACKAGE_QT5BASE_OPENGL_LIB=y
-BR2_PACKAGE_QT5BASE_EGLFS=y
-BR2_PACKAGE_QT5BASE_DEFAULT_QPA=""
-BR2_PACKAGE_QT5BASE_PRINTSUPPORT=y
-BR2_PACKAGE_QT5BASE_FONTCONFIG=y
-BR2_PACKAGE_QT5BASE_HARFBUZZ=y
-BR2_PACKAGE_QT5BASE_GIF=y
-BR2_PACKAGE_QT5BASE_JPEG=y
-BR2_PACKAGE_QT5BASE_PNG=y
-BR2_PACKAGE_QT5BASE_DBUS=y
-BR2_PACKAGE_QT5BASE_ICU=y
-BR2_PACKAGE_QT5CHARTS=y
-BR2_PACKAGE_QT5DECLARATIVE=y
-BR2_PACKAGE_QT5DECLARATIVE_QUICK=y
-BR2_PACKAGE_QT5MULTIMEDIA=y
-BR2_PACKAGE_QT5QUICKCONTROLS=y
-BR2_PACKAGE_QT5QUICKCONTROLS2=y
-BR2_PACKAGE_QT5SERIALBUS=y
-BR2_PACKAGE_QT5SERIALPORT=y
-BR2_PACKAGE_QT5SVG=y
-BR2_PACKAGE_QT5WAYLAND=y
-BR2_PACKAGE_QT5WEBCHANNEL=y
-BR2_PACKAGE_QT5WEBENGINE_ARCH_SUPPORTS=y
-BR2_PACKAGE_QT5WEBENGINE=y
-BR2_PACKAGE_QT5WEBENGINE_CHROMIUM=y
-BR2_PACKAGE_QT5WEBENGINE_CHROMIUM_CATAPULT=y
-BR2_PACKAGE_QT5WEBSOCKETS=y
```

**OK3506** (`buildroot/configs/rockchip_ok3506_emmc_defconfig`, the NAND version has only one additional line, `BR2_PACKAGE_QT5=y`):

```diff
--- a/buildroot/configs/rockchip_ok3506_emmc_defconfig
+++ b/buildroot/configs/rockchip_ok3506_emmc_defconfig
@@ -85,7 +85,6 @@
 BR2_PACKAGE_FORLINX=y
 BR2_PACKAGE_FORLINX_CMD_DEMO=y
 BR2_PACKAGE_FORLINX_LVGL_DEMO=y
-BR2_PACKAGE_FORLINX_QT_DEMO=y
 BR2_PACKAGE_FUSE_OVERLAYFS=y
 BR2_PACKAGE_GESFTPSERVER=y
 BR2_PACKAGE_HOSTAPD=y
@@ -120,15 +119,6 @@
 BR2_PACKAGE_NTFS_3G_QUARANTINED=y
 BR2_PACKAGE_OPENSSH=y
 BR2_PACKAGE_PM_UTILS=y
-BR2_PACKAGE_QT5BASE_DEFAULT_QPA="linuxfb"
-BR2_PACKAGE_QT5BASE_FONTCONFIG=y
-BR2_PACKAGE_QT5BASE_GIF=y
-BR2_PACKAGE_QT5BASE_JPEG=y
-BR2_PACKAGE_QT5BASE_PNG=y
-BR2_PACKAGE_QT5BASE_SQLITE_SYSTEM=y
-BR2_PACKAGE_QT5CHARTS=y
-BR2_PACKAGE_QT5SERIALPORT=y
-BR2_PACKAGE_QT5VIRTUALKEYBOARD=y
 BR2_PACKAGE_QUECTELCM=y
 BR2_PACKAGE_RIPGREP=y
 BR2_PACKAGE_RK3506=y
```

**OK1126B**（`buildroot/configs/rockchip_ok1126b-s_defconfig`）：

```diff
--- a/buildroot/configs/rockchip_ok1126b-s_defconfig
+++ b/buildroot/configs/rockchip_ok1126b-s_defconfig
@@ -21,8 +21,6 @@
 #include "tools/test.config"
 #include "gpu/mesa3d.config"
 #include "gui/weston.config"
-#include "qt.config"
-#include "qtwebengine.config"
 
 BR2_TARGET_GENERIC_ISSUE="Welcome to Forlinx OK1126B Board"
 BR2_ROOTFS_OVERLAY="board/rockchip/common/base board/rockchip/rv1126b/fs-overlay/ board/rockchip/common/powermanager"
```

# **3. Complete operating instructions using OK3568 as an example**
## 1. Edit defconfig
```bash
cd OK3562-linux-source
vi buildroot/configs/OK3562_Linux_defconfig
```

Delete two pieces of content:

Lines 25–27, three #include "qt/..." statements: QT configuration is introduced through fragment files.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/qt/disabling-qt-library-compilation-on-all-rk-platforms-en/1797229951985_3c7f5d39_c5d6_41cd_815a_4f216b2d3f04.png)

Line 43 BR2_PACKAGE_FORLINX_QT=y (QT test routine) and line 45 BR2_PACKAGE_DWKEYBOARD=y (soft keyboard).

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/qt/disabling-qt-library-compilation-on-all-rk-platforms-en/1797230008277_10d747a1_7f4e_4b7b_a179_da66eee14406.png)

Note: The font configuration snippet font/font.config is embedded in qt5.config. After removing the include, these fonts will no longer be compiled into the file system. If other components of the system still require font display, please keep the corresponding font configuration items separately in defconfig.

Can be located with grep:

```bash
grep -nE '^#include "qt|^BR2_PACKAGE_FORLINX_QT=y|^BR2_PACKAGE_DWKEYBOARD=y' buildroot/configs/OK3568_defconfig
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/qt/disabling-qt-library-compilation-on-all-rk-platforms-en/1797230103803_e245bf5c_a351_40b3_90dd_657ca49ea03e.png)

## 2. Clean up and reorganize
```bash
./build.sh cleanall         # Full clean
./build.sh buildroot        # Recompile buildroot
```

You can also perform the equivalent operation interactively: Run ./build.sh buildroot-config to enter menuconfig, disable the options related to Qt5, forlinx_qt, and DWKeyboard, and automatically write back to the same defconfig file when saving.

# **IV. Verification Methods**
Check after compilation is complete, taking OK3568 as an example:

```bash
# 1. There should be no QT-related "=y" lines in .config ("# ... is not set" is normal)
grep -E 'QT5|FORLINX_QT|DWKEYBOARD' buildroot/output/OK3568/.config

# 2. QT library files should not exist
ls buildroot/output/OK3568/target/usr/lib/libQt5* 2>&1
No such file or directory.
```

Confirmation after flashing: ls /usr/lib/libQt5* shows no files, the fltestqt series of test programs are gone, and non-QT programs run normally.
