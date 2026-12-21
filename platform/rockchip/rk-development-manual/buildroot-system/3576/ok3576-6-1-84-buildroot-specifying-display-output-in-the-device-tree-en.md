# OK3576 6.1.84 Buildroot Specifying Display Output in the Device Tree

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/10/2025 | V1.0 | Initial release |

## Overview
This document describes how to specify display output through the device tree on the Buildroot system with the Linux 6.1.84 kernel on the OK3576.

## Method
By default, the 3576 allows display output to be selected only during the U-Boot screen-selection stage. Some customers need to change it in the device tree, and some need to output 4K video over DP. Because the three VP ports of the 3576 support different resolutions, and by default vp0 is bound to HDMI, vp1 to MIPI-DSI, and vp2 to DP, selecting the display in the U-Boot stage cannot make DP output 4K.

![Display port default bindings](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-specifying-display-output-in-the-device-tree-en/1763082048658_efd124b5_0a88_47d5_bc7a_a6cf3faccccf.png)

![VP port resolution support](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-specifying-display-output-in-the-device-tree-en/1761892018604_b0c6082d_91c2_4fe2_865a_d82a228b99f7.png)

The 3576 source code also provides a corresponding interface. By adding the corresponding node in the device tree, you can specify whether display output is enabled and which display interface each VP port uses. `video-hdmi` corresponds to video port 0, and the following attribute is the display interface to be specified, such as HDMI or DP; the same applies to the other two. `video-mipi` is video port 1 and `video-dp0` is video port 2. You can change the attribute to map a video port to a different display interface. Also refer to `Rockchip_Developer_Guide_DRM_Display_Driver_CN.pdf` in the original manufacturer's docs.

```text
diff --git a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
index 38898911e..ae4688e91 100644
--- a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
@@ -16,6 +16,13 @@
 #include "rk3576-rk806.dtsi"

 / {
+       forlinx_control {
+                status = "okay";
+                video-hdmi = "dp0";
+                video-mipi = "off";
+                video-dp0  = "hdmi";
+        };
+
        adc_keys: adc-keys {
                compatible = "adc-keys";
                io-channels = <&saradc 1>;
@@ -462,10 +469,15 @@ &dp0 {
         status = "okay";
 };

-&dp0_in_vp2 {
+&dp0_in_vp0 {
         status = "okay";
 };

+&route_dp0 {
+       status = "okay";
+        connect = <&vp0_out_dp0>;
+};
+
 &dp0_sound {
         status = "okay";
 };
@@ -489,7 +501,7 @@ &hdmi {
         rockchip,sda-falling-delay-ns = <360>;
 };

-&hdmi_in_vp0 {
+&hdmi_in_vp2 {
         status = "okay";
 };

@@ -498,7 +510,7 @@ &hdptxphy_hdmi {
 };

 &route_hdmi {
-        status = "okay";
+        status = "disabled";
         connect = <&vp0_out_hdmi>;
 };
 &bus_a72 {
diff --git a/arch/arm64/boot/dts/rockchip/rk3576.dtsi b/arch/arm64/boot/dts/rockchip/rk3576.dtsi
index 4dc387e43..452695077 100644
--- a/arch/arm64/boot/dts/rockchip/rk3576.dtsi
+++ b/arch/arm64/boot/dts/rockchip/rk3576.dtsi
@@ -3412,7 +3412,7 @@ vop: vop@27d00000 {
                rockchip,grf = <&sys_grf>;
                rockchip,ioc-grf = <&ioc_grf>;
                rockchip,pmu = <&pmu>;
-               status = "disabled";
+               status = "okay";

                vop_out: ports {
                        #address-cells = <1>;
```

Result after the change:

![Result after the change](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-specifying-display-output-in-the-device-tree-en/1763081988589_9b67b825_0791_4ab7_8fb6_57bb2f27a5ce.png)
