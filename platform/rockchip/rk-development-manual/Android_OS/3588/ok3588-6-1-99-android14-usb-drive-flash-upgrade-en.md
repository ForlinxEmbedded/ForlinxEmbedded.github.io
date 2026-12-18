# OK3588 6.1.99 Android 14 Upgrade by Flashing from a USB Drive

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 28/02/2026 | V1.0 | Initial release |

## Overview

OK3588 6.1.99 Android 14: upgrading by flashing from a USB drive.

## 1. Background

Current local upgrade methods include OTA upgrade and TF card flashing. OTA (Over The Air) is the standard software upgrade method provided by Android. It is powerful and provides both full upgrade (complete package) and incremental upgrade (differential package) modes, and can be performed locally or over the network.

However, OTA upgrade has limitations: limited rollback capability on failure, and it cannot bypass official restrictions to flash third-party or modified systems. Where user data retention is not a concern, another local upgrade method is SD/TF card flashing (described in the "04 Flashing the System" chapter of the online Android 14.0 User Manual).

The SD/TF flashing method requires a reserved SD/TF interface. The following is a method using the USB interface.

## 2. Analysis of SD/TF/USB Flashing

### 2.1 Uboot Supports SD/TF/USB Boot

Before entering recovery, Uboot must be able to boot from the USB drive; only "Booting from USB" works. Therefore, Uboot must support USB boot.

The production image's uboot supports only TF/SD card boot, so contact a Forlinx engineer to enable uboot USB boot support.

### 2.2 Recovery Supports USB Storage Flashing (Supported by the Production Image by Default, No Modification Required)

The Android 14 recovery source is at `OK3576-android14-source/bootable/recovery`.

#### 2.2.1 Entering Recovery

`OK3576-android14-source/bootable/recovery/recovery_main.cpp`

Obtaining boot information, initialization, mounting, and so on are not described here.

```bash
if (usb_config != usb_state) {
      if (!SetUsbConfig("none")) {
        LOG(ERROR) << "Failed to clear USB config";
      }
      if (!SetUsbConfig(usb_config)) {
        LOG(ERROR) << "Failed to set USB config to " << usb_config;
      }
    }

    ui->SetEnableFastbootdLogo(fastboot);

    auto ret = fastboot ? StartFastboot(device, args) : start_recovery(device, args, &rksdboot);    //enterrecovery

    if (ret == Device::KEY_INTERRUPTED) {
      ret = action.exchange(ret);
      if (ret == Device::NO_ACTION) {
        continue;
      }
    }
    switch (ret
```

#### 2.2.2 start_recovery Implements Flashing

`OK3576-android14-source/bootable/recovery/recovery.cpp`

```bash
ui->SetBackground(RecoveryUI::INSTALLING_UPDATE);
    ui->SetProgressType(RecoveryUI::DETERMINATE);
    printf("start USB upgrade...\\n");
    ui->Print("start USB upgrade...\\n");

    if (bUpdateIDBlock)
    bRet= do_rk_firmware_upgrade(pFwPath,(void *)handle_upgrade_callback,(void *)handle_upgrade_progress_callback);   //Firmware update API
    else
    bRet = do_rk_partition_upgrade(pFwPath,(void *)handle_upgrade_callback,(void *)handle_upgrade_progress_callback);
    ui->SetProgressType(RecoveryUI::EMPTY);
    if (!bRet)
    {
        prksdboot->sdboot_set_status(INSTALL_ERROR);
        ui->Print("SD upgrade failed!\\n");
    }
    else
    {
        prksdboot->sdboot_set_status(INSTALL_SUCCESS);
        printf("USB upgrade ok.\\n");
        ui->Print("USB upgrade ok.\\n");
        forlinx_clear_env_partition();
    }
```

## 3. USB Flashing Implementation and Process

### 3.1 Creating the Flashing USB Drive

See the reference link; here you create a flashing USB drive instead of an SD card. Before creating it, ensure the USB drive is formatted as FAT32.

https://forlinx-book.yuque.com/rh74yu/ok3588/2b41cd06fc46f4b9ba68623879f4aad7#rQTfC

### 3.2 Booting from the USB Drive into Recovery

