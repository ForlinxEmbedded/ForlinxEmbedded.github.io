# OK62xx-C SPI Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK62xx platforms running Linux 6.1.33. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## 1. Using the SPI Interface

### 1.1 Device Tree Modification

```text
diff --git a/arch/arm64/boot/dts/ti/OK62xx.dtsi b/arch/arm64/boot/dts/ti/OK62xx.dtsi
index cfe0e9293..0c8dc9537 100644
--- a/arch/arm64/boot/dts/ti/OK62xx.dtsi
+++ b/arch/arm64/boot/dts/ti/OK62xx.dtsi
@@ -355,10 +355,6 @@
 	usr_led_pins_default: usr-led-pins-default {
 		pinctrl-single,pins = <
 			AM62X_IOPAD(0x0ac, PIN_OUTPUT, 7) /* (L21) GPMC0_CSn1.GPIO0_42 */
-			AM62X_IOPAD(0x1b8, PIN_OUTPUT, 7) /* (C13) SPI0_CS1.GPIO1_16 */
-			AM62X_IOPAD(0x1bc, PIN_OUTPUT, 7) /* (A14) SPI0_CLK.GPIO1_17*/
-			AM62X_IOPAD(0x1c0, PIN_OUTPUT, 7) /* (B13) SPI0_D0.GPIO1_18 */
-			AM62X_IOPAD(0x1c4, PIN_OUTPUT, 7) /* (B14) SPI0_D1.GPIO1_19 */
 		>;
 	};
@@ -526,6 +522,16 @@
 			AM62X_IOPAD(0x128, PIN_OUTPUT, 7) /* (B23) CSI_PWDN.GPIO0_72 */
 		>;
 	};
+
+	spi0_pins_default: spi0-pins-default {
+		pinctrl-single,pins = <
+			AM62X_IOPAD(0x1B8, PIN_OUTPUT, 0) /* (C13) SPI0_CS1 */
+			AM62X_IOPAD(0x1C0, PIN_INPUT, 0) /* (B13) SPI0_D0 */
+			AM62X_IOPAD(0x1BC, PIN_OUTPUT, 0) /* (A14) SPI0_CLK */
+			AM62X_IOPAD(0x1C4, PIN_INPUT, 0) /* (B14) SPI0_D1 */
+		>;
+	};
+
 };
 &mcu_pmx0 {
@@ -947,3 +953,16 @@
 &mcasp2 {
 	status = "disabled";
 };
+
+&main_spi0 {
+    status = "okay";
+    pinctrl-names = "default";
+	pinctrl-0 = <&spi0_pins_default>;
+        spidev@0 {
+                spi-max-frequency = <24000000>;
+                reg = <0>;
+        		compatible = "rohm,dh2228fv";
+	};
+};
+
+
```

Rebuild the kernel to generate the device tree, place it in the board's `/boot` directory, and reboot to update the device tree. Check whether the node `spidev3.0` is created under `/dev`.

#### 1.2 Testing the Spidev Device

Short `SPI_D0` and `SPI_D1`, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-spi-usage/1718323683398_d6c56abb_cf7c_47a7_af5e_185c4874ce1c.png)

```text
root@ok62xx:~# fltest_spidev_test -D /dev/spidev2.0 -s 42000
spi mode: 0
bits per word: 8
max speed: 42000 Hz (42 KHz)
FF FF FF FF FF FF 
40 00 00 00 00 95 
FF FF FF FF FF FF 
FF FF FF FF FF FF 
FF FF FF FF FF FF 
DE AD BE EF BA AD 
F0 0D
```

The test succeeds.

## 2. SPI Application

### 2.1 Chip Select

```text
spi0_pins_default: spi0-pins-default {
		pinctrl-single,pins = <
			AM62X_IOPAD(0x1B4, PIN_OUTPUT, 0) /* (A13) SPI0_CS0 */
			AM62X_IOPAD(0x1B8, PIN_OUTPUT, 0) /* (C13) SPI0_CS1 */
			AM62X_IOPAD(0x1C0, PIN_INPUT, 0) /* (B13) SPI0_D0 */
			AM62X_IOPAD(0x1BC, PIN_OUTPUT, 0) /* (A14) SPI0_CLK */
			AM62X_IOPAD(0x1C4, PIN_INPUT, 0) /* (B14) SPI0_D1 */
		>;
	};
&main_spi0 {
    status = "okay";
    pinctrl-names = "default";
	pinctrl-0 = <&spi0_pins_default>;
	ti,spi-num-cs = <2>;  //number of chip selects; chip-select pins are described in spi0_pins_default
	ti,pindir-d0-out-d1-in = <1>;  //indicates D0 is output and D1 is input

spidev@0 {
spi-max-frequency = <24000000>;
reg = <0>;  // chip select 0
compatible = "rohm,dh2228fv";
};
spidev@1 {
spi-max-frequency = <24000000>;
reg = <1>;  // chip select 1
compatible = "rohm,dh2228fv";
};
};
```

### 2.2 MISO/MOSI Switching

ti,pindir-d0-out-d1-in = <1>; // D0 is output and D1 is input; by default D0 is input and D1 is output
