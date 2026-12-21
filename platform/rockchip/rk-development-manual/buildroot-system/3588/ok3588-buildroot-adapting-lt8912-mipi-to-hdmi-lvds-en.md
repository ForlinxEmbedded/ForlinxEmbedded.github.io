# OK3588 Buildroot Adapting the LT8912 MIPI-to-HDMI/LVDS Module

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/08/2026 | V1.0 | Initial release |

## Overview

The LT8912 adaptation scheme described in this manual has been tested and verified for 8912 MIPI-to-HDMI/LVDS module adaptation on the boards and systems listed below.

**OK3588 5.10.209 Buildroot, OK3588 5.10.66 Buildroot**

**The test example connects to the MIPI DSI0 silkscreen port on the OK3588 board, with the OK3588 5.10.209 Buildroot system.**

## Attachments

[lt8912_cp.c](https://forlinx-book.yuque.com/attachments/yuque/0/2026/c/60826624/1795571852469-4e22fed3-97d4-4e13-9a23-49bbc3e13a15.c)

## OK3588 Schematic and Corresponding Reset Pin

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-buildroot-adapting-lt8912-mipi-to-hdmi-lvds-en/1788227503212_e5b73db9_184f_4d78_a04e_c2f1d22151aa.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-buildroot-adapting-lt8912-mipi-to-hdmi-lvds-en/1788227559690_cbd83a85_ee4c_4e57_a932_6c5382caaf3f.png)

## MIPI to HDMI

### 1. Modifying the Device Tree

Refer to `OK3588-C-common.dtsi` to modify the device tree. Add the `lt8912` node under the `i2c2` node and adjust the panel parameters according to the screen specifications.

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

### 2. Modifying the Driver

Place `lt8912_cp.c` in `OK3588-linux-source/kernel/drivers/gpu/drm/bridge/`, then modify the `Makefile` to add the driver.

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

### 3. Test

After the modifications, rebuild the kernel and flash the image to the development board. Use `dmesg` to check that the addresses are written correctly. Connect the MIPI end of the LT8912 module to MIPI-DSI0 and connect the other end to an HDMI display; the display should work normally.

```text
root@ok3588-buildroot:/var/log# dmesg | grep -i lt8912 | tail -30
[    3.365609] LT8912 ID: 12, b2
[    3.365612] LT8912: Start Initialization...
[    3.623459] LT8912: Setting Mode 1280x800
[    4.107461] LT8912: Releasing Reset (0xFF)...
[    4.207808] LT8912: Enabling HDMI...
[    4.208142] LT8912: Init Done.

```

## MIPI-to-LVDS

### 1. Device Tree and Driver Modifications

Modify the device tree and driver in the same way as for MIPI-to-HDMI.

The `lt8912_cp.c` driver in the attachment is configured for an HDMI display. To use an LVDS display, modify the configuration in the driver.

Refer to the following `lt8912_cp.c` modification notes for details:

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
     mdelay(100); // wait for the chip to wake up
 
-    // 5. Enable HDMI output
-    // [IMPORTANT] Do not call lt8912_lvds_power_up again! It will switch the chip to LVDS mode!
-    printk("LT8912: Enabling HDMI...\n");
-    lt8912_write_array(lt8912_hdmi_enable, sizeof(lt8912_hdmi_enable));
+    // // 5. Enable HDMI output
+    // // [IMPORTANT] Do not call lt8912_lvds_power_up again! It will switch the chip to LVDS mode!
+    // printk("LT8912: Enabling HDMI...\n");
+    // lt8912_write_array(lt8912_hdmi_enable, sizeof(lt8912_hdmi_enable));
+
+	printk("LT8912: Enabling LVDS...\n");
+	lt8912_write_array(lt8912_lvds_power_up, sizeof(lt8912_lvds_power_up));  // LVDS mode
     // =================================================
 
     printk("LT8912: Init Done.\n");
```

### 2. Test

After the modifications, rebuild the kernel and flash the image to the development board. Use `dmesg` to check that the addresses are written correctly. Connect the MIPI end of the LT8912 module to MIPI-DSI0 and connect the other end to an LVDS display; the display should work normally.

```text
root@ok3588-buildroot:/# dmesg | grep -i lt8912 | tail -30
[    3.491837] LT8912 ID: 12, b2
[    3.491841] LT8912: Start Initialization...
[    3.749720] LT8912: Setting Mode 1280x800
[    4.233749] LT8912: Releasing Reset (0xFF)...
[    4.334096] LT8912: Enabling LVDS...
[    4.881438] LT8912: Init Done.
```
