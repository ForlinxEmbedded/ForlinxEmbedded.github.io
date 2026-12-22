# OK3568 4.19.206 Splitting One PCIe 3.0 x2 Lane into Two PCIe 3.0 x1 Lanes

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/08/2024 | V1.0 | Initial release |

## Overview

This article describes how to split 1 PCIe3.0x2 into 2 PCIe3.0x1 on the OK3568 platform.

# Description of support related to resource allocation
Setuju
	$SDK/docs/Common/PCIe/Rockchip_RK356X_Developer_Guide_PCIe_CN.pdf

File Description The 3568 PCIe Gen3 x2 lane can be split into two PCIe Gen3 x1 lanes for use, as shown in the figure below:

![Image](https://cdn.nlark.com/yuque/0/2024/png/45387297/1722319317056-a2b045f4-2902-4903-801b-e685bd04a34c.png)

# Device Tree Modification:
```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
index 31ffd6024..58dd7368c 100644
--- a/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
@@ -704,13 +704,28 @@
 	status = "okay";
 };
 
+// &pcie3x2 {
+// 	reset-gpios = <&gpio0 RK_PC6 GPIO_ACTIVE_HIGH>;
+// 	//enable-gpios = <&gpio0 RK_PA5 GPIO_ACTIVE_HIGH>;
+// 	vpcie3v3-supply = <&vcc3v3_sys>;
+// 	status = "okay";
+// };
+
+&pcie3x1 {
+	rockchip,bifurcation;
+	reset-gpios = <&gpio3 RK_PA1 GPIO_ACTIVE_HIGH>;
+	vpcie3v3-supply = <&vcc3v3_sys>;
+	status = "okay";
+};
+
 &pcie3x2 {
+	rockchip,bifurcation;
 	reset-gpios = <&gpio0 RK_PC6 GPIO_ACTIVE_HIGH>;
-	enable-gpios = <&gpio0 RK_PA5 GPIO_ACTIVE_HIGH>;
 	vpcie3v3-supply = <&vcc3v3_sys>;
 	status = "okay";
 };
 
+
-- 
2.17.1
```

# Hardware Wiring Reference:
![Image](https://cdn.nlark.com/yuque/0/2024/png/45387297/1722320909546-b584dbdd-bd12-47de-9739-e54325f7c115.png)
![Image](https://cdn.nlark.com/yuque/0/2024/png/45387297/1722320604010-36a8d93b-9879-482c-aa22-f76a23e23f3d.png)

![Image](https://cdn.nlark.com/yuque/0/2024/png/45387297/1722320700887-27e37e73-f183-40a0-9e54-771abaf7b263.png)
