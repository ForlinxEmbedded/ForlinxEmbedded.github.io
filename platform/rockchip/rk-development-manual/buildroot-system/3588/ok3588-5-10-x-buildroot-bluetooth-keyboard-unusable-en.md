# OK3588 5.10.x Buildroot Bluetooth Keyboard Cannot Be Used

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/07/2026 | V1.0 | Initial release |

## Overview

This manual describes how to fix the issue that a Bluetooth keyboard cannot be used on OK3588 5.10.x Buildroot.

## Requirements

Using a Bluetooth keyboard on OK3588 5.10.x Buildroot.

### Cause

The BlueZ tool is missing the relevant configuration.

### Solution

Make the following changes to Buildroot.

```text
diff --git a/buildroot/package/bluez-alsa/bluez-alsa.mk b/buildroot/package/bluez-alsa/bluez-alsa.mk
index f81720f76..a19417ed6 100644
--- a/buildroot/package/bluez-alsa/bluez-alsa.mk
+++ b/buildroot/package/bluez-alsa/bluez-alsa.mk
@@ -16,6 +16,7 @@ BLUEZ_ALSA_AUTORECONF = YES
 BLUEZ_ALSA_CONF_OPTS = \
        --enable-a2dpconf \
        --enable-aplay \
+       --enable-msbc \
        --disable-debug-time \
        --with-alsaplugindir=/usr/lib/alsa-lib \
        --with-alsaconfdir=/etc/alsa/conf.d
```

```text
diff --git a/buildroot/package/bluez-alsa/Config.in b/buildroot/package/bluez-alsa/Config.in
index 42bb9133b..6780896f4 100644
--- a/buildroot/package/bluez-alsa/Config.in
+++ b/buildroot/package/bluez-alsa/Config.in
@@ -12,6 +12,7 @@ config BR2_PACKAGE_BLUEZ_ALSA
        select BR2_PACKAGE_BLUEZ5_UTILS_PLUGINS_AUDIO
        select BR2_PACKAGE_LIBGLIB2
        select BR2_PACKAGE_SBC
+       select BR2_PACKAGE_SPANDSP
        help
          Bluetooth Audio ALSA Backend.

```
