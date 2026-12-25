# FCU2601 Troubleshooting guide

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## Industrial PC Does Not Boot

### 1. RUN LED Steady On, POWER LED Not Blinking

1. **No DEBUG output**: This has not been observed on the **new version**; if it occurs, report it to technical support.

   On the **old version**, this may be caused by power toggling, rapid power unplugging/replugging, or accidentally running `poweroff` or selecting shutdown in the GUI (the industrial PC does not support shutdown; simply disconnect power to turn it off).

   In this state, the SoM enters a powered-off state and the capacitor only powers the LED with very low consumption, so it takes a long time to discharge. Replugging the power supply will not recover it. Disconnect power from the industrial PC and wait for the capacitor to discharge.

   In special cases, contact a sales engineer or technical support for a fast-discharge method. **Discharge carries a risk of capacitor explosion and is not recommended unless necessary.**

2. **DEBUG output present**: Generally indicates hardware damage. Keep the DEBUG output and contact sales engineering and technical support.

### 2. POWER LED Steady On, RUN LED Blinking

The industrial PC has booted normally. Enter its console through SSH or the DEBUG serial port to confirm.

Troubleshooting: run `dmesg | grep edid` in a terminal to check for EDID read failures.

If EDID reading fails, there are two possible causes: (1) a faulty HDMI cable, or (2) the HDMI display itself has no EDID chip.

Try a different HDMI cable to rule out cause 1. (Some users judge a cable to be good because it lights up a screen on a PC, but HDMI cables differ in material and impedance, and the drive capability of a PC differs from that of the CPU's native HDMI interface. If forced output below still does not display properly, try another HDMI cable.)

**Note:** EDID is a chip in the display that stores supported resolution information.

Useful commands:

```text
# Check HDMI resolutions
cat /sys/class/drm/card0-HDMI-A-1/modes

# Force HDMI signal output on
echo on > /sys/class/drm/card0-HDMI-A-1/status
```
## Flashing Issues

Currently the FCU2601 unit supports SD card flashing only. Known cards that cannot complete flashing include:

1. Some JD Jingzao SD cards

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-troubleshooting-guide-en-root-en/1780276051816_b720f428_0751_4382_a023_ecb2e23d63f5.png)

2. Lenovo SD cards

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-troubleshooting-guide-en-root-en/1780279851667_dcc5eab4_6b84_4a60_bb37_f8548a996815.png)

## Interface Issues

### 1. DEBUG Serial Port

The DEBUG port on the industrial PC is actually RS232 routed to an RJ45 connector, not a network port; it is normal for its LED not to blink.

Customers can make a cable using the pinout below or buy a USB-to-RJ45 console cable.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-troubleshooting-guide-en-root-en/1758794314425_1500e538_39ce_4ac7_b983_e6eb7bd5f4e7.png)

### 2. Serial Ports

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-troubleshooting-guide-en-root-en/1758791565411_2ebfe33a_c66c_4cd6_a0de_c7f2fd9d8caf.png)

RS232 `T10/R10` and RS485 `A10/B10` are multiplexed; only one can be used at a time, and devices cannot be connected to both simultaneously.

### 3. DI & DO

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-troubleshooting-guide-en-root-en/1758794528294_74f668e9_440e_42ca_9237_359a87d71f6e.png)

DI is a dry contact and does not support external input; it can only connect to the COM connector on the industrial PC.

DO controls a relay switch and does not output a voltage level.

For detailed test methods, see the user manual.

### 4. Bluetooth

Although the FCU2601 uses a Wi-Fi + Bluetooth combo chip, Bluetooth was not included in the product design and is unavailable in hardware.

## Network Issues

### 1. Wi-Fi

On Ubuntu:

1. Connect via command line:

```text
root@FCU2601:~# nmcli dev wifi connect "forlinx-wlan" password "fl03123102650"
Device 'mlan0' successfully activated with '8b568cbb-157e-44e8-a5c5-4ac2faa8e430".
```
2. Connect through the GUI:

The same Wi-Fi SSID appears three times due to the driver. Connect to the second or third entry from the top for normal operation.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-troubleshooting-guide-en-root-en/1719213396934_b28eb5ba_4b17_4d53_82a3_23a61fccca63.jpeg)

### 2. Ethernet

1. On Buildroot, edit the traditional `/etc/network/interfaces`.
2. On Ubuntu, the network configuration file is `/etc/netplan/01-netcfg.yaml`.
3. The MAC addresses of `eth2` and `eth3` on the FCU2601 are not individually assigned and are the same on all devices. Change the MAC addresses when using multiple units on the same LAN.

### 3. 4G Module

The industrial PC supports EC200N, EC20, and EC25 modules by default.

