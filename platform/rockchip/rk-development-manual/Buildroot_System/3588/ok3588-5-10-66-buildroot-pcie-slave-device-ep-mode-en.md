# OK3588 5.10.66 Buildroot PCIe Slave Device (EP Mode)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 05/01/2025 | V1.0 | Initial release |

## Overview

- This test is based on the RK3588 development board.
- During testing, both the RC (host device) and the EP (slave device) are Linux devices (RK3588 development boards).
- This manual focuses on the EP card configuration method and test procedure. For configuration details, refer to **Rockchip_Developer_Guide_PCIE_EP_Stardard_Card_CN.pdf**.
- Software: Linux 5.10.66, 4 GB + 32 GB.

Kernel version used: OK3588 Linux 5.10.66 version kernel (Android12 Linux ForlinxDesktop20.04 R5 release).

U-Boot version used: OK3588 protection encryption U-Boot (Android12 Linux ForlinxDesktop20.04 R4 release).

[uboot.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2024/zip/45444988/1731633244663-0a307200-0fda-4515-8b77-4be4d917cd3f.zip)

Complete resource package:

[Rockchip_PCIE_EP_Stardard_Card_20250218.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2025/gz/45444988/1760081580925-3e40b06e-598c-4cb2-95b5-9a1b1c690dbb.gz)

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 05/01/2025 | V1.0 | Initial release |
| 04/09/2025 |  | In Software Settings > II. General Kernel Configuration > 2. Hugepage, corrected the modification to `OK3588-C-Linux.dts` from `rootwaitdefault_hugepagesz` to `rootwait default_hugepagesz` |
| 10/10/2025 |  | Added the complete resource package |

## Hardware Connection

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632828602-ccef4631-f67c-4a85-b358-b1eb2e005bac.png)

Hardware connection requires only one PCIe 3x4 male-to-male extension cable (TX-RX crossover cable).

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632828676-475a477b-d2d8-4aeb-9f1e-f07c8d30f5fa.png)

---

## Software Settings

### I. Applying the Patch

Rockchip provides a reference document and source patches to be replaced for setting the PCIe EP mode on OK3588; the document is in the `docs` directory.

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632828793-0477efec-bad0-4740-a780-21fba181c795.png)

**PS**:

1. The patch file is the basic configuration of the EP card. The resource package also contains an update package, which is an update patch based on the base patch, mainly for optimizing the base patch and fixing issues. Apply the base patch first, then replace the files in the update package directory into the corresponding SDK files.
2. Both the patch directory and the source directory contain required modifications, and the two directories serve the same purpose. You can either apply the patch files in the patch directory or replace the specific files in the source directory at the corresponding locations—choose one.

#### 1. Kernel

The kernel patch files are at: `Rockchip_PCIE_EP_Stardard_Card_20231215\patch-kernel5.10\linux_base\patch directory\kernel`.

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632828878-56e4a2f7-d046-4ae1-9efc-0933a0899ff0.png)

According to the patch files, apply them to the kernel.

Then replace the files under `kernel` in the update package.

#### 2. U-Boot

The U-Boot patch files are at: `Rockchip_PCIE_EP_Stardard_Card_20231215\patch-kernel5.10\linux_base\patch directory\u-boot`.

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632828950-478c8542-7cf0-41c6-9fb2-90301dfb66dd.png)

After applying the patch, replace the files under `u-boot` in the update package.

#### 3. RKbin

Modifying the files under `rkbin` using the patch method is somewhat cumbersome; you can directly replace the source files instead:

```text
Rockchip_PCIE_EP_Stardard_Card_20231215\patch-kernel5.10\linux_base\source directory\rkbin
```

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632829033-fe4096ce-35cb-4ae4-ac8e-68ca473da81d.png)

After replacing the files in the folder, replace the files in the update package into the corresponding locations.

Both the EP card and the RC card must be configured as above.

## II. General Kernel Configuration

