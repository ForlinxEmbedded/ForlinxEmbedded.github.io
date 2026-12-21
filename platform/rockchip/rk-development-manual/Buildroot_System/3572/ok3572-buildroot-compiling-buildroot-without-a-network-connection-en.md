# OK3572 Buildroot Compiling Buildroot Without a Network Connection

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 15/09/2026 | V1.0 | Initial release |

## Background
The OK3572 Buildroot must be compiled without a network connection.

### Symptoms
![Compilation failure without a network connection](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3572/ok3572-buildroot-compiling-buildroot-without-a-network-connection-en/1789438152573_7a645c39_fd72_4b40_901f_e720a8776958.png)

### Cause
A configuration file restriction.

### Solution
Comment out the network check in `check-buildroot.sh`:

```text
diff --git a/device/forlinx/common/scripts/check-buildroot.sh b/device/forlinx/common/scripts/check-buildroot.sh
index 609b72336..1db7d6916 100755
--- a/device/forlinx/common/scripts/check-buildroot.sh
+++ b/device/forlinx/common/scripts/check-buildroot.sh
@@ -5,8 +5,8 @@ RK_SDK_DIR="${RK_SDK_DIR:-$RK_SCRIPTS_DIR/../../../..}"
 BUILDROOT_DIR="$RK_SDK_DIR/buildroot"

 # Check access to buildroot mirror
-"$RK_SCRIPTS_DIR/check-network.sh" sources.buildroot.net sources.buildroot.net \
-       "Please retry later (it could be down for a while) or setup a VPN to bypass the GFW."
+#"$RK_SCRIPTS_DIR/check-network.sh" sources.buildroot.net sources.buildroot.net \
+#      "Please retry later (it could be down for a while) or setup a VPN to bypass the GFW."

 # The new buildroot Makefile needs make (>= 4.0)
 if ! "$BUILDROOT_DIR/support/dependencies/check-host-make.sh" 4.0 make \
```

![Result after the change](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3572/ok3572-buildroot-compiling-buildroot-without-a-network-connection-en/1789438199461_24bb9893_dbdc_4918_8638_23ee5dd3d85e.png)
