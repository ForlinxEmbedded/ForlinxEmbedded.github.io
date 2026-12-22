# OK3588 Buildroot 5.10.209 Adapting the SCM2625 Wi-Fi Module

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 14/10/2026 | V1.0 | Initial release |

## Attachments

[JINJIHU_SCM2625A_V2.1.2-V18-R5.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/60826624/1792130687635-ad10fcb2-1547-4b3a-aa7f-13ab140a126a.zip)

[0023-scm2625-wifi-module-adaptation.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1792130717031-fe1e2968-d1d6-426b-9535-6e374b57cd1c.patch)

## Overview

This manual describes porting the driver source code in the OK3588 Buildroot 5.10.209 environment, together with the corresponding firmware, to enable Wi-Fi and Bluetooth functions on the board.

## Source Code Configuration

The source configuration stage can follow the steps below, or you can directly apply the patch from the attachment and compile the modules and kernel.

### Kernel Protocol Stack Configuration

```text
./build.sh kconfig
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1791946305003_fde0d1f3_0332_4249_9791_ed02b5f030ac.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1791946270809_613f54ec_57c0_47d0_adc8_385cfc0e0335.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1791946288958_2cb8a051_3acc_4f31_a394_4dd800d1e4e2.png)

After saving, you can check whether the modification was successful.

```text
forlinx@ubuntu:~/OK3588-linux-source$ grep -E "CFG80211|MAC80211" OK3588-linux-source/kernel/arch/arm64/configs/OK3588-C-linux_defconfig
CONFIG_CFG80211_DEBUGFS=y
CONFIG_MAC80211_DEBUGFS=y
```

Open `OK3588-linux-source/kernel/arch/arm64/configs/OK3588-C-linux_defconfig`, find the `CONFIG_MAC80211_DEBUGFS=y` entry just added, and add below it:

```text
CONFIG_CFG80211=m
CONFIG_MAC80211=m
```

## Copying the Complete Driver Source into the Kernel `drivers` Directory

Create the `drivers/net/wireless/senscomm/scm2625` folder and place the driver source code (see attachment `JINJIHU_SCM2625A_V2.1.2-V18-R5.zip`) in this folder.

Modify `pcie.c` and `usb.c` in the driver source `JINJIHU_SCM2625A_V2.1.2-V18-R5`.

At the module declaration in `pcie.c` and `usb.c`, add a namespace import macro. Find `module_init / module_exit / MODULE_LICENSE` in both files and add the following line nearby:

```text
MODULE_IMPORT_NS(VFS_internal_I_am_really_a_filesystem_and_am_NOT_a_driver);
```

Otherwise, an error will occur during compilation.

## Adding the Driver Kconfig File under `/senscomm`

```text
cd kernel/drivers/net/wireless/senscomm
vim Kconfig
```

```text
# SPDX-License-Identifier: GPL-2.0-only
config WLAN_VENDOR_SENSCOMM
    bool "Senscomm devices"
    default y
    help
      If you have a wireless card belonging to this class, say Y.
      Note that the answer to this question doesn't directly affect the
      kernel: saying N will just cause the configurator to skip all the
      questions about these cards. If you say Y, you will be asked for
      your specific card in the following questions.

if WLAN_VENDOR_SENSCOMM
source "drivers/net/wireless/senscomm/scm2625/Kconfig"
endif # WLAN_VENDOR_SENSCOMM

```

## Adding the Driver Makefile File under `/senscomm`

```text
mkdir kernel/drivers/net/wireless/senscomm/Makefile
vim Makefile
```

```text
# SPDX-License-Identifier: GPL-2.0-only
obj-$(CONFIG_WLAN_VENDOR_SENSCOMM) += scm2625/
```

## Loading the senscomm Configuration from the Upper-Level Kconfig

```text
vi kernel/drivers/net/wireless/Kconfig

source "drivers/net/wireless/senscomm/Kconfig"  # add at the end of the file
```

## Modifying the Driver's Parent Directory Makefile

```text
vi kernel/drivers/net/wireless/Makefile

obj-$(CONFIG_WLAN_VENDOR_SENSCOMM) += senscomm/  # end of the vendor section