The following configuration items must be **completed** during actual testing for the EP card functionality to work. It is recommended to modify according to the following configuration first. If in doubt, refer to the official Rockchip document: **Rockchip_Developer_Guide_PCIE_EP_Stardard_Card_CN.pdf**.

### 1. SRNS

In SRNS mode, the Refclock uses each device's own internal clock. With this setting, the RC card and the EP card each use their own 100 MHz clock generator.

#### U-Boot

```diff
diff --git a/arch/arm/mach-rockchip/spl_pcie_ep_boot.c b/arch/arm/mach-rockchip/spl_pcie_ep_boot.c
index 7a24a1d..f1ce41a 100755
--- a/arch/arm/mach-rockchip/spl_pcie_ep_boot.c
+++ b/arch/arm/mach-rockchip/spl_pcie_ep_boot.c
@@ -81,7 +81,7 @@
 #define PCIE_ATU_CPU_ADDR_HIGH         0x18

 /* SRNS: Use Separate refclk(internal clock) instead of from RC */
-// #define PCIE_ENABLE_SRNS_PLL_REFCLK
+ #define PCIE_ENABLE_SRNS_PLL_REFCLK
```

#### Kernel

The kernel has a patch file for SRNS mode: `Rockchip_PCIE_EP_Stardard_Card_20231215\patch-kernel5.10\SRNS`.

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632829127-dd34f848-8d84-496e-8f12-e2b5cbe3ca27.png)

Just apply it directly under the kernel.

### 2. Hugepage

**Hugepage** allocates memory through the Linux HugePageSize mechanism, which Rockchip's official documentation prefers for memory allocation.

Kernel configuration file `defconfig`:

```diff
diff --git a/arch/arm64/configs/OK3588-Linux_defconfig b/arch/arm64/configs/OK3588-Linux_defconfig
index 59b4bf7ca..62a77acf7 100644
--- a/arch/arm64/configs/OK3588-Linux_defconfig
+++ b/arch/arm64/configs/OK3588-Linux_defconfig
@@ -734,6 +734,7 @@ CONFIG_VIRTIO_NET=y
 CONFIG_NLMON=y
 CONFIG_POSIX_MQUEUE=y
 CONFIG_PCIE_DW_ROCKCHIP_EP=y
+CONFIG_HUGETLBFS=y
```

Device tree file:

```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts b/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts
index 8ea120342..651f81533 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts
@@ -5,7 +5,8 @@
        compatible = "forlinx,ok3588", "rockchip,rk3588";

        chosen: chosen {
-               bootargs = "earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 root=PARTUUID=614e0000-0000 rw rootwait";
+	//      bootargs = "earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 root=PARTUUID=614e0000-0000 rw rootwait";
+               bootargs = "earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 clk_gate.always_on=1pm_domains.always_on=1 root=PARTUUID=614e0000-0000 rw rootwait default_hugepagesz=32M hugepagesz=32M hugepages=16 ";
        };

        cspmu: cspmu@fd10c000 {
```

### 3. BAR

The BAR settings follow the Rockchip official documentation.

#### U-Boot

```diff
diff --git a/arch/arm/mach-rockchip/spl_pcie_ep_boot.c b/arch/arm/mach-rockchip/spl_pcie_ep_boot.c
index 7a24a1d..f1ce41a 100755
--- a/arch/arm/mach-rockchip/spl_pcie_ep_boot.c
+++ b/arch/arm/mach-rockchip/spl_pcie_ep_boot.c
@@ -201,14 +201,14 @@ static void pcie_bar_init(void *dbi_base)
        writel(val, dbi_base + 0x7c);

        /* Resize BAR0 to support 4M 32bits */
-       resbar_base = dbi_base + PCI_RESBAR;
-       writel(0x40, resbar_base + 0x4);
+       resbar_base = dbi_base + 0x2e8;
+       writel(0xfffff0, resbar_base + 0x4);
        writel(0x2c0, resbar_base + 0x8);
        /* BAR2: 64M 64bits */
-       writel(0x400, resbar_base + 0x14);
+       writel(0xfffff0, resbar_base + 0x14);
        writel(0x6c0, resbar_base + 0x18);
        /* BAR4: Fixed for EP wired register, 1M 32bits */
-       writel(0x10, resbar_base + 0x24);
+       writel(0xfffff0, resbar_base + 0x24);
        writel(0xc0, resbar_base + 0x28);
        /* Set flags */
        rockchip_pcie_ep_set_bar_flag(dbi_base, 0, PCI_BASE_ADDRESS_MEM_TYPE_32);
```

