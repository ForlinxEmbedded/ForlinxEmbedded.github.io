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

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632828602_ccef4631_f67c_4a85_b358_b1eb2e005bac.png)

Hardware connection requires only one PCIe 3x4 male-to-male extension cable (TX-RX crossover cable).

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632828676_475a477b_d2d8_4aeb_9f1e_f07c8d30f5fa.png)

---

## Software Settings

### I. Applying the Patch

Rockchip provides a reference document and source patches to be replaced for setting the PCIe EP mode on OK3588; the document is in the `docs` directory.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632828793_0477efec_bad0_4740_a780_21fba181c795.png)

**PS**:

1. The patch file is the basic configuration of the EP card. The resource package also contains an update package, which is an update patch based on the base patch, mainly for optimizing the base patch and fixing issues. Apply the base patch first, then replace the files in the update package directory into the corresponding SDK files.
2. Both the patch directory and the source directory contain required modifications, and the two directories serve the same purpose. You can either apply the patch files in the patch directory or replace the specific files in the source directory at the corresponding locations—choose one.

#### 1. Kernel

The kernel patch files are at: `Rockchip_PCIE_EP_Stardard_Card_20231215\patch-kernel5.10\linux_base\patch directory\kernel`.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632828878_56e4a2f7_d046_4ae1_9efc_0933a0899ff0.png)

According to the patch files, apply them to the kernel.

Then replace the files under `kernel` in the update package.

#### 2. U-Boot

The U-Boot patch files are at: `Rockchip_PCIE_EP_Stardard_Card_20231215\patch-kernel5.10\linux_base\patch directory\u-boot`.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632828950_478c8542_7cf0_41c6_9fb2_90301dfb66dd.png)

After applying the patch, replace the files under `u-boot` in the update package.

#### 3. RKbin

Modifying the files under `rkbin` using the patch method is somewhat cumbersome; you can directly replace the source files instead:

```text
Rockchip_PCIE_EP_Stardard_Card_20231215\patch-kernel5.10\linux_base\source directory\rkbin
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632829033_fe4096ce_35cb_4ae4_ac8e_68ca473da81d.png)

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

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632829127_dd34f848_8d84_496e_8f12_e2b5cbe3ca27.png)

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

- PCIe-related nodes can be seen under `dev`. ![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632829211_da7731c7_e6c5_4093_8ec8_f992dffd172e.png)
- The successful registration of the `rkep` driver can be queried. ![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632829294_0f2606c4_92f7_49a9_b32f_3d13fe6c372f.png)

#### EP Side

- PCIe-related nodes can be seen under `dev`. ![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632829368_7b98b78c_3a6a_4bf1_b281_900801160f0b.png)

### 2. Demo Test

The resource package provided by Rockchip contains many test demos. The speed test demo is used here: `Rockchip_PCIE_EP_Stardard_Card_20231215\examples\pcie_speed_test`.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632829439_6367a603_3ec9_4d20_a142_4b4627cc3b5e.png)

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

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632829553_0c167216_5304_4f78_8e07_05493806c7b5.png)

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

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632829639_403e232a_856a_4e29_8ad8_2dc1f3964ebd.png)

Copy them to the respective boards for speed testing.

The `README.txt` in the speed test demo folder describes how to use the executable: `Rockchip_PCIE_EP_Stardard_Card_20231215\examples\pcie_speed_test`.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632829712_2e465eb0_ef53_4623_83ef_180b99795e6e.png)

#### EP-Side Test Script Run

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632829785_8e93e403_ddf4_4f65_b305_ad04e6756b14.png)

#### RC-Side Test Script Run

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632829856_5956b465_cc86_4e98_b5c4_2463d8d99728.png)

#### EP-Side Actual Speed Test Result

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632829951_2c14c961_21a5_47b9_bcbf_626887bd9bea.png)

#### RC-Side Actual Speed Test Result

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632830024_764e2975_0735_40f2_ae1a_1e54f0a32fb6.png)



## Issues

### 1. Board Fails to Enter the System

The board hangs at startup, with the following terminal behavior:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632830142_b7fec286_e5d0_4c57_bd7b_97ea4b7a0c63.png)

After waiting a while, the SoM flashes an abnormal blue light.

This is because the configuration in `RK3588MINIALL.ini` was modified during configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632830231_727754a5_4ea6_406e_ad6e_8150dba7198e.png)

It must be set to all zeros by default.

---

If the EP card still cannot enter the system after trying the above methods, try connecting the RC card.

### 2. Error When Using the Speed Test Demo on the RC Side

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632830327_a33740e6_c212_40cf_8611_f5e245e51193.png)

The above error is summarized as **the program encountered a problem when allocating huge pages**.

You can check the number of hugepages:

`cat /sys/kernel/mm/hugepages/hugepages-2048kB/nr_hugepages`

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632830410_90f570ae_3c4b_42d0_bcd7_e0257f63969d.png)

You can see the number is 0; use `echo` to assign a number:

`echo 1000 > /sys/kernel/mm/hugepages/hugepages-2048kB/nr_hugepages`

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632830491_5cd720e9_24c3_4dd8_ad67_8144236a3ff0.png)

This resolves the above error.

**PS: The EP side also needs to check this configuration.**

The above information can also be found in `/proc/meminfo`:

`cat /proc/meminfo | grep Huge`

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-pcie-slave-device-ep-mode-en/1731632830580_fecbbe32_68d4_434b_9234_2a5418864f33.png)

If it is 0, you need to set the number of huge pages.
