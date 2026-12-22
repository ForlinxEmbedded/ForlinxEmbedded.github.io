# OK3588 5.10.209 Buildroot PCIe EP Function Configuration and Testing

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/04/2026 | V1.0 | Initial release |

## Overview

💡 Tip 1. The test uses RK-RC connected to RK-EP, i.e., two 3588 boards connected. 2. Test Data: OK3588-C&OK3588-C21_Linux5.10.209_User Data_R2 3. The 3588EP card **does not support the SRNS scheme, i.e., ****<font style="color:#DF2A3F;"> does not support the non-homologous clock scheme </font>** ![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741082098-f5fccbfb-a81a-432c-9a26-773ecb0974bc.png) 4. Information Package: [Rockchip_PCIE_EP_Stardard_Card_20250916.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/45444988/1776742111453-e1b14d9a-659e-48a2-913f-f88f110fee86.zip) 5. U-Boot image: The U-Boot for EP needs to enable a defconfig configuration: [uboot.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/45444988/1776742165719-0637da7e-9b11-4da1-be62-3f130d0d7fdc.zip)

# I. EP Support
In the latest 3588 5.10.209 source code, the PCIe-EP function is already supported by default, and the software only needs to be simply adapted.

## Software Modifications
Device Tree and defconfig File Configuration

```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
index 844dc9f58..42f338dad 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -46,22 +46,19 @@ forlinx-control {
         disp_type = "sync";
     };
 
+	
     reserved-memory {
         #address-cells = <2>;
         #size-cells = <2>;
         ranges;
-		dma_trans: dma-trans@3c000000 {
-			reg = <0x0 0x3c000000 0x0 0x04000000>;
+		bar0_region: bar0-region@3c000000 {
+			reg = <0x0 0x3c000000 0x0 0x00400000>;
         };
-
-		/* Reserve 256MB memory for hdmirx-controller@fdee0000 */
-		cma {
-			compatible = "shared-dma-pool";
-			reusable;
-			reg = <0x0 (256 * 0x100000) 0x0 (256 * 0x100000)>;
-			linux,cma-default;
+		bar2_region: bar2-region@40000000 {
+			reg = <0x0 0x40000000 0x0 0x04000000>;// # Bar size configuration: 0x04000000Bytes
         };
     };
+	
 
     fan: pwm-fan {
         compatible = "pwm-fan";
@@ -950,8 +947,12 @@ &pcie30phy {
 };
 
 &pcie3x4 {
+	compatible = "rockchip,rk3588-pcie-std-ep";
+	memory-region = <&bar0_region>, <&bar2_region>;
+	memory-region-names = "bar0", "bar2";
     reset-gpios = <&gpio4 RK_PB6 GPIO_ACTIVE_HIGH>;
-	memory-region = <&dma_trans>;
+	rockchip,ep-power-independent;
+//	memory-region = <&dma_trans>;
     vpcie3v3-supply = <&vcc3v3_pcie30>;
     status = "okay";
 };
diff --git a/arch/arm64/configs/OK3588-C-linux_defconfig b/arch/arm64/configs/OK3588-C-linux_defconfig
index 018f72a12..787e64ebc 100644
--- a/arch/arm64/configs/OK3588-C-linux_defconfig
+++ b/arch/arm64/configs/OK3588-C-linux_defconfig
@@ -122,6 +122,11 @@ CONFIG_PCIEPORTBUS=y
 CONFIG_PCIEASPM_POWERSAVE=y
 CONFIG_PCIE_ROCKCHIP_HOST=y
 CONFIG_PCIE_DW_ROCKCHIP=y
+CONFIG_PCIE_DW_ROCKCHIP_EP=y
+CONFIG_HUGETLBFS=y
+CONFIG_PCIE_FUNC_RKEP=y
+CONFIG_ARCH_ENABLE_HUGEPAGE_MIGRATION=y
+CONFIG_HUGETLB_PAGE=y
 CONFIG_DEVTMPFS=y
 CONFIG_FW_LOADER_USER_HELPER=y
 CONFIG_DEVTMPFS_MOUNT=y
```

Configure bar space (configure bar space, which can provide larger Hugepage space during testing, and the u-boot image needs to be updated simultaneously)

