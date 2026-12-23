# OK3506 6.1.99 Buildroot Adapting the LT8912 MIPI-to-HDMI Module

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
| 2026/08/11 | V1.0 | Initial release |

## Overview

The OK3506 U-Boot source code includes the LT8912B driver. If you need MIPI-to-HDMI, modify the kernel as follows.

## Requirements
+ There is no HDMI interface on the OK3506 carrier board. To use an HDMI display, use an LT8912 MIPI-to-HDMI converter module. Add the driver and device tree description as follows.

**Note: This function requires User Data R3 or later; R1 and R2 do not include the LT8912B driver in U-Boot.** (Verified on both OK3506-S & OK3506-C Linux6.1.99 User Data R3 packages; the HDMI display lights up normally.)
(Verified on OK3506-S & OK3506-C Linux6.1.99 User Data R3; the HDMI display lights up normally.)

## 1. Source Code Modification
```diff
diff --git a/arch/arm/boot/dts/OK3506-S-common.dtsi b/arch/arm/boot/dts/OK3506-S-common.dtsi
index a1b47cbf8..f261f2042 100644
--- a/arch/arm/boot/dts/OK3506-S-common.dtsi
+++ b/arch/arm/boot/dts/OK3506-S-common.dtsi
@@ -389,6 +389,11 @@ gt9xx_rgb: gt9xx-rgb@14 {
                uniq = "rgb";
                status = "disabled";
        };
+       lt8912b: lt8912b@48 {
+                compatible = "lontium,lt8912b-hdmi";
+                reg = <0x48>;
+                status = "okay";
+        };
 };

 &i2c2 {

```

## 2. Build Procedure
+ After modifying the kernel, run `./build.sh kernel` in the source root directory to build the kernel separately and flash it for verification.
+ For the standalone build method, see the Compilation Manual: [https://forlinx-book.yuque.com/rh74yu/ok3506/be74bbb97697eb7c7822c62184f9f7bd#ICMCQ](https://forlinx-book.yuque.com/rh74yu/ok3506/be74bbb97697eb7c7822c62184f9f7bd#ICMCQ)
+ For the standalone flashing method, see the User Manual: [https://forlinx-book.yuque.com/rh74yu/ok3506/la6xy1gbut9enazd#ePZkV](https://forlinx-book.yuque.com/rh74yu/ok3506/la6xy1gbut9enazd#ePZkV)

## 3. Testing
+ Verify using a MIPI-to-HDMI module; the hardware connection is shown below.
+ ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-to-hdmi/ok3506-6-1-99-buildroot-adapting-the-lt8912-mipi-to-hdmi-module-en/d12_img001.png)

Verified: the display lights up normally.