#### Kernel

```diff
diff --git a/drivers/pci/controller/dwc/pcie-dw-ep-rockchip.c b/drivers/pci/controller/dwc/pcie-dw-ep-rockchip.c
index 1addd6c38..55e7756d4 100755
--- a/drivers/pci/controller/dwc/pcie-dw-ep-rockchip.c
+++ b/drivers/pci/controller/dwc/pcie-dw-ep-rockchip.c
@@ -532,18 +532,18 @@ static void rockchip_pcie_resize_bar(struct rockchip_pcie *rockchip)

        /* Resize BAR0 4M 32bits, BAR2 64M 64bits-pref, BAR4 1MB 32bits */
        bar = BAR_0;
-       dw_pcie_writel_dbi(pci, resbar_base + 0x4 + bar * 0x8, 0x40);
+       dw_pcie_writel_dbi(pci, resbar_base + 0x4 + bar * 0x8, 0xfffff0);
        dw_pcie_writel_dbi(pci, resbar_base + 0x8 + bar * 0x8, 0x2c0);
        rockchip_pcie_ep_set_bar_flag(rockchip, bar, PCI_BASE_ADDRESS_MEM_TYPE_32);

        bar = BAR_2;
-       dw_pcie_writel_dbi(pci, resbar_base + 0x4 + bar * 0x8, 0x400);
+       dw_pcie_writel_dbi(pci, resbar_base + 0x4 + bar * 0x8, 0xfffff0);
        dw_pcie_writel_dbi(pci, resbar_base + 0x8 + bar * 0x8, 0x6c0);
        rockchip_pcie_ep_set_bar_flag(rockchip, bar,
                                     PCI_BASE_ADDRESS_MEM_PREFETCH | PCI_BASE_ADDRESS_MEM_TYPE_64);

        bar = BAR_4;
-       dw_pcie_writel_dbi(pci, resbar_base + 0x4 + bar * 0x8, 0x10);
+       dw_pcie_writel_dbi(pci, resbar_base + 0x4 + bar * 0x8, 0xfffff0);
        dw_pcie_writel_dbi(pci, resbar_base + 0x8 + bar * 0x8, 0xc0);
        rockchip_pcie_ep_set_bar_flag(rockchip, bar, PCI_BASE_ADDRESS_MEM_TYPE_32)
```

Both the EP card and the RC card must be configured as above.

## III. General U-Boot Configuration

U-Boot is configured in `defconfig`.

```diff
diff --git a/configs/OK3588-Linux_defconfig b/configs/OK3588-Linux_defconfig
index cde4d18..e6228b8 100644
--- a/configs/OK3588-Linux_defconfig
+++ b/configs/OK3588-Linux_defconfig
+CONFIG_SPL_PCIE_EP_SUPPORT=y
+CONFIG_SPL_RAM_SUPPORT=y
+CONFIG_SPL_RAM_DEVICE=y
```

Both the EP card and the RC card must be configured as above.

## IV. RC Kernel Configuration

RC-side configuration is simple; just add the configuration in `defconfig`.

