# OK3588 5.10 Buildroot Setting a Fixed HDMI Resolution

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

Buildroot Fixed HDMI Screen Resolution

The following is an example of adaptation using a fixed output resolution of 1280x800.

## 1 U-Boot selects HDMI screen
## 2 Modify the dw-hdmi-qp.c file
(1) Comment out the other resolutions in the dw_hdmi_default_modes[] array and add the 1280x800 screen parameters.

Screen parameters can be obtained using the gtf command in a Linux system as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/display/ok3588-5-10-buildroot-setting-a-fixed-hdmi-resolution-en/1773474632383_a9434990_9c47_4f07_ab06_3d14b9480366.png)

(2) Add <font style="color:red;">edid = NULL;</font>

```bash
--- a/drivers/gpu/drm/bridge/synopsys/dw-hdmi-qp.c
+++ b/drivers/gpu/drm/bridge/synopsys/dw-hdmi-qp.c
@@ -142,6 +142,12 @@ static const struct dw_hdmi_audio_tmds_n common_tmds_n_table[] = {
 };

 static const struct drm_display_mode dw_hdmi_default_modes[] = {
+
+       { DRM_MODE("1280x800", DRM_MODE_TYPE_DRIVER, 83460, 1280, 1344,
+                       1480, 1680, 0, 800, 801, 804, 828, 0,
+                       DRM_MODE_FLAG_PHSYNC | DRM_MODE_FLAG_PVSYNC),
+       .picture_aspect_ratio = HDMI_PICTURE_ASPECT_16_9, },
+#if 0
        /* 16 - 1920x1080@60Hz 16:9 */
        { DRM_MODE("1920x1080", DRM_MODE_TYPE_DRIVER, 148500, 1920, 2008,
                   2052, 2200, 0, 1080, 1084, 1089, 1125, 0,
@@ -177,6 +183,7 @@ static const struct drm_display_mode dw_hdmi_default_modes[] = {
                   798, 858, 0, 480, 489, 495, 525, 0,
                   DRM_MODE_FLAG_NHSYNC | DRM_MODE_FLAG_NVSYNC),
          .picture_aspect_ratio = HDMI_PICTURE_ASPECT_4_3, },
+#endif
 };

 enum quirk_case {
@@ -2337,6 +2344,8 @@ static int dw_hdmi_connector_get_modes(struct drm_connector *connector)
                edid = drm_get_edid(connector, hdmi->ddc);
        }

+       edid = NULL;
+
        if (edid) {
                u8 *raw_edid = (u8 *)edid;
```

## 3 Add logo display
Modify the following configuration in the device tree arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi, and change the screen parameters to 1280x800, which should be consistent with the modifications made in the driver above:

```bash
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -990,23 +990,23 @@ &hdptxphy_hdmi0 {
 &route_hdmi0 {
        status = "disabled";
        connect = <&vp0_out_hdmi0>;
-//     force-output;
-
-//     force_timing {
-//             clock-frequency = <65000000>;
-//             hactive = <1024>;
-//             vactive = <768>;
-//             hfront-porch = <24>;
-//             hsync-len = <136>;
-//             hback-porch = <160>;
-//             vfront-porch = <3>;
-//             vsync-len = <6>;
-//             vback-porch = <29>;
-//             hsync-active = <0>;
-//             vsync-active = <0>;
-//             de-active = <0>;
-//             pixelclk-active = <0>;
-//     };
+       force-output;
+
+       force_timing {
+               clock-frequency = <83460000>;
+               hactive = <1280>;
+               vactive = <800>;
+               hfront-porch = <72>;
+               hsync-len = <128>;
+               hback-porch = <200>;
+               vfront-porch = <3>;
+               vsync-len = <6>;
+               vback-porch = <22>;
+               hsync-active = <0>;
+               vsync-active = <0>;
+               de-active = <0>;
+               pixelclk-active = <0>;
+       };

 };
```

## 4 Clock Configuration (The following configuration is required for Linux kernel version 5.10.209)
Modify arch/arm64/boot/dts/rockchip/OK3588-C-linux.dts and add the following configuration:

```bash
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-linux.dts
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-linux.dts
@@ -88,6 +88,16 @@ drm_cubic_lut: drm-cubic-lut@00000000 {
 &display_subsystem {
        memory-region = <&drm_logo>;
        memory-region-names = "drm-logo";
+       clocks = <&hdptxphy_hdmi_clk0>, <&hdptxphy_hdmi_clk1>;
+       clock-names = "hdmi0_phy_pll", "hdmi1_phy_pll";
+};
+
+&hdptxphy_hdmi_clk0 {
+       status = "okay";
+};
+
+&hdptxphy_hdmi_clk1 {
+       status = "okay";
 };

 &dfi {
```

## 5 Compile the kernel separately
2. Compile separately with the./build. sh kernel to generate the/kernel/boot. img file;3. Flash the boot.img file separately.
