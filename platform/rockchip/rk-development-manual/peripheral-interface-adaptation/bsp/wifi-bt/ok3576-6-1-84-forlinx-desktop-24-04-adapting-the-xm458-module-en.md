# OK3576 6.1.84 Forlinx Desktop 24.04 Adapting the XM458 Module

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/01/2026 | V1.0 | Initial release |

## Overview

This article provides a method for adapting the XM458 WiFi module on a custom OK3576 baseboard; this solution is based on Forlinx Desktop24.04 R2 materials.

# Modifying the Source Code Interface Configuration
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/wifi-bt/ok3576-6-1-84-forlinx-desktop-24-04-adapting-the-xm458-module-en/1767921334141_b05c9d6f_e911_4f7b_9e57_b3537ce03df4.png)

Modify the device tree according to the schematic above.

```bash
diff --git a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
index f5b605da7..8605c0b68 100644
--- a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
@@ -321,7 +321,28 @@ vcc3v3_lcd_n: vcc3v3-lcd0-n {
                 vin-supply = <&vcc_3v3_s0>;
         };
 
-
+		 bt_wake: bt-wake {
+                compatible = "regulator-fixed";
+                regulator-name = "bt_wake";
+                regulator-min-microvolt = <1800000>;
+                regulator-max-microvolt = <1800000>;
+                enable-active-high;
+                regulator-boot-on;
+                regulator-always-on;
+                gpios = <&gpio4 RK_PB0 GPIO_ACTIVE_HIGH>;
+                vin-supply = <&vcc_sys>;
+        };
+		wlan_wake: wlan_wake {
+                compatible = "regulator-fixed";
+                regulator-name = "wlan_wake";
+                regulator-min-microvolt = <1800000>;
+                regulator-max-microvolt = <1800000>;
+                enable-active-high;
+                regulator-boot-on;
+                regulator-always-on;
+                gpios = <&gpio3 RK_PD6 GPIO_ACTIVE_HIGH>;
+                vin-supply = <&vcc_sys>;
+        };
 	vcc5v0_host: vcc5v0-host {
                 compatible = "regulator-fixed";
                 regulator-name = "vcc5v0_host";
@@ -357,7 +378,7 @@ vcc_mipicsi0: vcc-mipicsi0-regulator {
         vcc_mipicsi1: vcc-mipicsi1-regulator {
                 compatible = "regulator-fixed";
                 pinctrl-names = "default";
-                pinctrl-0 = <&mipicsi1_pwr>;
+              //  pinctrl-0 = <&mipicsi1_pwr>;
                 regulator-name = "vcc_mipicsi1";
                 enable-active-high;
         };
@@ -365,20 +386,20 @@ vcc_mipicsi1: vcc-mipicsi1-regulator {
 	vcc_mipidcphy0: vcc-mipidcphy0-regulator {
                 compatible = "regulator-fixed";
                 pinctrl-names = "default";
-                pinctrl-0 = <&mipidcphy0_pwr>;
+              //  pinctrl-0 = <&mipidcphy0_pwr>;
                 regulator-name = "vcc_mipidcphy0";
                 enable-active-high;
         };
 
 	wireless_bluetooth: wireless-bluetooth {
 		compatible = "bluetooth-platdata";
-		uart_rts_gpios = <&gpio1 RK_PC2 GPIO_ACTIVE_LOW>;
-		pinctrl-names = "default", "rts_gpio";
-		pinctrl-0 = <&uart4m1_rtsn>;
-		pinctrl-1 = <&uart4_gpios>;
-		BT,reset_gpio    = <&gpio1 RK_PC7 GPIO_ACTIVE_HIGH>;
-		BT,wake_gpio     = <&gpio1 RK_PD4 GPIO_ACTIVE_HIGH>;
-		BT,wake_host_irq = <&gpio0 RK_PB1 GPIO_ACTIVE_HIGH>;
+		// uart_rts_gpios = <&gpio1 RK_PC2 GPIO_ACTIVE_LOW>;
+		// pinctrl-names = "default", "rts_gpio";
+		// pinctrl-0 = <&uart4m1_rtsn>;
+		// pinctrl-1 = <&uart4_gpios>;
+		// BT,reset_gpio    = <&gpio1 RK_PC7 GPIO_ACTIVE_HIGH>;
+		// BT,wake_gpio     = <&gpio1 RK_PD4 GPIO_ACTIVE_HIGH>;
+		// BT,wake_host_irq = <&gpio0 RK_PB1 GPIO_ACTIVE_HIGH>;
 		status = "okay";
 	};
 
@@ -389,7 +410,7 @@ wireless_wlan: wireless-wlan {
 		pinctrl-0 = <&wifi_host_wake_irq>;
 		WIFI,host_wake_irq = <&gpio0 RK_PB0 GPIO_ACTIVE_HIGH>;
 		WIFI,poweren_gpio = <&gpio1 RK_PC6 GPIO_ACTIVE_HIGH>;
-		status = "okay";
+		status = "disabled";
 	};
 
 	sdio_pwrseq: sdio-pwrseq {
@@ -415,19 +436,7 @@ wifi_ext_clk: wifi_ext_clk {
 		#clock-cells = <0>;
 	};
 
-	5g-pwr {
-		compatible = "regulator-fixed";
-		regulator-name = "5g-pwr";
-		regulator-min-microvolt = <3300000>;
-		regulator-max-microvolt = <3300000>;
-		gpio = <&gpio2 RK_PB3 GPIO_ACTIVE_HIGH>;
-		enable-active-high;
-		regulator-boot-on;
-		regulator-always-on;
-		pinctrl-names = "default";
-		pinctrl-0 = <&net_5g_pwr_gpio>;
-		status = "okay";
-	};
+	
 };
 
 &can0 {
@@ -805,30 +814,8 @@ wifi_poweren_gpio: wifi-poweren-gpio {
 		};
 	};
 
-	5g {
-		net_5g_rst_gpio: net_5g_rst_gpio {
-			rockchip,pins = <3 RK_PD6 RK_FUNC_GPIO &pcfg_pull_none>;
-		};
+	
 
-		net_5g_pwr_gpio: net_5g_pwr_gpio {
-			rockchip,pins = <2 RK_PB3 RK_FUNC_GPIO &pcfg_pull_none>;
-		};
-	};
-
-	cam {
-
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
-        };
 
         headphone {
                 hp_det: hp-det {
@@ -1000,7 +987,7 @@ &u2phy1_otg {
 };
 
 &uart4 {
-	status = "okay";
+	status = "disabled";
 	pinctrl-names = "default";
 	pinctrl-0 = <&uart4m1_xfer &uart4m1_ctsn>;
 };
@@ -1163,6 +1150,7 @@ rgmii_phy1: phy@2 {
         };
 };
 
+
 &pcie0 {
 	reset-gpios = <&gpio0 RK_PC2 GPIO_ACTIVE_HIGH>;
 	rockchip,skip-scan-in-resume;
diff --git a/arch/arm64/configs/OK3576-C-linux_defconfig b/arch/arm64/configs/OK3576-C-linux_defconfig
index 8a8e5a08f..0a62b7002 100644
--- a/arch/arm64/configs/OK3576-C-linux_defconfig
+++ b/arch/arm64/configs/OK3576-C-linux_defconfig
@@ -250,7 +250,7 @@ CONFIG_USB_USBNET=y
 CONFIG_USB_NET_QMI_WWAN=y
 CONFIG_WL_ROCKCHIP=y
 CONFIG_WIFI_BUILD_MODULE=y
-CONFIG_MVL88W8987=m
+#CONFIG_MVL88W8987=m
 CONFIG_INPUT_FF_MEMLESS=y
 CONFIG_INPUT_EVDEV=y
 CONFIG_KEYBOARD_ADC=y
@@ -703,3 +703,4 @@ CONFIG_RCU_CPU_STALL_TIMEOUT=60
 CONFIG_FUNCTION_TRACER=y
 CONFIG_BLK_DEV_IO_TRACE=y
 CONFIG_LKDTM=y
+CONFIG_WLAN_VENDOR_NXP=y
diff --git a/arch/arm64/configs/OK3576-C-ubuntu_defconfig b/arch/arm64/configs/OK3576-C-ubuntu_defconfig
index ed50c9a74..0c753dffc 100644
--- a/arch/arm64/configs/OK3576-C-ubuntu_defconfig
+++ b/arch/arm64/configs/OK3576-C-ubuntu_defconfig
@@ -704,3 +704,7 @@ CONFIG_FUNCTION_TRACER=y
 CONFIG_BLK_DEV_IO_TRACE=y
 CONFIG_LKDTM=y
 CONFIG_WLAN_VENDOR_NXP=y
+CONFIG_BT_BREDR=y
+CONFIG_BT_BNEP=y
+CONFIG_BT_LE=y
+CONFIG_BT_HCIUART_H4=y
diff --git a/drivers/net/wireless/nxp/.gitignore b/drivers/net/wireless/nxp/.gitignore
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/LICENSE b/drivers/net/wireless/nxp/LICENSE
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/Makefile b/drivers/net/wireless/nxp/Makefile
old mode 100644
new mode 100755
index 99f4a6056..17a932ccd
--- a/drivers/net/wireless/nxp/Makefile
+++ b/drivers/net/wireless/nxp/Makefile
@@ -35,28 +35,28 @@ CONFIG_SD8897=n
 CONFIG_USB8897=n
 CONFIG_PCIE8897=n
 CONFIG_SD8977=n
-CONFIG_SD8978=y
+CONFIG_SD8978=n
 CONFIG_USB8978=n
-CONFIG_SD8997=y
+CONFIG_SD8997=n
 CONFIG_USB8997=n
-CONFIG_PCIE8997=y
-CONFIG_SD8987=y
+CONFIG_PCIE8997=n
+CONFIG_SD8987=n
 CONFIG_SD9097=n
-CONFIG_SD9177=y
+CONFIG_SD9177=n
 CONFIG_SD8801=n
 CONFIG_USB8801=n
 CONFIG_USB9097=n
 CONFIG_PCIE9097=n
-CONFIG_SD9098=y
+CONFIG_SD9098=n
 CONFIG_USB9098=n
 CONFIG_PCIE9098=y
-CONFIG_SDIW610=y
-CONFIG_USBIW610=y
+CONFIG_SDIW610=n
+CONFIG_USBIW610=n
 CONFIG_SDIW624=n
 CONFIG_SDAW693=n
 CONFIG_PCIEIW624=n
 CONFIG_USBIW624=n
-CONFIG_PCIEAW693=y
+CONFIG_PCIEAW693=n
 
 
 # Debug Option
@@ -73,11 +73,11 @@ CONFIG_STA_SUPPORT=y
 CONFIG_UAP_SUPPORT=y
 
 # Enable WIFIDIRECT support
-CONFIG_WIFI_DIRECT_SUPPORT=y
+CONFIG_WIFI_DIRECT_SUPPORT=n
 
 
 # Re-association in driver
-CONFIG_REASSOCIATION=y
+CONFIG_REASSOCIATION=n
 
 
 # Manufacturing firmware support
diff --git a/drivers/net/wireless/nxp/README b/drivers/net/wireless/nxp/README
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/SBOM.spdx.json b/drivers/net/wireless/nxp/SBOM.spdx.json
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/SCR.txt b/drivers/net/wireless/nxp/SCR.txt
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan.h b/drivers/net/wireless/nxp/mlan/mlan.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_11ac.c b/drivers/net/wireless/nxp/mlan/mlan_11ac.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_11ac.h b/drivers/net/wireless/nxp/mlan/mlan_11ac.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_11ax.c b/drivers/net/wireless/nxp/mlan/mlan_11ax.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_11ax.h b/drivers/net/wireless/nxp/mlan/mlan_11ax.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_11d.c b/drivers/net/wireless/nxp/mlan/mlan_11d.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_11h.c b/drivers/net/wireless/nxp/mlan/mlan_11h.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_11h.h b/drivers/net/wireless/nxp/mlan/mlan_11h.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_11n.c b/drivers/net/wireless/nxp/mlan/mlan_11n.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_11n.h b/drivers/net/wireless/nxp/mlan/mlan_11n.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_11n_aggr.c b/drivers/net/wireless/nxp/mlan/mlan_11n_aggr.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_11n_aggr.h b/drivers/net/wireless/nxp/mlan/mlan_11n_aggr.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_11n_rxreorder.c b/drivers/net/wireless/nxp/mlan/mlan_11n_rxreorder.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_11n_rxreorder.h b/drivers/net/wireless/nxp/mlan/mlan_11n_rxreorder.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_cfp.c b/drivers/net/wireless/nxp/mlan/mlan_cfp.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_cmdevt.c b/drivers/net/wireless/nxp/mlan/mlan_cmdevt.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_decl.h b/drivers/net/wireless/nxp/mlan/mlan_decl.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_event_ids.h b/drivers/net/wireless/nxp/mlan/mlan_event_ids.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_fw.h b/drivers/net/wireless/nxp/mlan/mlan_fw.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_hostcmd_ids.h b/drivers/net/wireless/nxp/mlan/mlan_hostcmd_ids.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_ieee.h b/drivers/net/wireless/nxp/mlan/mlan_ieee.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_init.c b/drivers/net/wireless/nxp/mlan/mlan_init.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_init.h b/drivers/net/wireless/nxp/mlan/mlan_init.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_ioctl.h b/drivers/net/wireless/nxp/mlan/mlan_ioctl.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_join.c b/drivers/net/wireless/nxp/mlan/mlan_join.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_join.h b/drivers/net/wireless/nxp/mlan/mlan_join.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_main.h b/drivers/net/wireless/nxp/mlan/mlan_main.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_meas.c b/drivers/net/wireless/nxp/mlan/mlan_meas.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_meas.h b/drivers/net/wireless/nxp/mlan/mlan_meas.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_misc.c b/drivers/net/wireless/nxp/mlan/mlan_misc.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_module.c b/drivers/net/wireless/nxp/mlan/mlan_module.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_pcie.c b/drivers/net/wireless/nxp/mlan/mlan_pcie.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_pcie.h b/drivers/net/wireless/nxp/mlan/mlan_pcie.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_scan.c b/drivers/net/wireless/nxp/mlan/mlan_scan.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_sdio.c b/drivers/net/wireless/nxp/mlan/mlan_sdio.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_sdio.h b/drivers/net/wireless/nxp/mlan/mlan_sdio.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_shim.c b/drivers/net/wireless/nxp/mlan/mlan_shim.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_sta_cmd.c b/drivers/net/wireless/nxp/mlan/mlan_sta_cmd.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_sta_cmdresp.c b/drivers/net/wireless/nxp/mlan/mlan_sta_cmdresp.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_sta_event.c b/drivers/net/wireless/nxp/mlan/mlan_sta_event.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_sta_ioctl.c b/drivers/net/wireless/nxp/mlan/mlan_sta_ioctl.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_sta_rx.c b/drivers/net/wireless/nxp/mlan/mlan_sta_rx.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_sta_tx.c b/drivers/net/wireless/nxp/mlan/mlan_sta_tx.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_tlv_ids.h b/drivers/net/wireless/nxp/mlan/mlan_tlv_ids.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_txrx.c b/drivers/net/wireless/nxp/mlan/mlan_txrx.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_uap.h b/drivers/net/wireless/nxp/mlan/mlan_uap.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_uap_cmdevent.c b/drivers/net/wireless/nxp/mlan/mlan_uap_cmdevent.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_uap_ioctl.c b/drivers/net/wireless/nxp/mlan/mlan_uap_ioctl.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_uap_txrx.c b/drivers/net/wireless/nxp/mlan/mlan_uap_txrx.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_usb.c b/drivers/net/wireless/nxp/mlan/mlan_usb.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_util.h b/drivers/net/wireless/nxp/mlan/mlan_util.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_wmm.c b/drivers/net/wireless/nxp/mlan/mlan_wmm.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlan/mlan_wmm.h b/drivers/net/wireless/nxp/mlan/mlan_wmm.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/ioctl_error_codes.h b/drivers/net/wireless/nxp/mlinux/ioctl_error_codes.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/mlan.h b/drivers/net/wireless/nxp/mlinux/mlan.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/mlan_decl.h b/drivers/net/wireless/nxp/mlinux/mlan_decl.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/mlan_ieee.h b/drivers/net/wireless/nxp/mlinux/mlan_ieee.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/mlan_ioctl.h b/drivers/net/wireless/nxp/mlinux/mlan_ioctl.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_cfg80211.c b/drivers/net/wireless/nxp/mlinux/moal_cfg80211.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_cfg80211.h b/drivers/net/wireless/nxp/mlinux/moal_cfg80211.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_cfg80211_util.c b/drivers/net/wireless/nxp/mlinux/moal_cfg80211_util.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_cfg80211_util.h b/drivers/net/wireless/nxp/mlinux/moal_cfg80211_util.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_debug.c b/drivers/net/wireless/nxp/mlinux/moal_debug.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_eth_ioctl.c b/drivers/net/wireless/nxp/mlinux/moal_eth_ioctl.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_eth_ioctl.h b/drivers/net/wireless/nxp/mlinux/moal_eth_ioctl.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_init.c b/drivers/net/wireless/nxp/mlinux/moal_init.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_ioctl.c b/drivers/net/wireless/nxp/mlinux/moal_ioctl.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_main.c b/drivers/net/wireless/nxp/mlinux/moal_main.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_main.h b/drivers/net/wireless/nxp/mlinux/moal_main.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_pcie.c b/drivers/net/wireless/nxp/mlinux/moal_pcie.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_pcie.h b/drivers/net/wireless/nxp/mlinux/moal_pcie.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_priv.c b/drivers/net/wireless/nxp/mlinux/moal_priv.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_priv.h b/drivers/net/wireless/nxp/mlinux/moal_priv.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_proc.c b/drivers/net/wireless/nxp/mlinux/moal_proc.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_sdio.h b/drivers/net/wireless/nxp/mlinux/moal_sdio.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_sdio_mmc.c b/drivers/net/wireless/nxp/mlinux/moal_sdio_mmc.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_shim.c b/drivers/net/wireless/nxp/mlinux/moal_shim.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_shim.h b/drivers/net/wireless/nxp/mlinux/moal_shim.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_sta_cfg80211.c b/drivers/net/wireless/nxp/mlinux/moal_sta_cfg80211.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_sta_cfg80211.h b/drivers/net/wireless/nxp/mlinux/moal_sta_cfg80211.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_uap.c b/drivers/net/wireless/nxp/mlinux/moal_uap.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_uap.h b/drivers/net/wireless/nxp/mlinux/moal_uap.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_uap_cfg80211.c b/drivers/net/wireless/nxp/mlinux/moal_uap_cfg80211.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_uap_cfg80211.h b/drivers/net/wireless/nxp/mlinux/moal_uap_cfg80211.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_uap_priv.c b/drivers/net/wireless/nxp/mlinux/moal_uap_priv.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_uap_priv.h b/drivers/net/wireless/nxp/mlinux/moal_uap_priv.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_uap_wext.c b/drivers/net/wireless/nxp/mlinux/moal_uap_wext.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_usb.c b/drivers/net/wireless/nxp/mlinux/moal_usb.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_usb.h b/drivers/net/wireless/nxp/mlinux/moal_usb.h
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_wext.c b/drivers/net/wireless/nxp/mlinux/moal_wext.c
old mode 100644
new mode 100755
diff --git a/drivers/net/wireless/nxp/mlinux/moal_wext.h b/drivers/net/wireless/nxp/mlinux/moal_wext.h
old mode 100644
new mode 100755

```