```

## Adding the Driver Kconfig under `scm2625`

```text
cd scm2625
vim Kconfig
```

```text
# SPDX-License-Identifier: GPL-2.0-only
config SCM
    tristate "Senscomm wireless support (mac80211 stack)"
    depends on MAC80211
    help
      SCM2625 PCIe/USB wireless devices.

```

## Open `menuconfig` and Confirm the Senscomm Menu Appears

Device Drivers ---> Network device support ---> Senscomm wireless support (mac80211 stack)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1791946236762_27d8885f_2d43_4f0d_b292_dbce767db0ad.png)

`[*] Senscomm devices` corresponds to `CONFIG_WLAN_VENDOR_SENSCOMM=y`.

It is recommended to select **M** for the `Senscomm wireless support (mac80211 stack)` option, so it is compiled as a `.ko` module for easier debugging.

```text
grep -E "WLAN_VENDOR_SENSCOMM|CONFIG_SCM" .config

# output
CONFIG_WLAN_VENDOR_SENSCOMM=y
CONFIG_SCM=m
```

After modification, compile the modules with `./build.sh modules` and the kernel with `./build.sh kernel`.

After compilation,

transfer the `.ko` files (`scm-btusb.ko`, `scm2625-pcie.ko`) under `kernel/drivers/net/wireless/senscomm/scm2625` to the board;

transfer all `.bin` files (`scm2020.bin`, `wise-pcie-wifi-usb-bt-A1_ram.bin`) under `kernel/drivers/net/wireless/senscomm/scm2625/firmware/` to the board.

## Board Side

### Placing the `.ko` and `.bin` Files in the Appropriate Directories

```text
root@ok3588-buildroot:/# mkdir -p /lib/modules/5.10.209/kernel/drivers/net/wireless/senscomm/scm2625
root@ok3588-buildroot:/# cd /run/media/sda1/wifi_2625/
root@ok3588-buildroot:/run/media/sda1/wifi_2625# ls
firmware  scm-btusb.ko  scm2625-pcie.ko
root@ok3588-buildroot:/run/media/sda1/wifi_2625# cp scm-btusb.ko  /lib/modules/5.10.209/kernel/drivers/net/wireless/senscomm/scm2625
root@ok3588-buildroot:/run/media/sda1/wifi_2625# cp scm2625-pcie.ko /lib/modules/5.10.209/kernel/drivers/net/wireless/senscomm/scm2625
root@ok3588-buildroot:/run/media/sda1/wifi_2625# cd firmware/
root@ok3588-buildroot:/run/media/sda1/wifi_2625/firmware# cp scm2020.bin /lib/firmware/senscomm/
root@ok3588-buildroot:/run/media/sda1/wifi_2625/firmware# cp wise-pcie-wifi-usb-bt-A1_ram.bin /lib/firmware/senscomm/
```

## Creating a Symbolic Link

The firmware name the driver wants to load is **wise-pcie.bin**, but the actual file in the directory is `wise-pcie-wifi-usb-bt-A1_ram.bin`. The names do not match, so the kernel cannot find it.

```text
root@ok3588-buildroot:/lib/firmware/senscomm# ln -s wise-pcie-wifi-usb-bt-A1_ram.bin wise-pcie.bin
root@ok3588-buildroot:/lib/firmware/senscomm# ls -l /lib/firmware/senscomm
total 404
-rwxr-xr-x 1 root root   7456 Jan  1  1970 scm2020.bin
-rwxr-xr-x 1 root root 404308 Jan  1  1970 wise-pcie-wifi-usb-bt-A1_ram.bin
lrwxrwxrwx 1 root root     32 Jan  1 08:03 wise-pcie.bin -> wise-pcie-wifi-usb-bt-A1_ram.bin
```

## Loading the Modules

Load the `scm-btusb.ko` and `scm2625-pcie.ko` modules.

```text
root@ok3588-buildroot:/# insmod /lib/modules/5.10.209/kernel/drivers/net/wireless/senscomm/scm2625/scm2625-pcie.ko
[   36.349011] scm80211: loading scm2020_2
[   36.349916] scm80211: loading scm2020
[   36.350734] scm2625-pcie 0004:41:00.0: Senscomm wireless device: 0004:41:00.0, build time=2026.07.15 11:22
[   36.350756] scm2625-pcie 0004:41:00.0: aspm have disabled as default
[   36.350805] scm2625-pcie 0004:41:00.0: enabling device (0000 -> 0002)
[   36.350986] scm2625-pcie 0004:41:00.0: h2t[0] ioaddr ffffffc00f7fffc0, target addr 200fffc0
[   36.351007] scm2625-pcie 0004:41:00.0: h2t[1] ioaddr ffffffc00f7fff80, target addr 200fff80
[   36.351027] scm2625-pcie 0004:41:00.0: h2t[2] ioaddr ffffffc00f7fff40, target addr 200fff40
[   36.351046] scm2625-pcie 0004:41:00.0: h2t[3] ioaddr ffffffc00f7fff00, target addr 200fff00
[   36.351065] scm2625-pcie 0004:41:00.0: h2t[4] ioaddr ffffffc00f7ffec0, target addr 200ffec0
[   36.351083] scm2625-pcie 0004:41:00.0: h2t[5] ioaddr ffffffc00f7ffe80, target addr 200ffe80
[   36.351102] scm2625-pcie 0004:41:00.0: h2t[6] ioaddr ffffffc00f7ffe40, target addr 200ffe40
[   36.351123] scm2625-pcie 0004:41:00.0: h2t[7] ioaddr ffffffc00f7ffe00, target addr 200ffe00
[   36.351142] scm2625-pcie 0004:41:00.0: t2h[0] ioaddr ffffffc00f7ffdc0, target addr 200ffdc0
[   36.351160] scm2625-pcie 0004:41:00.0: t2h[1] ioaddr ffffffc00f7ffd80, target addr 200ffd80
[   36.351180] scm2625-pcie 0004:41:00.0: t2h[2] ioaddr ffffffc00f7ffd40, target addr 200ffd40
[   36.351200] scm2625-pcie 0004:41:00.0: t2h[3] ioaddr ffffffc00f7ffd00, target addr 200ffd00
[   36.351220] scm2625-pcie 0004:41:00.0: pcie_endpoint_init success
[   36.351541] scm2625-pcie 0004:41:00.0: bp_base=0000000015935be8, last_bp_base=200f4000, mem_base=000000001c85581b, ep_memp_base=20000000
[   36.358643] scm2625-pcie 0004:41:00.0: Version info: 2022.03.31
[   36.358655] scm2625-pcie 0004:41:00.0: Driver version info: JINJIHU_SCM2625A_V2.1.2-V18-R5 Change time: 2026.07.15 11:22
[   36.358664] scm2625-pcie 0004:41:00.0: e33daf60798a1298f2a0fe6bcc1ceb597f8ae1c6
[   36.361500] scm2625-pcie 0004:41:00.0: downloading wise senscomm/wise-pcie.bin (404308 bytes)
[   36.526822] vbus5v0_typec0: disabling
[   37.326502] scm2625-pcie 0004:41:00.0: scm80211_pcie_start_wise crc cal by ca7 0x114e900e cal by driver 0x114e900e
[   37.326896] scm2625-pcie 0004:41:00.0: scm80211_pcie_start_wise boot flow
[   37.327946] scm2625-pcie 0004:41:00.0: wise boot success!
[   37.353022] scm2625-pcie 0004:41:00.0: scm80211_soc_init: WLAN_MCU_CFG=0x1001a017
[   37.393215] scm2625-pcie 0004:41:00.0: scm80211_alloc_hw: WLAN interface#0
[   37.397874] mcode00000000: 23 a0 e7 10 03 a7 07 10 05 46 13 67 c7 03 23 a0  #........F.g..#.
[   37.397968] mcode00000010: e7 10 23 80 c7 14 23 80 c7 1c 82 80 41 11 a5 67  ..#...#.....A..g
[   37.398054] mcode00000020: 26 c2 83 a4 47 10 06 c6 22 c4 93 f7 04 01 63 9e  &...G...".....c.
[   37.398140] mcode00000030: 07 10 93 f7 04 02 63 92 07 10 93 f7 14 00 63 9c  ......c.......c.
[   37.398574] scm2020 scm2020.0: probed dbdc=FALSE, rf=000000002702a59c, name=scm2020, devid=0, (board id=1)
[   37.513366] scm2020 scm2020.0: scm2020_probe: devid=0 radio=000000005c0b9b34 name=scm2020 PATH-B
[   37.513372] scm2020 scm2020.0: scm2020_probe: devid=0 radio=00000000ec6dcc3e name=scm2020 PATH-A
[   37.513399] ieee80211 phy0: phy_attach_rf: devid=0 phy->chain=0 phy->radio=000000005c0b9b34 devname=scm2020 146
[   37.513404] ieee80211 phy0: phy_attach_rf: devid=0 phy->chain=1 phy->radio=00000000ec6dcc3e devname=scm2020 146
[   37.513407] ieee80211 phy0: successfully attached RF scm2020.0
[   37.514493] ieee80211 phy0: Selected rate control algorithm 'scm80211_rc'
[   37.516185] scm2625-pcie 0004:41:00.0: backup 50 0x8b7005
[   37.516210] scm2625-pcie 0004:41:00.0: backup 54 0xfe650040
[   37.516227] scm2625-pcie 0004:41:00.0: backup 58 0x0
[   37.516244] scm2625-pcie 0004:41:00.0: backup 5c 0x0
[   37.516261] scm2625-pcie 0004:41:00.0: bar0: [mem 0xf4320000-0xf432ffff], base=0xffffffc00dc80000
[   37.516279] scm2625-pcie 0004:41:00.0: bar1: [mem 0xf4300000-0xf431ffff], base=0xffffffc00de20000
[   37.516295] scm2625-pcie 0004:41:00.0: bar2: [mem 0xf4330000-0xf433ffff], base=0xffffffc00dcb0000
[   37.516310] scm2625-pcie 0004:41:00.0: bar3: [mem 0xf4200000-0xf42fffff], base=0xffffffc00f700000
[   37.516324] scm2625-pcie 0004:41:00.0: bar4: [mem 0xf4340000-0xf4340fff], base=0xffffffc00b41d000
[   37.516337] scm2625-pcie 0004:41:00.0: ep bar3 mem base addr=20000000
[   37.516351] scm2625-pcie 0004:41:00.0: ep bar4 backplane addr=40111000
[   37.516365] scm2625-pcie 0004:41:00.0: ep: num_atu=64, page_size=2000000, page_shift=25
[   37.516378] scm2625-pcie 0004:41:00.0: ep: elbi offset=00000d00
[   39.100044] usb 2-1.2: new high-speed USB device number 3 using ehci-platform
[   39.201796] usb 2-1.2: New USB device found, idVendor=3464, idProduct=2020, bcdDevice= 5.04
[   39.201839] usb 2-1.2: New USB device strings: Mfr=1, Product=2, SerialNumber=0
[   39.201854] usb 2-1.2: Product: SCM2625 BT 5.2 network adapter
[   39.201869] usb 2-1.2: Manufacturer: Senscomm Semiconductor, Inc.

