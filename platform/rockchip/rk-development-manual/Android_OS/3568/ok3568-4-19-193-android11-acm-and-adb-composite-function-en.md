# OK3568 4.19.193 Android 11 ACM and ADB Composite Function

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/02/2026 | V1.0 | Initial release |

## Overview

This guide provides a compatible composite solution for ADB and ACM.

## 1. Requirement

The customer wants ADB and ACM to be compatible; that is, after connecting a single Type-C cable to the PC, ADB is available and a virtual serial device is also created, as shown below.

![ADB and ACM working together](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-acm-and-adb-composite-function-en/1757052582364_2a65add5_9c9b_44fd_9920_971114223f19.png)

Both ADB and ACM are purely software features. On the hardware side, this can be achieved as long as the USB controller can switch to the device hardware state.

## 2. Solution

### 2.1 Adding the Gadget Driver to the Kernel (Already Added in the OK3568 Standard Version)

```c
CONFIG_USB_CONFIGFS_ACM
CONFIG_USB_F_ACM
CONFIG_USB_U_SERIAL
```

### 2.2 DTS

```c
	usbdrd30: usbdrd {
		compatible = "rockchip,rk3568-dwc3", "rockchip,rk3399-dwc3";
		clocks = <&cru CLK_USB3OTG0_REF>, <&cru CLK_USB3OTG0_SUSPEND>,
			 <&cru ACLK_USB3OTG0>, <&cru PCLK_PIPE>;
		clock-names = "ref_clk", "suspend_clk",
			      "bus_clk", "pipe_clk";
		#address-cells = <2>;
		#size-cells = <2>;
		ranges;
		status = "disabled";

		usbdrd_dwc3: dwc3@fcc00000 {
			compatible = "snps,dwc3";
			reg = <0x0 0xfcc00000 0x0 0x400000>;
			interrupts = <GIC_SPI 169 IRQ_TYPE_LEVEL_HIGH>;
			dr_mode = "otg";
			phys = <&u2phy0_otg>, <&combphy0_us PHY_TYPE_USB3>;
			phy-names = "usb2-phy", "usb3-phy";
			phy_type = "utmi_wide";
			power-domains = <&power RK3568_PD_PIPE>;
			resets = <&cru SRST_USB3OTG0>;
			reset-names = "usb3-otg";
			snps,dis_enblslpm_quirk;
			snps,dis-u2-freeclk-exists-quirk;
			snps,dis-del-phy-power-chg-quirk;
			snps,dis-tx-ipgap-linecheck-quirk;
			snps,dis_rxdet_inp3_quirk;
			snps,xhci-trb-ent-quirk;
			status = "disabled";
		};
	};
    
    &usbdrd_dwc3 {
        dr_mode = "otg";
        extcon = <&usb2phy0>;
        status = "okay";
};
```

### 3.3 Adding ACM Support to the RC File

Android does not support ACM mode natively, so we modify the gadget to make it compatible.

