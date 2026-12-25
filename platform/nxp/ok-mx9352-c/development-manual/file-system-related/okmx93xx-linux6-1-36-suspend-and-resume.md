# OKMX93xx Linux 6.1.36 Suspend and Resume

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

> **Note:** Please refer to [Kernel and Device Tree Modification](../kernel-device-tree/okmx9352-linux6-1-36-kernel-and-device-tree-modification.md) to confirm which device tree you are using.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/12/2024 | V1.0 | Initial Version |

## Overview

This document describes how to configure suspend and wake-up on the OKMX93xx series development board.

## 1. Suspend Modes

Use the following command to check the suspend modes supported by the i.MX93 series CPU:

```plain
root@ok-mx93:~# cat /sys/power/state
freeze mem
```

The i.MX93 series CPU supports two suspend modes, `freeze` and `mem`:

- `freeze`: Freezes I/O devices and puts them into a low-power state, leaving the processor idle. Wake-up is fast, but power consumption is relatively high.
- `mem`: Suspend to RAM (standby). RAM must remain powered to retain its data. Wake-up is slower, but power consumption is lower.

## 2. Wake-up Methods

The i.MX93 series CPU supports multiple wake-up sources; the verified methods are serial port wake-up and GPIO wake-up.

### 2.1 Serial Port Wake-up

Enable wake-up for the corresponding serial port before entering suspend. Here the `uart1` (debug) interface is used as an example:

```plain
root@ok-mx93:~# echo enabled > /sys/class/tty/ttyLP0/power/wakeup
```

Enter suspend:

```plain
root@ok-mx93:~# echo mem > /sys/power/state
[  622.863939] PM: suspend entry (deep)
[  622.870832] Filesystems sync: 0.003 seconds
[  622.875646] Freezing user space processes
[  622.881633] Freezing user space processes completed (elapsed 0.001 seconds)
[  622.888630] OOM killer disabled.
[  622.891865] Freezing remaining freezable tasks
[  622.897609] Freezing remaining freezable tasks completed (elapsed 0.001 seconds)
[  622.905022] printk: Suspending console(s) (use no_console_suspend to debug)
```

Type any character in the serial terminal to wake up the system:

```plain
root@ok-mx93:~# echo mem > /sys/power/state
[  622.863939] PM: suspend entry (deep)
[  622.870832] Filesystems sync: 0.003 seconds
[  622.875646] Freezing user space processes
[  622.881633] Freezing user space processes completed (elapsed 0.001 seconds)
[  622.888630] OOM killer disabled.
[  622.891865] Freezing remaining freezable tasks
[  622.897609] Freezing remaining freezable tasks completed (elapsed 0.001 seconds)
[  622.905022] printk: Suspending console(s) (use no_console_suspend to debug)


[  622.920984] imx-dwmac 428a0000.ethernet eth1: FPE workqueue stop
[  623.017932] fec 42890000.ethernet eth0: Link is Down
[  623.018514] PM: suspend devices took 0.104 seconds
[  623.020987] Disabling non-boot CPUs ...
[  623.021390] psci: CPU1 killed (polled 0 ms)
[  623.022052] Enabling non-boot CPUs ...
[  623.022212] Detected VIPT I-cache on CPU1
[  623.022253] cacheinfo: Unable to detect cache hierarchy for CPU 1
[  623.022263] GICv3: CPU1: found redistributor 100 region 0:0x0000000048060000
[  623.022300] CPU1: Booted secondary processor 0x0000000100 [0x412fd050]
[  623.022585] CPU1 is up
[  623.667204] imx-dwmac 428a0000.ethernet eth1: configuring for phy/rgmii-id link mode
[  623.701676] imx-dwmac 428a0000.ethernet eth1: No Safety Features support found
[  623.701695] imx-dwmac 428a0000.ethernet eth1: IEEE 1588-2008 Advanced Timestamp supported
[  623.701942] imx-dwmac 428a0000.ethernet eth1: FPE workqueue start
[  623.979748] usb 1-1.1: reset high-speed USB device number 3 using ci_hdrc
[  624.837695] PM: resume devices took 1.812 seconds
[  624.843810] Bluetooth: hci0: RTL: examining hci_ver=08 hci_rev=000d lmp_ver=08 lmp_subver=8723
[  624.848829] Bluetooth: hci0: RTL: rom_version status=0 version=2
[  624.946539] Bluetooth: hci0: RTL: loading rtl_bt/rtl8723d_fw.bin
[  624.946752] Bluetooth: hci0: RTL: loading rtl_bt/rtl8723d_config.bin
[  624.952642] OOM killer enabled.
[  624.959101] Bluetooth: hci0: RTL: cfg_sz 14, total sz 32430
[  624.962075] Restarting tasks ... done.
[  624.976380] random: crng reseeded on system resumption
[  624.981629] PM: suspend exit
```