# Modifying the Build Script
Add `cp kernel/drivers/net/wireless/nxp/*.ko kernel/drivers/net/wireless/rockchip_wlan/mvl88w8987/` to device/rockchip/common/scripts/mk-kernel.sh.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/wifi-bt/ok3576-6-1-84-forlinx-desktop-24-04-adapting-the-xm458-module-en/1767834014039_a4a1915e_ce10_4694_ba80_9d77f1f49709.png)

# Modifying the File System
## Mounting the File System
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/wifi-bt/ok3576-6-1-84-forlinx-desktop-24-04-adapting-the-xm458-module-en/1767839019781_1116b042_ce49_4fe9_a3b3_76dd390f888f.png)

## Copying the WiFi Firmware to the Relevant File System Path
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/wifi-bt/ok3576-6-1-84-forlinx-desktop-24-04-adapting-the-xm458-module-en/1767839030612_761348ac_a5af_4807_905d_2c02d52d2cb9.png)

## Configuring the Auto-Start Service
```bash
sudo vi lib/systemd/system/hciattach.service
```

Modify as follows: add flow control and adjust according to the actual serial port number.

```bash
[Unit]
.........
#ExecStartPre=/usr/bin/sleep 20
#ExecStart=/usr/bin/hciattach /dev/ttyS4 any 115200 flow
ExecStartPre=/bin/sh -c "sleep 20 && lspci | grep -q '88W9098'"
ExecStart=/bin/sh -c "stty -F /dev/ttyS8 crtscts && exec /usr/bin/hciattach /dev/ttyS8 any 3000000"
RemainAfterExit=yes
TimeoutStartSec=30

[Install]
WantedBy=multi-user.target
```