```diff
diff --git a/device/rockchip/common/init.rk30board.usb.rc b/device/rockchip/common/init.rk30board.usb.rc
index 038c77ae59..ec3107f814 100644
--- a/device/rockchip/common/init.rk30board.usb.rc
+++ b/device/rockchip/common/init.rk30board.usb.rc
@@ -4,6 +4,7 @@ on boot
     mkdir /dev/usb-ffs/adb 0770 shell shell
     mkdir /dev/usb-ffs/mtp 0770 mtp mtp
     mkdir /dev/usb-ffs/ptp 0770 mtp mtp
+    mkdir /dev/usb-ffs/acm 0770 shell shell
     mount configfs none /config
     mkdir /config/usb_gadget/g1 0770 shell shell
     write /config/usb_gadget/g1/idVendor 0x2207
@@ -18,6 +19,7 @@ on boot
     mkdir /config/usb_gadget/g1/functions/ffs.adb
     mkdir /config/usb_gadget/g1/functions/ffs.mtp
     mkdir /config/usb_gadget/g1/functions/ffs.ptp
+    mkdir /config/usb_gadget/g1/functions/acm.gs6
     mkdir /config/usb_gadget/g1/functions/rndis.gs4
     write /config/usb_gadget/g1/functions/rndis.gs4/wceis 1
     mkdir /config/usb_gadget/g1/functions/midi.gs5
@@ -93,6 +95,7 @@ on boot
     mount functionfs adb /dev/usb-ffs/adb uid=2000,gid=2000
     mount functionfs mtp /dev/usb-ffs/mtp rmode=0770,fmode=0660,uid=1024,gid=1024,no_disconnect=1
     mount functionfs ptp /dev/usb-ffs/ptp rmode=0770,fmode=0660,uid=1024,gid=1024,no_disconnect=1
+    mount functionfs acm /dev/usb-ffs/acm uid=2000,gid=2000
     setprop sys.usb.mtp.device_type 3
     setprop sys.usb.configfs 1

diff --git a/system/core/rootdir/init.usb.configfs.rc b/system/core/rootdir/init.usb.configfs.rc
index 3a33c94d36..eb12679c1e 100644
--- a/system/core/rootdir/init.usb.configfs.rc
+++ b/system/core/rootdir/init.usb.configfs.rc
@@ -15,6 +15,13 @@ on property:init.svc.adbd=stopped
     setprop sys.usb.ffs.ready 0

 on property:sys.usb.config=adb && property:sys.usb.configfs=1
+    write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration "adb_acm"
+    symlink /config/usb_gadget/g1/functions/ffs.adb /config/usb_gadget/g1/configs/b.1/f1
+    symlink /config/usb_gadget/g1/functions/acm.gs6 /config/usb_gadget/g1/configs/b.1/f2
+    write /config/usb_gadget/g1/UDC ${sys.usb.controller}
+    setprop sys.usb.state ${sys.usb.config}
+    write /config/usb_gadget/g1/os_desc/use 1
+    write /config/usb_gadget/g1/idProduct 0x0019
     start adbd

 on property:sys.usb.ffs.ready=1 && property:sys.usb.config=adb && property:sys.usb.configfs=1

```

### 3.4 Granting Permissions to the Relevant Nodes

To prevent jump points on some customers' carrier boards, you can grant permissions to several more nodes.

```diff
diff --git a/rockchip/common/ueventd.rockchip.rc b/rockchip/common/ueventd.rockchip.rc
index 45ab36e..e73f0da 100755
--- a/rockchip/common/ueventd.rockchip.rc
+++ b/rockchip/common/ueventd.rockchip.rc
@@ -61,6 +61,15 @@
 /dev/ttyS4                0660   system     system
 /dev/ttyS5                0660   system     system
 /dev/ttyS8                0660   system     system
+/dev/ttyACM0              0666   system     system
+/dev/ttyACM1              0666   system     system
+/dev/ttyACM2              0666   system     system
+/dev/ttyACM3              0666   system     system
+/dev/ttyGS0               0666   system     system
+/dev/ttyGS1               0666   system     system
+/dev/ttyGS2               0666   system     system
+/dev/ttyGS3               0666   system     system
```

### 3.5 AVC Errors

Applications performing `open`/`read`/`write` on the nodes will report AVC errors. However, GMS disables SELinux directly; for GMS, please add security policies yourself, which will not be described here.

```diff
Modify /OK3568-android11-source/device/rockchip/common/BoardConfig.mk
BOARD_SELINUX_ENFORCING ?= false Disable SELinux mode
BOARD_SELINUX_ENFORCING ?= true  Enable SELinux mode
```

After adding, compile and flash.

## 4. Result

After flashing, insert a Type-C cable into the OTG port on the development board. The PC will recognize it as a virtual serial port and also support ADB screen mirroring.

![Result of virtual serial port and ADB](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-acm-and-adb-composite-function-en/1757053087282_a4d26b10_fbd1_4bf8_a19d_c423d5e2f8e9.png)