```c
scanning bus usb@fc000000 for devices... 1 USB Device(s) found
scanning bus usb@fc800000 for devices... 2 USB Device(s) found
scanning bus usb@fc840000 for devices... 1 USB Device(s) found
scanning bus usb@fc880000 for devices... 1 USB Device(s) found
scanning bus usb@fc8c0000 for devices... 2 USB Device(s) found
scanning bus usb@fc400000 for devices... 1 USB Device(s) found
       scanning usb for storage devices... 1 Storage Device(s) found          //Scan USB storage devices
Scanning usb 0 ...                                      
=== Booting from usb 0 ===                      //Boot from USB device 0
Minidump: init...
RESC: 'boot', blk@0x0001f600
```

The `uboot.img` used for flashing must be a uboot that supports USB boot.

### 3.3 Flashing According to the Update Process in Recovery

```bash
bSDBoot = 0, sdboot_update_package=1
bSDBoot = 0, sdboot_update_package=1
enter sdboot_set_bUpdateModel !
enter sdboot_get_bSDBoot !
enter sdboot_get_bUsbBoot !
UsbBoot do_rk_mode_update
UsbBoot do_rk_mode_update
enter sdboot_set_status !
start USB upgrade...
start USB upgrade...
librkupdate_Start to upgrade firmware...
Start to upgrade firmware... 
[   16.889130][  T195] usb 2-1: new SuperSpeed USB device number 2 using xhci-hcd
[   16.909900][  T195] usb 2-1: New USB device found, idVendor=2c7c, idProduct=0900, bcdDevice= 4.04
[   16.909939][  T195] usb 2-1: New USB device strings: Mfr=1, Product=2, SerialNumber=3
[   16.909955][  T195] usb 2-1: Product: RM500U-CN
[   16.909968][  T195] usb 2-1: Manufacturer: Quectel
[   16.909982][  T195] usb 2-1: SerialNumber: 0123456789ABCDEF
[   16.969799][  T195] cdc_ncm 2-1:1.0: MAC-Address: 2a:fa:91:8d:90:36
[   16.970415][  T195] cdc_ncm 2-1:1.0 usb0: register 'cdc_ncm' at usb-xhci-hcd.3.auto-1, CDC NCM (NO ZLP), 2a:fa:91:8d:90:36
[   16.970967][  T195] option 2-1:1.2: GSM modem (1-port) converter detected
[   16.971155][  T195] usb 2-1: GSM modem (1-port) converter now attached to ttyUSB0
[   16.971384][  T195] option 2-1:1.3: GSM modem (1-port) converter detected
[   16.971537][  T195] usb 2-1: GSM modem (1-port) converter now attached to ttyUSB1
[   16.971780][  T195] option 2-1:1.4: GSM modem (1-port) converter detected
[   16.971939][  T195] usb 2-1: GSM modem (1-port) converter now attached to ttyUSB2
[   16.972224][  T195] option 2-1:1.5: GSM modem (1-port) converter detected
[   16.972365][  T195] usb 2-1: GSM modem (1-port) converter now attached to ttyUSB3
[   16.972613][  T195] option 2-1:1.6: GSM modem (1-port) converter detected
[   16.972762][  T195] usb 2-1: GSM modem (1-port) converter now attached to ttyUSB4
[   17.253090][  T138] Freeing drm_logo memory: 2704K
[   18.049006][  T101] rk_pcie_establish_link: 451 callbacks suppressed
[   18.049025][  T101] rk-pcie fe170000.pcie: PCIe Linking... LTSSM is 0x3
[   18.069521][   T99] rk-pcie fe190000.pcie: PCIe Linking... LTSSM is 0x3
[   18.070269][  T101] rk-pcie fe170000.pcie: PCIe Linking... LTSSM is 0x3
[   18.090759][   T99] rk-pcie fe190000.pcie: PCIe Linking... LTSSM is 0x3
[   18.091471][  T101] rk-pcie fe170000.pcie: PCIe Linking... LTSSM is 0x3
[   18.112025][   T99] rk-pcie fe190000.pcie: PCIe Linking... LTSSM is 0x3
[   18.112680][  T101] rk-pcie fe170000.pcie: PCIe Linking... LTSSM is 0x3
[   18.133184][   T99] rk-pcie fe190000.pcie: PCIe Linking... LTSSM is 0x3
[   18.133882][  T101] rk-pcie fe170000.pcie: PCIe Linking... LTSSM is 0x3
[   18.154435][   T99] rk-pcie fe190000.pcie: PCIe Linking... LTSSM is 0x3
[   18.470438][   T99] rk-pcie fe190000.pcie: PCIe Link Fail, LTSSM is 0x3, hw_retries=1
[   18.472362][  T101] rk-pcie fe170000.pcie: PCIe Link Fail, LTSSM is 0x3, hw_retries=1
librkupdate_INFO:emmc_point-->is /dev/block/mmcblk0
librkupdate_INFO:is emmc devices...
flashSize is 61865984000
CRKUsbComm INFO m_bEmmc=1 m_ufs=0 
librkupdate_INFO:CRKUsbComm-->is emmc.
librkupdate_INFO:CRKUsbComm EMMC_DRIVER_DEV_VENDOR-->/dev/vendor_storage=18
librkupdate_INFO:CRKUsbComm emmc_point-->/dev/block/mmcblk0=20
In Md5Check
[   19.341061][  T195] rockchip-dp fded0000.edp: failed to read max link rate
[   19.493155][   T99] rk-pcie fe190000.pcie: failed to initialize host
[   19.498111][  T101] rk-pcie fe170000.pcie: failed to initialize host
[   19.673244][  T195] rockchip-dp fded0000.edp: failed to read max link rate
New Md5:
61 35 33 36 39 37 32 65 63 66 65 31 31 38 35 38 
34 65 35 33 37 36 63 61 33 30 63 34 66 39 36 39 
Old Md5:
61 35 33 36 39 37 32 65 63 66 65 31 31 38 35 38 
34 65 35 33 37 36 63 61 33 30 63 34 66 39 36 39 
librkupdate_uid: 52 4F 43 4B 43 48 49 50 E1 5C A1 69 6B 7B 98 73
 74 49 94 4C A3 E8 58 AB 2E B7 A9 46 A1 BE
uid: 52 4F 43 4B 43 48 49 50 E1 5C A1 69 6B 7B 98 73
 74 49 94 4C A3 E8 58 AB 2E B7 A9 46 A1 BE 
librkupdate_Get FlashInfo...
Get FlashInfo... 
librkupdate_INFO:FlashInfo: 00 00 80 00 00 04 04 00 28 00 01
librkupdate_INFO:m_flashInfo.uiFlashSize=59000 MB, RKU_GetFlashSize=120832000 sectors
librkupdate_IDBlock Preparing...
```

