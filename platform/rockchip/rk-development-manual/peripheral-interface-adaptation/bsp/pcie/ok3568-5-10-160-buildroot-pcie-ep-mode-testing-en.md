# OK3568 5.10.160 Buildroot PCIe EP Mode Testing

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 10/12/2025 | V1.0 | Initial release |

## Overview

This article mainly describes the method for testing the PCIe EP function on the OK3568 development board; **<font style="color:#DF2A3F;"> Note: </font>**<font style="color:#DF2A3F;"> Currently being tested in "OK3568-C&OK3568J-C&OK3568J-C21_Linux5.10.160_User Information_R4" </font>

Relevant documents
RK's Information Package on the PCIe EP Standard Card

[Rockchip_PCIE_EP_Stardard_Card_20250916_v3.2.0.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2025/gz/45471242/1765510510015-2e76bb18-66dd-41a5-bb25-8ea0288ce16f.gz)

Test image boot.img for RC and EP

[boot.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2025/rar/45471242/1765528610603-e3d893a7-a862-4ab5-9b19-8ee090f48308.rar)

Compiled examples application

[install.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2025/rar/45471242/1765528609951-7d33f247-2a25-481e-9b9e-957a7cdabbb9.rar)

Hardware Connections
Prepare two OK3568 development boards, labeled as RC (master device) and EP (slave device), respectively;

<font style="background-color:#E4495B;"> Special Note: </font> The RC terminal is connected to a 12V power supply; <font style="color:#E4495B;"> The EP terminal is not connected to a 12V power supply (RC is directly powered, no separate power line is required) </font>;

Connect the PCIe 3x2 interfaces of the RC and EP ends via the PCIe <font style="color:#2F4BDA;"> crossover </font> extension cable;

EP end Modify the clock generator circuit, remove R148, R157, R184, R185, and connect with flying leads `CLK0_CON_P -- PCIE30_REFCLK_P`

`CLK0_CON_N -- PCIE30_REFCLK_N`；

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pcie/ok3568-5-10-160-buildroot-pcie-ep-mode-testing-en/1765521946893_eda7b02e_e381_43a6_8412_2ac62a8c0bf8.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pcie/ok3568-5-10-160-buildroot-pcie-ep-mode-testing-en/1765522358182_abdb0419_ab0a_4a01_a978_a003407cb5bf.png)

## Software Modification Method
Download the PCIe EP standard card package from the related materials, place it in the compilation environment, and unzip it;

For PCIe EP-related configuration instructions, refer to the PDF document in the PCIe standard card package --> docs directory.

## PCIe EP Standard Package Added

1 Replace the source files in the pcie ep standard card package --> patch-kernel5.10 --> linux_base --> source code directory --> kernel with the kernel directory of the SDK source code;

```diff
cp -r ~/Rockchip_PCIE_EP_Stardard_Card_20250916/patch-kernel5.10/linux_base/ code directory/kernel/* kernel/
```

2 Replace the files in the pcie ep standard card package --> patch-kernel5.10 --> update package --> kernel with those in the kernel directory of the SDK source code

```diff
cp -r ~/Rockchip_PCIE_EP_Stardard_Card_20250916/patch-kernel5.10/ Package/kernel/* kernel/
```

3 Modify kernel/include/uapi/linux/rk-pcie-ep.h to add definitions, referring to the file of the same name in the patch-kernel6.1 package here;

```diff
diff --git a/include/uapi/linux/rk-pcie-ep.h b/include/uapi/linux/rk-pcie-ep.h
index 5fefbdfab..4717037af 100644
--- a/include/uapi/linux/rk-pcie-ep.h
+++ b/include/uapi/linux/rk-pcie-ep.h
@@ -123,6 +123,7 @@ struct pcie_ep_continuous_buffer_param {
 #define PCIE_EP_RAISE_MSI                                      _IOW(PCIE_BASE, 0x04, int)
 #define PCIE_EP_SET_MMAP_RESOURCE                              _IOW(PCIE_BASE, 0x06, int)
 #define PCIE_EP_RAISE_ELBI                                     _IOW(PCIE_BASE, 0x07, int)
+#define PCIE_EP_RESET_CTRL                                     _IOW(PCIE_BASE, 0x08, int)
 #define PCIE_EP_REQUEST_VIRTUAL_ID                             _IOR(PCIE_BASE, 0x10, int)
 #define PCIE_EP_RELEASE_VIRTUAL_ID                             _IOW(PCIE_BASE, 0x11, int)
 #define PCIE_EP_RAISE_IRQ_USER                                 _IOW(PCIE_BASE, 0x12, int)
```

4 Modify kernel/drivers/misc/rockchip/pcie-rkep.c to add header file calls

