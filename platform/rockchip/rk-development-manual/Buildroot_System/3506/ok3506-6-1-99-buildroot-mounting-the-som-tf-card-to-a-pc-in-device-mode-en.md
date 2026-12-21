# OK3506 6.1.99 Buildroot Mounting the SoM TF Card to a PC in Device Mode

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/08/2026 | V1.0 | Initial release |

## Introduction

The "4.2.26 TYPE-C Test" chapter of the OK3568 manual describes how to mount the TF card on the board to a PC when the Type-C port is used in device mode. OK3506 does not support this by default; this document describes the modification required to add the function.

⚠️ **Note:** Only the NAND configuration of OK3506 supports a TF card. This function also requires ADBD to be disabled, so this method cannot be used if ADB is required.

## Modification Method

Make the following changes in the source tree.

1. Run `./build.sh bconfig`, go to **Target packages -> System tools -> android-adbd**, and deselect it:

![Disabling android-adbd in Buildroot](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-mounting-the-som-tf-card-to-a-pc-in-device-mode-en/1788164682765_6d439d51_200f_4763_9525_2f60f4e49892.png)

2. Save the change and apply the patch in the `OK3506-linux-source` directory: [source-close-adbd.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/45201767/1788164824541-e2f9ed13-c426-4aa0-812b-f516a4b4209d.patch)

```text
forlinx@ubuntu:~/work/3506/OK3506-linux-source$ cp /mnt/j/3506/source-close-adbd.patch ../		# Copy source-close-adbd.patch to the directory above source
forlinx@ubuntu:~/work/3506/OK3506-linux-source$ patch -p1 < ../source-close-adbd.patch				# Apply the patch in the source directory
patching file device/rockchip/common/overlays/rootfs/usb-gadget/install.sh
patching file device/rockchip/common/scripts/check-kernel.sh
```

3. Delete the following two `adbd` files after applying the patch:

```text
forlinx@ubuntu:~/work/3506/OK3506-linux-source$ rm -rf buildroot/output/rockchip_ok3506_recovery/target/usr/bin/adbd
forlinx@ubuntu:~/work/3506/OK3506-linux-source$ rm -rf buildroot/output/rockchip_ok3506_nand/target/usr/bin/adbd
```

4. Run `./build.sh kconfig`, then go to **Device Drivers -> USB support -> USB Gadget Support -> USB Gadget precomposed configurations -> Mass Storage Gadget** and set it to `M`.

![Mass Storage Gadget set to module](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-mounting-the-som-tf-card-to-a-pc-in-device-mode-en/1788165007444_58176d96_3759_46d8_9846_3548d0f8925d.png)

It **must be built as `M` and loaded manually after boot**. Compiling it directly into the kernel makes it impossible to specify the partition to mount, and the operation fails.

5. After the configuration is complete, build a new image and flash it.

## Verification

1. Set DIP switch S2 on the board to OFF and connect the OTG port to the PC:

![DIP switch and OTG connection](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-mounting-the-som-tf-card-to-a-pc-in-device-mode-en/1788165178889_49c2ea3c_195b_4e56_8b64_fdfc41f98a27.png)

2. Make sure a TF card is inserted in the development board:

```text
root@ok3506-buildroot:/# ls /dev/mmcblk0*						# Check that the TF card partitions exist
mmcblk0    mmcblk0p1  
```

3. Load the driver and mount the TF card:

```text
root@ok3506-buildroot:/# modprobe g_mass_storage file=/dev/mmcblk0p1 luns=1 stall=0 removable=1
[   56.751506] Mass Storage Function, version: 2009/09/11
[   56.751700] LUN: removable file: (no medium)
[   56.751916] LUN: removable file: /dev/mmcblk0p1
root@ok3506-buildroot:/# [   56.752068] Number of LUNs=1
[   56.753213] g_mass_storage gadget.0: Mass Storage Gadget, version: 2009/09/11
[   56.753262] g_mass_storage gadget.0: userspace failed to provide iSerialNumber
[   56.753283] g_mass_storage gadget.0: g_mass_storage ready
[   56.753961] dwc2 ff740000.usb: bound driver g_mass_storage
[   56.970223] dwc2 ff740000.usb: new device is high-speed
[   57.238927] dwc2 ff740000.usb: new device is high-speed
[   57.276911] dwc2 ff740000.usb: new address 26
```

4. Check the PC side:

![TF card appears as a USB drive on the PC](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-mounting-the-som-tf-card-to-a-pc-in-device-mode-en/1788165291773_6937ef67_9d83_403f_a72d_9fbbd6cde091.png)

![Contents of the mounted drive](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-mounting-the-som-tf-card-to-a-pc-in-device-mode-en/1788165297571_9c52a016_8c2d_4e7d_a66c_6127f09e7497.png)

The contents of the USB drive mounted on the PC match those read from the TF card on the board, confirming the mount succeeded.