root@ok3588-buildroot:/# insmod /lib/modules/5.10.209/kernel/drivers/net/wireless/senscomm/scm2625/scm-btusb.ko
[   52.613216] Bluetooth: btusb_probe
[   52.613216]
[   52.613817] usbcore: registered new interface driver scm-btusb


```

After loading, the `wlan0` node can be seen.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1791882579194_227a1c34_651f_4923_8cea_e7c26729190d.png)

## Testing

### Wi-Fi Test

STA

```text
root@ok3588-buildroot:/# fltest_wifi.sh -i wlan0 -s  forlinx-wlan -p fl03123102650
ifconfig: SIOCGIFFLAGS: No such device
wifi wlan0
ssid forlinx-wlan
pasw fl03123102650
waiting...
[  631.411011] wlan0: authenticate with a2:5f:02:9b:49:cb
[  631.413197] wlan0: send auth to a2:5f:02:9b:49:cb (try 1/3)
[  631.416898] wlan0: authenticated
[  631.420359] wlan0: associate with a2:5f:02:9b:49:cb (try 1/3)
[  631.437956] wlan0: RX AssocResp from a2:5f:02:9b:49:cb (capab=0x11 status=0 aid=13)
[  631.462471] wlan0: associated
[  631.474077] IPv6: ADDRCONF(NETDEV_CHANGE): wlan0: link becomes ready
[  631.490163] wlan0: Limiting TX power to 23 (23 - 0) dBm as advertised by a2:5f:02:9b:49:cb
udhcpc: started, v1.36.1
udhcpc: broadcasting discover
udhcpc: broadcasting select for 10.10.23.14, server 10.10.23.254
udhcpc: lease of 10.10.23.14 obtained from 10.10.23.254, lease time 1800
deleting routers
adding dns 119.29.29.29
adding dns 114.114.114.114
Finshed!
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1791882883767_53fbc148_a1c6_45e6_b131_6bb092a1afdc.png)

