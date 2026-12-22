# OK3588 6.1.118 Implementing PCIe Hot Plug

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 10/11/2026 | V1.0 | Initial release |

## Overview

Target Hardware Platform: OK3588 Development Board Target Kernel: Linux 6.1.118 (Only this version and higher kernel versions are supported; hot-swapping is not supported on lower versions) Target file: kernel/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi This article aims to implement the PCIe hot-swap function for the OK3588 development board.

# Adaptation Process
Hardware requirements
1. The PRSNTN_1 of the PCIe slot needs to be connected to any GPIO of the host controller as a detection pin.

2. The power supply of the PCIe device needs to be controllable by software for power-on and power-off.

Here we use the development board's default plug-in detection pin **<font style="color:#DF2A3F;">gpio4_c6</font>**

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/pcie/ok3588-6-1-118-implementing-pcie-hot-plug-en/1794302202065_7e4954f2_bd89_4f48_a82a_7b936d5b0c00.png)

### Tips
Please refer to Hardware Information (Updated_20261029)\2-PDF Schematic\OK3588-C V1.4Beta.pdf, otherwise the insertion and removal detection pins may not align correctly.


Software requirement
:::color4
**Must be kernel version 6.1.118 or later.**

:::

1. Modify the device tree

```javascript
diff --git a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
index 0b1f41d6ba..d5a4de4296 100644
--- a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -502,6 +502,11 @@ &spdif_tx5 {
 };
 
 &pinctrl {
+       pcie {
+               hot_plug0: hot-plug0 {
+                       rockchip,pins = <4 RK_PC6 RK_FUNC_GPIO &pcfg_pull_up>;
+               };
+       };
 
        m2 {
                net_m2_rst_gpio: net_m2_rst_gpio {
@@ -978,6 +983,9 @@ &pcie3x4 {
        reset-gpios = <&gpio4 RK_PB6 GPIO_ACTIVE_HIGH>;
        memory-region = <&dma_trans>;
        vpcie3v3-supply = <&vcc3v3_pcie30>;
+       hotplug-gpios = <&gpio4 RK_PC6 IRQ_TYPE_EDGE_BOTH>;
+       pinctrl-names = "default";
+       pinctrl-0 = <&hot_plug0>;
        status = "disabled";
 };
```

2. Modify kernel configuration

```shell
diff --git a/kernel-6.1/arch/arm64/configs/OK3588-C-linux_defconfig b/kernel-6.1/arch/arm64/configs/OK3588-C-linux_defconfig
index d2a5cf1515..165af43b5c 100644
--- a/kernel-6.1/arch/arm64/configs/OK3588-C-linux_defconfig
+++ b/kernel-6.1/arch/arm64/configs/OK3588-C-linux_defconfig
@@ -143,6 +143,8 @@ CONFIG_PCI=y
 CONFIG_PCIEPORTBUS=y
 CONFIG_PCIEASPM_POWERSAVE=y
 # CONFIG_VGA_ARB is not set
+CONFIG_HOTPLUG_PCI=y
+CONFIG_HOTPLUG_PCI_GPIO=y
 CONFIG_PCIE_ROCKCHIP_HOST=y
 CONFIG_PCIE_DW_ROCKCHIP=y
 CONFIG_DEVTMPFS=y
```

Validation method
Compile, then burn