```diff
diff --git a/drivers/pci/controller/dwc/pcie-dw-ep-rockchip.c b/drivers/pci/controller/dwc/pcie-dw-ep-rockchip.c
index 9b85c355b..eaed7b66f 100644
--- a/drivers/pci/controller/dwc/pcie-dw-ep-rockchip.c
+++ b/drivers/pci/controller/dwc/pcie-dw-ep-rockchip.c
@@ -419,18 +419,18 @@ static void rockchip_pcie_resize_bar_nsticky(struct rockchip_pcie *rockchip)
 
     /* Resize BAR0 4M 32bits, BAR2 64M 64bits-pref, BAR4 1MB 32bits */
     bar = BAR_0;
-	dw_pcie_writel_dbi(pci, resbar_base + 0x4 + bar * 0x8, 0x40);
+	dw_pcie_writel_dbi(pci, resbar_base + 0x4 + bar * 0x8, 0xfffff0);
     dw_pcie_writel_dbi(pci, resbar_base + 0x8 + bar * 0x8, 0x2c0);
     rockchip_pcie_ep_set_bar_flag(rockchip, bar, PCI_BASE_ADDRESS_MEM_TYPE_32);
 
     bar = BAR_2;
-	dw_pcie_writel_dbi(pci, resbar_base + 0x4 + bar * 0x8, 0x400);
+	dw_pcie_writel_dbi(pci, resbar_base + 0x4 + bar * 0x8, 0xfffff0);
     dw_pcie_writel_dbi(pci, resbar_base + 0x8 + bar * 0x8, 0x6c0);
     rockchip_pcie_ep_set_bar_flag(rockchip, bar,
                       PCI_BASE_ADDRESS_MEM_PREFETCH | PCI_BASE_ADDRESS_MEM_TYPE_64);
 
     bar = BAR_4;
-	dw_pcie_writel_dbi(pci, resbar_base + 0x4 + bar * 0x8, 0x10);
+	dw_pcie_writel_dbi(pci, resbar_base + 0x4 + bar * 0x8, 0xfffff0);
     dw_pcie_writel_dbi(pci, resbar_base + 0x8 + bar * 0x8, 0xc0);
     rockchip_pcie_ep_set_bar_flag(rockchip, bar, PCI_BASE_ADDRESS_MEM_TYPE_32);
```