```diff
diff --git a/arch/arm64/configs/OK3588-Linux_defconfig b/arch/arm64/configs/OK3588-Linux_defconfig
index 350d18..e6228b 100644
--- a/arch/arm64/configs/OK3588-Linux_defconfig
+++ b/arch/arm64/configs/OK3588-Linux_defconfig
@@ -733,3 +733,4 @@ CONFIG_VIRTIO_NET=y
 CONFIG_NLMON=y
 CONFIG_POSIX_MQUEUE=y
+CONFIG_PCIE_FUNC_RKEP=y
```

## V. EP Kernel Configuration

The EP side requires kernel configuration. Note that if **CONFIG_STRICT_DEVMEM** is configured in the kernel, it must be disabled.

```diff
diff --git a/arch/arm64/configs/OK3588-Linux_defconfig b/arch/arm64/configs/OK3588-Linux_defconfig
index 350d18..59b4bf7 100644
--- a/arch/arm64/configs/OK3588-Linux_defconfig
+++ b/arch/arm64/configs/OK3588-Linux_defconfig
@@ -733,3 +733,4 @@ CONFIG_VIRTIO_NET=y
 CONFIG_NLMON=y
 CONFIG_POSIX_MQUEUE=y
+CONFIG_PCIE_DW_ROCKCHIP_EP=y
```

Device tree configuration:

```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
index 6dc06d5..1848562 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -46,8 +46,15 @@
                #address-cells = <2>;
                #size-cells = <2>;
                ranges;
-               dma_trans: dma-trans@3c000000 {
+	/*      dma_trans: dma-trans@3c000000 {
                        reg = <0x0 0x3c000000 0x0 0x04000000>;
+	};*/
+
+	bar0_region: bar0-region@3c000000 {
+		reg = <0x0 0x3c000000 0x0 0x00400000>;
+	};
+
+	bar2_region: bar2-region@40000000 {
+		reg = <0x0 0x40000000 0x0 0x04000000>;
+	}; // BAR size configuration: 0x04000000 bytes
 };

@@ -954,8 +961,11 @@
 };

 &pcie3x4 {
+       compatible = "rockchip,rk3588-pcie-std-ep";
        reset-gpios = <&gpio4 RK_PB6 GPIO_ACTIVE_HIGH>;
-       memory-region = <&dma_trans>;
+//     memory-region = <&dma_trans>;
+       memory-region = <&bar0_region>, <&bar2_region>;
+       memory-region-names = "bar0", "bar2";
        vpcie3v3-supply = <&vcc3v3_pcie30>;
        status = "okay";
 };
```

## VI. Testing

### 1. Verification

After completing the above configuration, the following should be visible on the development board.

#### RC Side

- PCIe-related nodes can be seen under `dev`. ![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632829211-da7731c7-e6c5-4093-8ec8-f992dffd172e.png)
- The successful registration of the `rkep` driver can be queried. ![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632829294-0f2606c4-92f7-49a9-b32f-3d13fe6c372f.png)

#### EP Side

- PCIe-related nodes can be seen under `dev`. ![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632829368-7b98b78c-3a6a-4bf1-b281-900801160f0b.png)

### 2. Demo Test

The resource package provided by Rockchip contains many test demos. The speed test demo is used here: `Rockchip_PCIE_EP_Stardard_Card_20231215\examples\pcie_speed_test`.

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632829439-6367a603-3ec9-4d20-a142-4b4627cc3b5e.png)

This demo must be compiled under Linux, and the compiled executable copied to the development board for testing.

According to the information in `README.txt` in the `examples` directory, you need to download the resources used by the demo.

> Considering that the dynamic libraries and resources required by the test application are large, a `resource` directory is created specifically to store the test resources.
>
> Download the `resource` directory via Baidu Netdisk to the `examples/` directory.
>
> Link: [https://pan.baidu.com/s/1dyXEXMUfWREZii0kHbkOFw?pwd=u1h7](https://pan.baidu.com/s/1dyXEXMUfWREZii0kHbkOFw?pwd=u1h7)
> Extraction code: u1h7
>
> The directory structure is as follows:
>
> examples/  
> └── resource  
> ├── pcie_camera_test  
> ├── pcie_speed_test  
> └── pcie_video_test

After downloading the resources, copy the entire resource package to any directory in the Linux source tree, and configure the compilation toolchain in the build script according to `README.txt` in the speed test demo.

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632829553-0c167216-5304-4f78-8e07-05493806c7b5.png)

