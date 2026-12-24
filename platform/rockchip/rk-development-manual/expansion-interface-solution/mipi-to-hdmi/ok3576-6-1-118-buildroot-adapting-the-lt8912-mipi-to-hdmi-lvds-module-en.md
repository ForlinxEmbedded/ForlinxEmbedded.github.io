# OK3576 6.1.118 Buildroot Adapting the LT8912 MIPI-to-HDMI/LVDS Module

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
| 2026/08/18 | V1.0 | Initial release |

## Overview

The LT8912 adaptation solution described in this document has been tested and verified on the OK3576 6.1.118 Buildroot board and its corresponding system for the LT8912 MIPI-to-HDMI/LVDS module.

## Annex
[lt8912_cp.c](https://forlinx-book.yuque.com/attachments/yuque/0/2026/c/60826624/1792113825957-23b30e73-278d-43ac-91fe-0c65b6a4998e.c)

## 1. 3576
The test connects to the MIPI DSI interface labeled on the OK3576 board, running the OK3576 6.1.118 Buildroot system.

### OK3576 Schematic and Corresponding Reset Pin
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-to-hdmi/ok3576-6-1-118-buildroot-adapting-the-lt8912-mipi-to-hdmi-lvds-module-en/d14_img001.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-to-hdmi/ok3576-6-1-118-buildroot-adapting-the-lt8912-mipi-to-hdmi-lvds-module-en/d14_img002.png)

### MIPI to HDMI
#### 1. Modify the Device Tree
Refer to `OK3576-C-common.dtsi` to modify the device tree: add the LT8912 node under the `i2c2` node and adjust the panel timing configuration according to the display specifications.

```text
diff --git a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
index 559f781..881d972 100644
--- a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
@@ -543,18 +543,37 @@ dsi_panel: panel@0 {
             05 00 01 10
         ];

-		disp_timings0: display-timings {
-			native-mode = <&dsi_timing0>;
-			dsi_timing0: timing0 {
-				clock-frequency = <45000000>;
-				hactive = <1024>;
-				vactive = <600>;
-				hfront-porch = <40>;
-				hsync-len = <48>;
-				hback-porch = <48>;
-				vfront-porch = <40>;
-				vsync-len = <4>;
-				vback-porch = <48>;
+		// disp_timings0: display-timings {
+		// 	native-mode = <&dsi_timing0>;
+		// 	dsi_timing0: timing0 {
+		// 		clock-frequency = <45000000>;
+		// 		hactive = <1024>;
+		// 		vactive = <600>;
+		// 		hfront-porch = <40>;
+		// 		hsync-len = <48>;
+		// 		hback-porch = <48>;
+		// 		vfront-porch = <40>;
+		// 		vsync-len = <4>;
+		// 		vback-porch = <48>;
+		// 		hsync-active = <0>;
+		// 		vsync-active = <0>;
+		// 		de-active = <0>;
+		// 		pixelclk-active = <0>;
+		// 	};
+		// };
+
+		panel0_disp_timings0: display-timings {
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
                 hsync-active = <0>;
                 vsync-active = <0>;
                 de-active = <0>;
@@ -613,6 +632,14 @@ &gpu {
 &i2c2 {
     status = "okay";

+	lt8912: lt8912@1 {
+		compatible = "lontium,lt8912";
+		reg = <0x01>;
+		reset-gpio = <&gpio0 RK_PD0 GPIO_ACTIVE_HIGH>;
+		i2c-bus = <&i2c2>;
+		status = "okay";
+	};
+
     gpio99: gpio@23 {
         compatible = "nxp,pcal6524";
         reg = <0x23>;
```

```text
    lt8912: lt8912@1 {
        compatible = "lontium,lt8912";
        reg = <0x01>;
        reset-gpio = <&gpio0 RK_PD0 GPIO_ACTIVE_HIGH>;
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
Place `lt8912_cp.c` in the `OK3576-linux-source/kernel/drivers/gpu/drm/bridge/` directory, then modify the `Makefile` to add the driver.

```text
diff --git a/drivers/gpu/drm/bridge/Makefile b/drivers/gpu/drm/bridge/Makefile
index 5c66939..1205667 100644
--- a/drivers/gpu/drm/bridge/Makefile
+++ b/drivers/gpu/drm/bridge/Makefile
@@ -44,3 +44,6 @@ obj-y += analogix/
 obj-y += cadence/
 obj-y += imx/
 obj-y += synopsys/
