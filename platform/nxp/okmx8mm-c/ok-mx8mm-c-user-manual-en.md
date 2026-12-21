# Linux 6.1.36_User Manual_V1.1

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without prior written permission from the company. Violators will be held legally responsible.

Forlinx respects the copyrights of graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable operating system and application licensing fees must be calculated or declared separately by the responsible party or its representatives.

## Revision History

|    Date    | Manual Version | SoM Version | Carrier Board Version | Revision History                                             |
| :--------: | :------------: | :---------: | :-------------------: | ------------------------------------------------------------ |
| 03/01/2025 |      V1.0      |    V1.0     |         V3.1          | Initial release of the OK-MX8MM-C Linux User Manual          |
| 24/12/2025 |      V1.1      |    V1.0     |         V3.1          | 1. Added display switching (Section 2.6); <br />2. Updated system information query (Section 4.1) |

## Overview

This manual describes the product interfaces, functional tests, system image programming procedures, and troubleshooting. Command annotations are provided where necessary. For kernel and application compilation and development environment setup, refer to the *OK-MX8MM-C Linux User Compilation Guide* provided by Forlinx.

This manual contains seven chapters:

- Chapter 1 — Hardware interfaces, kernel driver paths, supported flashing and boot methods, and reference documentation.
- Chapter 2 — Login via serial console or over the network.
- Chapter 3 — Desktop and Qt GUI function tests.
- Chapter 4 — Command-line function tests.
- Chapter 5 — Multimedia tests, including camera playback and hardware video encoding/decoding.
- Chapter 6 — Replacing the boot logo, auto-starting applications, enabling the watchdog in U-Boot, and a TFTP example.
- Chapter 7 — Flashing images to storage devices, with guidance on selecting the method for your setup.

The following conventions are used throughout this manual:

| Format | Meaning |
| :---: | --- |
| **Note** | Important information that requires careful attention |
| 📚 | Additional notes for a test section |
| 🛤️ | A file or directory path |
| <font style="color:blue;">Blue text</font> | Commands to be entered manually at the command line |
| <font style="color:black;">Black text</font> | Serial console output after a command is entered |
| **<font style="color:black;">Bold black text</font>** | Key information in serial console output |
| // | Explanation of a command or of output text |
| user@host | `forlinx@ubuntu`: Ubuntu development-environment account; identifies the environment in which an operation is performed |

Example: insert a TF card and list the mount points with `ls`.

```plain
root@okmx8mm:~# ls /run/media/                                  // list files in this directory
boot-mmcblk1p1  mmcblk2p1
```

- `root@okmx8mm`: user `root` on host `okmx8mm`; operations are performed as root on the development board.
- `//`: explanatory comment; do not enter it.
- <font style="color:blue;">`ls`</font>: blue text indicates a command to be entered manually.
- **`boot-mmcblk1p1`**: output produced by the command; bold text marks key information, here the TF card mount point.

## Application Scope

This manual applies primarily to the OK-MX8MM-C running Linux 6.1.36. It may serve as a reference for other platforms, but platform-specific adaptations are the responsibility of the user.

## 1. Hardware and Software Overview

The OK-MX8MM-C consists of a system-on-module (SoM) and a carrier board based on the NXP i.MX 8M Mini processor with four Arm® Cortex®-A53 cores. The industrial-grade processor operates at up to 1.6 GHz; the commercial-grade processor operates at up to 1.8 GHz.

The SoM includes 2 GB of DDR4 memory and 8 GB of eMMC storage. The development board provides Ethernet, audio, TF card, MIPI, Wi-Fi, 4G, PCIe, and UART interfaces.

Board interface layout:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/OK_MX8MM_C_Board_Interfaces_EN.jpg" width="800" height="742" alt="Image">

📚 **Note:** 

