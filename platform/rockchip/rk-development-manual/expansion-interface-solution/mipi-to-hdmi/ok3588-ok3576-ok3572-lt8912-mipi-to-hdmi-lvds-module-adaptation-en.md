# OK3588 / OK3576 / OK3572 LT8912 MIPI-to-HDMI/LVDS Module Adaptation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2026/11/25 | V1.0 | Initial release |

## Overview

This document describes how to adapt the LT8912 on all OK3576, OK3588, and OK3572 systems.

## 1.3576
This document applies to all systems.

The build procedure varies slightly between systems; refer to the corresponding system build chapter to build the kernel image separately and flash it.

Driver file: [lt8912_cp.c](https://forlinx-book.yuque.com/attachments/yuque/0/2026/c/60079601/1795584051594-def145db-d018-4156-b146-19edde8d1128.c)

[Adapting the LT8912 MIPI-to-HDMI/LVDS Module on OK3576 Buildroot](https://forlinx-book.yuque.com/rh74yu/rkword/afisgelodta76bq6#TtlOJ)


## 2.3588
This document applies to all systems.
The build procedure varies slightly between systems; refer to the corresponding system build chapter to build the kernel image separately and flash it.

Driver file: [lt8912_cp.c](https://forlinx-book.yuque.com/attachments/yuque/0/2026/c/60079601/1795584051594-def145db-d018-4156-b146-19edde8d1128.c)

[Adapting the LT8912 MIPI-to-HDMI/LVDS Module on OK3588 Buildroot](https://forlinx-book.yuque.com/rh74yu/rkword/wmy7pny7wz0n2x17#m8wQd)


## 3.3572
**The driver has been modified compared to the two solutions above!**

[lt8912_cp.c](https://forlinx-book.yuque.com/attachments/yuque/0/2026/c/60079601/1795677074974-72f90f6b-8071-44f8-aa18-864ffd71634f.c)

### 1. Modify the Device Tree
```text
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
index 3b5586f..0d3b41a 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -673,6 +673,14 @@ &gmac1_rgmii_clk
 &i2c2 {
     status = "okay";

+	lt8912: lt8912@1 {
+		compatible = "lontium,lt8912";
+		reg = <0x01>;
+		// reset-gpio = <&gpio3 RK_PB7 GPIO_ACTIVE_LOW>;
+		i2c-bus = <&i2c2>;
+		status = "okay";
+	};
+
     extio: tca6424@23 {
         compatible = "ti,tca6424";
         reg = <0x23>;
@@ -1061,22 +1069,40 @@ dsi0_panel: panel@0 {
 //		];

         panel0_disp_timings0: display-timings {
-			native-mode = <&panel0_7_1024x600>;
-            panel0_7_1024x600: timings {
-                hback-porch     = <48>;
-                hfront-porch    = <40>;
-                hactive                 = <1024>;
-                hsync-len               = <48>;
-                vback-porch     = <48>;
-                vfront-porch    = <40>;
-                vactive         = <600>;
-                vsync-len       = <4>;
-                clock-frequency = <45000000>;
-                vsync-active    = <0>;
-                hsync-active    = <0>;
-                de-active       = <0>;
-                pixelclk-active = <0>;
-            };
+			// native-mode = <&panel0_7_1024x600>;
+            // panel0_7_1024x600: timings {
+            //     hback-porch     = <48>;
+            //     hfront-porch    = <40>;
+            //     hactive                 = <1024>;
+            //     hsync-len               = <48>;
+            //     vback-porch     = <48>;
+            //     vfront-porch    = <40>;
+            //     vactive         = <600>;
+            //     vsync-len       = <4>;
+            //     clock-frequency = <45000000>;
+            //     vsync-active    = <0>;
+            //     hsync-active    = <0>;
+            //     de-active       = <0>;
+            //     pixelclk-active = <0>;
+            // };
+
+			native-mode = <&panel0_7_1280x800>;
+			panel0_7_1280x800: timings {
+				clock-frequency = <71000000>;
+				hactive = <1280>;
+				vactive = <800>;
+				hback-porch = <10>;
+				hfront-porch = <100>;
+				vback-porch = <1>;
+				vfront-porch = <2>;
+				hsync-len = <10>;
+				vsync-len = <20>;
+				hsync-active = <0>;
+				vsync-active = <0>;
+				de-active = <0>;
+				pixelclk-active = <0>;
+			};
+
         };

         ports {
```

```text
    lt8912: lt8912@1 {
        compatible = "lontium,lt8912";
        reg = <0x01>;
        // reset-gpio = <&gpio3 RK_PB7 GPIO_ACTIVE_LOW>;
        i2c-bus = <&i2c2>;
        status = "okay";
    };
```

```text
panel0_disp_timings0: display-timings {
                native-mode = <&panel0_7_1280x800>;
                panel0_7_1280x800: timings {
                    clock-frequency = <71000000>;
                    hactive = <1280>;
                    vactive = <800>;
                    hback-porch = <10>;
                    hfront-porch = <100>;
                    vback-porch = <1>;
                    vfront-porch = <2>;
                    hsync-len = <10>;
                    vsync-len = <20>;
                    hsync-active = <0>;
                    vsync-active = <0>;
                    de-active = <0>;
                    pixelclk-active = <0>;
                };
        };
```

#### 2. Modify the Driver
Place `lt8912_cp.c` in the `SDK/kernel/drivers/gpu/drm/bridge/` directory, then modify the `Makefile` to add the driver.

```text
diff --git a/drivers/gpu/drm/bridge/Makefile b/drivers/gpu/drm/bridge/Makefile
index 834d4d3..b9afa50 100644
--- a/drivers/gpu/drm/bridge/Makefile
+++ b/drivers/gpu/drm/bridge/Makefile
@@ -33,3 +33,5 @@ obj-$(CONFIG_DRM_NWL_MIPI_DSI) += nwl-dsi.o
 obj-y += analogix/
 obj-y += cadence/
 obj-y += synopsys/
+
+obj-y += lt8912_cp.o
\ No newline at end of file
```

#### 3. Testing
After the modification, build the kernel and flash the image to the development board. Use `dmesg` to confirm that register addresses are written normally. Connect the MIPI side of the LT8912 module to MIPI-DSI0 and the other side to an HDMI display; the display should work normally.

```text
root@ok3572-buildroot:/var/log# dmesg | grep -i lt8912 | tail -30
[    3.365609] LT8912 ID: 12, b2
[    3.365612] LT8912: Start Initialization...
[    3.623459] LT8912: Setting Mode 1280x800
[    4.107461] LT8912: Releasing Reset (0xFF)...
[    4.207808] LT8912: Enabling HDMI...
[    4.208142] LT8912: Init Done.

```