Configure hugepage size (RK's recommended memory allocation method)

```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-linux.dts b/arch/arm64/boot/dts/rockchip/OK3588-C-linux.dts
index 512b97d12..ede92bbab 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-linux.dts
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-linux.dts
@@ -6,7 +6,7 @@ / {
     compatible = "forlinx,ok3588", "rockchip,rk3588";
 
     chosen: chosen {
-		bootargs = "earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 root=PARTUUID=614e0000-0000 rw rootwait";
+		bootargs = "earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 root=PARTUUID=614e0000-0000 rw rootwait default_hugepagesz=32M hugepagesz=32M hugepages=16";
     };
 
     cspmu: cspmu@fd10c000 {
```

## Hardware Modifications
Regarding the use of clocks, 3588**<font style="color:#DF2A3F;"> does not support non-homologous clock schemes </font>**. Therefore, **the EP card uses a homologous reference clock, i.e., the EP uses the 100M reference clock provided by the RC side.**

Therefore, the original clock of the EP card needs to be disconnected to avoid interference between the RC clock and the original clock of the EP card.

![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741223349-709b6edb-3905-4264-83fe-97cfe4d5134a.png)

![Image](https://cdn.nlark.com/yuque/0/2026/jpeg/45444988/1776741275354-ebff8158-7c96-4e0a-b2d3-e11b0afb091a.jpeg?x-oss-process=image/auto-orient,1)

# II. RC Support
## Software Modifications
defconfig file modification

```diff
diff --git a/arch/arm64/configs/OK3588-C-linux_defconfig b/arch/arm64/configs/OK3588-C-linux_defconfig
index 018f72a12..fdda87ada 100644
--- a/arch/arm64/configs/OK3588-C-linux_defconfig
+++ b/arch/arm64/configs/OK3588-C-linux_defconfig
@@ -573,6 +573,7 @@ CONFIG_PHY_ROCKCHIP_SAMSUNG_DCPHY=y
 CONFIG_PHY_ROCKCHIP_SAMSUNG_HDPTX=y
 CONFIG_PHY_ROCKCHIP_SAMSUNG_HDPTX_HDMI=y
 CONFIG_PHY_ROCKCHIP_SNPS_PCIE3=y
+CONFIG_PCIE_FUNC_RKEP=y
 CONFIG_PHY_ROCKCHIP_TYPEC=y
 CONFIG_PHY_ROCKCHIP_USB=y
 CONFIG_PHY_ROCKCHIP_USBDP=y
```

Hugepage Feature Configuration

```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-linux.dts b/arch/arm64/boot/dts/rockchip/OK3588-C-linux.dts
index 512b97d12..ede92bbab 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-linux.dts
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-linux.dts
@@ -6,7 +6,7 @@ / {
        compatible = "forlinx,ok3588", "rockchip,rk3588";
 
        chosen: chosen {
-               bootargs = "earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 root=PARTUUID=614e0000-0000 rw rootwait";
+               bootargs = "earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 root=PARTUUID=614e0000-0000 rw rootwait default_hugepagesz=32M hugepagesz=32M hugepages=16";
        };
 
        cspmu: cspmu@fd10c000 {
diff --git a/arch/arm64/configs/OK3588-C-linux_defconfig b/arch/arm64/configs/OK3588-C-linux_defconfig
index fdda87ada..0975150ee 100644
--- a/arch/arm64/configs/OK3588-C-linux_defconfig
+++ b/arch/arm64/configs/OK3588-C-linux_defconfig
@@ -574,6 +574,7 @@ CONFIG_PHY_ROCKCHIP_SAMSUNG_HDPTX=y
 CONFIG_PHY_ROCKCHIP_SAMSUNG_HDPTX_HDMI=y
 CONFIG_PHY_ROCKCHIP_SNPS_PCIE3=y
 CONFIG_PCIE_FUNC_RKEP=y
+CONFIG_HUGETLBFS=y
 CONFIG_PHY_ROCKCHIP_TYPEC=y
 CONFIG_PHY_ROCKCHIP_USB=y
 CONFIG_PHY_ROCKCHIP_USBDP=y
```

The above are all the configurations that need to be done for the RC and EP boards before testing. Once the above configurations are completed, you can start the functional testing.

---

# III. Testing
## Hardware Connection Method:
**<font style="color:#DF2A3F;">PCIE-EP does not support hot-swapping. You must connect the RC end first before powering on the RC!</font>**

![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741429506-56b508c4-fb94-4877-81b8-1751f6d340c9.png)

![Image](https://cdn.nlark.com/yuque/0/2026/jpeg/45444988/1776741413992-4d4f7ea0-f7f1-4d3c-8892-f6cc4bea24dd.jpeg)

## Normal phenomena at the RC terminal after power-up:
If the hardware and software configurations are correct, you will see the following:

1. dmesg | grep rkep

```diff
[    3.583586] pcie-rkep 0000:01:00.0: success to request msi irq
[    3.583600] pcie-rkep 0000:01:00.0: vid=1d87
[    3.583606] pcie-rkep 0000:01:00.0: did=356a
[    3.583611] pcie-rkep 0000:01:00.0: obj_info magic=524b4550, ver=100
```

2. `ls /dev/pcie-rkep-0000:01:00.0`

```diff
root@ok3588-buildroot:/# ls /dev/pcie-rkep-0000\:01\:00.0
/dev/pcie-rkep-0000:01:00.0
```

3. Check the negotiated rate and the number of physical channels

```diff
root@ok3588-buildroot:/# cat /sys/bus/pci/devices/0000\:01\:00.0/current_link_speed
8.0 GT/s PCIe																		// PCIe 3.0 speed
root@ok3588-buildroot:/# cat /sys/bus/pci/devices/0000\:01\:00.0/current_link_width
4																					// 4 channels
root@ok3588-buildroot:/#
```

![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741814148-a6ffac50-98c7-4b9d-8690-e977944902aa.png)

## Normal phenomena at the EP terminal after power-on:
`ls /dev/pcie_ep`

![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741832804-0640f3d7-d61d-4e32-bd93-124982a5d2d6.png)

Ensure that both boards are functioning normally, and then perform read and write speed tests.

---

## Speed Test Demo
As described in the RK original factory documentation, in the provided resource package (the package needs to be copied to the development environment and unzipped for use)

There is a build.sh script in the `Rockchip_PCIE_EP_Stardard_Card_20250916\build\linux` directory. Since we are using a Linux environment, we only need to execute the script when compiling the test demo. The path of the cross-compilation tool used needs to be modified in the script.

![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741863701-c1a9341f-0714-4221-9800-a9bee12bd7ad.png)

```diff
// After the modifications are complete, it can be compiled directly.
./build.sh
```

![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741882039-0e892562-38a3-4f10-a47c-845300cde133.png)

We're using a speed test demo.

![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741892349-cd9d3b68-5ecb-464d-9bc0-2c15e10eefe5.png)

For specific instructions on how to use the demo, refer to the README.md file located at: Rockchip_PCIE_EP_Stardard_Card_20250218/examples/pcie_speed_test.

![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741904207-1fd73a04-b3ee-4dbd-961d-0c0ef13bd226.png)

### Actual Speed Test
1. Only use EP-DMA. EP-DMA is used by default and does not require any modifications.

RC

![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741922637-27a86db9-54a7-4f4d-bc49-78e2cb9e3076.png)

EP

![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741941535-8376d6a3-f079-4d02-9e48-ea796bac2988.png)

2. Enable RC-DMA. Enabling RC-DMA only requires modifying the test application and does not require modifying the driver source code.

In the speed test application, the source files on the RC side need to be modified.

![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741959262-c8c7fd66-4229-4ad2-8d15-d256e89faa6d.png)

RC

![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741967549-49539c3b-6e1e-4a5f-a365-d7497c28bb9e.png)

EP

![Image](https://cdn.nlark.com/yuque/0/2026/png/45444988/1776741975891-48a261d6-5cd1-4e8b-ba91-7ad0d405c89b.png)
