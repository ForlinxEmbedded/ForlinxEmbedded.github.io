# Overview of Flashing Methods for the RK Platform

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/02/2025 | V1.0 | Initial release |


## Overview

This document describes the flashing methods available on RK platforms.

## 1. OTG Flashing

RK platform devices support OTG flashing using a PC-side development tool. The tool reports four device states:

1. **Loader device:** The normal flashing mode. When the system can boot to U-Boot, this mode supports flashing individual partitions as well as `update.img`.
2. **MaskRom device:** The recovery ("unbricking") mode used when the system cannot boot to U-Boot. Normally the device does not enter MaskRom mode; it indicates that the CPU itself is functional but cannot boot from the boot media, for example due to a missing image, a software modification, or an unreadable/damaged eMMC. In this mode you can try flashing `update.img` to recover the board. If the cause is confirmed not to be software-related, suspect the eMMC first and test with TF card boot: [Booting the RK Platform from a TF Card](https://forlinx-book.yuque.com/rh74yu/rkword/ootfgbg20tgh0gg5). Note that MaskRom mode can be sensitive to the host PC and may fail intermittently; we recommend reserving access to Loader mode in product designs.
3. **ADB device:** After the system boots normally, the file system provides the `adbd` service, indicating a successful boot. At this point you can click the Switch button in the OTG flashing tool to switch to Loader mode without pressing any hardware button, which is convenient for remote-controlled flashing. A running `adbd` service also means ADB debugging commands such as `adb shell`, `adb push`, and `adb pull` are available.
4. **No device found:** The development tool has not detected any of the devices above. Typical causes are an incorrectly installed OTG driver, a faulty Type-C cable, or a connection to the wrong port. Check based on the actual behavior.

### 1.1 Four Ways to Enter Loader Mode

1. Hold the recovery button while powering on.
2. Run `reboot loader` at the command line.
3. Run `reboot loader` in U-Boot.
4. Click "Switch" in the flashing tool when an ADB device is detected.

![Switch button in the flashing tool](https://cdn.nlark.com/yuque/0/2024/png/45387297/1719739533665-741a5ac5-0e74-4a3e-bb2d-25112f4a0645.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_25%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10)

![ADB device detected by the flashing tool](https://cdn.nlark.com/yuque/0/2024/png/45387297/1719739549615-9dbe6b45-8578-4569-80da-8d4c989999b0.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_21%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10)

### 1.2 Two Ways to Enter MaskRom Mode

1. Press the MaskRom button (or boot button) while powering on.
2. Newer versions of the flashing tool can switch from Loader mode to a MaskRom device using a function button.

![Switching to MaskRom in the flashing tool](https://cdn.nlark.com/yuque/0/2024/png/45387297/1727677611102-3a6d3eba-92e0-4f32-9f34-e41761c41e11.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_17%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10)

### 1.3 Flashing an Individual Partition in MaskRom Mode

Compared with flashing an individual partition in Loader mode, MaskRom mode additionally requires selecting `MiniLoaderAll.bin` and `parameter.txt`.

Once `parameter.txt` is selected, the addresses of the corresponding partitions are populated:

![Selecting parameter.txt in MaskRom mode](https://cdn.nlark.com/yuque/0/2024/png/45387297/1719738462949-62ad1046-ce5e-4427-a23b-68314f3e3fb1.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_16%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10)

Select those three entries together to overwrite only the `boot` partition image in MaskRom mode:

![Overwriting the boot partition in MaskRom mode](https://cdn.nlark.com/yuque/0/2024/png/45387297/1719738524494-e321d2ce-0f00-4673-9ee9-8c44c558011d.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_20%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10)

## 2. Flashing Partitions from the Command Line

### 2.1 eMMC: Using `dd`

> **Note:** This method must not be used to flash `rootfs`.

Write the corresponding partition image to its partition. Query partitions with:

```text
fdisk -l
```text
![Partition list from fdisk -l](https://cdn.nlark.com/yuque/0/2024/png/45387297/1718722592880-e51a346d-8e43-419f-ab09-f9da93b99d61.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_12%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10)

Example mapping: `uboot -> mmcblk0p1`, `boot -> mmcblk0p3`. To flash `boot.img`:

```text
dd if=boot.img of=/dev/mmcblk0p3 conv=fsync
sync
reboot
```text
Run `sync` to flush the data and `reboot` for the change to take effect.

> **Notes:**
> 1. Do not use this method to flash `rootfs`.
> 2. If `fdisk -l` does not show a Name column, determine the partition mapping from `parameter.txt`.

Use case: no OTG interface available, and you want to overwrite only the U-Boot or boot partition to update U-Boot, the device tree, or a driver.

### 2.2 NAND: Using `mtd` Commands

```text
cat /proc/mtd  # List partitions
dev:    size   erasesize  name
mtd0: 00400000 00020000 "uboot"
mtd1: 00100000 00020000 "misc"
mtd2: 00a00000 00020000 "boot"
mtd3: 01000000 00020000 "recovery"
mtd4: 08000000 00020000 "rootfs"
mtd5: 01000000 00020000 "oem"
mtd6: 04c60000 00020000 "userdata"

# Taking boot as an example
mtd_debug erase /dev/mtd2 0 0x00a00000 # Erase the partition
ls -l boot.img # Check the size of boot.img
-rw------- 1 root root 9975808 Jan  1 00:09 boot.img
mtd_debug write /dev/mtd2 0 9975808 ./boot.img # Overwrite the partition
```text
> **Note:** Do not use this method to flash `rootfs`.
>
> Use case: no OTG interface available, and you want to overwrite only the U-Boot or boot partition to update U-Boot, the device tree, or a driver.

## 3. Flashing Partitions via ADB on Android

ADB flashing works from either Windows or Ubuntu on the PC. First install the ADB driver on the PC:

[platform-tools_r28.0.3-windows.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/40395721/1738890462309-4f263082-ff6a-4949-afac-9628a17bb472.zip)

Connect the device download port to the PC and run the following commands in a PC terminal:

```text
adb devices                # Confirm the device is connected
adb reboot fastboot        # The device reboots into fastboot mode
fastboot devices           # Confirm the device is connected
fastboot flash boot boot.img
# Include the full path to boot.img, or run from the directory containing boot.img
fastboot reboot            # Boot normally after flashing completes
```text
![Fastboot flashing](https://cdn.nlark.com/yuque/0/2024/png/45387297/1719738722792-321d73d1-2272-4067-a55e-75736aba039e.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_16%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10)

> **RK3399: Unlocking Fastboot**
>
> When fastboot is locked, flashing and OEM commands are not permitted. The initial state is locked. Unlock procedure:
>
> 1. Run `fastboot oem unlock`.
> 2. Within 5 seconds, run `fastboot oem unlock_accept`.
> 3. The device reboots into recovery and performs a factory reset.
> 4. Enter fastboot again; `fastboot getvar unlocked` should return `"yes"` (device unlocked).
>
> If fastboot reports no device found after entering fastboot mode, add the `-i` option to specify the device VID, for example: `fastboot -i 0x2207 getvar unlocked`.

## 4. TFTP Flashing

[OK3568 4.19.206: Flashing the File System to eMMC via TFTP in U-Boot](https://forlinx-book.yuque.com/rh74yu/rkword/fmwaee78bbdlf707)