The screen during flashing is shown below.

![Screen displayed during USB flashing](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-6-1-99-android14-usb-drive-flash-upgrade-en/1772267851500_2046d809_0eb9_484f_a032_97b90ea092eb.jpeg)

A completion message is displayed after flashing.

```bash
RKA_SparseFile_Check entry.name=super 
librkupdate_INFO:Start to check super,offset=0x1fd400,size=I64u
INFO:Start to check super,offset=0x1fd400,size=I64u 
RKA_SparseFile_Check entry.name=super Done! 
librkupdate_Finish to upgrade firmware.
Finish to upgrade firmware. 
enter sdboot_set_status !
USB upgrade ok.
USB upgrade ok.
enter sdboot_get_status !
enter sdboot_set_status !
prksdboot->do_rk_mode_update Successful! 
prksdboot->do_rk_mode_update Successful! 
enter sdboot_get_bSDBoot !
enter sdboot_get_bUsbBoot !
enter sdboot_get_status !
Doing Actions succeeded.please remove the usb disk......
enter sdboot_get_bUpdateModel !
enter sdboot_get_usb_device_path !
enter sdboot_get_usb_device_path !
enter sdboot_get_usb_device_path !
enter sdboot_get_usb_device_path !
enter sdboot_get_usb_device_path !
enter sdboot_get_usb_device_path !
enter sdboot_get_usb_device_path !
```

The screen after flashing completes is shown below.

![Screen displayed after flashing completes](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-6-1-99-android14-usb-drive-flash-upgrade-en/1772267874634_2407a4a1_3b45_4042_a425_f3c5e011267d.jpeg)
