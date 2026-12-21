# OK3568 5.10.160 Buildroot Split Display on Dual DSI Screens

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 02/09/2026 | V1.0 | Initial release |

## 1. Overview
This document describes how to implement split display on two DSI screens on the OK3568 platform running Linux 5.10.160.

Material version: OK3568-C / OK3568J-C / OK3568J-C21 Linux 5.10.160 User Materials R6.

Hardware environment: OK3568-C development board with an LVDS-to-MIPI adapter board.

## 2. Modification Method
By default, the OK3568 user materials configure one MIPI DSI interface, one HDMI interface, and one LVDS interface. According to the OK3568 device tree, however, the RK3568 SoC contains two MIPI DSI controllers and uses a COMBO PHY. The PHY mode can be changed to support either the DSI PHY protocol or the LVDS electrical protocol.

Disable the LVDS node and enable the DSI node. The DSI node then obtains the corresponding PHY and configures it in DPHY mode. Modify the following file:

`OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi`

```text
diff --git a/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
index bb9cfe209..ca0ec05b1 100644
--- a/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
@@ -320,6 +320,22 @@
 		vin-supply = <&vcc3v3>;
 	};
 
+	// vcc3v3_lcd1_n: vcc3v3-lcd1-n {
+	// 	compatible = "regulator-fixed";
+	// 	regulator-name = "vcc3v3_lcd1_n";
+	// 	regulator-always-on;
+	// 	regulator-boot-on;
+	// 	regulator-min-microvolt = <3300000>;
+	// 	regulator-max-microvolt = <3300000>;
+	// 	enable-active-high;
+	// 	gpio = <&gpio0 RK_PB0 GPIO_ACTIVE_HIGH>;
+	// 	vin-supply = <&vcc3v3_sys>;
+		
+	// 	regulator-state-mem {
+	// 		regulator-off-in-suspend;
+	// 	};
+	// };
+
 	vcc3v3_lcd2_n: vcc3v3-lcd2-n {
 		compatible = "regulator-fixed";
 		regulator-name = "vcc3v3_lcd2_n";
@@ -424,6 +440,8 @@
 	};
 	dsi1_backlight: dsi1-backlight {
 		compatible = "pwm-backlight";
+		// power-supply = <&vcc3v3_lcd1_n>;
+		// enable-gpios = <&gpio0 RK_PB0 GPIO_ACTIVE_HIGH>;
 		pwms = <&pwm5 0 20000 0>;
 		brightness-levels = <
 			  0  20  20  21  21  22  22  23
@@ -1665,91 +1683,91 @@
 	status = "disabled";
 	connect = <&vp1_out_edp>;
 };
-&route_dsi1 {
-	status = "disabled";
-	connect = <&vp1_out_dsi1>;
-};
-
-&dsi1_in_vp0 {
-	status = "disabled";
-};
-
-&dsi1_in_vp1 {
-	status = "disabled";
-};
-
 &dsi1 {
-	status = "disabled";
-	//rockchip,lane-rate = <1000>;
-	dsi1_panel: panel@0 {
-		status = "okay";
-		compatible = "simple-panel-dsi";
-		reg = <0>;
-		reset-delay-ms = <60>;
-		enable-delay-ms = <60>;
-		prepare-delay-ms = <60>;
-		unprepare-delay-ms = <60>;
-		disable-delay-ms = <60>;
-		dsi,flags = <(MIPI_DSI_MODE_VIDEO | MIPI_DSI_MODE_VIDEO_BURST |
-			MIPI_DSI_MODE_LPM | MIPI_DSI_MODE_EOT_PACKET)>;
-		dsi,format = <MIPI_DSI_FMT_RGB888>;
-		dsi,lanes  = <4>;
-		panel-init-sequence = [
-		];
-
-		panel-exit-sequence = [
-		];
-
-		panel-width-mm = <68>;
-        panel-height-mm = <121>;
-        backlight = <&dsi1_backlight>;
-		enable-gpios = <&gpio0 RK_PB0 GPIO_ACTIVE_HIGH>;
-
-        display-timings {
-			native-mode = <&panel7_1024x600>;
-            panel7_1024x600: timings {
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
-        };
-
-		ports {
-			#address-cells = <1>;
-			#size-cells = <0>;
-
-			port@0 {
-				reg = <0>;
-				panel_in_dsi: endpoint {
-					remote-endpoint = <&dsi_out_panel>;
-				};
-			};
-		};
-	};
-
-	ports {
-		#address-cells = <1>;
-		#size-cells = <0>;
-
-		port@1 {
-			reg = <1>;
-			dsi_out_panel: endpoint {
-				remote-endpoint = <&panel_in_dsi>;
-			};
-		};
-	};
+        status = "okay";
+	// dsi1_panel: panel@0 {
+    //             status = "okay";
+    //             compatible = "simple-panel-dsi";
+    //             reg = <0>;
+	// 			power-supply = <&vcc3v3_lcd1_n>;
+    //             reset-delay-ms = <60>;
+    //             enable-delay-ms = <60>;
+    //             prepare-delay-ms = <60>;
+    //             unprepare-delay-ms = <60>;
+    //             disable-delay-ms = <60>;
+    //             dsi,flags = <(MIPI_DSI_MODE_VIDEO | MIPI_DSI_MODE_VIDEO_BURST |
+    //                     MIPI_DSI_MODE_LPM )>;
+    //             dsi,format = <MIPI_DSI_FMT_RGB888>;
+    //             dsi,lanes  = <8>;
+    //             panel-init-sequence = [
+    //             ];
+
+    //             panel-exit-sequence = [
+    //             ];
+
+    //             panel-width-mm = <68>;
+    //     	panel-height-mm = <121>;
+    //     	backlight = <&dsi1_backlight>;
+	
+    //             // enable-gpios = <&gpio0 RK_PB0 GPIO_ACTIVE_HIGH>;
+
+    //     	display-timings {
+    //                     	native-mode = <&panel7_1024x600_dsi1>;
+    //         		panel7_1024x600_dsi1: timings {
+    //             		hback-porch     = <48>;
+    //             		hfront-porch    = <40>;
+    //             		hactive                 = <2048>;
+    //             		hsync-len               = <48>;
+    //             		vback-porch     = <48>;
+    //             		vfront-porch    = <40>;
+    //             		vactive         = <600>;
+    //             		vsync-len       = <4>;
+    //             		clock-frequency = <90000000>;
+    //             		vsync-active    = <0>;
+    //             		hsync-active    = <0>;
+    //             		de-active       = <0>;
+    //             		pixelclk-active = <0>;
+    //         		};
+    //     	};
+    //     	ports {
+    //                     #address-cells = <1>;
+    //                     #size-cells = <0>;
+
+    //                     port@0 {
+    //                             reg = <0>;
+    //                             panel_in_dsi1: endpoint {
+    //                                     remote-endpoint = <&dsi1_out_panel>;
+    //                             };
+    //                     };
+    //             };
+    //     };
+
+    //     ports {
+    //             #address-cells = <1>;
+    //             #size-cells = <0>;
+
+    //             port@1 {
+    //                     reg = <1>;
+    //                     dsi1_out_panel: endpoint {
+    //                             remote-endpoint = <&panel_in_dsi1>;
+    //                     };
+    //             };
+    //     };
+};
+
+// &dsi1_in_vp0 {
+//         status = "disabled";
+// };
+
+// &dsi1_in_vp1 {
+//         status = "okay";
+// };
+
+// &route_dsi1 {
+//         status = "okay";
+//          connect = <&vp1_out_dsi1>;
+// };
 
-};
 
 &hdmi {
 	status = "disabled";
@@ -1775,6 +1793,95 @@
 	connect = <&vp0_out_hdmi>;
 };
 
+&dsi0 {
+        status = "okay";
+        rockchip,dual-channel = <&dsi1>;
+        
+        //rockchip,lane-rate = <1000>;
+        dsi0_panel: panel@0 {
+                status = "okay";
+                compatible = "simple-panel-dsi";
+                reg = <0>;
+                power-supply = <&vcc3v3_lcd2_n>;
+                reset-delay-ms = <60>;
+                enable-delay-ms = <60>;
+                prepare-delay-ms = <60>;
+                unprepare-delay-ms = <60>;
+                disable-delay-ms = <60>;
+                dsi,flags = <(MIPI_DSI_MODE_VIDEO | MIPI_DSI_MODE_VIDEO_BURST |
+                        MIPI_DSI_MODE_LPM )>;
+                dsi,format = <MIPI_DSI_FMT_RGB888>;
+                dsi,lanes  = <8>;
+                panel-init-sequence = [
+                ];
+
+                panel-exit-sequence = [
+                ];
+
+                panel-width-mm = <68>;
+		panel-height-mm = <121>;
+		backlight = <&lvds_backlight>;
+        enable-gpios = <&gpio0 RK_PB0 GPIO_ACTIVE_HIGH>;
+
+		display-timings {
+			native-mode = <&panel7_2048x600>;
+			panel7_2048x600: timings {
+				hback-porch     = <48>;
+				hfront-porch    = <40>;
+				hactive                 = <2048>;
+				hsync-len               = <48>;
+				vback-porch     = <48>;
+				vfront-porch    = <40>;
+				vactive         = <600>;
+				vsync-len       = <4>;
+				clock-frequency = <90000000>;
+				vsync-active    = <0>;
+				hsync-active    = <0>;
+				de-active       = <0>;
+				pixelclk-active = <0>;
+			};
+		};
+				
+                ports {
+                        #address-cells = <1>;
+                        #size-cells = <0>;
+
+                        port@0 {
+                                reg = <0>;
+                                panel_in_dsi0: endpoint {
+                                        remote-endpoint = <&dsi0_out_panel>;
+                                };
+                        };
+                };
+        };
+
+        ports {
+                #address-cells = <1>;
+                #size-cells = <0>;
+
+                port@1 {
+                        reg = <1>;
+                        dsi0_out_panel: endpoint {
+                                remote-endpoint = <&panel_in_dsi0>;
+                        };
+                };
+        };
+
+};
+
+&dsi0_in_vp0 {
+        status = "disabled";
+};
+
+&dsi0_in_vp1 {
+        status = "okay";
+};
+
+&route_dsi0 {
+        status = "okay";
+        connect = <&vp1_out_dsi0>;
+};
+
 &lvds {
 	status = "disabled";
 	phys = <&video_phy0>;
 
```