**4G connectivity is affected by many factors and is not a stable internet option. We provide a daemon to improve uptime, but cannot guarantee 100% availability.** Configuration method: [https://forlinx-book.yuque.com/rh74yu/rkword/imakbwv3ehl1g1br](https://forlinx-book.yuque.com/rh74yu/rkword/imakbwv3ehl1g1br)

Troubleshooting when 4G cannot access the internet:

1. Run `lsusb` to check whether the 4G module is detected. If it is missing, this is a hardware issue; cross-test to determine whether the module or the industrial PC is at fault.
2. If `lsusb` shows the module, test with AT commands (usually `/dev/ttyUSB2`; check the actual node):

```text
root@FCU2601:~# busybox microcom /dev/ttyUSB2
AT		# Basic test: check communication between the 4G module and the industrial PC; no response indicates a hardware issue
OK
AT+CPIO		# An incorrect command returns ERROR; re-enter the correct command
ERROR
AT+CPIN?  # Check SIM card status
+CPIN: READY
AT+CSQ		# Check signal quality
+CSQ: 20,99
```
These are the most common AT commands. Press Ctrl+X to exit the 4G module's debug serial port and return to the system command line.

Possible `+CPIN` results:

| +CPIN: READY | Best state |
| --- | --- |
| +CPIN: SIM PIN | PIN code required |
| +CPIN: SIM PUK | PUK code required |
| +CPIN: NOT INSERTED | No SIM card detected |
| +CPIN: NOT READY | Other unknown error |

If this step is abnormal, check whether the account is suspended, the card is aged, an IoT card is locked, or the card is inserted backwards.

The correct orientation is the notched corner facing outward and the chip facing downward:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-troubleshooting-guide-en-root-en/1775714914227_15fdbcb8_6869_4218_bfaa_56d30e6468ac.png)

Signal strength (`rssi`) interpretation:

| RSSI Output | Meaning |
| --- | --- |
| 99 | Unknown or unavailable |
| 0 or 1 | Very poor signal |
| 2 - 10 | Basically unusable |
| 10 - 20 | Barely usable, very unstable |
| 20 - 30 | Good signal |
| 31 | Excellent signal |

**Notes:**

1. On Ubuntu, some customers configure Ethernet and 4G at the same time, using Ethernet as the SSH debug port without internet access, but the netplan configuration assigns the default gateway to the Ethernet interface. As a result, the default gateway cannot reach the internet while specifying the 4G interface works:

```text
root@FCU2601:~# ping 223.5.5.5
ping: connect: Network is unreachable
root@FCU2601:~# ping -I usb0 223.5.5.5
PING 223.5.5.5 (223.5.5.5) from 192.80.37.52 usb0: 56(84) bytes of data.
64 bytes from 223.5.5.5: icmp_seq=1 ttl=51 time=18.6 ms
64 bytes from 223.5.5.5: icmp_seq=2 ttl=51 time=19.5 ms
64 bytes from 223.5.5.5: icmp_seq=3 ttl=51 time=24.9 ms
64 bytes from 223.5.5.5: icmp_seq=4 ttl=51 time=18.6 ms
```
To fix this, edit the netplan configuration file, remove the `gateway` property, and add a specific route for `eth0`:

```text
root@FCU2601:~# cat /etc/netplan/01-netcfg.yaml
network:
        ethernets:
                eth0:
                        addresses: [172.20.2.163/24]
                        nameservers:
                                addresses: [223.5.5.5,8.8.8.8]
                        routes:
                            - to: 192.168.0.1/24
                              via: 0.0.0.0
                              metric: 100
                eth1:
                        dhcp4: true
        version: 2
```
## Development Environment

The environment is the same as for OK3568.

1. **Linux**: Download our standard Ubuntu 18.04 development environment or set up Ubuntu 18.04 directly. The cross-compilation toolchain can be our provided `host.tar` or configured from the OK3568 4.19.206 Buildroot source. See section 4.5 of the OK3568 compilation manual ("Compiling and Running Applications"): [3568 4.19.206 Buildroot Compilation Manual](https://forlinx-book.yuque.com/rh74yu/ok3568/ggdcgoc2ku8kw8eg)

2. **Forlinx Desktop 20.04**: No cross-compilation toolchain is provided for Ubuntu; we normally recommend installing one on the industrial PC and developing directly on it. For large programs where compiling on the industrial PC is slow, the method below lets you use a PC's computing power to compile from the command line (no GUI).

   Environment: any Ubuntu environment in theory; Ubuntu 18.04, 20.04, and 22.04 have been tested.

   Principle: unpack our `update.img` with a tool to obtain the file system from the firmware ([FCU2601 Firmware Modification Method](https://forlinx-book.yuque.com/rh74yu/rkword/tq7wp2vh4gtza2p8)), then run the ARM64 file system under QEMU to compile large programs using the PC's computing power ([Compiling ARM64 Programs in a Virtual Machine](https://forlinx-book.yuque.com/rh74yu/ok3568/meyurvv8hzg8v1kr)).

## Modifying the Default Image

**Background:** A customer has deployed the runtime environment or made configurations on one industrial PC and wants to save these changes into `update.img` so every unit has the same configuration without manual deployment.

1. Unpack and repack `update.img` using [FCU2601 Firmware Modification Method](https://forlinx-book.yuque.com/rh74yu/rkword/tq7wp2vh4gtza2p8).
2. Push and incrementally synchronize the file system image from the industrial PC to the virtual machine over the network using [rsync Incremental Synchronization Configuration](https://forlinx-book.yuque.com/rh74yu/rkword/rosra46krfav2k83).

Repacking the images into `update.img` synchronizes the industrial PC's changes into the firmware.