Add a soft-reboot unload service and configure it to start automatically at boot.

```bash
sudo vi etc/systemd/system/wifi-clean-reboot.service
```

```bash
[Unit]
Description=Unload WiFi drivers before reboot to fix IRQ storm
After=network.target

[Service]
Type=oneshot
RemainAfterExit=yes

ExecStart=/bin/true

# Executing Cleanup Logic on Shutdown/Reboot
ExecStop=/bin/bash -c "rfkill block wifi; \
killall -9 wpa_supplicant NetworkManager hostapd 2>/dev/null; \
rmmod moal; rmmod mlan"

[Install]
WantedBy]=multi-user.target
```

```bash
cd etc/systemd/system/multi-user.target.wants
sudo ln -sf ../wifi-clean-reboot.service wifi-clean-reboot.service
```

Add a script to automatically install the module at boot.

```bash
sudo vi etc/rcS.d/S11-wifibt.sh
```

```bash
#!/bin/bash
rfkill unblock all
insmod /data/mlan.ko
#insmod /data/moal.ko cal_data_cfg=none fw_name=sdiouart8987_combo_v0.bin sta_name=wlan cfg80211_wext=12
insmod /data/moal.ko cal_data_cfg=none fw_name=nxp/pcieuart9098_combo_v1.bin sta_name=wlan cfg80211_wext=12
```

Then unmount and perform a full build and flash.

# Result Verification
```bash
nmcli device wifi connect "forlinx-wlan" password "fl03123102650" ifname wlp1s0f1
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/wifi-bt/ok3576-6-1-84-forlinx-desktop-24-04-adapting-the-xm458-module-en/1767922917000_82334c09_5b82_41d1_a6e7_d1c633cd591d.png)

For AP mode verification, refer to the online manual: [04_OK3576 Command-Line Tool Application and Test](https://forlinx-book.yuque.com/rh74yu/ok3576/3d40db0eadb173c14c3ec0f55e11828b#fv5Hl)