+
+
+obj-y += lt8912_cp.o
\ No newline at end of file
```

#### 3. Testing
After the modification, build the kernel and flash the image to the development board. Use `dmesg` to confirm that register addresses are written normally. Connect the MIPI side of the LT8912 module to MIPI-DSI and the other side to an HDMI display; the display should work normally.

```text
root@OK3576-C-buildroot:~# dmesg | grep -i lt8912 | tail -30
[    4.908963] LT8912 ID: 12, b2
[    4.908967] LT8912: Start Initialization...
[    5.166416] LT8912: Setting Mode 1280x800
[    5.649940] LT8912: Releasing Reset (0xFF)...
[    5.750283] LT8912: Enabling HDMI...
[    6.297431] LT8912: Init Done.
```

### MIPI to LVDS
#### 1. Device Tree and Driver Modification
Modify the device tree and driver in the same way as for MIPI to HDMI.

The `lt8912_cp.c` driver in the annex is configured for an HDMI display. To adapt an LVDS display, modify the configuration in the driver.

See the `lt8912_cp.c` modification notes below for details:

```text
diff --git a/drivers/gpu/drm/bridge/lt8912_cp.c b/drivers/gpu/drm/bridge/lt8912_cp.c
index ae10248..e7eaf0e 100755
--- a/drivers/gpu/drm/bridge/lt8912_cp.c
+++ b/drivers/gpu/drm/bridge/lt8912_cp.c
@@ -398,36 +398,36 @@ static struct lt8912_reg_cfg lt8912_pclk_cfg[] = {
     {I2C_ADDR_MAIN, 0x42, 0x05, 20},
 };

-/* HDMI enable configuration */
-static struct lt8912_reg_cfg lt8912_hdmi_enable[] = {
-	{I2C_ADDR_MAIN, 0x44, 0x31, 0}, // 0x31 = HDMI Enable (originally LVDS was 0x30)
-};
-
-// static struct lt8912_reg_cfg lt8912_lvds_power_up[] = {
-//     {I2C_ADDR_MAIN, 0x50, 0x24, 0}, //core pll bypass   //cp=50uA
-//     {I2C_ADDR_MAIN, 0x51, 0x2d, 0}, //Pix_clk as reference,second order passive LPF PLL
-//     {I2C_ADDR_MAIN, 0x52, 0x04, 0}, //loopdiv=0;use secondorder PLL
-//     {I2C_ADDR_MAIN, 0x69, 0x0e, 0}, //CP_PRESET_DIV_RATIO
-//     {I2C_ADDR_MAIN, 0x69, 0x8e, 0},
-//     {I2C_ADDR_MAIN, 0x6a, 0x00, 0},
-//     {I2C_ADDR_MAIN, 0x6c, 0xb8, 0}, //RGD_CP_SOFT_K_EN,RGD_CP_SOFT_K[13:8]
-//     {I2C_ADDR_MAIN, 0x6b, 0x51, 0},
-//     {I2C_ADDR_MAIN, 0x04, 0xfb, 0}, //core pll reset
-//     {I2C_ADDR_MAIN, 0x04, 0xff, 0},
-//     {I2C_ADDR_MAIN, 0x7f, 0x00, 0}, //scaler bypass //disable scaler
-//     {I2C_ADDR_MAIN, 0xa8, 0x13, 0}, //0x13 : JEIDA, 0x33:VSEA
-//     {I2C_ADDR_MAIN, 0x03, 0x7f, 0},
-//     {I2C_ADDR_MAIN, 0x03, 0xff, 20},//mipi rx reset
-//     {I2C_ADDR_MAIN, 0x05, 0xfb, 0},
-//     {I2C_ADDR_MAIN, 0x05, 0xff, 20},//dds reset
-//     {I2C_ADDR_MAIN, 0x02, 0xf7, 0}, //lvds pll reset
-//     {I2C_ADDR_MAIN, 0x02, 0xff, 0},
-//     {I2C_ADDR_MAIN, 0x03, 0xcb, 0}, //scaler module reset
-//     {I2C_ADDR_MAIN, 0x03, 0xfb, 0}, //lvds tx module reset
-//     {I2C_ADDR_MAIN, 0x03, 0xff, 0},
-//     {I2C_ADDR_MAIN, 0x44, 0x30, 500},//enbale lvds output
+// /* HDMI enable configuration */
+// static struct lt8912_reg_cfg lt8912_hdmi_enable[] = {
+// 	{I2C_ADDR_MAIN, 0x44, 0x31, 0}, // 0x31 = HDMI Enable (originally LVDS was 0x30)
 // };

