# OK3576 6.1.84 Buildroot Enabling UART8

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 15/06/2026 | V1.0 | Initial release |

DISCLAIMER
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.
All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or consequential damages incurred by users during their use for any reason.
General
This article applies to the OK3576 Buildroot source code; other platforms can use it as a reference, but paths may differ slightly.
View Changelog

| **Date**    | **Manual Version**    | **Updates**    |
| --- | --- | --- |
| March 4, 2025    | V1.0    | Filing    |


# Background of the Requirement
+ The baseboard of the OK3576 development board has a silkscreen label for uart8, and some customers want to test it.
+ ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3576-6-1-84-buildroot-enabling-uart8-en/1781516732025_3389f477_ab66_44cb_9765_b9c36c72d696.png)

Its pins are in the red box in the figure above, and their silkscreen labels are on the back side, as shown below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3576-6-1-84-buildroot-enabling-uart8-en/1781516812450_ba28adc9_2a8b_4460_b5db_50109571a113.png)


# **<font style="color:rgb(34, 34, 34);">2. Modification Method</font>**
Because the transmit and receive pins of uart8 are defined as camera enable pins in the device tree, simply enabling uart8 in the device tree will not create the /dev/ttyS8 device node.


# **<font style="color:rgb(34, 34, 34);">2. Device Tree Modification Patch</font>**
```shell
diff --git a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
index cfb0d4013..b2cf31d9e 100644
--- a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
@@ -371,7 +371,7 @@ vcc_mipicsi1: vcc-mipicsi1-regulator {
                 compatible = "regulator-fixed";
                 gpio = <&gpio3 RK_PC5 GPIO_ACTIVE_HIGH>;
                 pinctrl-names = "default";
-                pinctrl-0 = <&mipicsi1_pwr>;
+                // pinctrl-0 = <&mipicsi1_pwr>;
                 regulator-name = "vcc_mipicsi1";
                 enable-active-high;
         };
@@ -380,7 +380,7 @@ vcc_mipidcphy0: vcc-mipidcphy0-regulator {
                 compatible = "regulator-fixed";
                 gpio = <&gpio3 RK_PC6 GPIO_ACTIVE_HIGH>;
                 pinctrl-names = "default";
-                pinctrl-0 = <&mipidcphy0_pwr>;
+                // pinctrl-0 = <&mipidcphy0_pwr>;
                 regulator-name = "vcc_mipidcphy0";
                 enable-active-high;
         };
@@ -826,17 +826,17 @@ mipicsi0_pwr: mipicsi0-pwr {
                                 <3 RK_PB0 RK_FUNC_GPIO &pcfg_pull_none>;
                 };
 
-                mipicsi1_pwr: mipicsi1-pwr {
-                        rockchip,pins =
-                                /* camera power en */
-                                <3 RK_PC5 RK_FUNC_GPIO &pcfg_pull_none>;
-                };
-
-                mipidcphy0_pwr: mipidcphy0-pwr {
-                        rockchip,pins =
-                                /* camera power en */
-                                <3 RK_PC6 RK_FUNC_GPIO &pcfg_pull_none>;
-                };
+    //             mipicsi1_pwr: mipicsi1-pwr {
+    //                     rockchip,pins =
+    //                             /* camera power en */
+    //                             <3 RK_PC5 RK_FUNC_GPIO &pcfg_pull_none>;
+    //             };
+
+    //             mipidcphy0_pwr: mipidcphy0-pwr {
+    //                     rockchip,pins =
+    //                             /* camera power en */
+    //                             <3 RK_PC6 RK_FUNC_GPIO &pcfg_pull_none>;
+    //             };
         };
 
         headphone {
@@ -1025,6 +1025,11 @@ &uart6 {
 	pinctrl-0 = <&uart6m3_xfer>;
 };
 
+&uart8 {
+	status = "okay";
+};
+
+
 &ufs {
 	status = "okay";
 	reset-gpios = <&gpio4 RK_PD0 GPIO_ACTIVE_HIGH>;

```


# 3. Building the Buildroot Source Code
```shell
OK3576_linux_source$ ./build.sh
```

> Image location: OK3576_linux_source/rockdev/update.img
>

# 4. Flashing
+ For flashing steps, refer to the flashing chapter of the user manual.

# 5. Verifying the Result
After system startup, run ls /dev/ttyS8 to confirm whether the node has been created.
