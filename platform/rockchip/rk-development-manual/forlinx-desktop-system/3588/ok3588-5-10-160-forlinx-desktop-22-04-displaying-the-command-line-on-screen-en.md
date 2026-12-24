# OK3588 5.10.160 Forlinx Desktop 22.04 Displaying the Command Line on Screen

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/07/2025 | V1.0 | Initial release |


## Overview

This manual describes how to display a command line on the screen using the OK3588 Ubuntu 22.04 R3 release.

## Requirements

The customer wants the screen to show a command line like a serial console instead of the graphical desktop.

## 1. Modifying the Kernel Source

### 1.1 Modifying the Device Tree

Edit the `bootargs` parameter in `kernel/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts`:

```text
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts b/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts
index 6623dea74f..2ceb783a19 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts
@@ -5,7 +5,7 @@
        compatible = "forlinx,ok3588", "rockchip,rk3588";
 
        chosen: chosen {
-               bootargs = "earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 root=PARTUUID=614e0000-0000 rw rootwait";
+               bootargs = "earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 console=tty0  root=PARTUUID=614e0000-0000 rw rootwait";
        };
 
        cspmu: cspmu@fd10c000 {
```text
### 1.2 Modifying the Kernel Configuration

Edit `kernel/arch/arm64/configs/OK3588-Linux_defconfig` and add `CONFIG_FRAMEBUFFER_CONSOLE=y`:

```text
diff --git a/arch/arm64/configs/OK3588-Linux_defconfig b/arch/arm64/configs/OK3588-Linux_defconfig
index 70cacb0289..e19c20c97b 100644
--- a/arch/arm64/configs/OK3588-Linux_defconfig
+++ b/arch/arm64/configs/OK3588-Linux_defconfig
@@ -725,3 +725,4 @@ CONFIG_VETH=y
 CONFIG_VIRTIO_NET=y
 CONFIG_NLMON=y
 CONFIG_POSIX_MQUEUE=y
+CONFIG_FRAMEBUFFER_CONSOLE=y
\ No newline at end of file
```text
Save and exit.

### 1.3 Rebuild the Kernel and Flash the Image

## 2. File System Configuration

After the development board boots, run `systemctl set-default multi-user.target` to enter text-only mode:

```text
root@ok3588:~# systemctl set-default multi-user.target
Created symlink /etc/systemd/system/default.target → /lib/systemd/system/multi-user.target.
```text
This command disables the GDM desktop service.

Reboot the development board to see the command line on the screen.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-displaying-the-command-line-on-screen-en/1753408164851_f5440f92_6782_4e47_9943_90493fc27329.png)![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-displaying-the-command-line-on-screen-en/1753408187488_b51ad02c_e768_4a0f_a6aa_70db78d84c5c.png)
