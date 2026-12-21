# OK3562 5.10.198 Buildroot Configuring a USB Virtual Network Adapter (RNDIS)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/10/2025 | V1.0 | Initial release |

## Background

A customer wanted to add USB virtual network adapter support on OK3562. The only available reference was the adaptation on the OK3568 4.19.206 kernel; OK3562 uses a 5.10 kernel with slightly different USB behavior, so this document reorganizes the procedure for reference. Function adaptation is based on the OK3562 Buildroot R2 image.

## Adaptation Method

### 1. DIP Switch Settings on OK3562

- S2: set to OFF to configure device mode.
- S3: set to OFF to configure USB.

In actual testing the S3 setting does not affect the result; both OFF and ON work. This is presumably related to the U-Boot combophy function selection.

### 2. U-Boot Configuration

This configuration can be checked in the U-Boot screen selection menu when the board boots. For details, see the boot-up chapter of the user manual:

[https://forlinx-book.yuque.com/rh74yu/ok3562/st3xon3bapzig8x0#Uhcrz](https://forlinx-book.yuque.com/rh74yu/ok3562/st3xon3bapzig8x0#Uhcrz)

![U-Boot screen selection menu](https://cdn.nlark.com/yuque/0/2025/png/45444988/1761364110209-5478dbca-7654-47da-a729-2f799d00a089.png)

### 3. Kernel Modifications

#### 3.1 Device Tree

Configure dwc3 in OTG mode:

```text
diff --git a/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi
index 0fa2a014d..69e872390 100644
--- a/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi
@@ -972,7 +972,10 @@
 
 &usbdrd_dwc3 {
        status = "okay";
-       dr_mode = "host";
+       dr_mode = "otg";
+       maximum-speed = "high-speed";
+       phys = <&u2phy_otg>;
+       phy-names = "usb2-phy";
        extcon = <&u2phy>;
        snps,dis_u2_susphy_quirk;
        snps,usb2-lpm-disable;
```

#### 3.2 menuconfig

```text
./build.sh kconfig
```

Search for `rndis`:

![Searching for rndis in menuconfig](https://cdn.nlark.com/yuque/0/2025/png/45444988/1761364132738-d7fd948a-0a3d-4e8b-bb1f-d648fe18ee3c.png)

Select option 1 and enable the following configurations:

![RNDIS configuration option 1](https://cdn.nlark.com/yuque/0/2025/png/45444988/1761364143191-e78eb916-c736-42b9-9114-0b2d053f0eda.png)

Go back, select option 2, and enable the following configurations:

![RNDIS configuration option 2](https://cdn.nlark.com/yuque/0/2025/png/45444988/1761364149163-510258ae-df69-44dd-b9a4-4fe25639efe7.png)

### 4. Build, Flash, and Verify

![USB virtual network adapter verification](https://cdn.nlark.com/yuque/0/2025/png/45444988/1761364176957-4ddbaa71-d735-463e-a8fc-71cc6bfcfd7e.png)