The main modifications are as follows.

```bash
## build_ep.sh file
#/bin/sh!

EP_CROSS_COMPILE=/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/aarch64-linux-		// configure the toolchain

# hugepage/rkdrm
EP_MEM_CONFIG=hugepage

make -f ep.mk CROSS_COMPILE=${EP_CROSS_COMPILE} MEM_CONFIG=${EP_MEM_CONFIG} $1
```

```bash
## build_rc.sh file
#/bin/sh!

#RC_ARCH=x86
#RC_CROSS_COMPILE=

RC_ARCH=aarch64
RC_CROSS_COMPILE=/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/aarch64-linux-		// configure the toolchain

# hugepage/rkep/rkdrm
RC_MEM_CONFIG=hugepage

RC_HOST=${RC_ARCH}-linux

make -f rc.mk CROSS_COMPILE=${RC_CROSS_COMPILE} HOST=${RC_HOST} MEM_CONFIG=${RC_MEM_CONFIG} $1
```

**!!! Modify the toolchain paths above according to the actual paths in your development environment !!!**

In the script directory, run the two `.sh` files respectively to obtain the speed test demo executables for the RC side and the EP side.

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632829639-403e232a-856a-4e29-8ad8-2dc1f3964ebd.png)

Copy them to the respective boards for speed testing.

The `README.txt` in the speed test demo folder describes how to use the executable: `Rockchip_PCIE_EP_Stardard_Card_20231215\examples\pcie_speed_test`.

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632829712-2e465eb0-ef53-4623-83ef-180b99795e6e.png)

#### EP-Side Test Script Run

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632829785-8e93e403-ddf4-4f65-b305-ad04e6756b14.png)

#### RC-Side Test Script Run

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632829856-5956b465-cc86-4e98-b5c4-2463d8d99728.png)

#### EP-Side Actual Speed Test Result

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632829951-2c14c961-21a5-47b9-bcbf-626887bd9bea.png)

#### RC-Side Actual Speed Test Result

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632830024-764e2975-0735-40f2-ae1a-1e54f0a32fb6.png)



## Issues

### 1. Board Fails to Enter the System

The board hangs at startup, with the following terminal behavior:

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632830142-b7fec286-e5d0-4c57-bd7b-97ea4b7a0c63.png)

After waiting a while, the SoM flashes an abnormal blue light.

This is because the configuration in `RK3588MINIALL.ini` was modified during configuration.

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632830231-727754a5-4ea6-406e-ad6e-8150dba7198e.png)

It must be set to all zeros by default.

---

If the EP card still cannot enter the system after trying the above methods, try connecting the RC card.

### 2. Error When Using the Speed Test Demo on the RC Side

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632830327-a33740e6-c212-40cf-8611-f5e245e51193.png)

The above error is summarized as **the program encountered a problem when allocating huge pages**.

You can check the number of hugepages:

`cat /sys/kernel/mm/hugepages/hugepages-2048kB/nr_hugepages`

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632830410-90f570ae-3c4b-42d0-bcd7-e0257f63969d.png)

You can see the number is 0; use `echo` to assign a number:

`echo 1000 > /sys/kernel/mm/hugepages/hugepages-2048kB/nr_hugepages`

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632830491-5cd720e9-24c3-4dd8-ad67-8144236a3ff0.png)

This resolves the above error.

**PS: The EP side also needs to check this configuration.**

The above information can also be found in `/proc/meminfo`:

`cat /proc/meminfo | grep Huge`

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1731632830580-fecbbe32-68d4-434b-9234-2a5418864f33.png)

If it is 0, you need to set the number of huge pages.