### 2.2 GPIO Wake-up

The OKMX93xx-C / OKMX91xx-C development board has a user button. Taking this button as an example, modify the device tree as follows:

> **Note:** Confirm the device tree in use according to **OKMX9352 Linux 6.1.36 Kernel and Device Tree Modification**.

```plain
        keys {
                compatible = "gpio-keys";
                pinctrl-names = "default";
                pinctrl-0 = <&pinctrl_gpio_key>;

                key1 {
                        label = "key1";
                        linux,code = <103>;
                        debounce-interval = <20>;
                        gpios = <&gpio3 27 GPIO_ACTIVE_LOW>;
                        gpio-key,wakeup;
                };
        };
```

After modification, rebuild and update the device tree; you can then wake the system with the button:

```plain
root@ok-mx93:~# echo mem > /sys/power/state
[ 3878.627891] PM: suspend entry (deep)
[ 3878.634374] Filesystems sync: 0.002 seconds
[ 3878.639241] Freezing user space processes
[ 3878.645227] Freezing user space processes completed (elapsed 0.001 seconds)
[ 3878.652220] OOM killer disabled.
[ 3878.655436] Freezing remaining freezable tasks
[ 3878.661152] Freezing remaining freezable tasks completed (elapsed 0.001 seconds)
[ 3878.668576] printk: Suspending console(s) (use no_console_suspend to debug)
[ 3878.684602] imx-dwmac 428a0000.ethernet eth1: FPE workqueue stop
[ 3878.782805] fec 42890000.ethernet eth0: Link is Down
[ 3878.783380] PM: suspend devices took 0.108 seconds
[ 3878.785916] Disabling non-boot CPUs ...
[ 3878.786314] psci: CPU1 killed (polled 0 ms)
[ 3878.787515] Enabling non-boot CPUs ...
[ 3878.787729] Detected VIPT I-cache on CPU1
[ 3878.787772] cacheinfo: Unable to detect cache hierarchy for CPU 1
[ 3878.787782] GICv3: CPU1: found redistributor 100 region 0:0x0000000048060000
[ 3878.787819] CPU1: Booted secondary processor 0x0000000100 [0x412fd050]
[ 3878.788083] CPU1 is up

[ 3879.431872] imx-dwmac 428a0000.ethernet eth1: configuring for phy/rgmii-id link mode
[ 3879.469623] imx-dwmac 428a0000.ethernet eth1: No Safety Features support found
[ 3879.469640] imx-dwmac 428a0000.ethernet eth1: IEEE 1588-2008 Advanced Timestamp supported
[ 3879.469854] imx-dwmac 428a0000.ethernet eth1: FPE workqueue start
[ 3879.747692] usb 1-1.1: reset high-speed USB device number 3 using ci_hdrc
[ 3880.605664] PM: resume devices took 1.816 seconds
[ 3880.608468] Bluetooth: hci0: RTL: examining hci_ver=08 hci_rev=000d lmp_ver=08 lmp_subver=8723
[ 3880.708439] OOM killer enabled.
[ 3880.709446] Bluetooth: hci0: RTL: rom_version status=0 version=2
[ 3880.711584] Restarting tasks ...
[ 3880.717628] Bluetooth: hci0: RTL: loading rtl_bt/rtl8723d_fw.bin
[ 3880.727770] done.
[ 3880.729721] random: crng reseeded on system resumption
[ 3880.732235] Bluetooth: hci0: RTL: loading rtl_bt/rtl8723d_config.bin
[ 3880.741325] Bluetooth: hci0: RTL: cfg_sz 14, total sz 32430
[ 3880.744019] PM: suspend exit
```
