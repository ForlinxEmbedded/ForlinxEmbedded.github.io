# OK3588 5.10.209 Buildroot Adapting the RTL8723DU Module

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/12/2024 | V1.0 | Initial release |

## Overview

This manual describes how to adapt the RTL8723DU Bluetooth and Wi-Fi module on the OK3588 Linux 5.10.209 kernel Buildroot system.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/12/2024 | V1.0 | Initial release |

## Hardware Schematic

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-rtl8723du-module-en/1735635195304_f5d34e1b_5e0f_41ba_bbf0_3fc36117869b.png)

## Software Configuration

This solution is based on the following user material version. For details, refer to the relevant patch files. Read the following instructions before performing the adaptation.

- `OK3588-C_Linux5.10.209+Qt5.15.10_User_Material_R1`
- RTL8723DU debugging reference files

[Reference Files.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2024/rar/45471242/1735636199564-eab70615-fad8-4a32-ad2e-a1ea3be41435.rar)

### Adding the Wi-Fi and Bluetooth Driver

**The driver is added in the source code. Finally, you need to compile the kernel image to obtain the driver module. The driver module usage is described later. There are two adding methods; choose according to your specific scenario.**

1. If the user material version is the same and the SDK driver has not been modified before, you can place `OK3588_linux5.10.209_8723du_add-driver-and-configurations.patch` in the SDK kernel directory and run the command below to apply the patch. This omits the driver configuration steps.

- Apply the patch directly: place the patch in the source directory `OK3588-linux-source/kernel/`, then run the following command.

```text
patch -p1 < OK3588_linux5.10.209_8723du_add-driver-and-configurations.patch
```

2. If you are not using this version of the user material, or the `defconfig`, `Makefile`, and other configuration files in the SDK have been modified before, it is recommended to open `OK3588_linux5.10.209_8723du_add-configurations.patch` and manually add the content to the source code following the modifications inside. Then recompile the image according to the user manual and flash it to the development board.

- Place the `rtl8723du` package from `Driver\Wi-Fi Driver Source` in the source directory `OK3588-linux-source/kernel/drivers/net/wireless/`.
- Place the driver files from `Driver\Bluetooth Driver Source` in the source directory `OK3588-linux-source/kernel/drivers/bluetooth/`.
- Modify the relevant configuration files in the kernel according to `OK3588_linux5.10.209_8723du_add-configurations.patch`.

### Enable Pin Configuration

**Note that the device tree configuration here is only a reference. In practice, handle it according to the specific wiring on the schematic and select the GPIOs appropriately.**

---

**There are three ways to modify the enable pin configuration: configure it directly in the device tree, resolve pin conflicts, and set the pin enable state, then compile the device tree and flash; alternatively, depending on the situation, check whether the device tree has pin conflicts and then do not configure the pin enable state—pins not multiplexed by the device tree are used as GPIOs by default, so you can export the pins in the filesystem for configuration later; or do not use an enable pin and instead modify the schematic to supply 3.3 V directly to the module.**

1. The schematic above reserves the power-enable pin for the RTL8723DU module; the device tree must be modified accordingly to add the enable pin configuration. Refer to `OK3588_linux5.10.209_8723du-WIFI_BT_EN.patch`.

The OK3588 pin used for WIFI_BT_EN in the schematic above is `3 RK_PD3`. Because this pin was originally the touch-chip interrupt pin for the MIPI DSI function, configuring it as WIFI_BT_EN would cause a conflict. Therefore, the conflicting function configuration must be removed from the device tree and the WIFI_BT_EN configuration added. The patch has two parts, modifying `FET3588-C.dtsi` and `OK3588-C-common.dtsi` respectively. The part in `FET3588-C.dtsi` adds the WIFI_BT_EN enable function; because the enable pin in the schematic is active low (the MOS transistor conducts when the pin outputs low, supplying 3.3 V at the module VCC3V3), the pinctrl is configured as pull-down by default. The part in `OK3588-C-common.dtsi` removes the original conflicting pin configuration.

2. If you do not want to configure the WIFI_BT_EN enable part in the device tree and want to control the GPIO directly in the filesystem to power the module on and off, you must first resolve the GPIO multiplexing conflict in the device tree. Refer to the `OK3588-C-common.dtsi` section to remove the GPIO multiplexing from the device tree.

- Use a script to export the GPIO sysfs node and configure the high and low levels.

The GPIO script folder contains the relevant scripts. Use `fltest_gpio.sh` for the CPU's original IO pins and `fltest_extgpio.sh` for the GPIOs of the IO expansion chip on the OK3588 carrier board. The CPU IO pin `3 RK_PD3` is used as an example.

```text
fltest_gpio.sh GPIO3_D3 1				# configure GPIO pin to high level
fltest_gpio.sh GPIO3_D3 0				# configure GPIO pin to low level
```

- Manually run commands to export the GPIO node; the node calculation method and configuration method are as follows, using the CPU IO pin `3 RK_PD3` as an example.

