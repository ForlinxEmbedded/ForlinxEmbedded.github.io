# PCIe-to-SATA Adaptation for 3576 Series Platforms

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/12/2026 | V1.0 | Initial release |

DISCLAIMER
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.
All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Adaptation Process
The following are the software modifications, but the compilation method for each system is slightly different. For compilation, please refer to the relevant code compilation section for the corresponding system.

### linux 6.1.118 Linux 6.1.84
```plain
diff --git a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
index 559f7816d5..c309d9bd41 100644
--- a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
+++ b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
@@ -1163,7 +1163,12 @@ &pcie0 {
        reset-gpios = <&gpio2 RK_PB4 GPIO_ACTIVE_HIGH>;
        rockchip,skip-scan-in-resume;
        pinctrl-names = "default";
+       status = "disabled";
+};
+
+&sata0 {
        status = "okay";
+       assigned-clock-rates = <24000000>;
 };
 
 &pdm1 {
diff --git a/kernel-6.1/arch/arm64/configs/OK3576-C-linux_defconfig b/kernel-6.1/arch/arm64/configs/OK3576-C-linux_defconfig
index 99db0f6fac..29b73fd62b 100644
--- a/kernel-6.1/arch/arm64/configs/OK3576-C-linux_defconfig
+++ b/kernel-6.1/arch/arm64/configs/OK3576-C-linux_defconfig
@@ -200,6 +200,8 @@ CONFIG_SCSI_SPI_ATTRS=y
 CONFIG_ATA=y
 CONFIG_SATA_AHCI=y
 CONFIG_SATA_AHCI_PLATFORM=y
+CONFIG_AHCI_DWC=y
+CONFIG_PHY_ROCKCHIP_NANENG_COMBO_PHY=y
 # CONFIG_ATA_SFF is not set
 CONFIG_MD=y
 CONFIG_NETDEVICES=y
```


### Ubuntu24
```plain
diff --git a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
index 585391d91..493b75491 100644
--- a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
@@ -1171,9 +1171,14 @@ &pcie0 {
        reset-gpios = <&gpio2 RK_PB4 GPIO_ACTIVE_HIGH>;
        rockchip,skip-scan-in-resume;
        pinctrl-names = "default";
-       status = "okay";
+       status = "disabled";
 };
 
+&sata0 {
+        status = "okay";
+        assigned-clock-rates = <24000000>;
+ };
+
 &pdm1 {
         status = "disabled";
         pinctrl-names = "default";
diff --git a/arch/arm64/configs/OK3576-C-ubuntu_defconfig b/arch/arm64/configs/OK3576-C-ubuntu_defconfig
index 57c96b8ca..d93bd3519 100644
--- a/arch/arm64/configs/OK3576-C-ubuntu_defconfig
+++ b/arch/arm64/configs/OK3576-C-ubuntu_defconfig
@@ -193,6 +193,8 @@ CONFIG_SCSI_SPI_ATTRS=y
 CONFIG_ATA=y
 CONFIG_SATA_AHCI=y
 CONFIG_SATA_AHCI_PLATFORM=y
+CONFIG_AHCI_DWC=y
+CONFIG_PHY_ROCKCHIP_NANENG_COMBO_PHY=y
 # CONFIG_ATA_SFF is not set
 CONFIG_MD=y
 CONFIG_NETDEVICES=y
```

A full compilation is recommended, otherwise Bluetooth errors will be printed.


### Android14
```plain
diff --git a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
index bf9d20d1f..e07f0dd06 100644
--- a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
@@ -333,6 +333,7 @@ vcc3v3_lcd_n: vcc3v3-lcd0-n {
        vcc3v3_pcie: gpio-regulator {
                compatible = "regulator-fixed";
                regulator-name = "vcc3v3_pcie";
+               regulator-always-on;
                regulator-min-microvolt = <3300000>;
                regulator-max-microvolt = <3300000>;
                enable-active-high;
@@ -1153,9 +1154,14 @@ rgmii_phy1: phy@2 {
 &pcie0 {
        reset-gpios = <&gpio2 RK_PB4 GPIO_ACTIVE_HIGH>;
        vpcie3v3-supply = <&vcc3v3_pcie>;
-       status = "okay";
+       status = "disabled";
 };
 
+&sata0 {
+        status = "okay";
+        assigned-clock-rates = <24000000>;
+ };
+
 &pdm1 {
         status = "disabled";
         pinctrl-names = "default";
diff --git a/kernel/configs/OK3576-C-android.config b/kernel/configs/OK3576-C-android.config
index 2c7198c65..9ec79d137 100644
--- a/kernel/configs/OK3576-C-android.config
+++ b/kernel/configs/OK3576-C-android.config
@@ -26,3 +26,9 @@ CONFIG_CAN=y
 CONFIG_CANFD_RK3576=y
 
 CONFIG_USB_SERIAL_EXAR=y
+
+# SATA (sata0 uses combphy0_ps, pcie0 must stay disabled)
+CONFIG_ATA=y
+CONFIG_SATA_AHCI=y
+CONFIG_AHCI_DWC=y
+CONFIG_PHY_ROCKCHIP_NANENG_COMBO_PHY=y
```

```plain
dmesg | grep "ata"
```

"Link up" indicates success.

Mount manually afterwards

```bash
mkdir -p /mnt/sata
mount -t ext4 -o rw /dev/block/sda1 /mnt/sata
```

### linux 6.1.75
```bash
diff --git a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
index cfb0d4013..ff257da8f 100644
--- a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
@@ -324,6 +324,7 @@ vcc3v3_lcd_n: vcc3v3-lcd0-n {
        vcc3v3_pcie: gpio-regulator {
                compatible = "regulator-fixed";
                regulator-name = "vcc3v3_pcie";
+               regulator-always-on;
                regulator-min-microvolt = <3300000>;
                regulator-max-microvolt = <3300000>;
                enable-active-high;
@@ -1168,7 +1169,14 @@ rgmii_phy1: phy@2 {
 &pcie0 {
        reset-gpios = <&gpio2 RK_PB4 GPIO_ACTIVE_HIGH>;
        vpcie3v3-supply = <&vcc3v3_pcie>;
+       status = "disabled";
+};
+
+&sata0 {
+       compatible = "snps,dwc-ahci";
        status = "okay";
+       assigned-clock-rates = <24000000>;
 };

 &pdm1 {
diff --git a/arch/arm64/configs/OK3576-C-linux_defconfig b/arch/arm64/configs/OK3576-C-linux_defconfig
index ff54d40a4..98495cf39 100644
--- a/arch/arm64/configs/OK3576-C-linux_defconfig
+++ b/arch/arm64/configs/OK3576-C-linux_defconfig
@@ -199,6 +199,8 @@ CONFIG_SCSI_SPI_ATTRS=y
 CONFIG_ATA=y
 CONFIG_SATA_AHCI=y
 CONFIG_SATA_AHCI_PLATFORM=y
+CONFIG_AHCI_DWC=y
+CONFIG_PHY_ROCKCHIP_NANENG_COMBO_PHY=y
 # CONFIG_ATA_SFF is not set
 CONFIG_MD=y
 CONFIG_NETDEVICES=y
```

```plain
dmesg | grep "ata"
```

"Link up" indicates success.

Mount manually afterwards

```bash
mkdir -r /run/media
mount /dev/sda1 /run/media
```