- **Before software development, consult the hardware manual in `Hardware Materials\1-Manuals\` for product naming conventions and board configurations. Hardware specifications are not repeated here.**
- **Images built with the new SDK result in higher CPU power consumption and operating temperatures than those built with the previous SDK. Improve the thermal design when using the OK-MX8MM-C in high-temperature environments. The following tables compare power consumption.**

**Linux 6.1.36**

| No. | Test item | SoM (W) | Carrier Board (W) | Full Board incl. SoM (W) |
| :---: | :---: | :---: | :---: | :---: |
| 1 | Peak power, no-load boot | 3.14 | 1.32 | 4.46 |
| 2 | Idle power, no load | 1.36 | 1.19 | 2.55 |
| 3 | CPU + GPU + memory + eMMC stress test | 3.84 | 1.19 | 5.03 |
| 4 | 7-inch LCD + 4G + video decode | 2.09 | 4.96 | 7.05 |
| 5 | 7-inch LCD + 4G + video encode | 1.38 | 4.68 | 6.06 |
| 6 | 7-inch LCD + 4G + camera preview + video encode | 2.07 | 6.02 | 8.09 |
| 7 | Suspend | 0.11 | 0.49 | 0.6 |

**Linux 4.14.78**

| No. | Test item | SoM (W) | Carrier Board (W) | Full Board incl. SoM (W) |
| :---: | :---: | :---: | :---: | :---: |
| 1 | Peak power, no-load boot | 2.15 | 1.13 | 3.28 |
| 2 | Idle power, no load | 1.01 | 1.1 | 2.11 |
| 3 | CPU + GPU + memory + eMMC stress test | 3.22 | 0.93 | 4.15 |
| 4 | 7-inch LCD + 4G + video decode | 1.92 | 4.04 | 5.96 |
| 5 | 7-inch LCD + 4G + video encode | 1.02 | 4.2 | 5.22 |
| 6 | 7-inch LCD + 4G + camera preview + video encode | 1.61 | 6.03 | 7.64 |
| 7 | Suspend | 0.14 | 0.51 | 0.65 |

### 1.1 Linux 6.1.36 Software Resources

| Device | Driver source location in kernel | Device node |
| --- | --- | --- |
| Ethernet | drivers/net/ethernet/freescale/fec_main.c | /sys/class/net/eth0 |
| LCD backlight | drivers/video/backlight/pwm_bl.c | /sys/class/backlight/ |
| LED | drivers/leds/leds-gpio.c | /sys/class/leds/ |
| USB | drivers/usb/chipidea/ci_hdrc_imx.c | |
| 4G | drivers/net/usb/gobi_net | |
| TF card | drivers/mmc/host/sdhci-esdhc-imx.c | /dev/block/mmcblk1pX |
| UART | drivers/tty/serial/imx.c | /dev/ttymxc* |
| Watchdog | drivers/watchdog/imx2_wdt.c | /dev/watchdog |
| Wi-Fi | drivers/net/wireless/realtek/rtl8723DU_WiFi | wlan0 |
| Audio | sound/soc/codecs/nau8822.c | /dev/snd/ |
| ecSPI | drivers/spi/spi-imx.c | |
| FlexSPI | drivers/spi/spi-nxp-fspi.c | |
| I2C | drivers/i2c/busses/i2c-imx.c | /dev/i2c-* |
| PWM | drivers/pwm/pwm-imx27.c | /sys/class/pwm/ |
| GT928 touchscreen | drivers/input/touchscreen/goodix.c | /dev/input/event* |
| FT5x06 touchscreen | drivers/input/touchscreen/edt-ft5x06.c | /dev/input/event* |
| RTC | drivers/rtc/rtc-pcf8563.c | /dev/rtc0 |
| MIPI DSI | drivers/gpu/drm/imx/sec_mipi_dsim-imx.c | |
| MIPI CSI | drivers/media/platform/mxc/capture/mxc_mipi_csi.c | |
| OV5640 | drivers/media/platform/mxc/capture/ov5640_mipi_v2.c | /dev/videoX |
| Keys | drivers/input/keyboard/gpio_keys.c | /dev/input/eventX |
| PMIC | drivers/mfd/rohm-bd718x7.c | |
| PCIe | drivers/pci/controller/dwc/pci-imx6.c | |
| SAI | sound/soc/fsl/fsl_sai.c | |

### 1.2 Programming and Boot Configuration

The OK-MX8MM-C supports system programming via USB OTG or TF card and supports booting U-Boot from eMMC, TF card, or QSPI.

DIP switch location:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872395181_3b7f88b8_04a7_4e36_b849_533b68918ef7.png" width="800" height="411" alt="Image">

Boot DIP switch settings:

| **BOOT** | **1** | **2** | **3** | **4** | **5** | **6** | **7** | **8** | **1** | **2** | **3** | **4** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| eMMC boot | OFF | OFF | OFF | OFF | OFF | OFF | OFF | OFF | OFF | OFF | ON | OFF |
| TF card boot | OFF | ON | OFF | OFF | OFF | ON | ON | ON | ON | OFF | ON | OFF |
| QSPI boot | ON | OFF | ON | OFF | ON | OFF | OFF | OFF | ON | ON | ON | OFF |
| OTG programming | X | X | X | X | X | X | X | X | X | X | OFF | ON |

📚 **Notes:**

- **Set the DIP switches according to the boot-mode markings on the carrier board.**
- **`X` indicates that either ON or OFF is acceptable.**

For programming instructions, see Chapter 7, *System Flashing*.

## 2. Startup Guide

### 2.1 Power-On Preparation

The OK-MX8MM-C supports serial console and network access.
Prepare the following equipment before powering on the board:

- **12 V / 3 A DC power cable**
- **Debug serial cable; the debug UART on the board has a DB9 male connector (for serial login)**
- **Ethernet cable (for network login)**
- **Compatible display (optional)**


Verify that the DIP switches are set to the required boot mode (see Section 1.2).

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1796718195572_2.png" width="800" height="582" alt="Image">

### 2.2 Serial Console Login

#### 2.2.1 Login Procedure

📚 **Notes:**

- **Serial settings: 115200 baud, 8 data bits, 1 stop bit, no parity, no flow control.**
- **The default user is `root`. No password is required.**
- **Install a serial terminal emulator on the Windows PC.**

PuTTY is used here as an example.

1. Connect the board to the PC using a serial cable. In Device Manager, identify the assigned COM port.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1796718195572_3.png" width="800" height="560" alt="Image">

2. Open PuTTY, select the assigned COM port, and set the baud rate to 115200.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872396953_89cb3c31_c7e9_43a0_84bc_f59c71ea3a79.png)

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872397033_1cb75da7_9e49_4fbb_a3b2_ddd6da0b5da4.png" width="800" height="771" alt="Image">

3. Power on the board. Boot is complete when `Welcome to forlinx OK-MX8MM-C` appears. No login credentials are required.

#### 2.2.2 Serial Login Troubleshooting

If serial console access fails, follow the troubleshooting steps below.

**Issue 1: No Serial Console Output**

1. Verify that the DIP switches are set correctly.
2. Reopen the serial terminal.
3. Try a different serial cable.
4. If the issue persists, check the SoM heartbeat LED. If it is not blinking, the system may have failed to boot. Check the boot process or reprogram the system.

**Issue 2: Serial Console Input Failure**

1. Reopen the serial terminal.
2. Move the USB-to-RS232 adapter to another USB port on the PC, check the corresponding COM port in Device Manager, and reopen the terminal.
3. Try a different serial cable.

**Issue 3: Missing COM Port in Device Manager**

Install the serial port driver and try again.

### 2.3 Network Login

#### 2.3.1 Network Connection Test

📚 **Notes:**

- **The factory-default IP address of `eth0` is 192.168.0.232.**
- **The PC and the board must be on the same subnet for testing.**

Before attempting network login, use `ping` to verify connectivity between the PC and the board:

1. Connect the board to the PC using an Ethernet cable, then power on the board. After the kernel starts, the red SoM heartbeat LED blinks and the LINK LED on the PC Ethernet adapter flashes rapidly. The connection is ready for testing.
2. Disable the PC firewall and open the Run dialog.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1796718195572_6.png)

3. Open Command Prompt as an administrator and use `ping` to verify connectivity.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1796718195572_7.png)

A successful reply confirms network connectivity.

#### 2.3.2 SSH Server

📚 **Notes:**

- **The factory default SSH account is `root`, with no password.**
- **The factory-default IP address of `eth0` is 192.168.0.232.**
- **Files can be transferred with `scp`.**

Connect an Ethernet cable to the carrier board and run `udhcpc` to obtain an IP address.

```plain
root@okmx8mm:~# udhcpc 
udhcpc: started, v1.36.1
udhcpc: broadcasting discover
udhcpc: broadcasting select for 192.168.1.20, server 192.168.1.1
udhcpc: lease of 192.168.1.20 obtained from 192.168.1.1, lease time 86400
/etc/udhcpc.d/50default: Adding DNS 192.168.1.1
root@okmx8mm:~#
root@okmx8mm:~# ifconfig
eth0: flags=-28605<UP,BROADCAST,RUNNING,MULTICAST,DYNAMIC>  mtu 1500
        inet 192.168.1.20  netmask 255.255.255.0  broadcast 192.168.1.255
        inet6 2408:8207:78d1:40:a084:faff:fe40:6626  prefixlen 64  scopeid 0x0<global>
        inet6 fe80::a084:faff:fe40:6626  prefixlen 64  scopeid 0x20<link>
        ether a2:84:fa:40:66:26  txqueuelen 1000  (Ethernet)
        RX packets 7319  bytes 1951518 (1.8 MiB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 255  bytes 26333 (25.7 KiB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0

lo: flags=73<UP,LOOPBACK,RUNNING>  mtu 65536
        inet 127.0.0.1  netmask 255.0.0.0
        inet6 ::1  prefixlen 128  scopeid 0x10<host>
        loop  txqueuelen 1000  (Local Loopback)
        RX packets 321  bytes 470180 (459.1 KiB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 321  bytes 470180 (459.1 KiB)
        TX errors 0  dropped 0  overruns 0  frame 0
root@okmx8mm:~#
```

To access the board from a Windows PC, use PuTTY.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872397249_44d22c1c_59fb_42f6_8c35_cb6cff935a2e.png)

Click **Open**, then click **Accept** in the dialog shown below to access the login prompt.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872397314_3521d04e_f949_4f3c_80d7_7ab7ecc14b18.png)

```plain
login as: root
Last login: Mon Apr  1 06:03:08 2024
============================================================================================================
root@okmx8mm:~#
```

The OK-MX8MM-C supports file transfer over SCP. Upload syntax:

```plain
scp client-file server-username@server-ip:server-directory
```

For example, upload `/boot/Image` from the board to `/home/` on a server at 192.168.1.202:

```plain
root@okmx8mm:~# scp /run/media/mmcblk2p1/Image root@192.168.1.202:/home
The authenticity of host '192.168.1.202 (192.168.1.202)' can't be established.
ED25519 key fingerprint is SHA256:aQbCgB6SqZd/52HLjLguCNJTVf36kSqfDeOf5lx1fAk.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '192.168.1.202' (ED25519) to the list of known hosts.
root@192.168.1.202's password: 
Image                                                                                                                                                                                                                 100%   31MB  87.8MB/s   00:00    
root@okmx8mm:~# 
```

The SFTP service starts automatically at boot. Configure the board’s IP address before connecting to it as an SFTP server.

🛤️ Path: `OK-MX8MM-C (Linux)\Software Materials\3-Tools\FileZilla*`

Install FileZilla on the Windows PC and configure it as shown below. Choose **File → Site Manager**, add a new site named `8mm`, enter the correct host IP, set login type to **Normal**, user `root`, no password, and click **Connect**.

The following example shows file transfer using FileZilla.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1796718195572_10.png" width="800" height="637" alt="Image">

After connecting, files can be uploaded or downloaded.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1796718195572_111.png" width="800" height="638" alt="Image">

### 2.4 System Partitions

The following table lists the Linux eMMC partition layout:

| Device node | Offset | Size | Partition | Filesystem | Content |
| --- | --- | --- | --- | --- | --- |
| bootloader | 33K | 4 MB | mmcblk2boot0 | None | U-Boot image |
| env | 4M | 0x4000 | None | None | U-Boot environment variables |
| boot | 8M | 64 MB | mmcblk2p1 | VFAT | Kernel image and device tree |
| rootfs | 72M | Remaining eMMC capacity | mmcblk2p2 | Ext4 | Root filesystem |

Run `df -Th` to display disk usage. The factory-default output below is for reference only; actual values may vary.

```plain
root@okmx8mm:~# df -Th
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       6.7G  5.3G  1.1G  84% /
devtmpfs        669M  4.0K  669M   1% /dev
tmpfs           990M  5.4M  985M   1% /dev/shm
tmpfs           396M  9.1M  387M   3% /run
tmpfs           4.0M     0  4.0M   0% /sys/fs/cgroup
tmpfs           990M  8.0K  990M   1% /tmp
tmpfs           990M  228K  990M   1% /var/volatile
/dev/mmcblk2p1   64M   31M   33M  49% /run/media/mmcblk2p1
tmpfs           198M  8.0K  198M   1% /run/user/0
```

Run `free -m` to display memory usage. The example shows a board with no peripherals connected; actual values may vary.

```plain
root@okmx8mm:~# free -m
               total        used        free      shared  buff/cache   available
Mem:            1979         437        1319          20         331        1542
Swap:              0           0           0
```

### 2.5 System Shutdown

The board can generally be powered off directly. Do not disconnect power while data is being written or operations are in progress. Unexpected power loss may cause file corruption that requires firmware reprogramming. Run `sync` before disconnecting power to flush pending writes.

To restart the system, run `reboot`, press RESET, or cycle the power.

**Note: For end products based on this SoM, consider implementing power-failure protection to mitigate system faults caused by unexpected power loss.**

### 2.6 Display Switching

**Note: The U-Boot menu lists displays supported by Forlinx. Other displays require hardware and software adaptation. The OK-MX8MM-C provides a MIPI interface. HDMI and LVDS displays require a Forlinx MIPI-to-LVDS/HDMI adapter. Contact sales for availability.**

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1766557607445_345ef492_3110_4e8c_b7f3_94b753e70e0a.png)

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1766557553121_e15c71d2_fd32_4fca_978e_87c426b66801.png" width="800" height="543" alt="Image">

**MIPI-to-LVDS/HDMI Module**

The factory image supports the following display types through U-Boot:

| Screen type | Resolution |
| :---: | :---: |
| 7-inch MIPI | 1024×600 |
| HDMI output, 1080p | 1920×1080 |
| 10.1-inch LVDS | 1280×800 |

The default display is the 7-inch MIPI panel (1024 × 600). To use another supported display, select it from the U-Boot menu.

To change the display configuration in U-Boot:

Power on the board and hold down the space bar in the serial terminal to open the U-Boot menu.

```bash
-------------------------- 
0:reboot 
1:exit to shell 
2:MIPI7 
3:MIPI2HDMI 1080P 
4:MIPI2LVDS 1280x800 
5:MIPI2LVDS_LT9211 1280x800 
-------------------------- 
```

U-Boot menu options:

| No. | Function |
| :--- | :--- |
| 0 | Reboot the board |
| 1 | Exit to the command line |
| 2 | Select the 7-inch MIPI panel (1024×600) |
| 3 | Select HDMI output at 1080p (1920×1080); requires an LT8912 converter |
| 4 | Select the 10.1-inch LVDS panel (1280×800); requires an LT8912 converter |
| 5 | Select the 10.1-inch LVDS panel (1280×800); requires an LT9211 converter |

## 3. GUI and Qt Function Tests

📚 **Notes:**

- **This chapter applies only to systems using a display and the Qt filesystem.**
- **Before testing Qt functions, ensure that peripherals are connected correctly and the corresponding drivers are loaded. Complete the command-line tests in Chapter 4 first.**

🛤️ Qt test source path: `Software Materials\2-Images and Source\1-Source\OK-8MM-linux-sdk.tar.bz2*`

After extraction: `/OK-8MM-linux-sdk/appsrc_8mm/forlinx-qt`.

🛤️ Test program path in the board filesystem: `/usr/bin/fltest_qt_*`

This chapter describes how to test the board’s expansion interfaces using the Qt GUI. The test programs are reference examples and may require application-specific adaptation.

### 3.1 GUI Overview

The desktop after boot is shown below:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399004_07fec51d_b252_49f7_9d65_dd9456e13b49.png" width="800" height="468" alt="Image">

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399095_003e6b95_c261_43f3_b4e2_a521993a7ba4.png" width="800" height="473" alt="Image">

📚 **Note:** **Icon order may vary.**

### 3.2 Network Configuration Test

📚 **Notes:**

- **Only `eth0` is configured in STATIC mode at the factory.**
- **Settings are saved in the corresponding configuration files under `/etc/systemd/network/`, so they persist across reboots.**

Icon: ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399171_d0b312f9_0d6b_43b5_8040_cc692a63e664.png)

Open the network configuration application. It supports STATIC and DHCP modes.

#### Static Mode

Select STATIC, configure the IP address, subnet mask, gateway, and DNS as shown below, then click **Apply and Restart Network**.

| Parameter | Description |
| :---: | --- |
| interface | Network interface to configure |
| ip | IP address |
| netmask | Subnet mask |
| gateway | Default gateway |
| dns | DNS server |
| <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399254_d686e9b6_a3ca_48cf_8efc_bf97b08650dc.png" width="800" height="469" alt="Image"> | |

#### DHCP Mode

**Note: Use DHCP mode only on a network with a router that assigns IP addresses automatically.**

Select DHCP and the network interface, then click **Apply and Restart Network**. The interface restarts and obtains an IP address automatically.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399334_b344128f_539e_4c5a_a17e_034b2abd92cd.png" width="800" height="471" alt="Image">

Reboot the board to confirm that the network settings have taken effect.

### 3.3 OpenGL Test

Icon: ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399408_69a72aca_624e_41c8_bb41_45ef4251f3c0.png)

The OK-MX8MM-C supports OpenGL ES 2.0.

Click the icon to open the OpenGL test interface.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399480_26113ed7_5cc8_4a70_86e0_0683b8475096.png" width="800" height="470" alt="Image">

### 3.4 4G Test

Icon: ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399555_87856d3d_6d20_44a6_9154_4d59c55aad24.png)

This test uses the external EM20 4G module. With the board powered off, install the module and insert a SIM card in the correct orientation. Power on the board and launch the test application.

1. Click **connect**. Wait a few seconds for the application to establish the connection, obtain an IP address, and configure DNS.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399635_a351ba67_b664_4fd9_aa42_3abb017c8a03.png" width="800" height="468" alt="Image">

2. Click **ping** to run the test.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399697_bf1e557d_9a3d_4b45_b958_ad02c415b316.png" width="800" height="467" alt="Image">

### 3.5 UART Test

Icon: ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399768_2a297986_94e0_4498_9a91_caee22312bfe.png)

This test uses UART3 (`ttymxc2`) on the carrier board. Refer to the schematic and connect the TX and RX pins (PIN3 and PIN8) to perform a loopback test.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399828_21e36371_4e6a_4cfd_9671_5eb15aabbb0f.png)

1. Click the UART test icon to open the application, then click the gear icon in the upper-left corner and configure the serial port as shown below.

   | Parameter | Description |
   | :---: | --- |
   | Select Serial Port | Serial port to use (`ttymxc2`) |
   | BaudRate | Baud rate (115200) |
   | Data bits | Data bits (8) |
   | Parity | Parity (none) |
   | Stop bits | Stop bits (1) |
   | Flow control | Flow control (none) |
   | <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399907_710bbdc2_cca7_434b_b971_d146d805218e.png" width="800" height="467" alt="Image"> | |

2. Configure the serial parameters, then click the connect button in the upper-left corner to enable data transmission and reception.
3. Click the black terminal area to open the virtual keyboard. Enter data and press Enter. The two identical lines represent the transmitted and received data, confirming loopback operation.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872399987_9f736f6f_90cc_4ae8_8c92_68fccdb7c6a2.png" width="800" height="467" alt="Image">

**Note: Data entered using the virtual keyboard appears in the test window only after Enter is pressed.**

### 3.6 Wi-Fi Test

📚 **Note:** **The OK-MX8MM-C SoM uses an RTL8723DU chip.**

The **WIFI** utility tests Wi-Fi station (STA) mode.

1. Click the icon ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872400066_ad8e011b_7a99_4204_b702_9d859b500dc4.png) to open the test interface. Select the module from the drop-down list, enter the router SSID in the SSID field, enter the router password in the PAWD field, and click **connect** to join the Wi-Fi network.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872400156_8ff2ca93_05bf_4580_a4d5_299a4fe5dd58.png" width="800" height="468" alt="Image">

2. After connecting, set the IP address and click **ping** for a network test.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872400245_d5eb5fe0_9aa2_4ceb_aca7_b2baa25abf51.png" width="800" height="469" alt="Image">

### 3.7 RTC Test

**Note: Verify that the coin-cell battery is installed and its voltage is within the normal range.**

Icon: ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872400322_16ecb0f4_681a_4cfb_ae35_6e54a1ad04c2.png)

This test verifies that the RTC retains the time after a power cycle.

Run the RTC application to view or set the system time:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872400382_7a39f64b_b515_496f_9058_fa0f1ea2e795.png" width="800" height="468" alt="Image">

Click **set** to adjust the time and **save** to store it. Power off the board, wait, then power it on and reopen the RTC application. Verify that the retained time is correct.

### 3.8 Watchdog Test

Icon: ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872400460_e64bb003_d3fd_4430_bf73_f699a6786b30.png)

Use the watchdog test application to verify watchdog operation.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872400527_c9516f43_fb41_4a5b_8b32_a533afacacdc.png" width="800" height="468" alt="Image">

Select **feed dog** and click **open watchdog**. The application periodically services the watchdog, preventing a system reset.

Clear **feed dog** and click **open watchdog**. The application stops servicing the watchdog. A system reset after approximately 10 seconds confirms watchdog operation.

### 3.9 Ping Test

Icon: ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872400609_fa32af81_5830_4b67_afa0_d6e400ef9d56.png)

The **Ping** application provides a graphical interface for the `ping` command.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872400689_ae839e08_abb0_4dc9_a7c8_f7bb1b811e85.png" width="800" height="468" alt="Image">

Enter the target IP address in the **hostname** field. Configure `eth0` for external network access first. Click **ping** to display the result, **stop** to end the test, and **clear** to empty the result window.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872400769_b2aec285_ee21_4770_b6a3_25421c1d63df.png" width="800" height="468" alt="Image">

The output confirms network connectivity.

### 3.10 Camera Test

Icon: ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872400854_e5e32526_870b_4722_af91_327111805974.png)

Click the icon to open the camera test application and connect a USB camera.

**Notes:**

- **The Qt application supports USB UVC cameras only. Testing an OV5640 MIPI camera requires modifying the Qt application source code; no example is provided.**
- **To test the OV5640 MIPI camera, use the command-line procedure in Section 5.6.**

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872400919_9d86ad4e_fe8d_48c1_ab3c_351d4fabe14b.png" width="800" height="469" alt="Image">

Select the device node under **camera video** and the resolution under **camera resolution**, then click **start** to begin capture, **stop** to end capture, and **picture** to take a photo.

The following example uses a LVB UVC camera.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872401002_1f92356e_a246_4076_a350_8187f1a04ddb.png" width="800" height="468" alt="Image">

During capture, click **picture** to take a snapshot. JPEG files are saved in `/home/root/` and can be opened using a compatible Windows application.

### 3.11 Backlight Test

Icon: ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872401091_91ef5c81_b13f_44a4_80a4_bfe75852bae9.png)

The **BackLight** application adjusts LCD backlight brightness.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872401164_3c7e388a_a454_4fb7_b053_be3aac535fcd.png" width="800" height="468" alt="Image">

Adjust the slider for the corresponding display. The supported range is 1 (minimum) to 255 (maximum). The Qt application cannot turn off the backlight completely. To do so, use a command-line utility or modify the Qt test application.

### 3.12 Recording Test

Icon: ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872401246_d8636e38_a4b4_44f5_acdf_5f178906cff5.png)

**Note: The microphone interface uses a three-contact connector.**

Connect a microphone to the microphone port, then launch the recording test application to verify audio recording.

Choose a location for the recording file. **Start** begins recording and **Stop** ends it. Set **Audio Codec** to Wave, **FILE Container** to Wave File, and **Channels** to 2.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872401314_c335b5b9_3f32_4ac7_b64f_7a5361e560e1.png" width="800" height="500" alt="Image">

Click **Record** to start the test. When recording ends, the file is saved under `/tmp/` as `record_*.wav`.

**Note: `/tmp` is a tmpfs; its files are lost after a reboot.**

### 3.13 Music Playback Test

Icon: ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872401397_86b0edab_b9d6_4401_8659_4660b7a5fa70.png)

The **Musicplayer** application provides basic audio playback for testing.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872401482_2d0578ed_4da4_460c_a1bb_fd71e072aa4f.png" width="800" height="469" alt="Image">

Click **Open** in the lower-left corner and select the test audio file `/home/forlinx/audio/30s.mp3`.

### 3.14 QML Video Playback Test

Icon: ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872401551_f5424caa_eee9_438d_ab30_5ad35fffa292.png)

`qmlvideo` plays H.264 and H.265 video up to 1080p at 60 fps.

Click the application icon to open the QML video player.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872401616_79d0c93f_fe8c_4733_a566_c6b0e2a2b64a.png" width="800" height="473" alt="Image">

Click **Select file 1** and select a video file. The example file path is shown below:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872401694_2c43bd73_0b56_4ae6_b487_efaf3c4f32f8.png" width="800" height="471" alt="Image">

Click **Fullscreen-inverted** to start full-screen playback.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872401758_60095bab_8c00_4126_996e_c7c9e2a72c45.png" width="800" height="458" alt="Image">

### 3.15 Browser Test

Icon: ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872401842_06274844_3189_49cd_8348_d7d8f938a71b.png)

**Note: Verify the system time before testing; an incorrect time may cause certificate errors. Ensure that `eth0` has external network access.**

Click the icon to open the browser; it loads the Forlinx website by default.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872401901_42c1e6aa_111d_4a19_84a0_59f53cdc5cbb.png" width="800" height="469" alt="Image">

## 4. Command-Line Function Tests

The OK-MX8MM-C provides command-line utilities and Forlinx test programs.

🛤️ Command-line test source path: `Software Materials\2-Images and Source\1-Source\OK-8MM-linux-sdk.tar.bz2*`

After extraction in the development environment: `OK-8MM-linux-sdk/appsrc_8mm/forlinx-cmd`

🛤️ Test program path in the board filesystem: `/usr/bin/*`

**Note: The SoM may support additional functions. Forlinx validates only the functions documented here; other functions are not guaranteed and may require user validation.**

### 4.1 System Information

Check kernel information:

```plain
root@okmx8mm:~# uname -a
Linux okmx8mm 6.1.36-g89b444ef8688 #56 SMP PREEMPT Sun Nov  2 23:49:42 PST 2025 aarch64 GNU/Linux
```

Check CPU information:

```plain
root@okmx8mm:~# cat /proc/cpuinfo
processor       : 0
BogoMIPS        : 16.00
Features        : fp asimd evtstrm aes pmull sha1 sha2 crc32 cpuid
CPU implementer : 0x41
CPU architecture: 8
CPU variant     : 0x0
CPU part        : 0xd03
CPU revision    : 4

processor       : 1
BogoMIPS        : 16.00
Features        : fp asimd evtstrm aes pmull sha1 sha2 crc32 cpuid
CPU implementer : 0x41
CPU architecture: 8
CPU variant     : 0x0
CPU part        : 0xd03
CPU revision    : 4

processor       : 2
BogoMIPS        : 16.00
Features        : fp asimd evtstrm aes pmull sha1 sha2 crc32 cpuid
CPU implementer : 0x41
CPU architecture: 8
CPU variant     : 0x0
CPU part        : 0xd03
CPU revision    : 4

processor       : 3
BogoMIPS        : 16.00
Features        : fp asimd evtstrm aes pmull sha1 sha2 crc32 cpuid
CPU implementer : 0x41
CPU architecture: 8
CPU variant     : 0x0
CPU part        : 0xd03
CPU revision    : 4
```

Check environment variables:

```plain
root@okmx8mm:~# env
SHELL=/bin/sh
EDITOR=vi
QTWEBENGINE_DISABLE_SANDBOX=1
PWD=/home/root
LOGNAME=root
XDG_SESSION_TYPE=tty
MOTD_SHOWN=pam
HOME=/home/root
LANG=en_US.utf8
WAYLAND_DISPLAY=/run/wayland-0
QT_QPA_PLATFORM=wayland
XDG_SESSION_CLASS=user
TERM=linux
USER=root
SHLVL=1
XDG_SESSION_ID=c2
XDG_RUNTIME_DIR=/run/user/0
PS1=\u@\h:\w\$ 
LC_ALL=en_US.utf8
TSLIB_TSDEVICE=/dev/input/touchscreen0
HUSHLOGIN=FALSE
PATH=/usr/local/bin:/usr/bin:/bin:/usr/local/sbin:/usr/sbin:/sbin
DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/0/bus
MAIL=/var/spool/mail/root
_=/usr/bin/env
```

### 4.2 CPU Frequency Scaling Test

📚 **Note: All CPU cores change frequency simultaneously.**

1. List all cpufreq governors supported by the current kernel:

   ```plain
   root@okmx8mm:~# cat  /sys/devices/system/cpu/cpufreq/policy0/scaling_available_governors
   conservative ondemand userspace powersave performance schedutil   
   ```

   Check the current governor. The default is `ondemand`, which adjusts CPU frequency according to demand.

   ```plain
   root@okmx8mm:~# cat /sys/devices/system/cpu/cpufreq/policy0/scaling_governor
   ondemand
   ```

2. Check the current frequency:

   ```plain
   root@okmx8mm:~# cat /sys/devices/system/cpu/cpufreq/policy0/scaling_cur_freq
   1200000
   ```

3. List the available CPU frequencies:

   ```plain
   root@okmx8mm:~# cat /sys/devices/system/cpu/cpufreq/policy0/scaling_available_frequencies
   1200000 1600000
   ```

4. To set the CPU frequency manually, switch the governor to `userspace`:

   ```plain
   root@okmx8mm:~# echo userspace > /sys/devices/system/cpu/cpufreq/policy0/scaling_governor
   ```

5. Set the frequency and verify it:

   ```plain
   root@okmx8mm:~# echo 1600000 > /sys/devices/system/cpu/cpufreq/policy0/scaling_setspeed
   root@okmx8mm:~# cat /sys/devices/system/cpu/cpufreq/policy0/scaling_cur_freq
   1600000
   ```

### 4.3 Temperature Test

Read the temperature value:

```plain
root@okmx8mm:~# cat /sys/class/thermal/thermal_zone0/temp
56000
```

The value `56000` corresponds to 56 °C.

### 4.4 DDR Bandwidth Test

```plain
root@okmx8mm:~# fltest_memory_bandwidth.sh
L1 cache bandwidth rd test with # process
0.008192 24945.32
0.008192 24929.49
0.008192 25168.16
0.008192 24990.22
0.008192 24945.77
L2 cache bandwidth rd test
0.131072 10861.11
0.131072 10803.42
0.131072 10894.97
0.131072 10840.15
0.131072 10855.51
Main mem bandwidth rd test
52.43 2172.85
52.43 2177.55
52.43 2178.81
52.43 2184.17
52.43 2186.17
L1 cache bandwidth wr test with # process
0.008192 21948.55
0.008192 21944.56
0.008192 21929.10
0.008192 21932.60
0.008192 21906.25
L2 cache bandwidth wr test
0.131072 12859.34
0.131072 12832.95
0.131072 12991.56
0.131072 11829.43
0.131072 12771.73
Main mem bandwidth wr test
52.43 1042.14
52.43 1038.30
52.43 1035.51
52.43 1049.23
52.43 1030.24
```

The measured DDR4 bandwidth is approximately 2170 MB/s for reads and 1030 MB/s for writes.

### 4.5 Watchdog Test

The watchdog device node on the OK-MX8MM-C is `/dev/watchdog`.

1. Start the watchdog with a 10-second timeout and enable periodic servicing to prevent a system reset.

   ```plain
   root@okmx8mm:~# fltest_watchdog -t10 -c
   Watchdog Ticking Away!
   ```

   Press Ctrl+C to stop the test and watchdog servicing. The watchdog remains enabled and resets the system after 10 seconds.

2. To avoid a reset, disable the watchdog within 10 seconds after stopping the test:

   ```plain
   root@okmx8mm:~# fltest_watchdog -d                      // disable the watchdog
   ```

3. Start the watchdog with a 10-second timeout without servicing it. The system resets after 10 seconds.

   ```plain
   root@okmx8mm:~# fltest_watchdog -t10 -e
   ```

### 4.6 RTC Function Test

**Note: Verify that the coin-cell battery is installed and its voltage is within the normal range.**

Use `date` and `hwclock` to set the system and hardware clocks, then verify that the system clock is restored from the RTC after a power cycle.

```plain
root@okmx8mm:~# date -s "2025-8-15 12:43:50"	           // set the software clock
Fri Aug 15 12:43:50 PM CST 2025
root@okmx8mm:~# hwclock -w			           // sync the software clock to the hardware clock
root@okmx8mm:~# hwclock -r			                       // display the hardware clock
2025-8-10 12:44:02.357990+08:00
```

Power-cycle the board, then read the system time to check whether it was retained:

```plain
root@okmx8mm:~# date
Thu Oct 10 12:44:56 PM CST 2024
```

### 4.7 UART Test

The carrier board exposes three UARTs: UART1, UART2, and UART3, mapped by default to `ttymxc0`, `ttymxc1`, and `ttymxc2`, respectively. UART2 is the debug console. This example tests UART3.

Connect UART3 PIN3 and PIN8 using a jumper wire, as shown below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872403623_20b78c55_9511_4b64_bb11_7f4e511dff84.png)

Run the following commands in the terminal. Identical transmitted and received data indicates a normal result.

```plain
root@okmx8mm:~# fltest_uarttest -d /dev/ttymxc2 -r & 
[2]1166
root@okmx8mm:~# fltest_uarttest -d /dev/ttymxc2 -w
tx_0: V4ZjUANy3Y3rmFw2lTqzDHI1hIpgW3j1
rx_0: V4ZjUANy3Y3rmFw2lTqzDHI1hIpgW3j1
[1]+  Done                    fltest_uarttest -d /dev/ttymxc2 -r
root@okmx8mm:~#
```

### 4.8 PCIe

Before powering on the board, insert a PCIe network card into the PCIe x1 slot. After Linux boots, run `lspci` to verify device enumeration. This example uses an RTL8111F card:

```plain
root@okmx8mm:~# lspci
00:00.0 PCI bridge: Synopsys, Inc. DWC_usb3 / PCIe bridge (rev 01)
01:00.0 Ethernet controller: Realtek Semiconductor Co., Ltd. RTL8111/8168/8411 PCI Express Gigabit Ethernet Controller (rev 07)
```

**Notes:**

- **The Mini PCIe interface of the OK-MX8MM-C supports both PCIe and USB; it can host a PCIe device or a 4G module.**
- **Some PCIe devices may not be supported by the default kernel. Add and compile the required driver if necessary.**

### 4.9 TF Card Test

📚 **Notes:**

- **The SD card is mounted under `/run/media` and supports hot-plugging.**
- **NTFS is not supported. If the TF card format is unknown, format it as FAT32 before use.**
- **After inserting a TF card, the device node is `/dev/mmcblk1`.**

1. Insert a TF card into the carrier board slot. The kernel prints:

   ```plain
   [ 4746.698199] mmc1: host does not support reading read-only switch, assuming write-enable
   [ 4746.724053] mmc1: new ultra high speed SDR104 SDHC card at address 5048
   [ 4746.744151] mmcblk1: mmc1:5048 SD32G 29.7 GiB 
   [ 4746.750291]  mmcblk1: p1
   ```

2. Identify the mount directory:

   ```plain
   root@okmx8mm:~# ls /run/media/                        // list files in /run/media
   boot-mmcblk1p1  mmcblk2p1
   ```

3. Measure write speed:

   Note: Ensure that the TF card partition has sufficient free space before writing.

   ```plain
   root@okmx8mm:~# dd if=/dev/zero of=/run/media/boot-mmcblk1p1/test.bin bs=1M count=200 conv=fsync oflag=direct
   200+0 records in
   200+0 records out
   209715200 bytes (210 MB, 200 MiB) copied, 12.399 s, 16.9 MB/s
   ```

4. Measure read speed:

**Note: Reboot the board before measuring read speed.**

   ```plain
   root@okmx8mm:~# dd if=/run/media/boot-mmcblk1p1/test.bin of=/dev/null bs=1M count=200 iflag=direct
   200+0 records in
   200+0 records out
   209715200 bytes (210 MB, 200 MiB) copied, 2.49818 s, 83.9 MB/s
   ```

5. Unmount the TF card before removing it:

   ```plain
   root@okmx8mm:~# umount /run/media/boot-mmcblk1p1
   ```

**Note: Exit the mount directory before removing the TF card.**

### 4.10 eMMC Test

The eMMC on the OK-MX8MM-C runs in HS200 mode by default. The following is a simple read/write test using the ext4 filesystem.

1. Measure write speed:

   ```plain
   root@okmx8mm:~# dd if=/dev/zero of=/data.img bs=1M count=500 conv=fsync oflag=direct
   500+0 records in
   500+0 records out
   524288000 bytes (524 MB, 500 MiB) copied, 16.8568 s, 31.1 MB/s
   ```

2. Measure read speed:

**Note: Reboot the board before measuring read speed.**

```plain
root@okmx8mm:~# dd if=/data.img of=/dev/null bs=1M count=500 iflag=direct
500+0 records in
500+0 records out
524288000 bytes (524 MB, 500 MiB) copied, 3.37701 s, 155 MB/s
```

### 4.11 USB

The OK-MX8MM-C provides two USB 2.0 ports and one OTG port. USB mice, keyboards, and flash drives support hot-plugging.

📚 **Notes:**

- **USB storage devices support hot-plugging.**
- **NTFS is not supported. If the format of a USB drive is unknown, format it as FAT32 before use.**

#### 4.11.1 USB 2.0

Connect a USB mouse to a USB port on the OK-MX8MM-C. The serial terminal prints:

```plain
[   29.463590] usb 1-1.2: new low-speed USB device number 4 using ci_hdrc
[   29.718770] input: SiGmaMicro USB Optical Mouse as /devices/platform/soc@0/32c00000.bus/32e50000.usb/ci_hdrc.1/usb1/1-1/1-1.2/1-1.2:1.0/0003:1C4F:0057.0001/input/input5
[   29.734108] hid-generic 0003:1C4F:0057.0001: input: USB HID v1.10 Mouse [SiGmaMicro USB Optical Mouse] on usb-ci_hdrc.1-1.2/input0
```

A cursor appears on the screen and the mouse is ready to use.

The following example uses a USB flash drive. Output may vary by device.

1. After the board boots, insert a USB drive into the USB 2.0 host port.

   Serial output:

   ```plain
   [  109.315195] usb 1-1.2: new high-speed USB device number 6 using ci_hdrc
   [  109.531266] usb-storage 1-1.2:1.0: USB Mass Storage device detected
   [  109.543268] scsi host0: usb-storage 1-1.2:1.0
   [  110.561110] scsi 0:0:0:0: Direct-Access     VendorCo ProductCode      2.00 PQ: 0 ANSI: 4
   [  110.571675] sd 0:0:0:0: [sda] 15728640 512-byte logical blocks: (8.05 GB/7.50 GiB)
   [  110.579855] sd 0:0:0:0: [sda] Write Protect is off
   [  110.585155] sd 0:0:0:0: [sda] No Caching mode page found
   [  110.590500] sd 0:0:0:0: [sda] Assuming drive cache: write through
   [  110.601709]  sda: sda1
   [  110.604873] sd 0:0:0:0: [sda] Attached SCSI removable disk
   [  112.848725] EXT4-fs (sda1): mounted filesystem with ordered data mode. Quota mode: none.
   ```

2. Identify the mount directory:

   ```plain
   root@okmx8mm:~# ls /run/media/
   mmcblk2p1  sda1
   ```

   `sda1` is the first partition of the first USB storage device inserted, and so on.

3. List the contents of the USB drive:

   ```plain
   root@okmx8mm:~# ls -l /run/media/sda1
   total 4096000
   -rwxrwx--- 1 root disk 4194304000 Mar 22 16:34 test
   ```

4. Measure write speed (speed varies by storage device):

   ```plain
   root@okmx8mm:~# dd if=/dev/zero of=/run/media/sda1/test bs=100M count=40 conv=fsync oflag=direct
   40+0 records in
   40+0 records out
   4194304000 bytes (4.2 GB, 3.9 GiB) copied, 591.759 s, 7.1 MB/s
   ```

5. Measure read speed:

   **Note: Reboot the board before measuring read speed.**

   ```plain
   root@okmx8mm:~# dd if=/run/media/sda1/test of=/dev/null bs=100M iflag=direct
   40+0 records in
   40+0 records out
   4194304000 bytes (4.2 GB, 3.9 GiB) copied, 192.007 s, 21.8 MB/s
   ```

6. Unmount the USB drive before removing it:

   ```plain
   root@okmx8mm:~# umount /run/media/sda1
   ```

**Note: Exit the mount directory before removing the USB drive.**

#### 4.11.2 OTG Test

The OK-MX8MM-C carrier board provides a Micro-USB OTG port that supports both host and device modes.

##### Host Mode

1. After the board boots, connect a USB drive to the Micro-USB port with an OTG cable.

   Serial output:

   ```plain
   [ 3493.381459] ci_hdrc ci_hdrc.0: EHCI Host Controller
   [ 3493.386394] ci_hdrc ci_hdrc.0: new USB bus registered, assigned bus number 2
   [ 3493.407090] ci_hdrc ci_hdrc.0: USB 2.0 started, EHCI 1.00
   [ 3493.413476] hub 2-0:1.0: USB hub found
   [ 3493.417323] hub 2-0:1.0: 1 port detected
   [ 3493.763438] usb 2-1: new high-speed USB device number 2 using ci_hdrc
   [ 3493.928437] usb-storage 2-1:1.0: USB Mass Storage device detected
   [ 3493.938201] scsi host0: usb-storage 2-1:1.0
   [ 3494.977770] scsi 0:0:0:0: Direct-Access     VendorCo ProductCode      2.00 PQ: 0 ANSI: 4
   [ 3494.988578] sd 0:0:0:0: [sda] 15728640 512-byte logical blocks: (8.05 GB/7.50 GiB)
   [ 3494.996855] sd 0:0:0:0: [sda] Write Protect is off
   [ 3495.002188] sd 0:0:0:0: [sda] No Caching mode page found
   [ 3495.007559] sd 0:0:0:0: [sda] Assuming drive cache: write through
   [ 3495.019533]  sda: sda1
   [ 3495.022546] sd 0:0:0:0: [sda] Attached SCSI removable disk
   [ 3497.284574] EXT4-fs (sda1): mounted filesystem with ordered data mode. Quota mode: none.
   ```

2. Identify the mount directory:

   ```plain
   root@okmx8mm:~# ls /run/media/
   mmcblk2p1  sda1
   ```

   `sda1` is the first partition of the first USB storage device inserted, and so on.

3. Measure write speed (speed varies by storage device):

   ```plain
   root@okmx8mm:~# dd if=/dev/zero of=/run/media/sda1/test bs=100M count=5 conv=fsync oflag=direct
   5+0 records in
   5+0 records out
   524288000 bytes (524 MB, 500 MiB) copied, 79.4966 s, 6.6 MB/s
   ```

4. Measure read speed:

   **Note: Reboot the board before measuring read speed.**

   ```plain
   root@okmx8mm:~# dd if=/run/media/sda1/test of=/dev/null bs=100M iflag=direct
   5+0 records in
   5+0 records out
   524288000 bytes (524 MB, 500 MiB) copied, 25.4382 s, 20.6 MB/s
   ```

5. Unmount the USB drive before removing it:

   ```plain
   root@okmx8mm:~# umount /run/media/sda1
   ```

**Note: Exit the mount directory before removing the USB drive.**

##### Device Mode

Insert a USB drive into a USB host port, connect the OTG port to a PC host with a Micro-B to USB-A (male) cable, and test the OTG port as a USB 2.0 device, exposing the USB drive through the board to the PC.

```plain
root@okmx8mm:~# modprobe g_mass_storage file=/dev/sda1 removable=1
[ 4955.563179] Mass Storage Function, version: 2009/09/11
[ 4955.568397] LUN: removable file: (no medium)
[ 4955.575198] LUN: removable file: /dev/sda1
[ 4955.579380] Number of LUNs=1
[ 4955.582725] g_mass_storage gadget.0: Mass Storage Gadget, version: 2009/09/11
[ 4955.589889] g_mass_storage gadget.0: userspace failed to provide iSerialNumber
[ 4955.597156] g_mass_storage gadget.0: g_mass_storage ready
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1796718195572_54.png)

The PC detects and mounts the USB drive connected to the OK-MX8MM-C carrier board.

**Note: Format the USB drive as FAT.**

### 4.12 Ethernet Configuration

The OK-MX8MM-C provides one Gigabit Ethernet port. The factory-default static IP address of `eth0` is 192.168.0.232. Configure Ethernet in `/etc/systemd/network/10-eth.network`.

#### 4.12.1 Static IP Configuration

📚 **Note:** **The Gigabit Ethernet interface is `eth0`, with default IP 192.168.0.232.**

After the board boots, open the network configuration file:

```plain
root@okmx8mm:~# vi /etc/systemd/network/10-eth.network
```

The configuration file contains the following entries. Contents may vary after software updates.

```plain
[Match]
Name=eth0
KernelCommandLine=!root=/dev/nfs

[Network]
Address=192.168.0.233/24
Gateway=192.168.0.1
DNS=114.114.114.114
```

- `Name` specifies the interface to be configured with a static IP.
- `Address` specifies the static IP address.
- `Gateway` specifies the default gateway.
- `DNS` specifies the domain name server.

To make `eth0` obtain an IP address automatically, delete `/etc/systemd/network/10-eth.network`.

#### 4.12.2 Ethernet Throughput Test

📚 **Notes:**

- **Verify network connectivity between the board and the PC before testing throughput.**
- **This test assumes that iperf3 is installed on the Windows PC.**

Use `iperf3` to test the throughput of `eth0` on the OK-MX8MM-C carrier board.

Run iperf3 in server mode in a Windows Command Prompt:

```plain
D:\tools\iperf\iperf-3.0.11-win64>iperf.exe -s
```

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872403876_554c38c2_eb19_4ad1_9db1_69a7f06bf117.png" width="800" height="416" alt="Image">

Connect the network cable to `eth0`, obtain an IP with `udhcpc` after boot, and run the following in the board's serial terminal:

```plain
root@okmx8mm:~# iperf3 -c 192.168.1.31       // enter the server IP address for your setup
Connecting to host 192.168.1.31, port 5201
[  5] local 192.168.1.12 port 50538 connected to 192.168.1.31 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]   0.00-1.00   sec   109 MBytes   916 Mbits/sec    0    220 KBytes       
[  5]   1.00-2.00   sec   111 MBytes   932 Mbits/sec    0    220 KBytes       
[  5]   2.00-3.00   sec   106 MBytes   887 Mbits/sec    0    220 KBytes       
[  5]   3.00-4.00   sec   106 MBytes   886 Mbits/sec    0    220 KBytes       
[  5]   4.00-5.00   sec   105 MBytes   884 Mbits/sec    0    220 KBytes       
[  5]   5.00-6.00   sec   106 MBytes   889 Mbits/sec    0    220 KBytes       
[  5]   6.00-7.00   sec   106 MBytes   892 Mbits/sec    0    220 KBytes       
[  5]   7.00-8.00   sec   108 MBytes   906 Mbits/sec    0    220 KBytes       
[  5]   8.00-9.00   sec   106 MBytes   890 Mbits/sec    0    220 KBytes       
[  5]   9.00-10.00  sec   106 MBytes   891 Mbits/sec    0    220 KBytes       
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.00  sec  1.04 GBytes   897 Mbits/sec    0             sender
[  5]   0.00-10.00  sec  1.04 GBytes   897 Mbits/sec                  receiver

iperf Done.       
root@okmx8mm:~# iperf3 -c 192.168.1.31 -R
Connecting to host 192.168.1.31, port 5201
Reverse mode, remote host 192.168.1.31 is sending
[  5] local 192.168.1.12 port 37900 connected to 192.168.1.31 port 5201
[ ID] Interval           Transfer     Bitrate
[  5]   0.00-1.00   sec   109 MBytes   912 Mbits/sec                  
[  5]   1.00-2.00   sec   110 MBytes   923 Mbits/sec                  
[  5]   2.00-3.00   sec   110 MBytes   925 Mbits/sec                  
[  5]   3.00-4.00   sec   111 MBytes   928 Mbits/sec                  
[  5]   4.00-5.00   sec   110 MBytes   927 Mbits/sec                  
[  5]   5.00-6.00   sec   111 MBytes   929 Mbits/sec                  
[  5]   6.00-7.00   sec   111 MBytes   932 Mbits/sec                  
[  5]   7.00-8.00   sec   111 MBytes   927 Mbits/sec                  
[  5]   8.00-9.00   sec   111 MBytes   929 Mbits/sec                  
[  5]   9.00-10.00  sec   111 MBytes   932 Mbits/sec                  
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate
[  5]   0.00-10.00  sec  1.08 GBytes   927 Mbits/sec                  sender
[  5]   0.00-10.00  sec  1.08 GBytes   927 Mbits/sec                  receiver

iperf Done.
```

The measured `eth0` throughput is approximately 897 Mbps for transmission and 927 Mbps for reception.

### 4.13 Network Services

📚 **Note:** **The default `eth0` IP address is 192.168.0.232.**

#### 4.13.1 Web Server

**Note: The PC must be on the same subnet as the board for this function to work.**

The OK-MX8MM-C ships with lighttpd, started automatically at boot. Enter the board's IP address in a browser to view the web pages served by the board:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872403959_20d5b9df_5886_415e_9cd2_b7600b0c219f.png" width="800" height="426" alt="Image">

#### 4.13.2 SFTP

See Section 2.3.2, "SSH Server".

### 4.14 Wi-Fi and Bluetooth Tests

📚 **Note:** **The OK-MX8MM-C SoM uses an RTL8723DU Wi-Fi/Bluetooth chip.**

#### 4.14.1 Wi-Fi STA Mode

📚 **Note:** **Configure the parameters for your network environment.**

In STA mode, the board connects to a wireless network as a client. This example uses WPA encryption, SSID `H3C_708`, and password `123456785`. Replace these values with your network credentials.

1. Enter the following command in the board terminal. The parameters are explained below.

   | Parameter | Description |
   | --- | --- |
   | -i | Wireless interface name |
   | -s | SSID of the access point to join |
   | -p | Password of the access point to join |

   Serial output:

   ```plain
   root@okmx8mm:~# fltest_sta.sh -i wlan0 -s H3C_708 -p 123456785.
   wifi wlan0
   ssid H3C_708
   pasw 123456785.
   waiting...
   udhcpc: broadcasting select for 192.168.1.57, server 192.168.1.1
   udhcpc: lease of 192.168.1.57 obtained from 192.168.1.1, lease time 86400
   /etc/udhcpc.d/50default: Adding DNS 192.168.1.1
   connect ok
   ```

2. Check access to the external network by pinging from the terminal:

   ```plain
   root@okmx8mm:~# ping -I wlan0 baidu.com -c 3    // ping three times via wlan0
   PING baidu.com (110.242.68.66) from 192.168.1.57 wlan0: 56(84) bytes of data.
   64 bytes from 110.242.68.66 (110.242.68.66): icmp_seq=1 ttl=54 time=14.5 ms
   64 bytes from 110.242.68.66 (110.242.68.66): icmp_seq=2 ttl=54 time=13.5 ms
   64 bytes from 110.242.68.66 (110.242.68.66): icmp_seq=3 ttl=54 time=13.0 ms

   --- baidu.com ping statistics ---
   3 packets transmitted, 3 received, 0% packet loss, time 2004ms
   rtt min/avg/max/mdev = 13.002/13.692/14.539/0.637 ms
   ```

#### 4.14.2 Wi-Fi AP Mode

📚 **Notes:**

- **Ensure that the Gigabit Ethernet interface `eth0` is connected to the network before this test.**
- **Wi-Fi AP mode supports 2.4 GHz only.**

The SSID and password can be checked in `/etc/hostapd-2.4g.conf`.

```plain
root@okmx8mm:~# fltest_hostapd.sh 
hostapd: no process found
SIOCSIFFLAGS: Operation not possible due to RF-kill
udhcpd: started, v1.36.1
[  452.022427] IPv6: ADDRCONF(NETDEV_CHANGE): uap0: link becomes ready
uap0: interface state UNINITIALIZED->ENABLED
uap0: AP-ENABLED 
```

A phone or other device can now connect to `OK8MM_WIFI_2.4G_AP`.

#### 4.14.3 Bluetooth Test

The RTL8723DU integrates Bluetooth. This section demonstrates Bluetooth file transfer between a phone and the board.

Bluetooth configuration:

```plain
root@okmx8mm:~# bluetoothctl                  // start the BlueZ Bluetooth daemon           
Agent registered
[CHG] Controller 34:7D:E4:1B:BA:E7 Pairable: yes
[bluetooth]# power on          // power on the Bluetooth device
Changing power on succeeded
[bluetooth]# pairable on       // set pairable mode
Changing pairable on succeeded
[bluetooth]# discoverable on   // set discoverable mode
Changing discoverable on succeeded
[CHG] Controller 34:7D:E4:1B:BA:E7 Discoverable: yes
[bluetooth]# agent on        // enable the agent
Agent is already registered
[bluetooth]# default-agent    // set the current agent as default
Default agent request successful
[bluetooth]# 
```

##### Phone-Initiated Pairing

After completing the configuration above, enable Bluetooth on the phone and scan for devices. 

Select `okmx8mm` to pair. If it does not appear, run **discoverable on** again.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872404045_ec7843b4_b1ca_4e23_8477_02cdfb7117b4.png)

The board prints the following; enter `yes`:

```plain
[CHG] Device 88:F8:72:0A:A0:0F Connected: yes
Request confirmation
[agent] Confirm passkey 882868 (yes/no):yes
Authorize service
[agent] Authorize service 0000111e-0000-1000-8000-00805f9b34fb (yes/no):yes
```

Then confirm pairing on the phone.

##### Connected Device Listing and Removal

```plain
[bluetooth]# devices Paired                                // list connected Bluetooth devices
Device 88:F8:72:0A:A0:0F forlinx
[bluetooth]# remove 88:F8:72:0A:A0:0F                         // remove the device
Device has been removed
[DEL] Device 88:F8:72:0A:A0:0F forlinx
```

##### Board-Initiated Pairing

A pairing request can also be initiated from the board terminal.

```plain
[bluetooth]# scan on        // start scanning
Discovery started
[CHG] Controller 34:7D:E4:1B:BA:E7 Discovering: yes
[NEW] Device 88:F8:72:0A:A0:0F forlinx                          // target device found
[NEW] Device 72:19:78:D4:AE:8F 72-19-78-D4-AE-8F
[NEW] Device 59:79:60:39:BD:7D 59-79-60-39-BD-7D
[NEW] Device F0:12:54:38:2E:01 BY-011e61b68cd0
[NEW] Device F1:22:33:17:35:C2 F1-22-33-17-35-C2
[NEW] Device 7B:E8:3E:70:C7:DC 7B-E8-3E-70-C7-DC
[NEW] Device 2C:DB:07:C7:4F:F6 DESKTOP-VND9V1F
[NEW] Device 61:30:F4:EA:BE:8A 61-30-F4-EA-BE-8A
[bluetooth]# scan off        // stop scanning
Discovery stopped
[CHG] Device 2C:DB:07:C7:4F:F6 TxPower is nil
[CHG] Device 2C:DB:07:C7:4F:F6 RSSI is nil
[CHG] Device 14:16:9E:62:39:BD RSSI is nil
[CHG] Device 7C:71:13:5F:A3:8F TxPower is nil
[CHG] Device 7C:71:13:5F:A3:8F RSSI is nil
[CHG] Device 7B:01:59:ED:69:50 RSSI is nil
[CHG] Controller E8:FB:1C:66:FA:A6 Discovering: no
[bluetooth]# pair 88:F8:72:0A:A0:0F        // pair with the specified device
Attempting to pair with 88:F8:72:0A:A0:0F
[CHG] Device 88:F8:72:0A:A0:0F Connected: yes
Request confirmation
[agent] Confirm passkey 989145 (yes/no): yes        // confirm the passkey
[CHG] Device 88:F8:72:0A:A0:0F Modalias: bluetooth:v010Fp107Ed1436
[CHG] Device 88:F8:72:0A:A0:0F UUIDs: 0000046a-0000-1000-8000-00805f9b34fb
[CHG] Device 88:F8:72:0A:A0:0F UUIDs: 00001105-0000-1000-8000-00805f9b34fb
[CHG] Device 88:F8:72:0A:A0:0F UUIDs: 0000110a-0000-1000-8000-00805f9b34fb
....................................................
[CHG] Device 88:F8:72:0A:A0:0F UUIDs: 00001800-0000-1000-8000-00805f9b34fb
[CHG] Device 88:F8:72:0A:A0:0F UUIDs: 00001801-0000-1000-8000-00805f9b34fb
[CHG] Device 88:F8:72:0A:A0:0F UUIDs: 0000fe35-0000-1000-8000-00805f9b34fb
[CHG] Device 88:F8:72:0A:A0:0F ServicesResolved: yes
[CHG] Device 88:F8:72:0A:A0:0F Paired: yes
Pairing successful[bluetooth]# 
```

A pairing request appears on the phone. Accept it there and enter `yes` on the board to complete pairing.

##### File Reception on the Board

After pairing, the phone can send files to the board. Start `obexd` on the board before Bluetooth configuration:

```plain
root@okmx8mm:~# /usr/libexec/bluetooth/obexd -a -r /tmp &
```

Received files are saved in `/tmp/` by default. Stop `obexd` after the transfer:

```plain
root@okmx8mm:~# killall obexd 
```

##### File Transfer from the Board

The board can also send files to the phone:

```plain
root@okmx8mm:~# bluetoothctl 
Agent registered
[CHG] Controller 34:7D:E4:1B:BA:E7 Pairable: yes
[bluetooth]# devices  Paired        // list paired devices
Device 88:F8:72:0A:A0:0F forlinx
[bluetooth]# exit
root@okmx8mm:~# /usr/libexec/bluetooth/obexd -a -r /tmp &
root@okmx8mm:~# obexctl 
[NEW] Client /org/bluez/obex 
[obex]# connect   88:F8:72:0A:A0:0F     // connect to the specified device
Attempting to connect to 88:F8:72:0A:A0:0F
[NEW] Session /org/bluez/obex/client/session0 [default]
[NEW] ObjectPush /org/bluez/obex/client/session0
Connection successful
[88:F8:72:0A:A0:0F]# send /home/forlinx/logo/logo-1920x1080.bmp  // send the file
Attempting to send /home/forlinx/logo/logo-1920x1080.bmp to /org/bluez/obex/client/session0
[NEW] Transfer /org/bluez/obex/client/session0/transfer0 
Transfer /org/bluez/obex/client/session0/transfer0
        Status: queued
        Name: logo-1920x1080.bmp
        Size: 6220854
        Filename: /home/forlinx/logo/logo-1920x1080.bmp
        Session: /org/bluez/obex/client/session0
[CHG] Transfer /org/bluez/obex/client/session0/transfer0 Status: active
[CHG] Transfer /org/bluez/obex/client/session0/transfer0 Transferred: 65477 (@65KB/s 01:34)
[CHG] Transfer /org/bluez/obex/client/session0/transfer0 Transferred: 131005 (@65KB/s 01:32)
.....
[CHG] Transfer /org/bluez/obex/client/session0/transfer0 Status: complete
[DEL] Transfer /org/bluez/obex/client/session0/transfer0 
[88:F8:72:0A:A0:0F]# exit
root@okmx8mm:~# 
```

The phone receives an incoming file request; accept it to start the transfer.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1796718195572_58.png)

### 4.15 4G Test

📚 **Note:** **The driver supports the EC20 4G module.**

Before powering on the board, connect the 4G module and antenna, and insert a SIM card. After boot, establish a cellular connection as follows.

1. After powering on the board and module, check whether the module is detected with `lsusb`.

   ```plain
   root@okmx8mm:~# lsusb
   Bus 001 Device 005: ID 2c7c:0125 Quectel Wireless Solutions Co., Ltd. EC25 LTE modem
   Bus 001 Device 003: ID 0bda:d723 Realtek Semiconductor Corp. 802.11n WLAN Adapter
   Bus 001 Device 002: ID 1a40:0101 Terminus Technology Inc. Hub
   Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
   ```

2. After detecting the module, test the cellular connection:

   ```plain
   root@okmx8mm:~# fltest_quectel.sh &
   The console output is as follows:
   [1] 1213
   root@okmx8mm:~# [10-11_17:24:42:375] Quectel_QConnectManager_Linux_V1.6.0.24
   [10-11_17:24:42:377] Find /sys/bus/usb/devices/1-1.4 idVendor=0x2c7c idProduct=0x125, bus=0x001, dev=0x005
   [10-11_17:24:42:377] Auto find qmichannel = /dev/qcqmi0
   [10-11_17:24:42:377] Auto find usbnet_adapter = usb0
   [10-11_17:24:42:377] netcard driver = GobiNet, driver version = V1.6.2.14
   [10-11_17:24:42:378] Modem works in QMI mode
   [10-11_17:24:42:420] Get clientWDS = 7
   [10-11_17:24:42:454] Get clientDMS = 8
   [10-11_17:24:42:484] Get clientNAS = 9
   [10-11_17:24:42:516] Get clientUIM = 10
   [10-11_17:24:42:548] Get clientWDA = 11
   [10-11_17:24:42:580] requestBaseBandVersion EC20CEHDLGR06A07M1G
   [10-11_17:24:42:709] requestGetSIMStatus SIMStatus: SIM_READY
   [10-11_17:24:42:741] requestGetProfile[1] 3gnet///0
   [10-11_17:24:42:774] requestRegistrationState2 MCC: 460, MNC: 1, PS: Attached, DataCap: LTE
   [10-11_17:24:42:805] requestQueryDataCall IPv4ConnectionStatus: DISCONNECTED
   [10-11_17:24:42:805] ifconfig usb0 0.0.0.0
   [10-11_17:24:42:820] ifconfig usb0 down
   [ 1773.557224] GobiNet 1-1.4:1.4: Runtime PM usage count underflow!
   [10-11_17:24:42:900] requestSetupDataCall WdsConnectionIPv4Handle: 0x86d9f030
   [10-11_17:24:43:061] ifconfig usb0 up
   [10-11_17:24:43:079] busybox udhcpc -f -n -q -t 5 -i usb0
   udhcpc: started, v1.36.1
   udhcpc: broadcasting discover
   [ 1774.079824] IPv6: ADDRCONF(NETDEV_CHANGE): usb0: link becomes ready
   udhcpc: broadcasting select for 10.38.154.244, server 10.38.154.245
   [ 1774.164041] audit: type=1334 audit(1728638683.436:23): prog-id=15 op=LOAD
   [ 1774.170941] audit: type=1334 audit(1728638683.440:24): prog-id=16 op=LOAD
   udhcpc: lease of 10.38.154.244 obtained from 10.38.154.245, lease time 7200
   RTNETLINK answers: File exists
   [10-11_17:24:43:525] /etc/udhcpc.d/50default: Adding DNS 123.123.123.123
   [10-11_17:24:43:525] /etc/udhcpc.d/50default: Adding DNS 123.123.123.124
   ```

   Automatic IP address assignment and DNS configuration indicate a successful connection.

3. After connecting, run `ifconfig` to identify the network interface (typically `usb0`), then use `ping` to verify connectivity:

   ```plain
   root@okmx8mm:~# ping -I usb0 www.forlinx.com -c 3
   PING s-526319.gotocdn.com (211.149.226.120) from 10.38.154.244 usb0: 56(84) bytes of data.
   64 bytes from 211.149.226.120 (211.149.226.120): icmp_seq=1 ttl=51 time=78.0 ms
   64 bytes from 211.149.226.120 (211.149.226.120): icmp_seq=2 ttl=51 time=75.7 ms
   64 bytes from 211.149.226.120 (211.149.226.120): icmp_seq=3 ttl=51 time=66.1 ms

   --- s-526319.gotocdn.com ping statistics ---
   3 packets transmitted, 3 received, 0% packet loss, time 2003ms
   rtt min/avg/max/mdev = 66.097/73.263/78.015/5.156 ms
   ```

### 4.16 Audio Playback and Recording Test

📚 **Note:** **The OK-MX8MM-C provides two 3.5 mm audio jacks and two PH2.0 speaker connectors. Audio is played through the speakers by default; inserting headphones switches output to the headphones and mutes the speakers.**

#### Audio Playback Test

Check the device number of the NAU88C22 audio codec:

```plain
root@okmx8mm:~# aplay -l
**** List of PLAYBACK Hardware Devices ****
card 0: nau88c22audio [nau88c22-audio], device 0: HiFi nau8822-hifi-0 [HiFi nau8822-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
```

Play an audio file with `aplay`:

```plain
root@okmx8mm:~# aplay -D hw:0,0 -f cd /home/forlinx/audio/30s.wav
```

To use GStreamer, list the available sound cards:

```plain
root@okmx8mm:~# pactl list sinks
Sink #0
        State: IDLE
        Name: alsa_output.platform-sound-nau8822.stereo-fallback
        Description: Built-in Audio Stereo
        Driver: module-alsa-card.c
        Sample Specification: s16le 2ch 44100Hz
        Channel Map: front-left,front-right
        Owner Module: 6
        Mute: no
        Volume: front-left: 26090 /  40% / -24.00 dB,   front-right: 26090 /  40% / -24.00 dB
                balance 0.00
        Base Volume: 52057 /  79% / -6.00 dB
        Monitor Source: alsa_output.platform-sound-nau8822.stereo-fallback.monitor
        Latency: 77358 usec, configured 99954 usec
        Flags: HARDWARE HW_MUTE_CTRL HW_VOLUME_CTRL DECIBEL_VOLUME LATENCY 
        Properties:
                alsa.resolution_bits = "16"
                device.api = "alsa"
                device.class = "sound"
                alsa.class = "generic"
                alsa.subclass = "generic-mix"
                alsa.name = "HiFi nau8822-hifi-0"
                alsa.id = "HiFi nau8822-hifi-0"
                alsa.subdevice = "0"
                alsa.subdevice_name = "subdevice #0"
                alsa.device = "0"
                alsa.card = "0"
                alsa.card_name = "nau88c22-audio"
                alsa.long_card_name = "nau88c22-audio"
                alsa.driver_name = "snd_soc_fsl_asoc_card"
                device.bus_path = "platform-sound-nau8822"
                sysfs.path = "/devices/platform/sound-nau8822/sound/card0"
                device.form_factor = "internal"
                device.string = "hw:0"
                device.buffering.buffer_size = "17632"
                device.buffering.fragment_size = "4408"
                device.access_mode = "mmap"
                device.profile.name = "stereo-fallback"
                device.profile.description = "Stereo"
                device.description = "Built-in Audio Stereo"
                module-udev-detect.discovered = "1"
                device.icon_name = "audio-card"
        Ports:
                analog-output-speaker: Speakers (type: Speaker, priority: 10000, not available)
                analog-output-headphones: Headphones (type: Headphones, priority: 9900, available)
        Active Port: analog-output-headphones
        Formats:
                pcm
```

Play audio with `gst-play-1.0`:

```plain
root@okmx8mm:~# gst-play-1.0 /home/forlinx/audio/30s.mp3
```

The Up/Down arrow keys adjust volume, Left/Right seek forward or backward, and Space starts or pauses playback.

#### Audio Recording Test

Check the device number of the NAU88C22 audio codec:

```plain
root@okmx8mm:~# arecord -l
**** List of CAPTURE Hardware Devices ****
card 0: nau88c22audio [nau88c22-audio], device 0: HiFi nau8822-hifi-0 [HiFi nau8822-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
```

Record audio:

```plain
root@okmx8mm:~# arecord -D hw:0,0 -c2 -f cd -d 10 mic.wav
Recording WAVE 'mic.wav' : Signed 16 bit Little Endian, Rate 48000 Hz, Stereo
```

- `-c2`: two channels
- `-f cd`: 16-bit little-endian, 44100 Hz, stereo
- `-d 10`: record for 10 seconds

### 4.17 Desktop Startup and Shutdown

```plain
root@okmx8mm:~# systemctl stop matrix                      // stop the desktop
root@okmx8mm:~# systemctl start matrix                      // start the desktop
```

### 4.18 LED Test

The OK-MX8MM-C SoM has one controllable red LED, which blinks after the system boots.

1. Check the current trigger:

   ```plain
   root@okmx8mm:~# cat /sys/class/leds/heartbeat/trigger 
   none rc-feedback rfkill-any kbd-scrolllock kbd-numlock kbd-capslock kbd-kanalock kbd-shiftlock kbd-altgrlock kbd-ctrllock kbd-altlock kbd-shiftllock kbd-shiftrlock kbd-ctrlllock kbd-ctrlrlock mmc0 mmc1 mmc2 timer oneshot [heartbeat] gpio cpu cpu0 cpu1 cpu2 cpu3 cpu4 cpu5 default-on rfkill0 bluetooth-power hci0-power rfkill1
   ```

   `[heartbeat]` indicates that the current trigger is the system heartbeat. Write one of the listed strings to `trigger` to change it.

2. Set the LED trigger to `none` for manual control:

   When the LED trigger is set to `none`, its state can be controlled from the command line:

   ```plain
   root@okmx8mm:~# echo none > /sys/class/leds/heartbeat/trigger
   root@okmx8mm:~# echo 1 > /sys/class/leds/heartbeat/brightness
   root@okmx8mm:~# echo 0 > /sys/class/leds/heartbeat/brightness
   ```

3. Restore the heartbeat trigger:

   ```plain
   root@okmx8mm:~# echo heartbeat > /sys/class/leds/heartbeat/trigger
   ```

The LED now acts as a heartbeat indicator.

### 4.19 SQLite3 Test

The OK-MX8MM-C includes SQLite 3.41.0, a lightweight ACID-compliant relational database engine.

```plain
root@okmx8mm:~# sqlite3
SQLite version 3.41.0 2023-02-21 18:09:37
Enter ".help" for usage hints.
Connected to a transient in-memory database.
Use ".open FILENAME" to reopen on a persistent database.
sqlite> create table tbl1 (one varchar(10), two smallint);         // create table tbl1
sqlite> insert into tbl1 values('hello!',10);                      // insert row hello!|10 into tbl1
sqlite> insert into tbl1 values('goodbye', 20);                  // insert row goodbye|20 into tbl1
sqlite> select * from tbl1;                                   // query the contents of tbl1
hello!|10
goodbye|20
sqlite> delete from tbl1 where one = 'hello!';                  // delete the row
sqlite> select * from tbl1;                                   // query the contents of tbl1
goodbye|20
sqlite> .quit 			                                     // exit the database (or use .exit)
root@okmx8mm:~#
```

### 4.20 PWM Test

The OK-MX8MM-C provides one PWM channel for MIPI-DSI backlight control. Brightness ranges from 0 (off) to 255 (maximum). After booting, run the following commands to test the backlight.

1. Check the MIPI-DSI backlight brightness:

   ```plain
   root@okmx8mm:~# cat /sys/class/backlight/backlight/brightness
   250
   ```

2. Turn off the MIPI-DSI backlight:

   ```plain
   root@okmx8mm:~# echo 0 > /sys/class/backlight/backlight/brightness
   ```

3. Turn on the MIPI-DSI backlight:

   ```plain
   root@okmx8mm:~# echo 255 > /sys/class/backlight/backlight/brightness
   ```

### 4.21 SPI Test

The OK-MX8MM-C carrier board exposes two SPI interfaces. SPI1 is configured as `spidev` in software by default for loopback testing. Refer to the schematic and short MOSI to MISO before running the commands below.

SPI1 schematic:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872404207_bb97b9b7_29f9_423d_ad7f_1fff9616c798.png" width="800" height="493" alt="Image">

Short PIN8 and PIN10 with a jumper wire as shown:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872404274_1336b16c_1778_436b_90f1_7a3a82ed38c6.png" width="800" height="359" alt="Image">

Run the following command to verify SPI loopback operation:

```plain
root@okmx8mm:~# fltest_spidev_test -D /dev/spidev1.0 
spi mode: 0
bits per word: 8
max speed: 500000 Hz (500 KHz)

FF FF FF FF FF FF 
40 00 00 00 00 95 
FF FF FF FF FF FF 
FF FF FF FF FF FF 
FF FF FF FF FF FF 
DE AD BE EF BA AD 
F0 0D 
```

### 4.22 GPIO Test

The carrier board exposes one GPIO pin, as shown below:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872404348_ee162bb6_7d7c_422f_81f4_a519f6e12126.png" width="800" height="414" alt="Image">

The command sets the GPIO output level. Its arguments specify the GPIO bank, pin number within the bank, and output level, respectively.

The exposed GPIO is GPIO1_0; the corresponding commands are:

```plain
root@okmx8mm:~# fltest_gpio.sh GPIO_1 0 1                       // drive GPIO1_0 high
root@okmx8mm:~# fltest_gpio.sh GPIO_1 0 0                       // drive GPIO1_0 low
```

### 4.23 Key Test

Use `fltest_keytest` to test the three carrier board keys K1, K2, and K3, whose key codes are 115, 102, and 114 respectively.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872404419_064527f5_d66e_4cc8_ae46_05199b850c8a.png" width="800" height="487" alt="Image">

Run `fltest_keytest`, then press and release each key in turn. The terminal prints:

```plain
root@okmx8mm:~# fltest_keytest
key115 Presse                                                             // K1 pressed
key115 Released                                                           // K1 released
key102 Presse                                                             // K2 pressed
key102 Released                                                           // K2 released
key114 Presse                                                             // K3 pressed
key114 Released                                                           // K3 released
```

### 4.24 QSPI Test

**Note: Do not perform this test if the system boots from NOR flash. These operations will damage the U-Boot image stored in NOR flash.**

1. The QSPI driver is enabled by default. If the chip is present on the carrier board, its partition information is available after boot:

   ```plain
   root@okmx8mm:~# cat /proc/mtd
   dev:    size   erasesize  name
   mtd0: 01000000 00010000 "30bb0000.spi"
   ```

2. The factory QSPI flash contains no filesystem. Use the following command to format the partition as JFFS2. Formatting NOR flash may take some time.

   ```plain
   root@okmx8mm:~# flash_erase -j /dev/mtd0 0 0
   Erasing 16384 Kibyte @ 0 -- 100 % complete 
   flash_erase: 0 : Cleanmarker Updated.
   flash_erase: 10000 : Cleanmarker Updated.
   flash_erase: 20000 : Cleanmarker Updated.
   flash_erase: 30000 : Cleanmarker Updated.
   flash_erase: 40000 : Cleanmarker Updated.
   flash_erase: 50000 : Cleanmarker Updated.
   ..............................................
   flash_erase: fc0000 : Cleanmarker Updated.
   flash_erase: fd0000 : Cleanmarker Updated.
   flash_erase: fe0000 : Cleanmarker Updated.
   flash_erase: ff0000 : Cleanmarker Updated.
   root@okmx8mm:~# mount -t jffs2 /dev/mtdblock0 /mnt/
   ```

3. Use `dd` to test reads and writes on NOR Flash:

   ```plain
   root@okmx8mm:~# dd if=/dev/urandom of=./test bs=100k count=1 conv=fsync oflag=direct
   1+0 records in
   1+0 records out
   102400 bytes (102 kB, 100 KiB) copied, 0.00875525 s, 11.7 MB/s
   root@okmx8mm:~# 
   root@okmx8mm:~# dd if=./test of=/dev/mtdblock0 bs=100k count=1 conv=fsync oflag=direct
   1+0 records in
   1+0 records out
   102400 bytes (102 kB, 100 KiB) copied, 0.622012 s, 165 kB/s
   root@okmx8mm:~# 
   root@okmx8mm:~# 
   root@okmx8mm:~# 
   root@okmx8mm:~# dd if=/dev/mtdblock0 of=./test2 bs=100k count=1 conv=fsync iflag=direct
   1+0 records in
   1+0 records out
   102400 bytes (102 kB, 100 KiB) copied, 0.0173696 s, 5.9 MB/s
   root@okmx8mm:~# 
   root@okmx8mm:~# 
   ```

4. Matching MD5 checksums for the written and read images indicate a successful test:

   ```plain
   root@okmx8mm:~# md5sum test test2
   380245d20bd86951035f85234bcdd6c9  test
   380245d20bd86951035f85234bcdd6c9  test2
   ```

### 4.25 RS485 Test

UART1 is used for RS485 communication. Connect the RS485 interfaces of two OK-MX8MM-C carrier boards using jumper wires: RS485A to RS485A and RS485B to RS485B, as shown in the carrier board schematic.

Power on both boards. After booting, run the following on the receiving board; it waits for data:

```plain
root@okmx8mm:~# fltest_uarttest -d /dev/ttymxc0 -r
```

On the other board, run the following to send data. The test program exits after sending and prints the transmitted data:

```plain
root@okmx8mm:~# fltest_uarttest -d /dev/ttymxc0 -w
tx_0: Dpo2xB55Jzkye0Vf8CZCeIJqPsdiNkha
```

The receiving end prints the data and exits:

```plain
rx_0: Dpo2xB55Jzkye0Vf8CZCeIJqPsdiNkha
```

Compare the transmitted and received data; matching data indicates a successful test.

### 4.26 Suspend and Wake Test

The OK-MX8MM-C supports system suspend and wake-up via the serial port.

Enable serial wake-up:

```plain
root@okmx8mm:~# echo enabled > /sys/class/tty/ttymxc1/power/wakeup
```

Enter suspend:

```plain
root@okmx8mm:~# echo mem > /sys/power/state 
[ 1119.939519] PM: suspend entry (deep)
[ 1119.944683] Filesystems sync: 0.001 seconds
[ 1119.951591] rtk_btusb: rtkbt_pm_notify: pm_event 3
[ 1119.956419] rtk_btusb: rtkbt_pm_notify: suspend prepare
[ 1119.961670] rtk_btusb: Remote wakeup not support, set intf->needs_binding = 1
[ 1119.968882] Freezing user space processes
[ 1119.974576] Freezing user space processes completed (elapsed 0.001 seconds)
[ 1119.981574] OOM killer disabled.
[ 1119.984807] Freezing remaining freezable tasks
[ 1119.990526] Freezing remaining freezable tasks completed (elapsed 0.001 seconds)
[ 1119.997943] printk: Suspending console(s) (use no_console_suspend to debug)
```

Press Enter on the serial console to wake the board:

```plain
[ 1120.009840] RTW:  suspend start
[ 1120.009849] RTW: ==> rtw_suspend_common (kworker/u8:5:967)
[ 1120.009854] RTW: rtw_suspend_common bup=0 bDriverStopped=True bSurpriseRemoved = False
[ 1120.009859] RTW: <===  rtw_suspend_common return 0.............. in 0ms
[ 1120.009864] rtk_btusb: btusb_suspend message.event 0x2, data->suspend_count 0
[ 1120.009868] rtk_btusb: btusb_suspend: suspending...
[ 1120.045284] fec 30be0000.ethernet eth0: Link is Down
[ 1120.082188] PM: suspend devices took 0.076 seconds
[ 1120.099354] Disabling non-boot CPUs ...
[ 1120.100100] IRQ221: set affinity failed(-22).
[ 1120.100158] psci: CPU1 killed (polled 0 ms)
[ 1120.101417] IRQ221: set affinity failed(-22).
[ 1120.102482] psci: CPU2 killed (polled 0 ms)
[ 1120.103803] IRQ221: set affinity failed(-22).
[ 1120.103871] psci: CPU3 killed (polled 0 ms)
[ 1120.104701] Enabling non-boot CPUs ...
[ 1120.105112] Detected VIPT I-cache on CPU1
......
[ 1123.844551] OOM killer enabled.
[ 1123.847160] rtk_btusb: fw_version = 0x829a4b4a
[ 1123.847729] Restarting tasks ... 
[ 1123.852138] rtk_btusb: number_of_total_patch = 3
[ 1123.854952] now in rfkill_fop_read 11 
[ 1123.855712] rtk_btusb: chipID 3
[ 1123.861568] now in rfkill_fop_read 11 
[ 1123.863889] rtk_btusb: patch_length 0x7ea0
[ 1123.863899] rtk_btusb: start_offset 0x00004940
[ 1123.863901] rtk_btusb: Svn version:    24232
[ 1123.863903] rtk_btusb: Coexistence: BTCOEX_20200103-3535
[ 1123.863906] rtk_btusb: buf_len = 0x7eae
[ 1123.863949] rtk_btusb: fw: exists, config file: exists
[ 1123.867444] done.
[ 1123.870888] rtk_btusb: load_firmware done
[ 1123.874976] random: crng reseeded on system resumption
[ 1123.879426] rtk_btusb: download_data start
[ 1123.913341] Hot alarm is canceled. GPU3D clock will return to 64/64
[ 1123.920062] rtk_btusb: rtkbt_pm_notify: pm_event 4
[ 1123.924925] PM: suspend exit
```

## 5. Multimedia Tests

The OK-MX8MM-C uses GStreamer for audio and video processing with hardware-accelerated encoding and decoding. This chapter uses GStreamer command-line examples. Qt multimedia classes also support hardware-accelerated encoding and decoding for GUI applications (see Chapter 3).

The OK-MX8MM-C integrates a VPU with the following hardware codec capabilities:

- Video decode: H.264, H.265, VP8, VP9, up to 1080p at 60 fps
- Video encode: H.264, VP8, up to 1080p at 60 fps

Hardware codec parameters:

| | Format | Profile | Resolution | Frame rate | Bitrate |
| --- | --- | --- | --- | --- | --- |
| **Video Decoder** | HEVC | main / main 10 | 1920×1080 | 60 fps | 160 Mbps |
| **Video Decoder** | H.264 | HP / MP / BP | 1920×1080 | 60 fps | 60 Mbps |
| **Video Decoder** | VP9 | Profile 0, 2 | 1920×1080 | 60 fps | 100 Mbps |
| **Video Decoder** | VP8 | — | 1920×1080 | 60 fps | 60 Mbps |
| **Video Encoder** | H.264 | HP / MP / BP | 1920×1080 | 60 fps | 60 Mbps |
| **Video Encoder** | VP8 | — | 1920×1080 | 60 fps | 60 Mbps |

### 5.1 Audio and Video Playback

#### Playback with `gplay`

`gplay` is a GStreamer-based media player that automatically selects suitable plugins for hardware-accelerated playback.

```plain
root@okmx8mm:~# gst-play-1.0 /home/forlinx/video/1080p_30fps_h265.mp4
```

#### Playback with `gst-launch`

`gst-launch` is a development and debugging utility that provides more flexible pipeline configuration than `gplay`.

Audio only:

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=/home/forlinx/audio/30s.mp3 ! id3demux ! queue ! mpegaudioparse ! decodebin ! audioconvert ! audioresample ! pulsesink
```

Video only:

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=/home/forlinx/video/1080p_60fps_h264-30S.mp4 typefind=true ! video/quicktime ! aiurdemux ! queue max-size-time=0 ! vpudec ! imxvideoconvert_g2d ! video/x-raw, format=RGB16, width=1024, height=600 ! waylandsink
```

Audio and video together:

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=/home/forlinx/video/1080p_60fps_h264-30S.mp4 typefind=true ! video/quicktime ! aiurdemux name=demux demux. ! queue max-size-buffers=0 max-size-time=0 ! vpudec !  imxvideoconvert_g2d ! video/x-raw, format=RGB16, width=1024, height=600 ! waylandsink demux. ! queue max-size-buffers=0 max-size-time=0 ! decodebin ! audioconvert ! audioresample ! pulsesink
```

### 5.2 Hardware Video Encoding

The OK-MX8MM-C supports H.264 and VP8 encoding up to 1080p at 60 fps.

#### H.264 Hardware Encoding

Encode a YUV420 source to H.264 using `videotestsrc` as the data source:

```plain
root@okmx8mm:~# gst-launch-1.0 videotestsrc num-buffers=300 ! "video/x-raw,format=YUY2,width=1920,height=1080,framerate=60/1" ! vpuenc_h264 ! queue ! h264parse ! qtmux ! filesink location=yuv2h264.mp4
```

Play the encoded H.264 video:

```plain
root@okmx8mm:~# gst-play-1.0 yuv2h264.mp4 
```

#### VP8 Hardware Encoding

Encode a YUV420 source to VP8:

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=/home/forlinx/video/yuv420_p352x288.yuv ! videoparse format=2 width=352 height=288 ! video/x-raw,width=352,height=288 ! vpuenc_vp8 ! queue ! qtmux ! filesink location=yuv2vp8.mkv
```

Play the encoded VP8 video:

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=yuv2vp8.mkv ! qtdemux ! queue ! vpudec ! waylandsink 
```

### 5.3 Hardware Video Decoding

The OK-MX8MM-C supports hardware decoding of H.264, H.265, VP8, and VP9 up to 1080p at 60 fps.

Hardware decoding uses the `vpudec` element, which outputs NV12, I420, or YV12.

#### H.264 Decoding

Decode and play an H.264 file:

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=/home/forlinx/video/1080p_60fps_h264-30S.mp4 typefind=true ! video/quicktime ! aiurdemux ! queue max-size-time=0 ! vpudec ! imxvideoconvert_g2d ! video/x-raw, format=RGB16, width=1024, height=600 ! waylandsink 
```

Decode and play an H.264 file with audio:

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=/home/forlinx/video/1080p_60fps_h264-30S.mp4 typefind=true ! video/quicktime ! aiurdemux name=demux demux. ! queue max-size-buffers=0 max-size-time=0 ! vpudec ! imxvideoconvert_g2d ! video/x-raw, format=RGB16, width=1024, height=600 ! waylandsink demux. ! queue max-size-buffers=0 max-size-time=0 ! decodebin ! audioconvert ! audioresample ! pulsesink 
```

#### H.265 Decoding

Decode and play an H.265 file:

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=/home/forlinx/video/1080p_30fps_h265-30S.mp4 typefind=true ! video/quicktime ! aiurdemux ! queue max-size-time=0 ! vpudec ! imxvideoconvert_g2d ! video/x-raw, format=RGB16, width=1024, height=600 ! waylandsink 
```

Decode and play an H.265 file with audio:

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=/home/forlinx/video/1080p_30fps_h265-30S.mp4 typefind=true ! video/quicktime ! aiurdemux name=demux demux. ! queue max-size-buffers=0 max-size-time=0 ! vpudec ! imxvideoconvert_g2d ! video/x-raw, format=RGB16, width=1024, height=600 ! waylandsink demux. ! queue max-size-buffers=0 max-size-time=0 ! decodebin ! audioconvert ! audioresample ! pulsesink 
```

#### VP8 Decoding

Decode and play a VP8 file:

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=/home/forlinx/video/1080p_30fps_vp8.webm typefind=true ! video/x-matroska ! aiurdemux ! queue max-size-time=0 ! vpudec ! imxvideoconvert_g2d ! video/x-raw, format=RGB16,width=1024, height=600 ! waylandsink 
```

Decode and play a VP8 file with audio:

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=/home/forlinx/video/1080p_30fps_vp8.webm typefind=true ! video/x-matroska ! aiurdemux name=demux demux. ! queue max-size-buffers=0 max-size-time=0 ! vpudec ! imxvideoconvert_g2d ! video/x-raw,format=RGB16,width=1024, height=600 ! waylandsink demux. ! queue max-size-buffers=0 max-size-time=0 ! decodebin ! audioconvert ! audioresample ! pulsesink 
```

#### VP9 Decoding

Decode and play a VP9 file:

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=/home/forlinx/video/1080p_30fps_vp9.webm typefind=true ! video/x-matroska ! aiurdemux ! queue max-size-time=0 ! vpudec ! imxvideoconvert_g2d ! video/x-raw, format=RGB16,width=1024, height=600 ! waylandsink 
```

Decode and play a VP9 file with audio:

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=/home/forlinx/video/1080p_30fps_vp9.webm typefind=true ! video/x-matroska ! aiurdemux name=demux demux. ! queue max-size-buffers=0 max-size-time=0 ! vpudec ! imxvideoconvert_g2d ! video/x-raw,format=RGB16,width=1024, height=600 ! waylandsink demux. ! queue max-size-buffers=0 max-size-time=0 ! decodebin ! audioconvert ! audioresample ! pulsesink 
```

### 5.4 Video Conversion (CSC, Scaling, and Rotation)

The OK-MX8MM-C provides the `imxvideoconvert_g2d` element with the following functions:

- Color space conversion
- Scaling
- Rotation

**Note: For color space conversion, `imxvideoconvert_g2d` supports conversion to RGB only.**

#### Color Space Conversion

Convert the built-in GStreamer NV12 video source to RGB16:

```plain
root@okmx8mm:~# gst-launch-1.0 videotestsrc ! video/x-raw,format=NV12 ! imxvideoconvert_g2d ! video/x-raw,format=RGB16 ! waylandsink 
```

#### H.264 Decoding and RGB16 Conversion with `imxvideoconvert_g2d`

```plain
root@okmx8mm:~# gst-launch-1.0 filesrc location=/home/forlinx/video/1080p_60fps_h264-30S.mp4 ! qtdemux ! queue ! h264parse ! vpudec ! imxvideoconvert_g2d ! video/x-raw, format=RGB16, width=1920, height=1080 ! waylandsink 
```

Other formats can be converted in the same way after decoding.

#### Video Scaling

Convert the built-in NV12 1280×720 source to RGB16 640×480:

```plain
root@okmx8mm:~# gst-launch-1.0 videotestsrc ! video/x-raw,format=NV12,width=1280,height=720 ! imxvideoconvert_g2d ! video/x-raw, format=RGB16, width=640, height=480 ! waylandsink 
```

#### Video Rotation

Rotate the built-in source by 90 degrees:

```plain
root@okmx8mm:~# gst-launch-1.0 videotestsrc ! imxvideoconvert_g2d rotation=1 ! waylandsink 
```

Rotate the built-in source by 180 degrees:

```plain
root@okmx8mm:~# gst-launch-1.0 videotestsrc ! imxvideoconvert_g2d rotation=2 ! waylandsink 
```

### 5.5 Video Composition

The OK-MX8MM-C uses `imxcompositor_g2d` for hardware-accelerated video composition. It outputs RGB video only.

#### Two-Source Video Composition

```plain
root@okmx8mm:~# gst-launch-1.0 imxcompositor_g2d name=comp sink_1::xpos=160 sink_1::ypos=480 ! glimagesink videotestsrc ! comp.sink_0 videotestsrc ! comp.sink_1
```

#### Two-Source Composition with a Red Background

```plain
root@okmx8mm:~# gst-launch-1.0 imxcompositor_g2d background=0x000000FF name=comp sink_1::xpos=160 sink_1::ypos=480 ! glimagesink videotestsrc ! comp.sink_0 videotestsrc ! comp.sink_1
```

#### Two-Source Composition with CSC, Scaling, and Rotation

```plain
root@okmx8mm:~# gst-launch-1.0 imxcompositor_g2d name=comp sink_0::width=640 sink_0::height=480 sink_1::xpos=160 sink_1::ypos=500 sink_1::width=640 sink_1::height=480 sink_1::rotate=1 ! video/x-raw,format=RGB16 ! glimagesink videotestsrc ! video/x-raw,format=NV12,width=320,height=240 ! comp.sink_0 videotestsrc ! video/x-raw,format=I420,width=320,height=240 ! comp.sink_1
```

#### Three-Source Composition with CSC, Scaling, Rotation, Alpha, Z-Order, and Aspect-Ratio Preservation

```plain
root@okmx8mm:~# gst-launch-1.0 imxcompositor_g2d name=comp sink_0::width=640 sink_0::height=480 sink_0::alpha=0.5 sink_0::z-order=3 sink_1::alpha=0.8 sink_1::z-order=2 sink_1::xpos=160 sink_1::ypos=120 sink_1::width=640 sink_1::height=480 sink_1::rotate=1 sink_2::xpos=320 sink_2::ypos=240 sink_2::width=500 sink_2::height=500 sink_2::alpha=0.6 sink_2::keep-ratio=true ! video/x-raw,format=RGB16 ! glimagesink videotestsrc ! video/x-raw,format=NV12,width=320,height=240 ! comp.sink_0 videotestsrc ! video/x-raw,format=I420,width=320,height=240 ! comp.sink_1 videotestsrc ! video/x-raw,format=RGB16,width=320,height=240 ! comp.sink_2
```

### 5.6 Camera Test

**Note: Video device node numbers may vary depending on the connected cameras. Select the appropriate `/dev/videoX` node.**

#### 5.6.1 USB Camera Test

Verify that the UVC camera is detected (`/dev/video3` in this example), then list its supported formats and resolutions:

```plain
root@okmx8mm:~# v4l2-ctl --list-devices
i.MX6S_CSI (platform:32e20000.csi1_bridge):
        /dev/video0

vsi_v4l2dec (platform:vsi_v4l2dec):
        /dev/video2

vsi_v4l2enc (platform:vsi_v4l2enc):
        /dev/video1

RMONCAM FHD 1080P: RMONCAM FHD  (usb-ci_hdrc.1-1.3):
        /dev/video3
        /dev/video4
        /dev/media0
root@okmx8mm:~# 

root@okmx8mm:~# v4l2-ctl --list-formats-ext -d /dev/video3
ioctl: VIDIOC_ENUM_FMT
        Type: Video Capture

        [0]: 'MJPG' (Motion-JPEG, compressed)
                Size: Discrete 1920x1080
                        Interval: Discrete 0.017s (60.000 fps)
                Size: Discrete 160x120
                        Interval: Discrete 0.017s (60.000 fps)
                Size: Discrete 320x240
                        Interval: Discrete 0.017s (60.000 fps)
                Size: Discrete 352x288
                        Interval: Discrete 0.017s (60.000 fps)
                Size: Discrete 640x480
                        Interval: Discrete 0.017s (60.000 fps)
                Size: Discrete 800x600
                        Interval: Discrete 0.017s (60.000 fps)
                Size: Discrete 1024x768
                        Interval: Discrete 0.017s (60.000 fps)
                Size: Discrete 1280x720
                        Interval: Discrete 0.017s (60.000 fps)
                Size: Discrete 1280x960
                        Interval: Discrete 0.017s (60.000 fps)
        [1]: 'YUYV' (YUYV 4:2:2)
                Size: Discrete 1920x1080
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 640x480
                        Interval: Discrete 0.033s (30.000 fps)
                Size: Discrete 1280x720
                        Interval: Discrete 0.100s (10.000 fps)
                Size: Discrete 800x600
                        Interval: Discrete 0.050s (20.000 fps)
                Size: Discrete 960x540
                        Interval: Discrete 0.050s (20.000 fps)
                Size: Discrete 1280x960
                        Interval: Discrete 0.125s (8.000 fps).....
```

##### Camera Preview

```plain
root@okmx8mm:~# gst-launch-1.0 v4l2src device=/dev/video3 io-mode=2 ! video/x-raw, format=YUY2, width=640, height=480,framerate=30/1 ! imxvideoconvert_g2d ! queue ! video/x-raw, format=RGB16, width=640, height=480 ! waylandsink
Setting pipeline to PAUSED ...
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
Redistribute latency...
^Chandling interrupt.
Interrupt: Stopping pipeline ...
Execution ended after 0:00:02.338545375
Setting pipeline to NULL ...
Total showed frames (63), playing for (0:00:02.338408250), fps (26.941).
Freeing pipeline ...
root@okmx8mm:~# 
```

The display shows the camera preview. Press Ctrl+C in the terminal to stop the preview.

##### Camera Snapshot

```plain
root@okmx8mm:~# gst-launch-1.0 v4l2src device=/dev/video3 io-mode=2 num-buffers=1 ! video/x-raw,format=YUY2,width=640,height=480,framerate=30/1 ! jpegenc ! filesink location=usb.jpeg
Setting pipeline to PAUSED ...
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
Redistribute latency...
Got EOS from element "pipeline0".
Execution ended after 0:00:00.287752375
Setting pipeline to NULL ...
Freeing pipeline ..
root@okmx8mm:~# 
```

The command saves `usb.jpeg` in the current directory. Display the image using:

```plain
root@okmx8mm:~# gst-play-1.0 usb.jpeg --wait-on-eos
```

##### Camera Recording

```plain
root@okmx8mm:~# gst-launch-1.0 v4l2src device=/dev/video3 io-mode=2 ! video/x-raw, format=YUY2, width=640, height=480,framerate=30/1 ! imxvideoconvert_g2d ! tee name=t ! queue ! video/x-raw, format=RGB16, width=640, height=480 ! filesink location=uvc_pic.rgb16 t. ! queue ! waylandsink
Setting pipeline to PAUSED ...
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
Redistribute latency...
Redistribute latency...
^Chandling interrupt.
Interrupt: Stopping pipeline ...
Execution ended after 0:00:04.229906750
Setting pipeline to NULL ...
Total showed frames (120), playing for (0:00:04.229849750), fps (28.370).
Freeing pipeline ...
```

This command starts preview and recording. After a few seconds, press Ctrl+C to stop. Copy `uvc_pic.rgb16` to a Windows PC and open it with `yuv.exe` at 640 × 480.

#### 5.6.2 OV5640 Test

Verify that the OV5640 camera is detected (`/dev/video0` in this example), then list its supported formats and resolutions:

```plain
root@okmx8mm:~# v4l2-ctl --list-devices
i.MX6S_CSI (platform:32e20000.csi1_bridge):
        /dev/video0

vsi_v4l2dec (platform:vsi_v4l2dec):
        /dev/video2

vsi_v4l2enc (platform:vsi_v4l2enc):
        /dev/video1
root@okmx8mm:~# 
root@okmx8mm:~# v4l2-ctl --list-formats-ext -d /dev/video0
ioctl: VIDIOC_ENUM_FMT
        Type: Video Capture

        [0]: 'YUYV' (YUYV 4:2:2)
                Size: Discrete 640x480
                        Interval: Discrete 0.033s (30.000 fps)
                Size: Discrete 320x240
                        Interval: Discrete 0.033s (30.000 fps)
                Size: Discrete 720x480
                        Interval: Discrete 0.033s (30.000 fps)
                Size: Discrete 1280x720
                        Interval: Discrete 0.033s (30.000 fps)
                Size: Discrete 1920x1080
                        Interval: Discrete 0.033s (30.000 fps)
                Size: Discrete 2592x1944
                        Interval: Discrete 0.067s (15.000 fps)
```

##### Camera Preview

```plain
root@okmx8mm:~# gst-launch-1.0 v4l2src device=/dev/video0 io-mode=4 ! video/x-raw, format=YUY2, width=640, height=480,framerate=30/1 ! imxvideoconvert_g2d ! queue ! video/x-raw, format=RGB16, width=1024, height=600 ! waylandsink
Setting pipeline to PAUSED ...
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
[  780.867470] ov5640_mipi 3-003c: s_stream: 1
[  780.994945] skip frame 1
[  781.068072] skip frame 1
[  781.141229] skip frame 1
Redistribute latency...
^Chandling interrupt.
[  815.353969] ov5640_mipi 3-003c: s_stream: 0
Interrupt: Stopping pipeline ...
Execution ended after 0:00:34.650773000
Setting pipeline to NULL ...
Total showed frames (935), playing for (0:00:34.650677375), fps (26.984).
Freeing pipeline ...
root@okmx8mm:~# 
```

The display shows the camera preview. Press Ctrl+C in the terminal to stop the preview.

##### Camera Snapshot

```plain
root@okmx8mm:~# gst-launch-1.0 v4l2src device=/dev/video0 io-mode=4 num-buffers=10 ! video/x-raw,format=YUY2,width=640,height=480,framerate=30/1 ! jpegenc ! filesink location=5640.jpeg
Setting pipeline to PAUSED ...
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
[  964.043088] ov5640_mipi 3-003c: s_stream: 1
[  964.183115] skip frame 1
[  964.256271] skip frame 1
[  964.329399] skip frame 1
Redistribute latency...
Got EOS from element "pipeline0".[  965.260462] ov5640_mipi 3-003c: s_stream: 0

Execution ended after 0:00:01.396609875
Setting pipeline to NULL ...
Freeing pipeline ...
root@okmx8mm:~# 
```

The command saves `5640.jpeg` in the current directory. Display the image using:

```plain
root@okmx8mm:~# gst-play-1.0 5640.jpeg --wait-on-eos
```

##### Camera Recording

```plain
root@okmx8mm:~# gst-launch-1.0 v4l2src device=/dev/video0 io-mode=4 ! video/x-raw, format=YUY2, width=1280, height=720,framerate=30/1 ! imxvideoconvert_g2d ! tee name=t ! queue ! video/x-raw, format=RGB16, width=1280, height=720 ! filesink location=5640_video.rgb16 t. ! queue ! waylandsink
Setting pipeline to PAUSED ...
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
[ 1387.535109] ov5640_mipi 3-003c: s_stream: 1
[ 1387.643053] skip frame 1
[ 1387.709709] skip frame 1
[ 1387.776365] skip frame 1
Redistribute latency...
Redistribute latency...
^Chandling interrupt.
Interrupt: Stopping pipeline ...
Execution ended after 0:00:0[ 1392.192983] ov5640_mipi 3-003c: s_stream: 0
4.758922875
Setting pipeline to NULL ...
Total showed frames (132), playing for (0:00:04.758888250), fps (27.738).
Freeing pipeline ...
```

This command starts preview and recording. After a few seconds, press Ctrl+C to stop. Copy `5640_video.rgb16` to a Windows PC and open it with `yuvplayer.exe` at 1280 × 720.

### 5.7 OpenCV Test

The OK-MX8MM-C supports OpenCV 3.4. Connect an MIPI-DSI display and a USB camera to the board, then run the edge detection test:

```plain
root@okmx8mm:~# fltest_opencv
```

The display shows:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872406112_88acff4a_ea6d_4509_8e65_d5ff2a46f208.png" width="800" height="456" alt="Image">

Press Ctrl+C when the test is complete.

## 6. System Configuration

### 6.1 Logo Replacement

The OK-MX8MM-C displays a logo during U-Boot startup and through Weston.

#### U-Boot Logo

U-Boot currently supports MIPI displays. To replace the U-Boot logo, power on the board and replace the image in `/run/media/mmcblk2p1`. For the 1024 × 600 MIPI panel, replace `1024x600.bmp` with the new image, retaining the original filename.

#### Weston Logo

Weston uses the logo as its background image. Edit `/etc/xdg/weston/weston.ini` and replace the path in `background-image=/home/forlinx/logo/logo-1024x600.png` with the path to the new logo.

### 6.2 Application Autostart Configuration

The OK-MX8MM-C uses systemd to run the predefined `/etc/autorun.sh` script at boot. Modify this script to launch an application automatically.

A new systemd service can also be created to launch an application at boot.

### 6.3 Watchdog Configuration in U-Boot

The watchdog is disabled in U-Boot by default. Enable it using the environment variables below, or modify the device tree or source code to enable it by default.

```plain
u-boot=> setenv wdt_start 1
u-boot=> setenv wdt_timeout 10
u-boot=> saveenv
Saving Environment to MMC... Writing to MMC(2)... OK
```

After rebooting the board, the following message appears in the boot log, indicating that the watchdog is enabled:

```plain
WDT:   Started watchdog@30280000 with servicing every 1000ms (10s timeout)
```

Once enabled, the watchdog is serviced by U-Boot to prevent a reset. After U-Boot starts the kernel, the watchdog resets the system after 10 seconds unless the kernel reinitializes or services it.

The default device tree of the OK-MX8MM-C reinitializes the watchdog.

### 6.4 Kernel and Device Tree Loading over TFTP in U-Boot

U-Boot supports TFTP transfers, including loading the kernel and device tree. Configure a TFTP server before running the example commands below.

```plain
u-boot=> setenv gatewayip 192.168.1.1
u-boot=> setenv ipaddr 192.168.1.20
u-boot=> setenv netmask 255.255.255.0
u-boot=> setenv serverip 192.168.1.31
u-boot=> ping 192.168.1.31
Using ethernet@30be0000 device
host 192.168.1.31 is alive
u-boot=> tftp ${fdt_addr_r} OK8MM-C.dtb
Using ethernet@30be0000 device
TFTP from server 192.168.1.31; our IP address is 192.168.1.20
Filename 'OK8MM-C.dtb'.
Load address: 0x43000000
Loading: ####
         680.7 KiB/s
done
Bytes transferred = 50238 (c43e hex)
u-boot=> tftp ${loadaddr} Image
Using ethernet@30be0000 device
TFTP from server 192.168.1.31; our IP address is 192.168.1.20
Filename 'Image'.
Load address: 0x40400000
Loading: #################################################################
         #################################################################
         .........................................
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #################################################################
         #
         7.4 MiB/s
done
Bytes transferred = 43893248 (29dc200 hex)
u-boot=> setenv bootargs ${jh_clk} ${mcore_clk} console=${console} root=${mmcroot}
u-boot=> booti ${loadaddr} - ${fdt_addr_r}
## Flattened Device Tree blob at 43000000
   Booting using the fdt blob at 0x43000000
Working FDT set to 43000000
   Using Device Tree in place at 0000000043000000, end 000000004300f43d
Working FDT set to 43000000
adv7535_mipi2hdmi adv7535@3d: Can't find cec device id=0x3c
fail to probe panel device adv7535@3d
mxs_video lcdif@32e00000: failed to get any video link display timings
probe video device failed, ret -22

Starting kernel ...
```

## 7. System Flashing

The OK-MX8MM-C supports system programming via USB OTG using `uuu` or via TF card. The required tools are included in the user materials.

**Note: If programming with `uuu` fails or stalls on first use, the required driver may be missing from the PC. Use the driver tool to check for missing drivers, or try another PC.**

### 7.1 Required Images

🛤️ Image path: `Software Materials\2-Images and Source\0-Images`

| Image | Description |
| :---: | --- |
| flash.bin | U-Boot to be programmed to eMMC |
| flash_qspi.bin | U-Boot to be programmed to NOR Flash |
| rootfs.sdcard.a* | Files split from the complete eMMC filesystem |
| ramdisk.img.gz | Ramdisk filesystem used for TF-card programming |
| Image | Kernel image |
| OK8MM-C.dtb | Device tree for the board |

The `rootfs.sdcard.a*` files are segments of `rootfs.sdcard`, created to accommodate filesystems with file size limits. Concatenate them to reconstruct the complete eMMC filesystem image, `rootfs.sdcard`. The following sections distinguish the complete image from its split files.

On Linux, concatenate the files using:

```plain
root@5d90dd71f33a:~# cat rootfs.sdcard.a* > rootfs.sdcard
```

When programming with `uuu`, place the `uuu` tool and the images in the same directory.

### 7.2 OTG Programming of U-Boot

#### 7.2.1 U-Boot Programming to eMMC

Connect the board’s Micro-USB port to the PC using a USB cable. Set the DIP switches to OTG programming mode, then power on the board.

On the PC, open Command Prompt as an administrator and program U-Boot to eMMC with `uuu.exe`:

```plain
D:\uuu>uuu.exe -b emmc flash.bin
```

Example programming output:

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872409020_166581c9_66e9_4452_9912_fa83a27993c2.png)

U-Boot is written to the `boot0` partition of eMMC.

#### 7.2.2 U-Boot Programming to an SD Card

Connect the board’s Micro-USB port to the PC using a USB cable. Set the DIP switches to OTG programming mode, then power on the board.

On the PC, open Command Prompt as an administrator and program U-Boot to the SD card with `uuu.exe`:

```plain
D:\uuu>uuu.exe -b sd flash.bin
```

Example programming output:

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872409094_59688238_2287_485c_a86d_ff96d7bde11b.png)

U-Boot is written at offset 32 KB of the SD card.

#### 7.2.3 U-Boot Programming to QSPI Flash

Connect the board’s Micro-USB port to the PC using a USB cable. Set the DIP switches to OTG programming mode, then power on the board.

On the PC, open Command Prompt as an administrator and program U-Boot to QSPI flash with `uuu.exe`:

```plain
D:\uuu>uuu.exe -b qspi flash_qspi.bin
```

Example programming output:

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872409163_aa43a502_c5af_4a38_bc4f_33da542ae634.png)

### 7.3 OTG Programming of the Filesystem

#### 7.3.1 Filesystem Programming to eMMC

Connect the board’s Micro-USB port to the PC using a USB cable. Set the DIP switches to OTG programming mode, then power on the board.

On the PC, open Command Prompt as an administrator and program U-Boot and the filesystem to eMMC with `uuu.exe`:

```plain
D:\uuu>uuu.exe -b emmc_all flash.bin rootfs.sdcard
```

Example programming output:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872409237_dcb9c46d_4446_40c7_a4d0_946ae6a55bdd.png" width="800" height="189" alt="Image">

#### 7.3.2 Filesystem Programming to a TF Card

Connect the board’s Micro-USB port to the PC using a USB cable. Set the DIP switches to OTG programming mode, then power on the board.

On the PC, open Command Prompt as an administrator and program U-Boot and the filesystem to the TF card with `uuu.exe`:

```plain
D:\uuu>uuu.exe -b sd_all flash.bin rootfs.sdcard
```

Example programming output:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-manual-en/1735872409310_5350571d_e9ff_4a11_a068_96f84e2f9cf1.png" width="800" height="191" alt="Image">

### 7.4 Programming U-Boot from the Filesystem

#### 7.4.1 U-Boot Programming to SPI Flash

Copy `flash_qspi.bin` to `/home/root/` on the board and run the following commands to write the U-Boot image to SPI flash:

```plain
root@okmx8mm:~# cat /proc/mtd                         
dev:    size   erasesize  name
mtd0: 01000000 00010000 "30bb0000.spi"
root@okmx8mm:~# dd if=flash_qspi.bin of=/dev/mtdblock0
2729+1 records in
2729+1 records out
1397456 bytes (1.4 MB, 1.3 MiB) copied, 7.76364 s, 180 kB/s
```

U-Boot is written to SPI flash with no offset.

#### 7.4.2 U-Boot Programming to eMMC

Copy `flash.bin` to `/home/root/` on the board and run the following commands to write it to eMMC:

```plain
root@okmx8mm:~# echo 0 > /sys/block/mmcblk2boot0/force_ro
root@okmx8mm:~# dd if=flash.bin of=/dev/mmcblk2boot0 conv=notrunc seek=33 bs=1K
1518+1 records in
1518+1 records out
1555104 bytes (1.6 MB, 1.5 MiB) copied, 0.105652 s, 14.7 MB/s
root@okmx8mm:~# echo 1 > /sys/block/mmcblk2boot0/force_ro
```

### 7.5 Programming via TF Card

#### 7.5.1 Programming Card Creation

- **Format the TF card as FAT32 and connect it to the PC using a USB card reader.**
- **Use a TF card with at least 16 GB of capacity.**

🛤️ Card creation script: `OK-MX8MM-C (Linux)\02-User Materials\01-Software Materials\04-Tools\mksdcard8mm.sh`

Create the programming card as follows:

Copy the card creation script (see the path above) and `flash.bin` to the virtual machine. Connect the TF card to the virtual machine, navigate to the script directory, and run the script.

```plain
forlinx@ubuntu:~/8mm$ ls
flash.bin  mksdcard8mm.sh
forlinx@ubuntu:~/8mm$ sudo ./mksdcard8mm.sh 
[sudo] password for forlinx:               // enter the forlinx user password (no echo), then press Enter
........................... 
Availible Drives to write images to: 
 
#  major   minor    size   name 
1:   8       16   31178752 sdb
 
Enter Device Number: 1
 

sdb was selected

################################################################################

        **********WARNING**********

    Selected Device is greater then 16GB
    Continuing past this point will erase data from device
    Double check that this is the correct SD Card

################################################################################

Would you like to continue [y/n] : y

 


Checking the device is unmounted
unmounting device '/dev/sdb1'
Would you like to re-partition the drive anyways [y/n] : y

 
Now partitioning sdb ...


################################################################################

        Now making 1 partitions

################################################################################

1+0 records in
1+0 records out
1024 bytes (1.0 kB, 1.0 KiB) copied, 0.0263536 s, 38.9 kB/s
DISK SIZE - 31927042048 bytes

Welcome to fdisk (util-linux 2.34).
Changes will remain in memory only, until you decide to write them.
Be careful before using the write command.

Device does not contain a recognized partition table.
Created a new DOS disklabel with disk identifier 0xeb61e7ff.

Command (m for help): Partition type
   p   primary (0 primary, 0 extended, 4 free)
   e   extended (container for logical partitions)
Select (default p): Partition number (1-4, default 1): First sector (2048-62357503, default 2048): Last sector, +/-sectors or +/-size{K,M,G,T,P} (16384-62357503, default 62357503): 
Created a new partition 1 of type 'Linux' and of size 29.7 GiB.
Partition #1 contains a vfat signature.

Command (m for help): 
Selected partition 1
Hex code (type L to list all codes): Changed type of partition 'Linux' to 'W95 FAT32'.

Command (m for help): The partition table has been altered.
Calling ioctl() to re-read partition table.
Syncing disks.


################################################################################

        Partitioning Boot

################################################################################
mkfs.fat 4.1 (2017-01-24)
mkfs.fat: warning - lowercase labels might not work properly with DOS or Windows
Buring th sdfuse.bin to sdcard
1518+1 records in
1518+1 records out
1555104 bytes (1.6 MB, 1.5 MiB) copied, 0.673971 s, 2.3 MB/s

Syncing....

unmounting device '/dev/sdb1'
```

#### 7.5.2 Image Transfer to the Programming Card

In Windows, mount the TF card and copy `flash_qspi.bin`, `Image`, `flash.bin`, `OK8MM-C.dtb`, `ramdisk.img.gz`, and `rootfs.sdcard.a*` from `OK-MX8MM-C (Linux)\02-User Materials\01-Software Materials\03-Images and Source\01-Images` to the card.

| File | Description |
| :---: | --- |
| flash.bin | U-Boot to be programmed to eMMC |
| flash_qspi.bin | U-Boot to be programmed to NOR Flash |
| flash.bin | U-Boot to be programmed to eMMC |
| Image | Kernel image |
| OK8MM-C.dtb | Device tree |
| ramdisk.img.gz | Ramdisk image |
| rootfs.sdcard.a* | Image package containing U-Boot, kernel, and filesystem |

Forlinx provides `ramdisk.img.gz`, which contains the `update.sh` programming script executed by the filesystem init process by default. A custom ramdisk can also be built using tools such as BusyBox.

**Note: The kernel `Image` and DTB programmed to eMMC are included in `rootfs.sdcard.a*`. The kernel `Image` and DTB on the TF card are used only to boot the programming environment. To copy these files to eMMC after programming, modify the programming script in the ramdisk.**

#### 7.5.3 eMMC Programming from a TF Card

Set the DIP switches to TF card boot mode, insert the programming card, and power on the board.

U-Boot starts from the TF card and, if `ramdisk.img.gz` is read successfully, boots the filesystem from the ramdisk as configured in the default U-Boot environment.

After startup, the filesystem runs `/etc/update.sh` to program the target filesystem. The following output indicates successful programming:

```plain
update start...
......

Command (m for help): The partition table has been altered.
Calling ioctl() to re-read partition table
[  302.127165]  mmcblk2: p1 p2
[Done] 296s
Please remove SD CARD!!!, wait for reboot.
```