```diff
diff --git a/drivers/misc/rockchip/pcie-rkep.c b/drivers/misc/rockchip/pcie-rkep.c
index 4662086ad..1cd9bc27b 100644
--- a/drivers/misc/rockchip/pcie-rkep.c
+++ b/drivers/misc/rockchip/pcie-rkep.c
@@ -21,6 +21,7 @@
 #include <linux/of.h>
 #include <linux/interrupt.h>
 #include <linux/iopoll.h>
+#include <linux/aspm_ext.h>

 #include <uapi/linux/rk-pcie-ep.h>
```

## PCIe EP Configuration
RK recommends using Hugepage to allocate memory, and the modifications in this test were also made using this method;

Control the EP and RC modes through the `PCIE_EP_PATTERN` node in the device tree;

For the convenience of testing, the boot.img files of RC and EP are packaged in the relevant materials. You can download them and flash them separately;

```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
index 03561451e..0cef5f624 100644
--- a/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
@@ -8,6 +8,7 @@
 #include <dt-bindings/display/media-bus-format.h>
 #include "rk3568.dtsi"

+#define PCIE_EP_PATTERN 1

 / {

@@ -543,6 +544,21 @@
                >;
                default-brightness-level = <200>;
        };
+
+#if PCIE_EP_PATTERN
+       reserved-memory {
+               #address-cells = <2>;
+               #size-cells = <2>;
+               ranges;
+               bar0_region: bar0-region@0x3c000000 {
+                       reg = <0x0 0x3c000000 0x0 0x00400000>;
+               };
+               bar2_region: bar2-region@0x40000000 {
+                       reg = <0x0 0x40000000 0x0 0x04000000>;
+               };
+       };
+#endif
+
 };

 &reserved_memory {
@@ -694,12 +710,24 @@
        status = "okay";
 };

+#if PCIE_EP_PATTERN
+&pcie3x2 {
+       compatible = "rockchip,rk3568-pcie-std-ep";
+       memory-region = <&bar0_region>, <&bar2_region>;
+       memory-region-names = "bar0", "bar2";
+//     reset-gpios = <&gpio0 RK_PC6 GPIO_ACTIVE_LOW>;
+//     rockchip,ep-power-independent;
+//     wake-gpios = <&gpio0 RK_PC5 GPIO_ACTIVE_HIGH>;
+       status = "okay";
+};
+#else
 &pcie3x2 {
        reset-gpios = <&gpio0 RK_PC6 GPIO_ACTIVE_HIGH>;
 /*     enable-gpios = <&gpio0 RK_PA5 GPIO_ACTIVE_HIGH>; */
        vpcie3v3-supply = <&vcc3v3_pcie>;
        status = "okay";
 };
+#endif

 &pcie2x1 {
        reset-gpios = <&gpio0 RK_PB6 GPIO_ACTIVE_HIGH>;
diff --git a/arch/arm64/boot/dts/rockchip/OK3568-C-linux.dts b/arch/arm64/boot/dts/rockchip/OK3568-C-linux.dts
index 178b4d831..78e9fb729 100644
--- a/arch/arm64/boot/dts/rockchip/OK3568-C-linux.dts
+++ b/arch/arm64/boot/dts/rockchip/OK3568-C-linux.dts
@@ -2,6 +2,6 @@

 / {
        chosen: chosen {
-               bootargs = "earlycon=uart8250,mmio32,0xfe660000 console=ttyFIQ0 root=PARTUUID=614e0000-0000 rw rootwait";
+               bootargs = "earlycon=uart8250,mmio32,0xfe660000 console=ttyFIQ0 root=PARTUUID=614e0000-0000 rw rootwait default_hugepagesz=32M hugepagesz=32M hugepages=16";
        };
 };
diff --git a/arch/arm64/configs/OK3568-C-linux_defconfig b/arch/arm64/configs/OK3568-C-linux_defconfig
index e7418f38f..74577e046 100644
--- a/arch/arm64/configs/OK3568-C-linux_defconfig
+++ b/arch/arm64/configs/OK3568-C-linux_defconfig
@@ -191,6 +191,22 @@ CONFIG_PCIEASPM_POWERSAVE=y
 CONFIG_PCIEASPM_EXT=y
 CONFIG_PCIE_ROCKCHIP_HOST=y
 CONFIG_PCIE_DW_ROCKCHIP=y
+
+#EP Configuration
+CONFIG_PCIE_DW_ROCKCHIP_EP=y
+
+#RC Configuration
+CONFIG_PCIE_FUNC_RKEP=y
+
+#RKEP Memory Allocation Method
+# CONFIG_PCIE_FUNC_RKEP_USERPAGES is not set
+
+#HUGETLB Memory Allocation Method
+CONFIG_HUGETLBFS=y
+CONFIG_ARCH_ENABLE_HUGEPAGE_MIGRATION=y
+# CONFIG_CGROUP_HUGETLB is not set
+CONFIG_HUGETLB_PAGE=y
+
 CONFIG_DEVTMPFS=y
 CONFIG_DEVTMPFS_MOUNT=y
 CONFIG_DEBUG_DEVRES=y
```

## Speed Test
The pcie_speed_test tool can be found in the pcie ep standard package --> examples folder;