AP

```text
root@ok3588-buildroot:/# ip link set wlan0 down
root@ok3588-buildroot:/# iw dev wlan0 del
root@ok3588-buildroot:/# iw phy phy0 interface add uap0 type managed
root@ok3588-buildroot:/# ip link set uap0 up
[ 1299.457612] ieee80211 phy0: [PHY] scm80211_phy_start: enable phy#0
[ 1299.457661] ieee80211 phy0: [PHY] scm80211_phy_start: enable phy#1
root@ok3588-buildroot:/# ifconfig uap0 192.168.0.72 netmask 255.255.255.0
root@ok3588-buildroot:/# fltest_hostapd.sh
killall: hostapd: no process killed
Stopping dnsmasq: FAIL
Starting dnsmasq: HT (IEEE 802.11n) with WPA/WPA2 requires CCMP/GCMP to be enabled, disabling HT capabilities
OK
root@ok3588-buildroot:/# [ 1352.872817] IPv6: ADDRCONF(NETDEV_CHANGE): uap0: link becomes ready
uap0: interface state UNINITIALIZED->ENABLED
uap0: AP-ENABLED

root@ok3588-buildroot:/# uap0: STA e6:7b:0e:cf:b6:b1 IEEE 802.11: authenticated
uap0: STA e6:7b:0e:cf:b6:b1 IEEE 802.11: authenticated
uap0: STA e6:7b:0e:cf:b6:b1 IEEE 802.11: associated (aid 1)
uap0: AP-STA-CONNECTED e6:7b:0e:cf:b6:b1
uap0: STA e6:7b:0e:cf:b6:b1 WPA: pairwise key handshake completed (WPA)
uap0: EAPOL-4WAY-HS-COMPLETED e6:7b:0e:cf:b6:b1
uap0: STA e6:7b:0e:cf:b6:b1 WPA: group key handshake completed (WPA)


```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1792027084728_a401fc79_3c71_4fa1_bb82_7b33f4e5c674.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1792027075126_30ae8d9b_9133_4d95_a8bb_8960a5b49ea9.png)

### Bluetooth Test

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1791946181030_809d8b65_3353_4f48_b6d6_756187f09c2a.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1791946158665_b5cad3ca_8e85_431d_aabb_ac93e8c403ad.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1791946202089_b9f367a1_f84b_46de_a29a_5796bd74b77b.png)

File transfer

Modify the script

```text
vi /etc/init.d/S98Bluez_init
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1792029201354_cfc515a3_784c_4545_b1e8_397e687fdc82.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1792031398011_811b3a97_af5d_4bd5_833e_a37ed79544d6.jpeg)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1792031405356_054a1be3_23c7_4747_9451_98ebc08af6c9.jpeg)

Active mode

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1792031865335_545184a0_c98f_4cec_b47f_39320541fc03.png)

Transferring files from the board to the phone

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1792033028987_2023bc5b_8597_461f_98bc_d026cb479732.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-scm2625-wifi-module-en/1792033163533_5cd175d8_e02b_43d9_9b55_74647ee568bc.png)
