# OK3506 Linux 6.1.99 Displaying Serial Console Output on the Screen

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/05/2026 | V1.0 | Initial release |

## Scope

This document describes outputting debug serial console messages to the screen on OK3506-S. Other platforms can use it as a reference, but differences exist between platforms and must be adapted to the target system.

## 1. Introduction

During development, some users do not want to connect a debug serial cable and prefer to see debug messages directly on the screen, so that a USB keyboard can be used for operation. This document describes how to output debug serial console messages to the screen.

## 2. Modification Method

### 2.1 Modify the Kernel Configuration

Enter the OK3506 source directory, run `./build.sh kconfig` to open the graphical configuration interface, and enable the following options:

> Device Drivers > Character devices

![Character devices configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-displaying-serial-console-output-on-the-screen-en/1779330131494_4973ce06_f436_4869_8abc_842964db5e59.png)

> Device Drivers > Graphics support > Frame buffer Devices

![Frame buffer devices configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-displaying-serial-console-output-on-the-screen-en/1779330234929_141fe9a7_aa5a_421b_9f11_9f394f4f288a.png)

> Device Drivers > Graphics support > Console display driver support

![Console display driver support configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-displaying-serial-console-output-on-the-screen-en/1779330303460_a3a5f8e6_e412_4351_82fe_d12191aa74ff.png)

### 2.2 Modify the Device Tree

- eMMC: `kernel/arch/arm/boot/dts/OK3506-S_linux_emmc.dts`
- NAND: `kernel/arch/arm/boot/dts/OK3506-S_linux_nand.dts`

```text
diff --git a/arch/arm/boot/dts/OK3506-S_linux_emmc.dts b/arch/arm/boot/dts/OK3506-S_linux_emmc.dts
index 6abf34fc4..3de0c70dd 100644
--- a/arch/arm/boot/dts/OK3506-S_linux_emmc.dts
+++ b/arch/arm/boot/dts/OK3506-S_linux_emmc.dts
@@ -9,7 +9,7 @@
 
 / {
        chosen {
-               bootargs = "earlycon=uart8250,mmio32,0xff0a0000 console=ttyFIQ0 root=PARTUUID=614e0000-0000 rw rootwait snd_aloop.index=7 snd_aloop.use_raw_jiffies=1";
+               bootargs = "earlycon=uart8250,mmio32,0xff0a0000 console=ttyFIQ0 console=tty0 root=PARTUUID=614e0000-0000 rw rootwait snd_aloop.index=7 snd_aloop.use_raw_jiffies=1";
        };
 };
```

Save the configuration, run `./build.sh kernel` to generate `boot.img`, and update the image.

## 3. Rotating the Display

If screen rotation is required, apply the following changes.

### 3.1 Modify the Kernel Configuration

> Device Drivers > Graphics support > Console display driver support

![Console rotation configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-displaying-serial-console-output-on-the-screen-en/1779330855478_01bd376f_1d20_4597_b513_987029b42d44.png)

### 3.2 Modify the Device Tree

- eMMC: `kernel/arch/arm/boot/dts/OK3506-S_linux_emmc.dts`
- NAND: `kernel/arch/arm/boot/dts/OK3506-S_linux_nand.dts`

```text
diff --git a/arch/arm/boot/dts/OK3506-S_linux_emmc.dts b/arch/arm/boot/dts/OK3506-S_linux_emmc.dts
index 6abf34fc4..3de0c70dd 100644
--- a/arch/arm/boot/dts/OK3506-S_linux_emmc.dts
+++ b/arch/arm/boot/dts/OK3506-S_linux_emmc.dts
@@ -9,7 +9,7 @@
 
 / {
        chosen {
-               bootargs = "earlycon=uart8250,mmio32,0xff0a0000 console=ttyFIQ0 console=tty0 root=PARTUUID=614e0000-0000 rw rootwait snd_aloop.index=7 snd_aloop.use_raw_jiffies=1";
+               bootargs = "earlycon=uart8250,mmio32,0xff0a0000 console=ttyFIQ0 console=tty0 fbcon=rotate:1 root=PARTUUID=614e0000-0000 rw rootwait snd_aloop.index=7 snd_aloop.use_raw_jiffies=1";
        };
 };
```

- `fbcon=rotate:1` rotates clockwise by 90 degrees.
- `fbcon=rotate:2` rotates by 180 degrees.
- `fbcon=rotate:3` rotates counter-clockwise by 90 degrees.

Save the configuration, run `./build.sh kernel` to generate `boot.img`, and update the image.

![Console output rotated on the screen](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-displaying-serial-console-output-on-the-screen-en/1779330981132_f3f10707_0d52_4476_9f9f_b0116a85a6a5.png)