According to the instructions in the PCIe EP standard package --> examples --> README.txt, download the test application dynamic library and place it in the examples directory;

> Considering that the dynamic libraries and resources that the test application depends on are relatively large, a resource directory is created specifically to store test resources.
>
> Download the resource directory to the examples/ directory via Baidu Netdisk
>
> Link: [https://pan.baidu.com/s/1dyXEXMUfWREZii0kHbkOFw?pwd=u1h7](https://pan.baidu.com/s/1dyXEXMUfWREZii0kHbkOFw?pwd=u1h7)
>
> Extraction code: u1h7
>

```shell
~/Rockchip_PCIE_EP_Stardard_Card_20250916$ ls examples/
CMakeLists.txt  README.txt  pcie_auto_test  pcie_download_test  pcie_loopback_test  pcie_speed_test  pcie_upgrade_tool  pcie_video_test  pcie_vuart_rc  resource  windows
```

Modify the compilation script according to `Rockchip_PCIE_EP_Stardard_Card_20250916 --> examples --> pcie_speed_test --> README.md` and add the cross-compilation chain path. After executing the compilation script, the install folder can be found in the directory where the compilation script is located, and the files generated after compilation are stored in it.

```shell
#################################################
# Linux Options
#################################################
# e.g：buildroot/output/rockchip_rk356x_nvr/host/bin
LINUX_TOOLCHAIN=/home/ubuntu/OK3568-linux-sdk5.10/buildroot/output/OK3568/host/bin
```

Refer to the `Rockchip_PCIE_EP_Stardard_Card_20250916 --> examples --> pcie_speed_test --> README.md` document for testing.

For ease of testing, this article provides a compiled version that can be downloaded from the relevant resources.

Import the install package into the RC and EP development boards, grant executable permissions to each, and then call it first on the EP side and then on the RC side.

```shell
root@OK3568-buildroot:~# cat /proc/meminfo | grep -i huge
HugePages_Total:      16
HugePages_Free:       16
HugePages_Rsvd:        0
HugePages_Surp:        0
Hugepagesize:      32768 kB
Hugetlb:          524288 kB
root@OK3568-buildroot:~# ls /dev/pcie_ep
/dev/pcie_ep
root@OK3568-buildroot:~# ls
install
root@OK3568-buildroot:~# chmod +x /root/install/ep/bin/pcie_speed_test_ep
root@OK3568-buildroot:~# /root/install/ep/bin/pcie_speed_test_ep
Usage: /root/install/ep/bin/pcie_speed_test_ep <mem_type>(1 hugepage, 2 rkdrm)
```

```shell
root@OK3568-buildroot:~# /root/install/ep/bin/pcie_speed_test_ep 1
```

```shell
root@OK3568-buildroot:~# cat /proc/meminfo | grep -i huge
HugePages_Total:      16
HugePages_Free:       16
HugePages_Rsvd:        0
HugePages_Surp:        0
Hugepagesize:      32768 kB
Hugetlb:          524288 kB
root@OK3568-buildroot:~# lspci
21:00.0 Class 0580: 1d87:356a
20:00.0 Class 0604: 1d87:3566
root@OK3568-buildroot:~# dmesg | grep -i rkep
[    4.658797] pcie-rkep 0002:21:00.0: success to request msi irq
[    4.658842] pcie-rkep 0002:21:00.0: successfully allocate continuouse buffer for userspace
[    4.658858] pcie-rkep 0002:21:00.0: vid=1d87
[    4.658870] pcie-rkep 0002:21:00.0: did=356a
[    4.658881] pcie-rkep 0002:21:00.0: obj_info magic=524b4550, ver=1
[    4.658888] pcie-rkep 0002:21:00.0: func_ver=30200
root@OK3568-buildroot:~# chmod +x /root/install/rc/bin/pcie_speed_test_rc
root@OK3568-buildroot:~# /root/install/rc/bin/pcie_speed_test_rc
Usage: /root/install/rc/bin/pcie_speed_test_rc <soc_name> <rw: r/0 w/1 rw/2> <buff size> task_num <mem_type 1:hugepage 2:drm 3:rkep>
Example: /root/install/rc/bin/pcie_speed_test_rc rk3588 2 1024 1 1
Example: /root/install/rc/bin/pcie_speed_test_rc rk1820 2 1024 1 1
```

```shell
/root/install/rc/bin/pcie_speed_test_rc rk3568 2 2097152 1 1
```

Press the Enter key again on the RC debugging terminal to end the read/write test.


RC-side execution results

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pcie/ok3568-5-10-160-buildroot-pcie-ep-mode-testing-en/1765526209897_b190ee81_bf40_4ce2_be49_7647c53d84c3.png)

EP-side execution results

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pcie/ok3568-5-10-160-buildroot-pcie-ep-mode-testing-en/1765526188747_7eae3470_bf17_41f9_a34a_3ef6caf33cd6.png)