```bash
root@OK3588-C-buildroot:~# cd /sys/kernel/debug/dynamic_debug/control
root@OK3588-C-buildroot:~# echo 'file gpio_php.c +p'          > /sys/kernel/debug/dynamic_debug/control
root@OK3588-C-buildroot:~# echo 'file pcie-dw-rockchip.c +p'  > /sys/kernel/debug/dynamic_debug/control
root@OK3588-C-buildroot:~# dmesg -n 8
root@OK3588-C-buildroot:~# grep pcie_gpio /proc/interrupts
103:          1          0          0          0          0          0          0          0  rockchip_gpio_irq  22 Edge      pcie_gpio_hp_irq_0
root@OK3588-C-buildroot:~# ##### At this point, plug in and unplug the camera once.
[ 1512.247271] pcieport 0000:00:00.0: Hot-Plug Event
[ 1512.247288] pcieport 0000:00:00.0: Power Status = 0
[ 1512.247294] rk-pcie fe150000.pcie: rk_pcie_slot_enable
[ 1512.448367] rk_pcie_establish_link: 92 callbacks suppressed
[ 1512.448371] rk-pcie fe150000.pcie: PCIe Linking... LTSSM is 0x0
[ 1512.468438] rk-pcie fe150000.pcie: PCIe Linking... LTSSM is 0x2
[ 1512.546381] rk-pcie fe150000.pcie: PCIe Link up, LTSSM is 0x30011
[ 1512.550617] pcieport 0000:00:00.0: bridge configuration invalid ([bus 00-00]), reconfiguring
[ 1512.550706] pci 0000:01:00.0: [144d:a809] type 00 class 0x010802
[ 1512.550786] pci 0000:01:00.0: reg 0x10: [mem 0x00000000-0x00003fff 64bit]
[ 1512.551399] pci 0000:01:00.0: 2.000 Gb/s available PCIe bandwidth, limited by 2.5 GT/s PCIe x1 link at 0000:00:00.0 (capable of 31.504 Gb/s with 8.0 GT/s PCIe x4 link)
[ 1512.578452] pci_bus 0000:01: busn_res: [bus 01-ff] end is updated to 01
[ 1512.578471] pci 0000:01:00.0: BAR 0: assigned [mem 0xf0200000-0xf0203fff 64bit]
[ 1512.578859] nvme nvme0: pci function 0000:01:00.0
[ 1512.578956] nvme 0000:01:00.0: enabling device (0000 -> 0002)
[ 1512.583633] nvme nvme0: Shutdown timeout set to 8 seconds
[ 1512.595449] nvme nvme0: allocated 64 MiB host memory buffer.
[ 1513.106047] nvme nvme0: 8/0/0 default/read/poll queues
[ 1513.328822]  nvme0n1: p1
[ 1527.646534] pcieport 0000:00:00.0: Hot-UnPlug Event
[ 1527.646553] pcieport 0000:00:00.0: Power Status = 1
[ 1530.050723] rk-pcie fe150000.pcie: rk_pcie_slot_disable

root@OK3588-C-buildroot:~# grep pcie_gpio /proc/interrupts
103:          3          0          0          0          0          0          0          0  rockchip_gpio_irq  22 Edge      pcie_gpio_hp_irq_0
root@OK3588-C-buildroot:~#

```

Log Parsing
**Insert (1512s)**

Hot-Plug Event                 ← PRSNT edge, gpiod_get_value()=1 (logical "present")
Power Status = 0               ← There is no 0.0 device under the root port, power can be turned on
rk_pcie_slot_enable            ← Call rk_pcie_enable_power + Start training
PCIe Linking... LTSSM is 0x0/0x2  
PCIe Link up, LTSSM is 0x30011 ← Link established
... Enumeration 0000:01:00.0 ...      ← NVMe appears normally
nvme0n1: p1                    ← The partition is also displayed
**Pull out (1527s)**

Hot-UnPlug Event               ← PRSNT edge, logic value 0
Power Status = 1               ← 0.0 The device is still present; uninstall it first
rk_pcie_slot_disable           ← Disable LTSSM, PERST# pull low, power off

  
**/proc/interrupts The pcie_gpio_hp_irq_0 count goes from 1 → 3, indicating that both edges have entered the interrupt, which is completely normal.**

****

<g id="2">L</g><g id="3">imitation</g> <g id="4">of</g> Us<g id="5">e</g>	4
1. Hot-plugging PCIe devices is highly likely to damage the device and the controller. The uninstallation and power-off processes after the device is unplugged take some time, so rapid hot-plugging is prohibited. Wait until the following removal log appears before reinserting:

```shell
[ 35.680289][ T134] pcieport 0000:00:00.0: Hot-UnPlug Event
[ 35.680361][ T134] pcieport 0000:00:00.0: Power Status = 1
[ 35.827183][ T134] rk-pcie 2a200000.pcie: rk_pcie_slot_disable
[ 35.827303][ T134] pcieport 0000:00:00.0: Hot-UnPlug Event
[ 35.827323][ T134] pcieport 0000:00:00.0: Power Status = 0
[ 35.827334][ T134] pcieport 0000:00:00.0: Device is already removed
```

2. To ensure data integrity and system stability, it is necessary to ensure that the system stops accessing the device to be unplugged.
3. Individual hot-plugging of downstream devices connected to the switch is not supported. If this is required, first confirm that the switch supports individual hot-swapping of downstream devices, then refer to
Refer to the section "How to rescan a single downstream device or replace a device online?" in Common Application Issues "Perform a rescan in this section to achieve the same result.
Effect
4. Detection of device insertion or removal is not supported in sleep/standby mode.

<x id="1"/>Reference Documentation
Rockchip Linux PCIe Development Guide, Version V7.0.0, updated on March 5, 2026
