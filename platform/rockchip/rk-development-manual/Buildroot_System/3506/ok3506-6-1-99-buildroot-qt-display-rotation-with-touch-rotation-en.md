# OK3506 6.1.99 Buildroot Qt Display Rotation with Touch Rotation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/10/2025 | V1.0 | Initial release |

## Background

Some user applications need to change the display orientation for different screens. On other Rockchip platforms, display rotation can be done through the Weston/X11 display framework, but on OK3506 the UI is implemented with LVGL/Qt. This document describes how to rotate the display in Qt. Based on the OK3506-S & OK3506-C Linux 6.1.99 User Materials R3 release.

## Qt Display Rotation

Qt does not support a rotation attribute by default, so the `qt5base` source must be modified. The patch is:

[0014-linuxfb-Support-rotate.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2025/patch/45387297/1760323537200-1727adfd-5cd4-4932-94ff-1234ab728775.patch)

Merge the patch into the `../buildroot/output/rockchip_ok3506_emmc/build/qt5base-**` directory:

```text
forlinx@ubuntu:~$ cd 3506/OK3506-linux-source/buildroot/output/rockchip_ok3506_emmc/build/qt5base-da6e958319e95fe564d3b30c931492dd666bfaff
forlinx@ubuntu:~/3506/OK3506-linux-source/buildroot/output/rockchip_ok3506_emmc/build/qt5base-da6e958319e95fe564d3b30c931492dd666bfaff$ patch -p1 < 0014-linuxfb-Support-rotate.patch
forlinx@ubuntu:~/3506/OK3506-linux-source/buildroot/output/rockchip_ok3506_emmc/build/qt5base-da6e958319e95fe564d3b30c931492dd666bfaff$ cd ../../../../
forlinx@ubuntu:~/3506/OK3506-linux-source/buildroot$ make qt5base-rebuild
```

After these commands complete, extract the `qt5base-**.tar` package generated under `buildroot/output/rockchip_ok3506_emmc/build/qt5base-*` into the filesystem root directory. The resulting file is:

[qt5base-da6e958319e95fe564d3b30c931492dd666bfaff.tar](https://forlinx-book.yuque.com/attachments/yuque/0/2025/tar/45387297/1760324234363-06337692-ab28-4074-8359-7924cee2d968.tar)

Copy the tar package to the development board and run:

```text
root@ok3506-buildroot:/# tar -xvf qt5base-da6e958319e95fe564d3b30c931492dd666bfaff.tar -C /
root@ok3506-buildroot:/# export QT_QPA_PLATFORM=linuxfb:rotation=90
root@ok3506-buildroot:/# killall demo_lvgl
root@ok3506-buildroot:/# fltest_qt_4g
```

To change the rotation direction, set the `rotation` value in the `QT_QPA_PLATFORM` variable to 90, 180, or 270.

## Touch Rotation

Touch rotation only requires modifying the device tree files in `/home/forlinx/3506/OK3506-linux-source/kernel/arch/arm/boot/dts`:

```text
	ft5x06_mipi: ft5x06@38 {
		compatible = "edt,edt-ft5406", "edt,edt-ft5x06";
		reg = <0x38>;
		pinctrl-names = "ft5x06_defaults";
		pinctrl-0 = <&ft5x06_mipi_gpio>;
		reset-gpio = <&gpio4 RK_PB3 GPIO_ACTIVE_LOW>;
		interrupt-parent = <&gpio4>;
		interrupts = <RK_PB2 IRQ_TYPE_EDGE_FALLING>;
		irq-gpio = <&gpio4 RK_PB2 GPIO_ACTIVE_HIGH>;
		touchscreen-size-x = <1024>;
		touchscreen-size-y = <600>;
		touchscreen-inverted-x;
		touchscreen-swapped-x-y;
		status = "disabled";
```

![Touch rotation device tree configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-qt-display-rotation-with-touch-rotation-en/1761274742717_77fc3beb_0f73_4cea_b843_393e82407a4f.png)

## Possible Issues

### Q: How to keep the modification in the source tree

Place the corresponding patch file in `buildroot/package/qt5/qt5base`. Buildroot then applies it automatically during the patch phase. To verify, delete the `buildroot/output` folder and rebuild Buildroot.

### Q: How to set the QT_QPA_PLATFORM variable automatically at boot

- On the board: add the variable to `/etc/profile.d/qt.sh`.
- In the source: keep the change in `buildroot/board/forlinx/ok3506/fs-overlay-emmc/etc/profeild.d/qt.sh`, then rebuild Buildroot to verify.