> GPIO pin sysfs node calculation (A=0, B=1, C=2, D=3, and so on)

```text
3 RK_PD3
32*3+8*3+3 = 123
```

> Export the node and configure the level.

```text
echo 123 > /sys/class/gpio/export
cd /sys/class/gpio/gpio123
cat value
echo out > direction
echo 1 > value
echo 0 > value
```

3. If you do not need to control module enable via a pin, you can also try modifying the schematic to supply power directly to the RTL8723DU module, in which case the device tree does not need this pin enable control.

### Adding Firmware to the Filesystem

When the Bluetooth driver loads, it needs to call the firmware. The firmware must be placed in the `/lib/firmware/` directory of the development board filesystem. If Bluetooth is not used, this step can be skipped.

```text
/lib/firmware/rtl8723du_config
/lib/firmware/rtl8723du_fw
```

### Loading the Driver Modules

**Because Realtek modules generally use their own drivers, and the drivers cannot be added to the kernel, they are compiled as modules.** After compilation, the driver modules are generated at the following locations:

> `OK3588-linux-source/kernel/drivers/net/wireless/8723du.ko`
>
> `OK3588-linux-source/kernel/drivers/bluetooth/rtk_btusb.ko`

- Normally, driver modules can be loaded manually. Just place the compiled Wi-Fi and Bluetooth driver output files on the development board (there are many file transfer methods, such as SSH, ADB, USB flash drive, and TF card) and run the load commands.

```text
insmod 8723du.ko
insmod rtk_btusb.ko
```

- To load the drivers automatically at boot, place the drivers in the specified location and add load calls in the boot Wi-Fi/Bluetooth enable script. Modify the `S36wifibt-init.sh` file as follows and place the relevant modules in the specified locations (create the paths if they do not exist). The drivers will then be loaded automatically at boot.

> `/etc/init.d/S36wifibt-init.sh`
>
> `/lib/modules/5.10.209/kernel/drivers/net/wireless/rtl8723du/8723du.ko`
>
> `/lib/modules/5.10.209/kernel/drivers/bluetooth/rtk_btusb.ko`

```shell
#!/bin/sh
### BEGIN INIT INFO
# Provides:       wifibt-init
# Required-Start: $local_fs $syslog
# Required-Stop:  $local_fs
# Default-Start:  S
# Default-Stop:   K
# Description:    Init Rockchip Wifi/BT
### END INIT INFO

case "$1" in
        start|stop|restart)
                insmod /lib/modules/5.10.209/kernel/drivers/net/wireless/rtl8723du/8723du.ko
                insmod /lib/modules/5.10.209/kernel/drivers/bluetooth/rtk_btusb.ko
                /usr/bin/wifibt-init.sh $1
                ;;
        *)
                echo "Usage: [start|stop|restart]" >&2
                exit 3
                ;;
esac

:
```

- After the drivers are loaded, the corresponding device nodes should be visible; otherwise, something may be wrong.

> Check the Wi-Fi node

```shell
root@ok3588-buildroot:/# ifconfig wlan0
wlan0     Link encap:Ethernet  HWaddr 38:7A:CC:70:86:F6
          BROADCAST MULTICAST  MTU:1500  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)

```

> Check the Bluetooth node.

```shell
root@ok3588-buildroot:/# hciconfig -a
hci0:   Type: Primary  Bus: USB
        BD Address: 38:7A:CC:70:86:F7  ACL MTU: 1021:8  SCO MTU: 255:12
        UP RUNNING PSCAN
        RX bytes:729 acl:0 sco:0 events:54 errors:0
        TX bytes:3187 acl:0 sco:0 commands:54 errors:0
        Features: 0xff 0xff 0xff 0xfa 0xdb 0xbd 0x7b 0x87
        Packet type: DM1 DM3 DM5 DH1 DH3 DH5 HV1 HV2 HV3
        Link policy: RSWITCH HOLD SNIFF PARK
        Link mode: PERIPHERAL ACCEPT
        Name: 'BlueZ 5.72'
        Class: 0x6c0000
        Service Classes: Rendering, Capturing, Audio, Telephony
        Device Class: Miscellaneous,
        HCI Version: 4.1 (0x7)  Revision: 0x92b7
        LMP Version: 4.1 (0x7)  Subversion: 0x6f71
        Manufacturer: Realtek Semiconductor Corporation (93)
```

## Modifying the Root Filesystem in the SDK

After verifying that the compiled driver modules and firmware are correct using the previous method, if you need to create an `update.img` for later flashing:

After the Buildroot source code is compiled, the filesystem image is stored at `OK3588-linux-source/prebuilts/forlinx/buildroot/rootfs.ext4`. Mount the filesystem in the development environment, place the firmware and compiled modules in the specified locations, modify the relevant files, then unmount it, recompile `update.img`, and flash it. The root filesystem will then contain the relevant modifications.

## Test Status

Just test according to the relevant chapters in the user manual.
