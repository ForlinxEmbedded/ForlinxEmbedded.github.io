# OK3588 5.10.66 Android 12 PTP Network Time Synchronization Test

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Overview

Attachments: [ptp4l_for_Android12.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45447432/1754295582214-4e0cb58f-c6e2-4233-9663-f02c751c0d70.zip), [Rockchip_Developer_Guide_GMAC_PTP1588_CN.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2025/pdf/45447432/1754295586043-887c0c74-c84f-4ee6-b851-1fb98035a6c8.pdf)

## 1. Requirement

The customer needs a method for PTP network time synchronization on Android 12.

## 2. Solution

### 2.1 Preparation

1. Connect the `eth0` of two OK3588 boards directly with a network cable and set them to the same network segment.
2. In the device tree, the `gpio2_c4` pin can be multiplexed to the `GMAC0_PPSCLK` function.

```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
index 6dc06d53e..e88625441 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -147,7 +147,7 @@
         enable-active-high;
         regulator-boot-on;
         regulator-always-on;
-		gpios = <&gpio2 RK_PC4 GPIO_ACTIVE_HIGH>;
+		// gpios = <&gpio2 RK_PC4 GPIO_ACTIVE_HIGH>;
         startup-delay-us = <5000>;
         vin-supply = <&vcc5v0_sys>;
     };
@@ -496,11 +496,11 @@
             rockchip,pins = <1 RK_PA4 RK_FUNC_GPIO &pcfg_pull_none>;
         };
     };
-	tf {
-		sdmmc_pwren_gpio: sdmmc-pwren-gpio {
-			rockchip,pins = <2 RK_PC4 RK_FUNC_GPIO &pcfg_pull_none>;
-		};
-	};
+	// tf {
+	// 	sdmmc_pwren_gpio: sdmmc-pwren-gpio {
+	// 		rockchip,pins = <2 RK_PC4 RK_FUNC_GPIO &pcfg_pull_none>;
+	// 	};
+	// };
 
     lcd {
         mipi0_enable_gpio: mipi0-enable-gpio {
@@ -641,7 +641,8 @@
              &gmac0_tx_bus2
              &gmac0_rx_bus2
              &gmac0_rgmii_clk
-		     &gmac0_rgmii_bus>;
+		     &gmac0_rgmii_bus
+			 &gmac0_ppsclk>;
 
     tx_delay = <0x44>;
     /* rx_delay = <0x4f>; */

```

```shell
#After adding it, verify the pin multiplexing
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 
```

### 2.2 Installing the PTP Tool

Push `ptp4l` from the attachment to the file system of both boards via ADB, and push `ptp4l.conf` to the `/data/` directory.

### 2.3 Starting the Test

```shell
#Android
#Device A
ptp4l -i eth0 -m -H -s -f /data/ptp4l.conf
#Device B
ptp4l -i eth0 -m -H -f /data/ptp4l.conf

#Use the log to view the current time-synchronization delay
console:/ #
tp4l -i eth0 -m -H -s -f /data/ptp4l.conf                                     <
ptp4l[1732.602]: selected /dev/ptp0 as PTP clock
ptp4l[1732.603]: port 1: INITIALIZING to LISTENING on INIT_COMPLETE
ptp4l[1732.603]: port 0: INITIALIZING to LISTENING on INIT_COMPLETE
ptp4l[1733.736]: port 1: new foreign master 06381d.fffe.4c5269-1
ptp4l[1737.736]: selected best master clock 06381d.fffe.4c5269
ptp4l[1737.736]: port 1: LISTENING to UNCALIBRATED on RS_SLAVE
ptp4l[1739.736]: master offset -32583395953697677 s0 freq      +0 path delay     17780
ptp4l[1740.736]: master offset -32583395953689842 s1 freq   +7834 path delay     17385
ptp4l[1741.736]: master offset       -380 s2 freq   +7454 path delay     17385
ptp4l[1741.736]: port 1: UNCALIBRATED to SLAVE on MASTER_CLOCK_SELECTED
ptp4l[1742.736]: master offset       -400 s2 freq   +7320 path delay     17385
ptp4l[1743.736]: master offset       -675 s2 freq   +6925 path delay     17780
ptp4l[1744.736]: master offset       -155 s2 freq   +7243 path delay     17780
ptp4l[1745.736]: master offset       -500 s2 freq   +6851 path delay     18345
[ 1750.104980][  T442] healthd: battery l=50 v=3 t=2.6 h=2 st=3 c=-1600 fc=100 chg=au
ptp4l[1746.736]: master offset       -395 s2 freq   +6806 path delay     18820
ptp4l[1747.736]: master offset        360 s2 freq   +7443 path delay     18725
ptp4l[1748.736]: master offset        360 s2 freq   +7551 path delay     18725
ptp4l[1749.736]: master offset        145 s2 freq   +7444 path delay     18820
ptp4l[1750.737]: master offset        100 s2 freq   +7442 path delay     18865
ptp4l[1751.737]: master offset        120 s2 freq   +7492 path delay     18865

```

## 3. PTP on Ubuntu and Linux Systems

Refer to the following link:
[OK3588 5.10.66 Forlinx Desktop 20.04 PTP Network Time Synchronization Test](https://forlinx-book.yuque.com/rh74yu/rkword/ldgnblyenz6cg9u9)