+static struct lt8912_reg_cfg lt8912_lvds_power_up[] = {
+    {I2C_ADDR_MAIN, 0x50, 0x24, 0}, //core pll bypass   //cp=50uA
+    {I2C_ADDR_MAIN, 0x51, 0x2d, 0}, //Pix_clk as reference,second order passive LPF PLL
+    {I2C_ADDR_MAIN, 0x52, 0x04, 0}, //loopdiv=0;use secondorder PLL
+    {I2C_ADDR_MAIN, 0x69, 0x0e, 0}, //CP_PRESET_DIV_RATIO
+    {I2C_ADDR_MAIN, 0x69, 0x8e, 0},
+    {I2C_ADDR_MAIN, 0x6a, 0x00, 0},
+    {I2C_ADDR_MAIN, 0x6c, 0xb8, 0}, //RGD_CP_SOFT_K_EN,RGD_CP_SOFT_K[13:8]
+    {I2C_ADDR_MAIN, 0x6b, 0x51, 0},
+    {I2C_ADDR_MAIN, 0x04, 0xfb, 0}, //core pll reset
+    {I2C_ADDR_MAIN, 0x04, 0xff, 0},
+    {I2C_ADDR_MAIN, 0x7f, 0x00, 0}, //scaler bypass //disable scaler
+    {I2C_ADDR_MAIN, 0xa8, 0x13, 0}, //0x13 : JEIDA, 0x33:VSEA
+    {I2C_ADDR_MAIN, 0x03, 0x7f, 0},
+    {I2C_ADDR_MAIN, 0x03, 0xff, 20},//mipi rx reset
+    {I2C_ADDR_MAIN, 0x05, 0xfb, 0},
+    {I2C_ADDR_MAIN, 0x05, 0xff, 20},//dds reset
+    {I2C_ADDR_MAIN, 0x02, 0xf7, 0}, //lvds pll reset
+    {I2C_ADDR_MAIN, 0x02, 0xff, 0},
+    {I2C_ADDR_MAIN, 0x03, 0xcb, 0}, //scaler module reset
+    {I2C_ADDR_MAIN, 0x03, 0xfb, 0}, //lvds tx module reset
+    {I2C_ADDR_MAIN, 0x03, 0xff, 0},
+    {I2C_ADDR_MAIN, 0x44, 0x30, 500},//enbale lvds output
+};
+
 static int i2c_write(u8 addr, u8 reg, u8 reg_size, u8 value, u8 val_size) {
     int temp;
     int ret = 0;
@@ -528,10 +528,13 @@ void lt8912_reg_init(struct lt8912 *lt8912)
     i2c_write(I2C_ADDR_MAIN, 0x02, 1, 0xff, 1);
     mdelay(100); // Wait for the chip to wake up

-    // 5. Enable HDMI output
-    // [IMPORTANT] Do NOT call lt8912_lvds_power_up again! It switches the chip to LVDS mode!
-    printk("LT8912: Enabling HDMI...\n");
-    lt8912_write_array(lt8912_hdmi_enable, sizeof(lt8912_hdmi_enable));
+    // // 5. Enable HDMI output
+    // // [IMPORTANT] Do NOT call lt8912_lvds_power_up again! It switches the chip to LVDS mode!
+    // printk("LT8912: Enabling HDMI...\n");
+    // lt8912_write_array(lt8912_hdmi_enable, sizeof(lt8912_hdmi_enable));
+
+	printk("LT8912: Enabling LVDS...\n");
+	lt8912_write_array(lt8912_lvds_power_up, sizeof(lt8912_lvds_power_up));  // LVDS mode
     // =================================================

     printk("LT8912: Init Done.\n");
```

#### 2. Testing
After flashing the image, use `dmesg` to confirm that register addresses are written normally. Connect the MIPI side of the LT8912 module to MIPI-DSI and the other side to an LVDS display; the display should work normally.

```text
root@OK3576-C-buildroot:~# dmesg | grep -i lt8912 | tail -30
[    4.908963] LT8912 ID: 12, b2
[    4.908967] LT8912: Start Initialization...
[    5.166416] LT8912: Setting Mode 1280x800
[    5.649940] LT8912: Releasing Reset (0xFF)...
[    5.750283] LT8912: Enabling LVDS...
[    6.297431] LT8912: Init Done.
```
