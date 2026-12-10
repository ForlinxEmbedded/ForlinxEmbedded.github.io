# Linux 4.1.15_User's Manual_2.5

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.

Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms. 

The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## Revision History

| Date       | Manual Version | Revision History                                             |
| ---------- | :------------: | ------------------------------------------------------------ |
| 08/06/2020 |      V1.0      | Initial release of the Linux 4.1.15 and Qt 5.6 User Manual.  |
| 06/07/2020 |      V1.1      | Revised flashing instructions.                               |
| 22/09/2020 |      V1.2      | Added FTP service testing.                                   |
| 01/11/2020 |      V1.3      | Corrected documentation errors and revised audio configuration. |
| 13/04/2021 |      V1.4      | Added EC20 4G module testing.                                |
| 15/09/2021 |      V2.0      | Reorganized the manual and added command descriptions.       |
| 20/12/2021 |      V2.1      | Added commands for automatic display adaptation testing.     |
| 16/05/2022 |      V2.2      | Added Bluetooth testing for the Qt filesystem and revised audio and SSH commands. |
| 29/08/2022 |      V2.3      | Clarified the lack of GPRS support in the NAND filesystem, added RT8723BU Bluetooth support, <br />and revised default IP address descriptions for Ethernet and SSH. |
| 16/08/2023 |      V2.4      | Added NAU88C22 audio codec testing.                          |
| 23/10/2023 |      V2.5      | Added IPv6 testing.                                          |
| 16/07/2024 |      V2.5      | Initial Github release.                                      |

## Overview

This manual describes the OKMX6ULL-S development board, startup procedures, functional tests, and system flashing under Linux.

## Application Scope

This manual applies to OKMX6ULL-S boards with 512 MB RAM and 4 GB or 8 GB eMMC, or 256 MB RAM and 256 MB NAND flash.

## 1. Development Board Overview

The OKMX6ULL-S consists of a SoM and carrier board based on the low-power NXP i.MX 6ULL processor, featuring an Arm Cortex-A7 core operating at 800 MHz. Its power management architecture provides lower power consumption than ARM9-based SoMs. Interfaces include CAN, Wi-Fi, USB, UART, I2C, and Ethernet.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250513851_8a3b0f2f_7a44_4849_b179_46b66b80a5b1.jpeg)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250513851_8a3b0f2f_7a44_4849_b179_46b66b80a5b1.jpeg)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

**Note: Hardware specifications are not repeated in this manual. Before software development, consult the OKMX6ULL-S Hardware Manual in the hardware materials/user manuals directory for product naming conventions and hardware configurations. Original directory: `Hardware documentation\user's manual`.**

### 1.1 Linux 4.1.15 Software Resources

| Device | Kernel Driver Source Path | Device Node |
| --- | --- | --- |
| Ethernet | drivers/net/ethernet/freescale/fec_main.c | /sys/class/net/eth* |
| LCD backlight | drivers/video/backlight/pwm_bl.c | /sys/class/backlight |
| LED | drivers/leds/leds-gpio.c | /sys/class/leds/ |
| USB storage | drivers/usb/chipidea/ci_hdrc_imx.c | /dev/sdx |
| USB 4G | drivers/usb/serial/ | /dev/ttyUSB* |
| USB Camera | drivers/media/usb/uvc/uvc_video.c | /dev/videox |
| SD card | drivers/mmc/host/sdhci-esdhc-imx.c | /dev/block/mmcblk0pX |
| LCD FrameBuffer | drivers/video/fbdev/mxsfb.c | /dev/fb0 |
| FT5x06 capacitive touchscreen | drivers/input/touchsrcreen/edt-ft5x06.c | /dev/input/eventx |
| GT9xx capacitive touchscreen | drivers/input/touchscreen/ gt9xx.c | dev/input/eventx |
| RTC | drivers/rtc/rtc-pcf8563.c | /dev/rtcx |
| UART | drivers/tty/serial/imx.c | /dev/ttymxc* |
| Watchdog | drivers/watchdog/imx2_wdt.c | /dev/watchdog |
| CAN | drivers/net/can/flexcan.c | /sys/class/net/can* |
| WIFI | drivers/net/wireless/realtek | wlan0 |
| Audio | sound/soc/ | /dev/snd/ |
| SPI | drivers/spi/spi-imx.c | /dev/spidev0.0, etc. |
| MCP2515 | drivers/net/can/spi/mcp251x.c | /dev/canx |
| ADC | drivers/iio/adc/vf610_adc.c | iio:device0 |

### 1.2 Flashing and Boot Configuration

The OKMX6ULL-S supports flashing via USB OTG or SD card and booting from NAND or eMMC. Select the mode using the DIP switches. The figure shows NAND boot.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250514197_96c5fb5b_2dca_4e96_9d03_6adb27925171.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250514197_96c5fb5b_2dca_4e96_9d03_6adb27925171.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

| Mode | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SD card flashing | OFF | OFF | ON | OFF | ON | OFF | OFF | ON |
| NAND boot | OFF | OFF | OFF | ON | ON | OFF | OFF | ON |
| USB OTG flashing | ON | ON | OFF | OFF | OFF | OFF | OFF | OFF |
| eMMC boot | OFF | OFF | ON | OFF | OFF | OFF | OFF | OFF |

---

## 2. Startup Guide

### 2.1 Power-On Preparation

The board supports serial console and network login. Prepare the following equipment:

- 5 V / 3 A DC power cable
- Debug serial cable (for serial login)

The debug serial port uses a DB9 male connector. Connect it to the PC using a female-to-female crossover serial cable or a USB-to-RS232 cable to monitor board status.

- Ethernet cable (for network login)
- Boot-mode DIP switch verification

Verify that the DIP switches are set to the required boot mode. See Section *1.3, Flashing and Boot Configuration*. [Source reference](<https://forlinx-book.yuque.com/okypkp/okmx6ull-s/stzhqdri4hqg3stq#LXcBq>)

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250514552_776808bb_25f6_4d48_a0f2_e5f844b745f4.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250514552_776808bb_25f6_4d48_a0f2_e5f844b745f4.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

### 2.2 Serial Console Login

#### 2.2.1 Login Procedure

**Notes:**
- **Serial settings: 115200 baud, 8 data bits, 1 stop bit, no parity, and no flow control.**
- **The default serial console account is `root`, with no password. To change the password, see Section 3.1.4.1, FTP Service. [Source reference](<https://forlinx-book.yuque.com/okypkp/mqahl1/dobwbkp048bk4ipa#_3.1.4  以太网相关服务>)**
- **Install a serial terminal emulator on the Windows PC.**

The following procedure uses PuTTY as an example:

1. Connect the board to the PC using a serial cable. Identify the assigned COM port in Device Manager.

<<<<<<< HEAD
   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250514845_478b058d_59c3_47b8_b185_37e905454535.png)

2. Open PuTTY, select the detected COM port, and set the baud rate to 115200.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250515126_0cbc2a75_89b9_4cdd_8ccb_a2661d852a5f.png)

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250515504_b9346e02_2b1f_4504_bc1f_ebb60cd8626f.png)
=======
   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250514845_478b058d_59c3_47b8_b185_37e905454535.png)

2. Open PuTTY, select the detected COM port, and set the baud rate to 115200.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250515126_0cbc2a75_89b9_4cdd_8ccb_a2661d852a5f.png)

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250515504_b9346e02_2b1f_4504_bc1f_ebb60cd8626f.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

3. Log in as `root`. No password is required.

   ```text
   Freescale i.MX Release Distro 4.1.15-2.0.1 fl-imx6ull /dev/ttymxc0
   fl-imx6ull login: root
   ```

4. Display kernel version information:

   ```text
   root@fl-imx6ull:~# uname -a
   Linux fl-imx6ull 4.1.15-00035-g535f267 #1 SMP PREEMPT Wed Sep 9 15:20:52 CST 2020 armv7l GNU/Linux
   ```

   The output identifies the installed Linux 4.1.15 image.

#### 2.2.2 Serial Console Troubleshooting

If the PC has no serial port, use a USB-to-serial cable and install its driver.

Use a reliable serial cable to avoid corrupted output.

### 2.3 Network Login

#### 2.3.1 Network Connectivity Test

**Note: In the factory console filesystem, `eth0` defaults to 192.168.0.232 and `eth1` to 192.168.1.232.**

To change the default IP addresses, edit `/etc/network/interfaces`.

The factory Qt filesystem obtains IP addresses dynamically. To configure a static address, add `ifconfig eth0 192.168.0.232` to `/etc/rc.local`.

Connect the board to the PC via Ethernet. This example uses `eth0` and a PC address of 192.168.0.58. Perform board-side operations through the serial console.

Before network login, verify connectivity using `ping`:

1. Connect `eth0` to the PC and power on the board. After the kernel starts, the blue SoM heartbeat LED blinks and the PC Ethernet activity LED flashes rapidly.

<<<<<<< HEAD
   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250515732_2426e283_fa24_4348_8823_e7215a34f84f.png)

2. Disable the PC firewall and open the Run dialog.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250515926_22605014_9613_43d7_871f_4e601e5e29ff.png)

3. Open Command Prompt as administrator and run `ping` to verify connectivity.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250516260_cc92ef90_8fa9_4138_8419_cf6085568f0e.png)
=======
   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250515732_2426e283_fa24_4348_8823_e7215a34f84f.png)

2. Disable the PC firewall and open the Run dialog.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250515926_22605014_9613_43d7_871f_4e601e5e29ff.png)

3. Open Command Prompt as administrator and run `ping` to verify connectivity.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250516260_cc92ef90_8fa9_4138_8419_cf6085568f0e.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

A successful reply confirms connectivity.

#### 2.3.2 SSH Server

**Note:**

- **The factory SSH account is `root`, with no password.**
- **The filesystem uses Dropbear, a lightweight SSH server and client. The board can act as an SSH server.**

- **The following procedures describe access from Linux and Windows hosts. Configure credentials as needed; actual output may vary.**

##### Linux Host Access

Install and enable SSH on the Linux host as described in the application notes. This example uses an Ubuntu development environment.

1. Use the following configuration:

   Linux host: IP address 192.168.0.27; username `forlinx`; hostname `ubuntu`.

   Development board: IP address 192.168.0.232; username `root`; hostname `fl-imx6ull`.

2. Verify network connectivity between the host and board.

   ```text
   forlinx@ubuntu:~$ ping -c 5 192.168.0.232                            //-c 5 sends five ping requests
   PING 192.168.0.232 (192.168.0.232) 56(84) bytes of data.
   64 bytes from 192.168.0.232: icmp_seq=1 ttl=128 time=0.557 ms
   64 bytes from 192.168.0.232: icmp_seq=2 ttl=128 time=0.562 ms
   64 bytes from 192.168.0.232: icmp_seq=3 ttl=128 time=0.685 ms
   64 bytes from 192.168.0.232: icmp_seq=4 ttl=128 time=0.495 ms
   64 bytes from 192.168.0.232: icmp_seq=5 ttl=128 time=1.29 ms

   --- 192.168.0.232 ping statistics ---
   5 packets transmitted, 5 received, 0% packet loss, time 4074ms
   rtt min/avg/max/mdev = 0.495/0.718/1.291/0.293 ms
   ```

3. Connect to the board via SSH.

   ```text
   forlinx@ubuntu:~# ssh root@192.168.0.232
   The authenticity of host '192.168.0.232 (192.168.0.232)' can't be established.
   RSA key fingerprint is 8c:b8:9e:01:06:03:fb:f8:4c:4f:dd:db:79:28:d7:02.
   Are you sure you want to continue connecting (yes/no)? yes                     //Enter yes
   Warning: Permanently added '192.168.0.232' (RSA) to the list of known hosts.
   -sh: /home/root: Is a directory
   root@fl-imx6ull:~#                                   //The hostname confirms successful SSH login
   ```

   The shell prompt confirms successful login.

4. Exit the SSH session.

```text
root@fl-imx6ull: ~$ logout                                             //Exit the SSH session
Connection to 192.168.0.232 closed.
forlinx@ubuntu:~$                                  //The hostname confirms the SSH session has ended
```

##### Windows Host Access

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250516495_990356c4_6e11_42b8_a686_45f746e32795.png)

Click **Open**, then click **Yes** in the dialog to access the login prompt.

![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250516900_07045b97_7a1a_4480_876a_e7316d826cb3.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250516495_990356c4_6e11_42b8_a686_45f746e32795.png)

Click **Open**, then click **Yes** in the dialog to access the login prompt.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250516900_07045b97_7a1a_4480_876a_e7316d826cb3.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

```text
Login as：root
-sh: /home/root: Is a directory
root@fl-imx6ull:~#
```

### 2.4 Display Selection

The platform supports 4.3-, 5.6-, 7-, 8-, and 10.4-inch resistive touchscreens, a 7-inch capacitive touchscreen, and a 10.1-inch LVDS display. The default is a 7-inch LCD at 1024 × 600.

**Note:** **For the Forlinx 10.4-inch resistive touchscreen (800 × 600), see Section 3.1.13.3, Touchscreen. The default touch orientation is for the 8-inch 800 × 600 resistive touchscreen. [Source reference**](<https://forlinx-book.yuque.com/okypkp/mqahl1/dobwbkp048bk4ipa#_3.1.13  LCD test>)

Select the display size and resolution from the U-Boot menu during startup.

Open PuTTY and press **Space** after powering on the board to enter the main menu.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250517127_8a78711c_706d_4580_8f64_c0b107f900ab.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250517127_8a78711c_706d_4580_8f64_c0b107f900ab.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

U-Boot main menu options:

| No. | Function |
| --- | --- |
| 1 | Display selection (factory default: 7-inch LCD, 1024 × 600) |
| 2 | Touchscreen calibration settings |
| 9 | U-Boot command line |
| 0 | Reset |

Enter **1** to open **Switch panel**. The system restarts after a display is selected.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250517441_fac27b88_7ff3_47fb_8bef_31586cad46ed.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250517441_fac27b88_7ff3_47fb_8bef_31586cad46ed.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

The menu columns show the option number, resolution, and display size/type (`c` for capacitive, `r` for resistive). For example, enter 1 to select the 7-inch capacitive touchscreen at 800 × 480.

**Note:** **The display selection menu is unavailable when using a Forlinx auto-adaptive display.**

Enter **2** to open **Touch calibration**. The system boots after an option is selected.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250517657_90456c4c_f989_4260_a1dd_f56a8a9d4266.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250517657_90456c4c_f989_4260_a1dd_f56a8a9d4266.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

### 2.5 Touchscreen Calibration

On the first boot after flashing the Qt filesystem, touch each displayed crosshair (+) in sequence to calibrate the touchscreen. Subsequent boots do not display the calibration screen.

#### 2.5.1 Touchscreen Recalibration (eMMC Only)

Two recalibration methods are available.

##### Calibration File Removal

Delete the existing calibration file:

```text
root@fl-imx6ull:~# rm -rf /etc/pointercal.xinput
root@fl-imx6ull:~# sync
```

Reset or reboot the board and follow the calibration prompts.

##### Qt Calibration Utility

Use the **Calibrate Touchscreen** Qt application:

1. Boot the board to the Qt desktop.

<<<<<<< HEAD
   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250518028_d1056b82_bc9d_45d0_a35f_01110c477a6d.png)

2. Open the **Forlinx** menu and select **Utilities**.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250518289_9fe4470c_82ef_461f_b929_c3d3147546c8.png)

3. Select **Calibrate Touchscreen**.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250518724_181734f5_d778_4b8b_8d9b_93e3fa9ac702.png)

4. Touch each crosshair (+) in sequence to complete calibration.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250518956_c6517829_5f6a_4da7_9c75_531af2c3c96d.png)
=======
   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250518028_d1056b82_bc9d_45d0_a35f_01110c477a6d.png)

2. Open the **Forlinx** menu and select **Utilities**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250518289_9fe4470c_82ef_461f_b929_c3d3147546c8.png)

3. Select **Calibrate Touchscreen**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250518724_181734f5_d778_4b8b_8d9b_93e3fa9ac702.png)

4. Touch each crosshair (+) in sequence to complete calibration.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250518956_c6517829_5f6a_4da7_9c75_531af2c3c96d.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

### 2.6 System Partitions

#### 4 GB eMMC Partition Layout

| Partition | Name | Offset | Size | Filesystem | Contents |
| --- | --- | --- | --- | --- | --- |
| /dev/mmcblk1boot0 | Bootloader | 1 KB | 2 MB | RAW | Bootloader |
| /dev/mmcblk1p1 | Kernel | 10 MB | 500 MB | vfat | Kernel, DTB, etc. |
| /dev/mmcblk1p2 | Filesystem | Follow Boot | Remaining capacity | ext3 | Root filesystem |

Factory-default disk usage for the Qt filesystem is shown below. Actual values may vary.

```text
root@fl-imx6ull:~# df -m
Filesystem     1M-blocks  Used Available  Use% Mounted on
/dev/root           3015   733      2126  26%  /
devtmpfs             79     1        79   1%  /dev
tmpfs                 1     0         1   0%  /mnt/.psplash
tmpfs               240     1       239   1%  /run
tmpfs               240     1       239   1%  /var/volatile
/dev/mmcblk1p1      500   15       486   3%  /run/media/mmcblk1p1
```

Memory usage with no peripherals connected is shown below for reference.

```text
root@fl-imx6ull:~# free
              total        used        free      shared  buff/cache   available
Mem:       489520       28984     407520      1040    53016      392360
Swap:            0           0           0
```

#### 256 MB NAND Flash Partition Layout

| Partition | Name | Size | Contents |
| --- | --- | --- | --- |
| /dev/mtd0 | Bootloader | 4 MB | U-Boot |
| /dev/mtd1 | Logo | 2 MB | Logo |
| /dev/mtd2 | ENV | 1MB | ENV |
| /dev/mtd3 | Device tree | 3 MB | DTB |
| /dev/mtd4 | Kernel | 8 MB | Kernel |
| /dev/mtd5 | Filesystem | 238 MB | Filesystem |

Run `df -m` to display filesystem disk usage in MB. The factory console filesystem output is for reference only.

```text
root@fl-imx6ull:~# df -m
Filesystem           1M-blocks      Used Available Use% Mounted on
/dev/root                  236       133       104  56% /
devtmpfs                   112				 0       112   0% /dev
tmpfs                      112         0       112   0% /run
tmpfs                      112         0       112 0% /var/volatile
root@fl-imx6ull:~#
```

Run `free` to display memory usage. The example shows the board without peripherals; actual values may vary.

```text
root@fl-imx6ull:~# free
             total       used       free     shared    buffers     cached
Mem:       230312    31640      198672    176        0        11788
-/+ buffers/cache:       19852      210460
Swap:        0          0          0
root@fl-imx6ull:~# 
```

### 2.7 System Shutdown

The board can generally be powered off directly. Do not disconnect power during writes or active operations, as file corruption may require reflashing the firmware. Run `sync` before disconnecting power to flush pending writes.

**Note:** **Consider power-failure protection in end products based on the SoM to mitigate unexpected shutdowns.**

---

## 3. Command-Line Functional Tests

**Note:** **Forlinx validates only the functions documented in this manual. Other SoM functions may require user validation and are not guaranteed.**

This chapter describes the use of the board's expansion interfaces.

### 3.1 Command-Line Tests

Test source path: User Materials/Linux/Test Program Source Code (original directory: `User data/Linux/Test program source`).

The test programs are included in the Forlinx demo image.

#### 3.1**.1 SDHC/MMC Card Test**

**Notes:**
- **NTFS is not supported. Format the SD card as FAT32 if its filesystem is unknown.**
- **SD cards are mounted under `/run/media` and support hot-plugging. Device information appears in the terminal.**
- **This example uses an 8 GB SanDisk SD card. Output may vary by card.**
- **The following figure shows MMC transfer modes supported by the CPU.**

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250519165_b755f6a5_5fc5_43e8_977a_02b171210ddc.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250519165_b755f6a5_5fc5_43e8_977a_02b171210ddc.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

The system detects and mounts the SD card automatically. Read and write operations are available after mounting.

1. Insert the 8 GB SD card. Identify the mounted device in the output:

   ```text
   root@fl-imx6ull:~# mmc0: host does not support reading read-only switch, assuming write-enable
   mmc0: Problem setting current limit!
   mmc0: new ultra high speed DDR50 SDHC card at address aaaa
   mmcblk0: mmc0:aaaa SS08G 7.40 GiB
    mmcblk0: p1                                            //Mounted partition: mmcblk0p1
   FAT-fs (mmcblk0p1): Volume was not properly unmounted. Some data may be corrupt. Please run fsck.
   ```

2. List the contents of `/run/media`:

   ```text
   root@fl-imx6ull:~# ls /run/media   		                     //List files under /run/media
   ```

   The output identifies `mmcblk0p1` as the SD card partition.

   ```text
   mmcblk0p1  mmcblk1p1
   ```

3. List files on the SD card:

   ```text
   root@fl-imx6ull:~# ls -l  /run/media/mmcblk0p1	//List file attributes under /run/media/mmcblk0p1
   ```

   Example output:

   ```text
   drwxr-xr-x    2 root     root          4096 Jan 22  2016 bin
   drwxr-xr-x    2 root     root          4096 Feb 21  2016 system
   ```

4. Write `1` to `test.txt` and verify the contents:

   ```text
   root@fl-imx6ull:~# echo 1 > /run/media/mmcblk0p1/test.txt		 //Write 1 to test.txt
   root@fl-imx6ull:~# sync                                      //Flush pending writes
   root@fl-imx6ull:~# cat /run/media/mmcblk0p1/test.txt			   //Read test.txt on the SD card
   1
   ```

   The output should be `1`.

5. Unmount the SD card before removing it:

   ```text
   root@fl-imx6ull:~# umount  /run/media/mmcblk0p1
   ```

**Note:** **Exit the mount directory before removing the SD card.**

#### 3.1.2 USB Interface Tests

##### 3.1.2.1 USB Host Storage Test

**Note:**

- **USB mice, keyboards, and storage devices support hot-plugging.**
- **Format USB flash drives as FAT32 before testing.**
- **USB drives up to 32 GB have been tested; larger drives have not been validated.**
- **USB drives are mounted under `/run/media`.**

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250519977_bda7085a_8f4f_4005_8eed_6a39e42bd066.jpeg)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250519977_bda7085a_8f4f_4005_8eed_6a39e42bd066.jpeg)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

Use any of the three USB host ports. The system automatically detects and mounts the drive; terminal output may vary by device.

1. Insert a USB flash drive and check the output:

   ```text
   root@fl-imx6ull:~# usb 1-1.3: new high-speed USB device number 5 using ci_hdrc
   usb-storage 1-1.3:1.0: USB Mass Storage device detected
   scsi host1: usb-storage 1-1.3:1.0
   scsi 1:0:0:0: Direct-Access     Generic  MassStorageClass 1536 PQ: 0 ANSI: 6
   sd 1:0:0:0: [sda] 31116288 512-byte logical blocks: (7.94 GB/7.40 GiB)
   sd 1:0:0:0: [sda] Write Protect is off
   sd 1:0:0:0: [sda] Write cache: disabled, read cache: enabled, doesn't support DPO or FUA
   sda: sda1                                                       //Mounted device: sda1
   sd 1:0:0:0: [sda] Attached SCSI removable disk
   FAT-fs (sda1): Volume was not properly unmounted. Some data may be corrupt. Please run fsck.
   ```

2. List files on the mounted USB storage device (`sda1` in this example):

   ```text
   root@fl-imx6ull:~# ls -la /run/media/sda1/		    //List file attributes under /run/media/sda1
   drwxrwx---    4 root     disk          4096 Jan  1  1970 .
   drwxr-xr-x    3 root     root            60 May  2 13:57 ..
   drwxrwx---    2 root     disk          4096 Mar 17  2020 sdrun
   drwxrwx---    2 root     disk          4096 Mar 17  2020 target
   ```

3. Write `2` to `test.txt`:

   ```text
   root@fl-imx6ull:~# echo 2 > /run/media/sda1/test.txt		            //Write 2 to test.txt
   root@fl-imx6ull:~# sync                                                      //Flush pending writes
   ```

   Read the file:

   ```text
   root@fl-imx6ull:~# cat /run/media/sda1/test.txt			        //Read test.txt on the USB drive
   2
   ```

   The output should be `2`.

4. Unmount the USB drive before removing it:

   ```text
   root@fl-imx6ull:~# umount  /run/media/sda1
   ```

**Note:** **Exit the mount directory before removing the SD card.**

##### 3.1.2.2 USB OTG Host Mode Test

Connect an OTG-to-host adapter to the OTG port and insert a USB flash drive to access its contents.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250520331_97104df9_0255_4601_b573_4a1a6235e87a.jpeg)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250520331_97104df9_0255_4601_b573_4a1a6235e87a.jpeg)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

```text
root@fl-imx6ull:~# ci_hdrc ci_hdrc.0: EHCI Host Controller
ci_hdrc ci_hdrc.0: new USB bus registered, assigned bus number 2
ci_hdrc ci_hdrc.0: USB 2.0 started, EHCI 1.00
hub 2-0:1.0: USB hub found
hub 2-0:1.0: 1 port detected
usb 2-1: new high-speed USB device number 2 using ci_hdrc
usb-storage 2-1:1.0: USB Mass Storage device detected
scsi host0: usb-storage 2-1:1.0
usb 2-1: USB disconnect, device number 2
usb 2-1: new high-speed USB device number 3 using ci_hdrc
usb-storage 2-1:1.0: USB Mass Storage device detected
scsi host1: usb-storage 2-1:1.0
scsi 1:0:0:0: Direct-Access     Generic  MassStorageClass 1536 PQ: 0 ANSI: 6
sd 1:0:0:0: [sda] 31116288 512-byte logical blocks: (15.9 GB/14.8 GiB)
sd 1:0:0:0: [sda] Write Protect is off
sd 1:0:0:0: [sda] Write cache: disabled, read cache: enabled, doesn't support DPO or FUA
 sda: sda1                                     //Mounted device: sda1
sd 1:0:0:0: [sda] Attached SCSI removable disk
FAT-fs (sda1): Volume was not properly unmounted. Some data may be corrupt. Please run fsck.
```

##### 3.1.2.3 USB OTG Mass Storage Gadget Test

This test exposes a USB flash drive or SD card connected to the board as storage on a PC.

Connect the storage device to the board and set `file=xxx` to its device node (for example, `file=/dev/mmcblk0p1` for an SD card). Connect the OTG port to the PC.

Load the USB storage gadget:

```text
root@fl-imx6ull:~# insmod /lib/modules/$(uname -r)/kernel/fs/configfs/configfs.ko
root@fl-imx6ull:~# insmod /lib/modules/$(uname -r)/kernel/drivers/usb/gadget/libcomposite.ko
root@fl-imx6ull:~# insmod /lib/modules/$(uname -r)/kernel/drivers/usb/gadget/function/usb_f_mass_storage.ko
root@fl-imx6ull:~# insmod /lib/modules/$(uname -r)/kernel/drivers/usb/gadget/legacy/g_mass_storage.ko file=/dev/sda1 removable=1
```

Example output:

```text
Mass Storage Function, version: 2009/09/11
LUN: removable file: (no medium)
LUN: removable file: /dev/sda1
Number of LUNs=1
Number of LUNs=1
g_mass_storage gadget: Mass Storage Gadget, version: 2009/09/11
g_mass_storage gadget: userspace failed to provide iSerialNumber
g_mass_storage gadget: g_mass_storage ready
root@fl-imx6ull:~# g_mass_storage gadget: high-speed config #1: Linux File-Backed Storage
```

The USB drive is mounted on the PC and can be read or written.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250520644_719acb32_79bb_4d09_8c9d_34b869b657c9.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250520644_719acb32_79bb_4d09_8c9d_34b869b657c9.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

Unload the module:

```text
root@fl-imx6ull:~# rmmod g_mass_storage
```

##### 3.1.2.4 USB Camera Test

**Note:** **The Webcam C270 is supported.**

1. Before connecting the camera, inspect USB devices and device nodes under `/dev` using `lsusb`.

   ```text
   root@fl-imx6ull:~# lsusb
   ```

   Example output:

   ```text
   Bus 001 Device 003: ID 0bda:b720
   Bus 001 Device 002: ID 0424:2514
   Bus 001 Device 001: ID 1d6b:0002
   ```

   List video device nodes before connecting the camera:

   ```text
   root@fl-imx6ull:~# ls /dev/video*
   ```

   Example output:

   ```text
   /dev/video0  /dev/video1
   ```

2. Connect the USB camera and list USB devices again.

   ```text
   root@fl-imx6ull:~# lsusb
   ```

   A new USB vendor ID and product ID appear:

   ```text
   Bus 001 Device 003: ID 0bda:b720
   Bus 001 Device 004: ID 046d:0825                      //USB camera VID and PID
   Bus 001 Device 002: ID 0424:2514
   Bus 001 Device 001: ID 1d6b:0002
   ```

   List video device nodes:

   ```text
   root@fl-imx6ull:~# ls /dev/video*
   ```

   The new node `video2` identifies the connected camera:

   ```text
   /dev/video0  /dev/video1  /dev/video2   
   ```

3. To list supported resolutions and frame rates, change to `/forlinx/cmdbin/`.

   ```text
   root@fl-imx6ull:~# cd /forlinx/cmdbin/
   ```

   Run the camera test program. `-d` specifies the device file and `-L` lists supported image formats.

   ```text
   root@fl-imx6ull:~# fltest_cmd_luvcivew -d /dev/video2 -L
   ```

   Example output:

   ```text
   luvcview version v0.1
   starting process
   video /dev/video2 
   /dev/video2 does not support read i/o
   { pixelformat = 'YUYV', description = 'YUV 4:2:2 (YUYV)' }
   { discrete: width = 640, height = 480 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 160, height = 120 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 176, height = 144 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 320, height = 176 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 320, height = 240 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 352, height = 288 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 432, height = 240 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 544, height = 288 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 640, height = 360 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 752, height = 416 }
           Time interval between frame: 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 800, height = 448 }
           Time interval between frame: 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 800, height = 600 }
           Time interval between frame: 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 864, height = 480 }
           Time interval between frame: 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 960, height = 544 }
           Time interval between frame: 1/15, 1/10, 1/5,
   { discrete: width = 960, height = 720 }
           Time interval between frame: 1/10, 1/5,
   { discrete: width = 1024, height = 576 }
           Time interval between frame: 1/10, 1/5,
   { discrete: width = 1184, height = 656 }
           Time interval between frame: 1/10, 1/5,
   { discrete: width = 1280, height = 720 }
           Time interval between frame: 1/10, 1/5,
   { discrete: width = 1280, height = 960 }
           Time interval between frame: 2/15, 1/5,
   { pixelformat = 'MJPG', description = 'MJPEG' }
   { discrete: width = 640, height = 480 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 160, height = 120 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 176, height = 144 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 320, height = 176 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 320, height = 240 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 352, height = 288 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 432, height = 240 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 544, height = 288 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 640, height = 360 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 752, height = 416 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 800, height = 448 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 800, height = 600 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 864, height = 480 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 960, height = 720 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 1024, height = 576 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 1184, height = 656 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 1280, height = 720 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   { discrete: width = 1280, height = 960 }
           Time interval between frame: 1/30, 1/25, 1/20, 1/15, 1/10, 1/5,
   ```

4. Capture YUV images and preview them on the LCD.

   `-d`: device file; `-f`: YUV format; `-s`: 800 × 448 resolution; `-i`: 25 fps.

   ```text
   root@fl-imx6ull:~# fltest_cmd_luvcivew -d /dev/video2 -f yuv -s 800x448 -i 25 	//Select an image size appropriate for the display.
   ```

   Example output:

   ```text
   luvcview version v0.1
   size width: 800 height: 448
   interval: 25 fps
   starting process
   video /dev/video2
   get picture !
   vinfo: xoffset:0  yoffset:0 bits_per_pixel:16 xres:800 yres:480
   ```

5. Capture MJPEG images and preview them on the LCD. Recording occurs simultaneously; the AVI file is saved in the current directory and can be played with a standard media player.

   `-d`: device file; `-f`: JPG format; `-s`: 800 × 448 resolution; `-i`: 30 fps.

   ```text
   root@fl-imx6ull:~# fltest_cmd_luvcivew -d /dev/video2 -f jpg -s 800x448 -i 30
   ```

   Example output:

   ```text
   luvcview version v0.1
    size width: 800 height: 448
    interval: 30 fps
   video /dev/video2
    format asked unavailable get width 640 height 480
   vinfo: xoffset:0  yoffset:0 bits_per_pixel:32 xres:800 yres:480
   recording to video.avi
   find DRI
   get picture !
   ```

#### 3.1.3 Ethernet Tests

##### 3.1.3.1 Basic IPv4 Commands

**Notes: The OKMX6ULL-S provides two Ethernet interfaces, `eth0` and `eth1`.**

Console filesystem: the default addresses are 192.168.0.232 for `eth0` and 192.168.1.232 for `eth1`. Edit `/etc/network/interfaces` to change them.

Qt filesystem: the default addresses are 192.168.0.232 for `eth0` and 192.168.2.232 for `eth1`. To configure a static address, add `ifconfig eth0 192.168.10.232` to `/etc/autorun.sh`.

Configure the network according to your actual environment.

| Carrier Board Silkscreen | Linux Interface |
| --- | --- |
| NET1 | eth1 |
| NET2 | eth0 |

**Note: Do not use `eth0` and `eth1` on the same LAN.**

The examples below use `eth0`.

Use `ifconfig` to display or configure network interfaces and `ethtool` to query or modify Ethernet settings.
**Static IP Address Configuration**

```text
root@fl-imx6ull:~# ifconfig eth0 192.168.1.120 		                             //Set the IP address
root@fl-imx6ull:~# ifconfig eth0            		                     //Verify the network configuration
eth0      Link encap:Ethernet  HWaddr 3A:D9:93:8E:A8:A4
 inet addr:192.168.1.120  Bcast:192.168.1.255  Mask:255.255.255.0
          inet6 addr: fe80::38d9:93ff:fe8e:a8a4%2124311408/64 Scope:Link
          inet6 addr: fec0::38d9:93ff:fe8e:a8a4%2124311408/64 Scope:Site
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:28 errors:0 dropped:0 overruns:0 frame:0
          TX packets:63 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:11550 (11.2 KiB)  TX bytes:11579 (11.3 KiB)
```

The `inet addr:192.168.1.120` field confirms the configured address.

**Dynamic IP Address Assignment**

If the board is connected to a router with DHCP enabled, run:

```text
root@fl-imx6ull:~# udhcpc -i eth0
udhcpc (v1.24.1) started
Sending discover...
Sending select for 192.168.20.101...
Lease of 192.168.20.101 obtained, lease time 86400
/etc/udhcpc.d/50default: Adding DNS 222.222.222.222
```

The `-i` option specifies the interface used to obtain an IP address dynamically.

DNS server information is added automatically to `/etc/resolv.conf`.

**MAC Address Configuration**

```text
root@fl-imx6ull:~# ifconfig eth0 hw ether 00:00:00:00:00:01
root@fl-imx6ull:~# ifconfig eth0
eth0      Link encap:Ethernet  HWaddr 00:00:00:00:00:01
          inet addr:192.168.20.101  Bcast:192.168.20.255  Mask:255.255.255.0
          inet6 addr: fec0::38d9:93ff:fe8e:a8a4%2128292720/64 Scope:Site
          inet6 addr: fec0::200:ff:fe00:1%2128292720/64 Scope:Site
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:85 errors:0 dropped:0 overruns:0 frame:0
          TX packets:118 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:22942 (22.4 KiB)  TX bytes:22259 (21.7 KiB)
```

**Subnet Mask Configuration**

```text
root@fl-imx6ull:~# ifconfig eth0 hw ether 00:00:00:00:00:01
root@fl-imx6ull:~# ifconfig eth0
eth0      Link encap:Ethernet  HWaddr 00:00:00:00:00:01
          inet addr:192.168.20.101  Bcast:192.168.20.255  Mask:255.255.255.0
          inet6 addr: fec0::38d9:93ff:fe8e:a8a4%2128292720/64 Scope:Site
          inet6 addr: fec0::200:ff:fe00:1%2128292720/64 Scope:Site
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:85 errors:0 dropped:0 overruns:0 frame:0
          TX packets:118 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:22942 (22.4 KiB)  TX bytes:22259 (21.7 KiB)
```

**Broadcast Address Configuration**

```text
root@fl-imx6ull:~# ifconfig eth0 broadcast 192.168.1.255//Set the eth0 broadcast address to 192.168.1.255
root@fl-imx6ull:~# ifconfig eth0
```

Example output:

```text
eth0      Link encap:Ethernet  HWaddr 00:00:00:00:00:01
          inet addr:192.168.20.101  Bcast:192.168.1.255  Mask:255.255.255.0
          inet6 addr: fec0::38d9:93ff:fe8e:a8a4%2123332464/64 Scope:Site
          inet6 addr: fec0::200:ff:fe00:1%2123332464/64 Scope:Site
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:111 errors:0 dropped:0 overruns:0 frame:0
          TX packets:132 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:26130 (25.5 KiB)  TX bytes:25947 (25.3 KiB)
```

`Bcast:192.168.1.255` confirms the configured broadcast address.

**Default Gateway Configuration**

Add a default gateway:

```text
root@fl-imx6ull:~# route add default gw 192.168.20.1
```

Remove the default gateway:

```text
root@fl-imx6ull:~# route del default gw 192.168.20.1
```

**Network Interface Activation and Deactivation**

Disable `eth0`:

```text
root@fl-imx6ull:~# ifconfig eth0 down
```

Enable `eth0`:

```text
root@fl-imx6ull:~# ifconfig eth0 up
fec 20b4000.ethernet eth0: Freescale FEC PHY driver [Micrel KSZ8081 or KSZ8091] (mii_bus:phy_addr=20b4000.ethernet:01, irq=-1)
root@fl-imx6ull:~# fec 20b4000.ethernet eth0: Link is Up - 100Mbps/Full - flow control rx/tx
```

##### 3.1.3.2 IPv6 Test

1. Configure an IPv6 address on `eth1`.

   ```text
   root@fl-imx6ull:~# ip -6 addr add 2001:250:4000:2000::50/64 dev eth1	   //Set the IPv6 address
   ```

2. Configure the PC IPv6 address.

   Open **Control Panel > Network and Internet > Change adapter options**.

<<<<<<< HEAD
   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250520824_ec7971b6_5f18_4c24_8ec3_2fb49a7e3f8b.png)

   Right-click **Ethernet** and select **Properties**.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250521088_2beec6ad_3f9b_44b6_80c6_9912e5c5c215.png)

   Disable IPv4, enable IPv6, and double-click **Internet Protocol Version 6 (TCP/IPv6)**. Configure the settings as shown.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250521469_b2fa1c2f_a02f_4578_a538_5f327f38a659.png)
=======
   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250520824_ec7971b6_5f18_4c24_8ec3_2fb49a7e3f8b.png)

   Right-click **Ethernet** and select **Properties**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250521088_2beec6ad_3f9b_44b6_80c6_9912e5c5c215.png)

   Disable IPv4, enable IPv6, and double-click **Internet Protocol Version 6 (TCP/IPv6)**. Configure the settings as shown.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250521469_b2fa1c2f_a02f_4578_a538_5f327f38a659.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

3. Connect the board directly to the PC using an Ethernet cable and test connectivity with `ping6`:

   ```text
   root@fl-imx6ull:~# ping6 2001:250:4000:2000::49
   PING 2001:250:4000:2000::49(2001:250:4000:2000::49) 56 data bytes
   64 bytes from 2001:250:4000:2000::49: icmp_seq=1 ttl=128 time=1.43 ms
   64 bytes from 2001:250:4000:2000::49: icmp_seq=2 ttl=128 time=0.399 ms
   64 bytes from 2001:250:4000:2000::49: icmp_seq=3 ttl=128 time=0.501 ms
   ^C
   --- 2001:250:4000:2000::49 ping statistics ---
   5 packets transmitted, 5 received, 0% packet loss, time 4006ms
   rtt min/avg/max/mdev = 0.399/0.640/1.432/0.398 ms
   ```

##### 3.1.3.3 USB-to-Ethernet Test

1. Connect a USB-to-Ethernet adapter to a USB host port. Check the detection output:

   ```text
   usb 1-1.3: new high-speed USB device number 8 using ci_hdrc
   asix 1-1.3:1.0 eth2: register 'asix' at usb-ci_hdrc.1-1.3, ASIX AX88772B USB 2.0 Ethernet, 00:0e:c6:8f:9c:b7
   IPv6: ADDRCONF(NETDEV_UP): eth2: link is not ready
   ```

2. Follow the basic IPv4 test procedure in Section 3.1.3.1. [Source reference](<https://forlinx-book.yuque.com/okypkp/mqahl1/dobwbkp048bk4ipa#OLE_LINK2>)

#### 3.1.4 Ethernet Services

##### 3.1.4.1 FTP Service

**Note:**

- **Default account: `root`, with no password.**
- **Default `eth0` IP address: 192.168.0.232.**

Verify network connectivity before testing. See Section 3.1.3, Ethernet Tests. [Source reference](<https://forlinx-book.yuque.com/okypkp/mqahl1/dobwbkp048bk4ipa#_3.1.3  有线网络测试>)

1. Set the `root` password. This example uses `forlinx`.

   ```text
   root@imx6ullevk:~# passwd root 
   Changing password for root
   Enter the new password (minimum of 5 characters)
   Please use a combination of upper and lower case letters and numbers.
   New password: 
   Bad password: too simple.  
   Warning: weak password (enter it again to use it anyway).
   New password: 
   Re-enter new password: 
   passwd: password changed.
   ```

2. Connect to the board using FileZilla on the PC.

   Create a new site, enter the board IP address, select plain FTP encryption, set the logon type to **Normal**, enter the board credentials, and click **Connect**.

<<<<<<< HEAD
   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250524071_a265aa93_b396_466d_b476_7d47006f0385.png)

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250524330_3d602239_b513_4aa5_a86c_6665787662be.png)
=======
   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250524071_a265aa93_b396_466d_b476_7d47006f0385.png)

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250524330_3d602239_b513_4aa5_a86c_6665787662be.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

##### 3.1.4.2 SSH Client Test

**Notes:**

- **Console filesystem: default `eth0` address 192.168.10.232; `eth1` address 192.168.1.232.**

- **Qt filesystem: `eth0` address 192.168.10.232; `eth1` address 192.168.2.232.**

Dropbear provides a lightweight SSH client and server. This test uses the board as an SSH client connecting to an Ubuntu host running an SSH server. See the application notes for host setup.

Configuration:

Board IP address: 192.168.0.232.

Linux host IP address: 192.168.0.149; username: `forlinx`; hostname: `ubuntu`.

Connect to the Linux host from the board:

```text
root@fl-imx6ull:~# dbclient forlinx@192.168.0.149       //192.168.0.149 is the Linux host IP address
                                                             forlinx is the Linux host username
Host '192.168.0.149' is not in the trusted hosts file.
(ecdsa-sha2-nistp256 fingerprint md5 93:ff:74:8a:ed:ba:fd:21:39:d9:87:93:ad:9e:19:6f)
Do you want to continue connecting? (y/n) y
forlinx@192.168.0.149's password:
Welcome to Ubuntu 14.04.5 LTS (GNU/Linux 4.4.0-31-generic x86_64)

 * Documentation:  https://help.ubuntu.com/

504 packages can be updated.
421 updates are security updates.

New release '16.04.6 LTS' available.
Run 'do-release-upgrade' to upgrade to it.

Last login: Mon Mar 23 12:50:22 2020 from 192.168.0.232
```

#### 3.1.5 Wireless Network Tests

##### 3.1.5.1 Wi-Fi Test

Supported Wi-Fi modules:

| Module | Support |
| --- | --- |
| RTL8188EUS | WiFi |
| RTL8723BU | WiFi |
| RTL8723DU | WiFi |

###### 3.1.5.1.1 RTL8188EUS USB Wi-Fi Module

**Note:** **The USB Wi-Fi adapter is optional. Contact Forlinx sales for availability.**

The following procedure tests wireless connectivity in station (STA) mode:

1. Power on the board and boot Linux.

2. Connect the USB Wi-Fi adapter to a USB host port as shown.

<<<<<<< HEAD
   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250524705_f9b8f8fa_20f8_4cff_8c84_851f9d57589c.png)
=======
   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250524705_f9b8f8fa_20f8_4cff_8c84_851f9d57589c.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

3. Specify the parameters in the following format:

   `-i`: Wi-Fi module model.

   `-s`: Wi-Fi hotspot name (SSID).

   `-p`: password. Use `-p NONE` for an open network.

   The router uses WPA encryption. See the `wifi.sh` script for command details.

   Connection command:

   ```text
   root@fl-imx6ull:~# fltest_cmd_wifi.sh -i 8188 -s forlinx -p xxxx
   ```

   Example output:

   ```text
   ssid forlinx
   pasw xxxx
   usbcore: deregistering interface driver rtl8723bu
   RTL871X: module exit start
   usbcore: deregistering interface driver rtl8188eu
   RTL871X: rtw_ndev_uninit(wlan1)
   usb 1-1.3: reset high-speed USB device number 7 using ci_hdrc
   RTL871X: module exit success
   RTL871X: module init start
   RTL871X: rtl8188eu v4.3.0.9_15178.20150907
   RTL871X: build time: Mar 25 2020 02:23:46
   bFWReady == _FALSE call reset 8051...
   RTL871X: rtw_ndev_init(wlan0)
   usbcore: registered new interface driver rtl8188eu
   RTL871X: module init ret=0
   ==> rtl8188e_iol_efuse_patch
   IPv6: ADDRCONF(NETDEV_UP): wlan0: link is not ready
   ps: invalid option -- 'f'
   BusyBox v1.24.1 (2019-04-27 02:24:01 CST) multi-call binary.

   Usage: ps
   Successfully initialized wpa_supplicant
   rfkill: Cannot open RFKILL controRTL871X: set bssid:00:00:00:00:00:00
   l device
   RTL871X: set ssid [g▒isQ▒J▒)ͺ▒▒▒▒F|▒T▒▒vZ.c3▒ɚ𞌌<▒▒▒▒] fw_state=0x00000008
   ioctl[SIOCSIWAP]: Operation not permitted
   ioctl[SIOCGIWSCAN]: Resource temporarily unavailable
   ioctl[SIOCGIWSCAN]: Resource temporarily unavailable
   RTL871X: indicate disassoc
   wlan0: Trying to associate with 04:d7:a5:84:fa:40 (SSID='forlinx' freq=2437 MHz)
   RTL871X: set ssid [forlinx] fw_state=0x00000008
   RTL871X: set bssid:04:d7:a5:84:fa:40
   RTL871X: start auth
   RTL871X: auth success, start assoc
   RTL871X: assoc success
   IPv6: ADDRCONF(NETDEV_CHANGE): wlan0: link becomes ready
   RTL871X: recv eapol packet
   wlan0: Associated with 04:d7:a5:84:fa:40
   RTL871X: send eapol packet
   RsvdPageNum: 8
   udhcpc (v1.24.1) started
   RTL871X: recv eapol packet
   RTL871X: send eapol packet
   RTL871X: recv eapol packet
   RTL871X: send eapol packet
   RTL871X: set pairwise key camid:4, addr:04:d7:a5:84:fa:40, kid:0, type:AES
   wlan0: WPA: Key negotiation completed with 04:d7:a5:84:fa:40 [PTKRTL871X: set group key camid:5, addr:04:d7:a5:84:fa:40, kid:2, type:AES
   =CCMP GTK=CCMP]
   wlan0: CTRL-EVENT-CONNECTED - Connection to 04:d7:a5:84:fa:40 completed [id=0 id_str=]
   Sending discover...
   Sending select for 192.168.4.129...
   Lease of 192.168.4.129 obtained, lease time 36000
   /etc/udhcpc.d/50default: Adding DNS 222.222.202.202
   /etc/udhcpc.d/50default: Adding DNS 222.222.222.222
   Finshed!
   ```

   Automatic IP address assignment and DNS configuration indicate a successful connection.

4. Test connectivity by pinging an IP address or domain name:

   ```text
   root@fl-imx6ull:~# ping -c 4 www.baidu.com
   PING www.baidu.com (220.181.38.149): 56 data bytes
   64 bytes from 220.181.38.149: seq=0 ttl=51 time=26.648 ms
   64 bytes from 220.181.38.149: seq=1 ttl=51 time=13.529 ms
   64 bytes from 220.181.38.149: seq=2 ttl=51 time=15.656 ms
   64 bytes from 220.181.38.149: seq=3 ttl=51 time=26.249 ms

   --- www.baidu.com ping statistics ---
   4 packets transmitted, 4 packets received, 0% packet loss
   round-trip min/avg/max = 13.529/20.520/26.648 ms
   ```

5. Unload the kernel modules:

   ```text
   root@fl-imx6ull:~# rmmod 8188eu
   ```

   Example output:

```text
RTL871X: module exit start
usbcore: deregistering interface driver rtl8188eu
RTL871X: indicate disassoc
RTL871X: rtw_cmd_thread: DriverStopped(1) SurpriseRemoved(0) break at line 478
wlan0: CTRL-EVENT-DISCONNECTED bssid=04:d7:a5:84:fa:40 reason=3 locally_generated=1
RTL871X: rtw_ndev_uninit(wlan0)
RTL871X: rtw_dev_unload: driver not in IPS
usb 1-1.3: reset high-speed USB device number 7 using ci_hdrc
RTL871X: module exit success
```

###### 3.1.5.1.2 Onboard Wi-Fi Module

**Notes:**
- **Wi-Fi frequency: 2.4 GHz.**
- **Both RTL8723BU and RTL8723DU drivers are supported.**
- **The router uses WPA encryption by default.**

The optional onboard Wi-Fi module is soldered to the evaluation board at the location shown below.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250525163_f46aec37_6344_4085_acbb_dd7e0b0e30b9.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250525163_f46aec37_6344_4085_acbb_dd7e0b0e30b9.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

Verify that the module is installed as shown and connect the antenna.

Power on the board, boot Linux, and run `lsmod` to check the loaded modules:

```text
root@fl-imx6ull:~# lsmod
Module                  Size  Used by
mx6s_capture           14876  0
8723du               1313893  0	            //Wi-Fi loads automatically; 8723du is loaded
ov9650_camera          12446  0
```

**Note:** **If the RTL8723DU is installed, `lsmod` displays `8723du`.**

The following examples use the RTL8723DU.

**Wi-Fi Functional Tests**

**STA Mode**

In STA mode, the module connects to an existing wireless network.

`-i`: module model; `-s`: SSID; `-p`: password (use `-p NONE` for an open network). The router uses WPA encryption. See `wifi.sh` for command details.

```text
root@fl-imx6ull:~# fltest_cmd_wifi.sh -i 8723du -s forlinx -p xxx        //Run the test script
```

Example output:

```text
wifi 8723du
ssid forlinx
pasw xxx
usbcore: deregistering interface driver rtl8723du
usbcore: registered new interface driver rtl8723du
IPv6: ADDRCONF(NETDEV_UP): wlan0: link is not ready
Successfully initialized wpa_supplicant
rfkill: Cannot open RFKILL control device
udhcpc (v1.24.1) started
Sending discover...
wlan0: CTRL-EVENT-REGDOM-CHANGE init=BEACON_HINT type=UNKNOWN
wlan0: Trying to associate with 04:d7:a5:f9:26:1d (SSID='forlinx' freq=2427 MHz)
wlan0: Associated with 04:d7:a5:f9:26:1d
IPv6: ADDRCONF(NETDEV_CHANGE): wlan0: link becomes ready
wlan0: WPA: Key negotiation completed with 04:d7:a5:f9:26:1d [PTK=CCMP GTK=TKIP]
wlan0: CTRL-EVENT-CONNECTED - Connection to 04:d7:a5:f9:26:1d completed [id=0 id_str=]
nf_conntrack: automatic helper assignment is deprecated and it will be removed soon. Use the iptables CT target to attach helpers instead.
Sending discover...
Sending select for 192.168.5.186...
Lease of 192.168.5.186 obtained, lease time 1800
/etc/udhcpc.d/50default: Adding DNS 222.222.202.202
/etc/udhcpc.d/50default: Adding DNS 222.222.222.222
WLAN Finshed!
```

Automatic IP address assignment and DNS configuration indicate a successful connection.

Test connectivity by pinging an IP address or domain name:

```text
root@fl-imx6ull:~# ping -c 5 www.baidu.com
```

Example output:

```text
PING 192.168.4.1 (192.168.4.1): 56 data bytes
64 bytes from 192.168.4.1: seq=0 ttl=128 time=39.783 ms
64 bytes from 192.168.4.1: seq=1 ttl=128 time=81.529 ms
64 bytes from 192.168.4.1: seq=2 ttl=128 time=15.236 ms
64 bytes from 192.168.4.1: seq=3 ttl=128 time=12.076 ms
64 bytes from 192.168.4.1: seq=4 ttl=128 time=16.300 ms

--- 192.168.4.1 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 12.076/32.984/81.529 ms
```

**Wi-Fi Signal Strength**

Check the Wi-Fi signal strength:

```text
oot@fl-imx6ull:~# cat /proc/net/wireless | grep wlan0 | awk '{print $3}' //Read signal strength
78.
root@fl-imx6ull:~# cat /proc/net/wireless | grep wlan0 | awk '{print $4}' //Read signal quality in dBm
-68.
root@fl-imx6ull:~# cat /proc/net/wireless | grep wlan0 | awk '{print $5}' //Read background noise in dBm
-256.
```

**AP Mode**

**Note:**

- **The module supports AP mode with a theoretical maximum of eight connected clients.**
- **This example connects `eth0` to a router. Verify external network access through `eth0` before proceeding (see the Ethernet Tests section). If connectivity fails, check the Ethernet and router connections.**

Mobile devices can connect directly to the module in AP mode.

Configure the Ethernet IP address and firewall:

```text
root@fl-imx6ull:~# udhcpc -i eth0     //Obtain an IP address automatically; skip if eth0 connectivity is verified
root@fl-imx6ull:~# echo 1 > /proc/sys/net/ipv4/ip_forward 	                 //Enable IP forwarding
root@fl-imx6ull:~# iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE//Configure forwarding rules
```

Configure the Wi-Fi mode and IP address.

Verify that the `8723bu` module is loaded.

```text
root@fl-imx6ull:~# ifconfig wlan0 up                                         //Enable Wi-Fi
root@fl-imx6ull:~# ifconfig wlan0 192.168.0.10 netmask 255.255.255.0  //Set the IP address and subnet mask
root@fl-imx6ull:~# ifconfig wlan0 promisc                        //Set wlan0 to promiscuous mode
```

Start the access point:

```text
root@fl-imx6ull:~# udhcpd /etc/udhcpd/udhcpd.conf &                 //Wi-Fi address, gateway, and related settings
root@fl-imx6ull:~# hostapd -d /etc/hostapd/hostapd.conf &   //Encryption, username, and password settings
```

In `hostapd.conf`, `ssid` specifies the network name and `wpa_passphrase` specifies the password.

Mobile devices can connect to the board's access point using the following default credentials:

SSID: `forlinxtest`; password: `1234567890`.

**Kernel Module Removal**

```text
root@fl-imx6ull:~# rmmod 8723du
usbcore: deregistering interface driver rtl8723du
wlan0: CTRL-EVENT-DISCONNECTED bssid=04:d7:a5:f9:26:1d reason=0
```

##### 3.1.5.2 4G Internet Connectivity

**Notes:**
- **The OKMX6ULL-S supports Huawei ME909 and Quectel EC20 4G modules.**
- **The USB 4G expansion board is optional. Contact Forlinx sales for availability.**

###### 3.1.5.2.1 Huawei ME909S 4G Test

1. Connect the USB 4G expansion board to a USB port, secure the ME909s-821 PCIe-form-factor module, attach the IPEX antenna connector, insert the SIM card, and power on the board.

2. Run `lsusb` to check USB device detection:

   ```text
   root@fl-imx6ull:~# lsusb
   Bus 001 Device 004: ID 0bda:b720
   Bus 001 Device 006: ID 12d1:15c1                               //ME909S VID and PID
   Bus 001 Device 002: ID 0424:2514
   Bus 001 Device 001: ID 1d6b:0002
   ```

   Check device nodes under `/dev`:

   ```text
   root@fl-imx6ull:~# ls /dev/ttyUSB*
   /dev/ttyUSB0  /dev/ttyUSB1  /dev/ttyUSB2  /dev/ttyUSB3  /dev/ttyUSB4
   ```

3. After the device is detected, establish the mobile data connection:

   ```text
   root@fl-imx6ull:~# fltest_cmd_me909.sh
   ```

   Example output:

   ```text
   eth0      Link encap:Ethernet  HWaddr 7E:09:81:93:F3:0A
   eth1      Link encap:Ethernet  HWaddr DE:EA:3F:6C:A7:33
   wlan0     Link encap:Ethernet  HWaddr 7C:A7:B0:0F:FC:14
   udhcpc (v1.24.1) started
   Sending discover...
   Sending select for 10.63.223.158...
   Lease of 10.63.223.158 obtained, lease time 518400
   /etc/udhcpc.d/50default: Adding DNS 222.222.222.222
   /etc/udhcpc.d/50default: Adding DNS 222.222.202.202
   fec 20b4000.ethernet eth0: Freescale FEC PHY driver [Micrel KSZ8081 or KSZ8091] (mii_bus:phy_addr=20b4000.ethernet:01, irq=-1)
   IPv6: ADDRCONF(NETDEV_UP): eth0: link is not ready
   fec 2188000.ethernet eth1: Freescale FEC PHY driver [Micrel KSZ8081 or KSZ8091] (mii_bus:phy_addr=20b4000.ethernet:02, irq=-1)
   IPv6: ADDRCONF(NETDEV_UP): eth1: link is not ready
   Finished!
   ```

4. After connecting, ping Baidu to verify connectivity:

   ```text
   root@fl-imx6ull:~# ping www.baidu.com
   PING www.baidu.com (220.181.38.150): 56 data bytes
   64 bytes from 220.181.38.150: seq=0 ttl=53 time=59.450 ms
   64 bytes from 220.181.38.150: seq=1 ttl=53 time=71.086 ms
   64 bytes from 220.181.38.150: seq=2 ttl=53 time=57.385 ms
   64 bytes from 220.181.38.150: seq=3 ttl=53 time=71.033 ms

   --- www.baidu.com ping statistics ---
   4 packets transmitted, 4 packets received, 0% packet loss
   round-trip min/avg/max = 57.385/64.738/71.086 ms
   ```

5. Test disconnection and module reset:

   Disconnect the network:

   ```text
   root@fl-imx6ull:~# echo "AT^NDISDUP=1,0"> /dev/ttyUSB2
   ```

   Reset the module:

   ```text
   root@fl-imx6ull:~# echo "AT^RESET "> /dev/ttyUSB2
   ```

6. When replacing the SIM card, update the APN in `fltest_cmd_me909.sh` as appropriate:

   China Mobile:

   ```text
   echo "AT^NDISDUP=1,1,\\"cmnet\\""> /dev/ttyUSB2
   ```

   China Unicom:

   ```text
   echo "AT^NDISDUP=1,1,\\"3gnet\\""> /dev/ttyUSB2
   ```

   China Telecom (used in this example):

###### 3.1.5.2.2 EC20 Module Test

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250525696_496cdd4a_d0c1_4fbe_b762_102ce32ee54a.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250525696_496cdd4a_d0c1_4fbe_b762_102ce32ee54a.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

**Note:**

- **For IoT SIM cards, verify the module firmware version. Older firmware does not support this function and must be upgraded.**
- **The `quectel-CM` dial-up script is located in `/usr/bin`.**
- **Some IoT SIM cards require a dedicated username and password. Adjust the command accordingly.**
- **Run `quectel-CM --help` for parameter descriptions.**

1. Connect the module, power on the board and module, and run `lsusb` to check detection.

   ```text
   root@imx6ulevk:~# lsusb
   Bus 001 Device 004: ID 0bda:b720
   Bus 001 Device 005: ID 2c7c:0125                                    //EC20 VID and PID
   Bus 001 Device 002: ID 0424:2514
   Bus 001 Device 001: ID 1d6b:0002
   ```

2. Check device nodes under `/dev`:

   ```text
   root@imx6ulevk:~# ls /dev/ttyUSB*
   /dev/ttyUSB0  /dev/ttyUSB1  /dev/ttyUSB2  /dev/ttyUSB3 
   ```

3. Establish the EC20 data connection:

   ```text
   root@fl-imx6ull:~# ifconfig eth0 down
   root@fl-imx6ull:~# ifconfig eth1 down
   root@fl-imx6ull:~# quectel-CM &
   [1] 598
   root@fl-imx6ull:/forlinx/cmdbin#[04-26_19:16:06:781] WCDMA&LTE_QConnectManager_Linux&Android_V1.1.34
   [04-26_19:16:06:783] ./quectel-CM profile[1] = (null)/(null)/(null)/0, pincode = (null)
   [04-26_19:16:06:790] Find /sys/bus/usb/devices/1-1.1 idVendor=2c7c idProduct=0125
   [04-26_19:16:06:791] Find /sys/bus/usb/devices/1-1.1:1.4/net/eth2
   [04-26_19:16:06:791] Find usbnet_adapter = eth2
   [04-26_19:16:06:792] Find /sys/bus/usb/devices/1-1.1:1.4/GobiQMI/qcqmi2
   [04-26_19:16:06:792] Find qmichannel = /dev/qcqmi2
   [04-26_19:16:06:851] Get clientWDS = 7
   [04-26_19:16:06:882] Get clientDMS = 8
   [04-26_19:16:06:914] Get clientNAS = 9
   [04-26_19:16:06:946] Get clientUIM = 10
   [04-26_19:16:06:978] Get clientWDA = 11
   [04-26_19:16:07:011] requestBaseBandVersion EC20CEHCLGR06A05M1G
   //Firmware version 5Mxx supports IoT SIM cards; 2Mxx does not
   [04-26_19:16:07:106] requestGetSIMStatus SIMStatus: SIM_READY
   [04-26_19:16:07:138] requestGetProfile[1] ctnet///0
   [04-26_19:16:07:171] requestRegistrationState2 MCC: 460, MNC: 11, PS: Attached, DataCap: LTE
   [04-26_19:16:07:202] requestQueryDataCall IPv4ConnectionStatus: DISCONNECTED
   [04-26_19:16:07:266] requestRegistrationState2 MCC: 460, MNC: 11, PS: Attached, DataCap: LTE
   [04-26_19:16:07:300] requestSetupDataCall WdsConnectionIPv4Handle: 0xe1645ec0
   [04-26_19:16:07:394] requestQueryDataCall IPv4ConnectionStatus: CONNECTED
   [04-26_19:16:07:427] ifconfig eth2 up
   [04-26_19:16:07:471] busybox udhcpc -f -n -q -t 5 -i eth2
   [04-26_19:16:07:506] udhcpc (v1.24.1) started
   [04-26_19:16:07:631] Sending discover...
   [04-26_19:16:07:691] Sending select for 172.29.86.131...
   [04-26_19:16:07:751] Lease of 172.29.86.131 obtained, lease time 7200
   [04-26_19:16:07:869] /etc/udhcpc.d/50default: Adding DNS 222.222.222.222
   [04-26_19:16:07:869] /etc/udhcpc.d/50default: Adding DNS 222.222.202.202
   ```

   After connecting, ping Baidu to verify connectivity:

   ```text
   root@fl-imx6ull:~# ping www.baidu.com -I eth2 -c 3
   PING www.baidu.com (220.181.38.150): 56 data bytes
   64 bytes from 220.181.38.150: seq=0 ttl=53 time=137.243 ms
   64 bytes from 220.181.38.150: seq=1 ttl=53 time=51.239 ms
   64 bytes from 220.181.38.150: seq=2 ttl=53 time=94.440 ms

   --- www.baidu.com ping statistics ---
   3 packets transmitted, 3 packets received, 0% packet loss
   round-trip min/avg/max = 51.239/94.307/137.243 ms
   ```

##### 3.1.5.3 GPRS Module Test

**Note:** **The GPRS module communicates with the board via UART. Use a Forlinx GPRS module or a compatible third-party serial module. The NAND filesystem does not include this function; skip this test on NAND boards.**

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250526092_a5c62608_f780_40f2_8948_c78f2436bd6f.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250526092_a5c62608_f780_40f2_8948_c78f2436bd6f.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

The GPRS module connects to the board through a serial interface.

1. Connect the module to UART3, power on the module and board, and run the following command in the terminal:

   ```text
   root@fl-imx6ull:~# pppd call gprs /dev/ttymxc2 &
   [1] 638
   timeout set to 15 seconds
   abort on (\
   DELAYED\\r)
   abort on (\
   BUSY\\r)
   abort on (\
   ERROR\\r)
   abort on (\
   NO DIALTONE\\r)
   abort on (\
   NO CARRIER\\r)
   send (^MAT^M)
   expect (OK)
   AT^M^M
   OK
    -- got it

   send (ATS0=0^M)
   expect (OK)
   ^M
   ATS0=0^M^M
   OK
    -- got it

   send (ATE0V1^M)
   expect (OK)
   ^M
   ATE0V1^M^M
   OK
    -- got it

   send (AT+CGDCONT=1,"IP","CMNET"^M)
   expect (OK)
   ^M
   ^M
   OK
    -- got it

   send (ATDT*99***1#^M)
   expect (CONNECT)
   ^M
   ^M
   CONNECT
    -- got it

   send (^M)
   Script /usr/sbin/chat -s -v -f /etc/ppp/peers/chat-gprs-connect finished (pid 639), status = 0x0
   Serial connection established.
   using channel 1
   Using interface ppp0
   Connect: ppp0 <--> /dev/ttymxc2
   sent [LCP ConfReq id=0x1 <asyncmap 0x0> <magic 0x23b2996e> <pcomp> <accomp>]
   rcvd [LCP ConfReq id=0x1 <asyncmap 0xa0000> <auth pap>]
   No auth is possible
   sent [LCP ConfRej id=0x1 <auth pap>]
   rcvd [LCP ConfRej id=0x1 <magic 0x23b2996e> <pcomp> <accomp>]
   sent [LCP ConfReq id=0x2 <asyncmap 0x0>]
   rcvd [LCP ConfReq id=0x2 <asyncmap 0xa0000> <auth chap MD5>]
   No auth is possible
   sent [LCP ConfRej id=0x2 <auth chap MD5>]
   rcvd [LCP ConfAck id=0x2 <asyncmap 0x0>]
   rcvd [LCP ConfReq id=0x3 <asyncmap 0xa0000>]
   sent [LCP ConfAck id=0x3 <asyncmap 0xa0000>]
   sent [IPCP ConfReq id=0x1 <compress VJ 0f 01> <addr 0.0.0.0> <ms-dns1 0.0.0.0> <ms-dns2 0.0.0.0>]
   sent [IPCP ConfReq id=0x1 <compress VJ 0f 01> <addr 0.0.0.0> <ms-dns1 0.0.0.0> <ms-dns2 0.0.0.0>]
   sent [IPCP ConfReq id=0x1 <compress VJ 0f 01> <addr 0.0.0.0> <ms-dns1 0.0.0.0> <ms-dns2 0.0.0.0>]
   sent [IPCP ConfReq id=0x1 <compress VJ 0f 01> <addr 0.0.0.0> <ms-dns1 0.0.0.0> <ms-dns2 0.0.0.0>]
   rcvd [IPCP ConfReq id=0x1 <addr 192.200.1.21>]
   sent [IPCP ConfAck id=0x1 <addr 192.200.1.21>]
   rcvd [IPCP ConfRej id=0x1 <compress VJ 0f 01>]
   sent [IPCP ConfReq id=0x2 <addr 0.0.0.0> <ms-dns1 0.0.0.0> <ms-dns2 0.0.0.0>]
   rcvd [IPCP ConfNak id=0x2 <addr 10.131.70.33> <ms-dns1 111.11.1.3> <ms-dns2 111.11.11.3>]
   sent [IPCP ConfReq id=0x3 <addr 10.131.70.33> <ms-dns1 111.11.1.3> <ms-dns2 111.11.11.3>]
   rcvd [IPCP ConfAck id=0x3 <addr 10.131.70.33> <ms-dns1 111.11.1.3> <ms-dns2 111.11.11.3>]
   not replacing existing default route via 192.168.1.1 with metric -1
   local  IP address 10.131.70.33
   remote IP address 192.200.1.21
   primary   DNS address 111.11.1.3
   secondary DNS address 111.11.11.3
   ```

2. After connecting, ping `www.baidu.com` to verify connectivity. [Source reference](<http://www.baidu.com>)

   ```text
   root@fl-imx6ull:~# ping www.baidu.com
   PING www.baidu.com (39.156.66.18): 56 data bytes
   64 bytes from 39.156.66.18: seq=0 ttl=51 time=315.605 ms
   64 bytes from 39.156.66.18: seq=1 ttl=51 time=732.351 ms
   64 bytes from 39.156.66.18: seq=2 ttl=51 time=234.874 ms
   64 bytes from 39.156.66.18: seq=3 ttl=51 time=2990.813 ms
   64 bytes from 39.156.66.18: seq=4 ttl=51 time=2110.219 ms
   64 bytes from 39.156.66.18: seq=5 ttl=51 time=1151.022 ms
   64 bytes from 39.156.66.18: seq=6 ttl=51 time=450.403 ms
   64 bytes from 39.156.66.18: seq=7 ttl=51 time=4650.867 ms
   64 bytes from 39.156.66.18: seq=8 ttl=51 time=3747.240 ms
   64 bytes from 39.156.66.18: seq=9 ttl=51 time=2866.635 ms
   64 bytes from 39.156.66.18: seq=10 ttl=51 time=1986.155 ms
   64 bytes from 39.156.66.18: seq=11 ttl=51 time=1087.178 ms
   64 bytes from 39.156.66.18: seq=12 ttl=51 time=368.113 ms

   --- www.baidu.com ping statistics ---
   13 packets transmitted, 13 packets received, 0% packet loss
   round-trip min/avg/max = 234.874/1745.498/4650.867 ms
   ```

If the ping fails, previous Ethernet or Wi-Fi configurations may be interfering. Run the following commands before retesting:

```text
root@fl-imx6ull:~# ifconfig eth0 down
root@fl-imx6ull:~# ifconfig wlan0 down
```

#### 3.1.6 Watchdog Test

Both U-Boot and the Linux kernel support the watchdog. It is disabled by default. The following tests cover both stages.

**U-Boot Watchdog Operation**

Power on the board and press Space to open the U-Boot menu. Enter 0 to access the command line.

The watchdog is disabled by default in U-Boot.

```text
=> setenv fl_wdt_en "1"	                                                 //Enable the watchdog
=> setenv fl_wdt_timeout "60"      //Set a 60 s reset timeout; configurable from 10 to 128 s
=> saveenv	                                                           //Save environment variables
Saving Environment to NAND...
Erasing NAND...
Erasing at 0x600000 -- 100% complete.
Writing to NAND... OK
```

Disable the watchdog:

```text
=> setenv fl_wdt_en "0"	                                                 //Disable the watchdog
=> saveenv	                                                           //Save environment variables
Saving Environment to NAND...
Erasing NAND...
Erasing at 0x600000 -- 100% complete.
Writing to NAND... OK
```

**Linux Watchdog Operation**

Parameters:

| Parameter | Description | Notes |
| --- | --- | --- |
| settimeout | Enable the watchdog and configure the reset timeout without servicing it | Timeout must exceed 2 s |
| keepalive | Enable the watchdog and configure the reset timeout, servicing it every 2 s | Timeout must exceed 2 s |

**Note:** **Use only one of these options at a time. Run `ps` to ensure that only one `fltest_wdt` process is running.**

**Timeout Reset Test**

```text
root@fl-imx6ull:~# fltest_cmd_wdt /dev/watchdog settimeout 60 &
[1] 582
```

The timeout is configurable. For a 10-second timeout, replace 60 with 10. The minimum configurable reset interval is 2 s.

**Periodic Watchdog Servicing Test** — Configure a reset if the watchdog is not serviced within 10 s. With `keepalive`, the test services the watchdog every 2 s. Terminating the background `wdttest` process causes a timeout reset within 10 s.

```text
root@fl-imx6ul:~# fltest_cmd_wdt /dev/watchdog keepalive 10 &
[1] 584
root@fl-imx6ull:~# kill -9 584    //Replace the process ID as appropriate
root@fl-imx6ul:~# watchdog watchdog0: watchdog did not stop!
```

The maximum servicing interval is configurable. For a 40-second timeout, replace 10 with 40.

#### 3.1.7 RTC Test

**Note:** **Verify that the coin-cell battery is installed and its voltage is within the normal range.**

Use `date` and `hwclock` to set the system and hardware clocks, then verify RTC synchronization after a power cycle.

```text
root@fl-imx6ull:~# date -u 031912002020.00                     //Set the system clock
Thu Mar 19 12:00:00 UTC 2020
root@fl-imx6ull:~# hwclock -r                                  //Read the hardware clock
Fri May  3 17:50:51 2019  0.000000 seconds
root@fl-imx6ull:~# hwclock -w                      //Synchronize the hardware clock with the system clock
Fri May  3 17:50:51 2019  0.000000 seconds
```

Power-cycle the board and run `date` to verify that the system time is synchronized.

#### 3.1.8 Audio and Video Tests

The OKMX6ULL-S uses either a WM8960 or NAU88C22 audio codec and the Advanced Linux Sound Architecture (ALSA). Applications access audio functions through the `alsa-lib` API. Use the ALSA recording, playback, and configuration utilities included in the filesystem for testing.

**Note:** **For carrier board OKMX6ULx-S V1.2, see Section 3.1.8.1.1, WM8960 Audio Codec Test.**

For carrier board OKMX6ULx-S V3.0, see Section 3.1.8.1.2, NAU88C22 Audio Codec Test.

##### 3.1.8.1 Headphone and Microphone Tests

The board provides an onboard microphone (MIC1) and a standard 3.5 mm stereo audio jack (CON25). The onboard microphone is used by default and is disconnected automatically when an external microphone is connected to CON25.

###### 3.1.8.1.1 WM8960 Audio Codec Test

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250526429_be0aefea_ae20_451c_b1b7_0d5f8cdc2b2b.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250526429_be0aefea_ae20_451c_b1b7_0d5f8cdc2b2b.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

1. Configure the parameters using the following commands:

   ```text
   amixer sset Headphone 127,127    
   amixer cset name='Playback Volume' 255,255 
   amixer sset 'Left Output Mixer PCM' on 
   amixer sset 'Right Output Mixer PCM' on
   amixer cset name='Capture Volume' 0,35
   amixer cset name='ADC PCM Capture Volume' 0,195
   amixer cset name='Left Input Mixer Boost Switch' off 
   amixer cset name='Left Input Boost Mixer LINPUT2 Volume' 0
   amixer cset name='Left Input Boost Mixer LINPUT3 Volume' 0
   amixer cset  name='Right Boost Mixer RINPUT1 Switch' on
   amixer cset  name='Right Boost Mixer RINPUT2 Switch' on
   amixer cset name='Right Input Boost Mixer RINPUT1 Volume' 1
   amixer cset  name='Right Input Mixer Boost Switch' on
   amixer cset name='ADC Data Output Select' 'Left Data = Right ADC; Right Data = Right ADC'
   ```

2. Test audio playback.

   ```text
   root@fl-imx6ull:~# aplay /home/root/test.wav
   Playing WAVE '/forlinx/audio/wo.wav' : Signed 16 bit Little Endian, Rate 22050 Hz, Stereo
   ```

3. Test audio recording.

   `-r`: sampling rate; `-f`: sample format; `-c`: channel count; `-d`: recording duration; `record.wav`: output filename. Run `arecord --help` for details.

   ```text
   root@fl-imx6ull:~# arecord -r 44100 -f S16_LE -c 2 -d 10 record.wav
   Recording WAVE 'record.wav' : Signed 16 bit Little Endian, Rate 44100 Hz, Stereo
   ```

4. Play back the recording.

   ```text
   root@fl-imx6ull:~# aplay record.wav 
   Playing WAVE 'record.wav' : Signed 16 bit Little Endian, Rate 44100 Hz, Stereo
   ```

###### 3.1.8.1.2 NAU88C22 Audio Codec Test

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250526727_a340c33c_4f4b_44f9_a4e6_26518afe29cb.jpeg)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250526727_a340c33c_4f4b_44f9_a4e6_26518afe29cb.jpeg)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

NAU88C22

1. Configure the parameters using the following commands:

   ```text
   root@fl-imx6ull:~# amixer cset name='Headphone Playback Switch' on
   root@fl-imx6ull:~# amixer sset Headphone 63,63 
   root@fl-imx6ull:~# amixer cset name='PCM Volume' 235,235
   root@fl-imx6ull:~# amixer cset name='DAC Limiter Volume' 12
   root@fl-imx6ull:~# amixer cset name='ADC Volume' 255,255
   root@fl-imx6ull:~# amixer cset name='Speaker Volume' 63,63
   ```

2. Test audio playback.

   ```text
   root@fl-imx6ull:~# aplay /home/root/test.wav
   ```

3. Test audio recording.

   `-r`: sampling rate; `-f`: sample format; `-c`: channel count; `-d`: recording duration; `record.wav`: output filename.

   Run `arecord --help` for details.

   ```text
   root@fl-imx6ull:~# arecord -r 44100 -f S16_LE -c 2 -d 10 record.wav
   nau8822 1-001a: master sysclk 11289600Hz, source MCLK
   nau8822 1-001a: master clock prescaler 0 for fs 44100
   Recording WAVE 'record.wav' : Signed 16 bit Little Endian, Rate 44100 Hz, Stereo
   ```

4. Play back the recording.

```text
root@fl-imx6ull:~# aplay record.wav
nau8822 1-001a: master sysclk 11289600Hz, source MCLK
nau8822 1-001a: master clock prescaler 0 for fs 44100
Playing WAVE 'record.wav' : Signed 16 bit Little Endian, Rate 44100 Hz, Stereo
```

##### 3.1.8.2 Speaker Test

The WM8960 integrated Class-D amplifier outputs are routed to two white XH2.54-2P connectors, CON16 and CON17. They can drive two 8 Ω speakers with a maximum output power of 1 W. For a higher-power external amplifier, use the headphone output, not the speaker output. Disconnect headphones before testing the speakers:

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250527172_e7ae29ee_e803_440c_8da9_7af0af08ff92.jpeg)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250527172_e7ae29ee_e803_440c_8da9_7af0af08ff92.jpeg)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

```text
root@fl-imx6ull:~# mplayer /home/root/test.mp3
```

Example output:

```text
MPlayer 1.3.0-5.3.0 (C) 2000-2016 MPlayer Team

Playing /forlinx/audio/test.mp3.
libavformat version 57.25.100 (internal)
Audio only file format detected.
Load subtitles in /forlinx/audio/
……
```

##### 3.1.8.3 Video Playback Test

The CPU has no hardware multimedia decoder and limited processing resources, restricting video playback resolution and frame rate.

`-fs`: full-screen playback; `-vo fdbdev`: framebuffer video driver (as stated in the source); `/forlinx/video/test.mp4`: video file. Run `mplayer --help` for details.

```text
root@fl-imx6ull:~# mplayer -fs -vo fbdev /home/root/test.mp4
Creating config file: /home/root/.mplayer/config
MPlayer 1.3.0-5.3.0 (C) 2000-2016 MPlayer Team

Playing /home/root/test.mp4.
libavformat version 57.25.100 (internal)
libavformat file format detected.
[mov,mp4,m4a,3gp,3g2,mj2 @ 0x887550]Protocol name not provided, cannot determine if input is local or a network protocol, buffers and access patterns cannot be configured optimally without knowing the protocol
[lavf] stream 0: video (mpeg4), -vid 0
[lavf] stream 1: audio (aac), -aid 0, -alang und
VIDEO:  [MP4V]  480x272  24bpp  23.976 fps  1077.9 kbps (131.6 kbyte/s)
==========================================================================
Opening video decoder: [ffmpeg] FFmpeg's libavcodec codec family
libavcodec version 57.24.102 (internal)
Selected video codec: [ffodivx] vfm: ffmpeg (FFmpeg MPEG-4)
==========================================================================
Clip info:
 major_brand: isom
 minor_version: 512
 compatible_brands: isomiso2mp41
 encoder: Lavf55.19.104
Load subtitles in /home/root/
==========================================================================
Opening audio decoder: [ffmpeg] FFmpeg/libavcodec audio decoders
AUDIO: 44100 Hz, 2 ch, floatle, 126.2 kbit/4.47% (ratio: 15775->352800)
Selected audio codec: [ffaac] afm: ffmpeg (FFmpeg AAC (MPEG-2/MPEG-4 Audio))
==========================================================================
[AO OSS] audio_setup: Can't open audio device /dev/dsp: No such file or directory
AO: [alsa] 44100Hz 2ch floatle (4 bytes per sample)
Starting playback...
Could not find matching colorspace - retrying with -vf scale...
Opening video filter: [scale]
Movie-Aspect is 1.78:1 - prescaling to correct movie aspect.
[swscaler @ 0xab8380]bicubic scaler, from yuv420p to bgra using C
[swscaler @ 0xab8380]No accelerated colorspace conversion found from yuv420p to bgra.
[swscaler @ 0xab8380]using unscaled yuv420p -> bgra special converter
VO: [fbdev] 480x272 => 484x272 BGRA  [fs]
Movie-Aspect is 1.78:1 - prescaling to correct movie aspect.
[swscaler @ 0xab8380]No accelerated colorspace conversion found from yuv420p to bgra.
VO: [fbdev] 480x272 => 484x272 BGRA  [fs]
A:   0.1 V:   0.0 A-V:  0.102 ct:  0.004   0/  0 ??% ??% ??,?% 0 0
[VD_FFMPEG] DRI failure.
A:  20.0 V:  20.0 A-V:  0.005 ct:  0.068   0/  0 24%  2%  5.2% 0 0

Exiting... (End of file)
```

Press Ctrl+C to stop playback, or wait until `Exiting... (End of file)` appears.

#### 3.1.9 OV9650 CMOS Camera Test

**Note:**

- **The OKMX6ULL supports OV9650 resolutions of 320 × 240 and 640 × 480, but not 1280 × 1024.**
- **Image capture and preview are supported; autofocus is not supported.**
- **The `ov9650.c` source is not currently released. The kernel module and application are provided in the Linux/test programs directory (`Linux/test program`).**

The CPU supports an 8-bit parallel DVP interface. The OV9650 camera interface is exposed through CON23, a 20-pin connector with 2.0 mm pitch. The camera interface supports up to 5 megapixels.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250527583_dae170c6_d9b9_4f94_842c_e7f799b90032.jpeg)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250527583_dae170c6_d9b9_4f94_842c_e7f799b90032.jpeg)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

1. Check whether the kernel modules are loaded:

   ```text
   root@fl-imx6ull:~# lsmod
   Module                  Size  Used by
   8723bu               1313893  0
   mx6s_capture           14876  0
   ov9650_camera          12446  1         //OV9650 module loaded
   evbug                   1882  0
   ```

   If `mx6s_capture` and `ov9650_camera` are absent, load them manually:

   ```text
   root@fl-imx6ull:~# insmod /lib/modules/$(uname -r)/kernel/drivers/media/platform/mxc/subdev/mx6s_capture.ko		//Load the mx6s_capture.ko driver module
   root@fl-imx6ull:~# insmod /lib/modules/$(uname -r)/kernel/drivers/media/platform/mxc/subdev/ov9650_camera.ko		//Load ov9650_camera.ko
   ```

2. Capture an image.

   Before capture, verify that `video1` is named `mx6s-csi`. The OV9650 uses `video1` for capture and preview.

   ```text
   root@fl-imx6ull:~# cat /sys/class/video4linux/video1/name
   mx6s-csi
   ```

   For a 4.3-inch display, run:

   ```text
   root@fl-imx6ull:~# fltest_cmd_ov9650-320x240 -c
   ```

   For 5.6-, 7.0-, 8.0-, and 10.4-inch displays, run:

   ```text
   root@fl-imx6ull:~# fltest_cmd_ov9650-640x480 -c
   capability driver mx6s-csi card i.MX6S_CSI businfo platform:21c4000.csi
   cam set width 640 height 480
   w 640 h 480
   done
   ```

3. Preview the camera image.

   For a 4.3-inch display, run:

   ```text
   root@fl-imx6ull:~# fltest_cmd_ov9650-320x240 -p
   ```

   For 5.6-, 7.0-, 8.0-, and 10.4-inch displays, run:

   ```text
   root@fl-imx6ull:~# fltest_cmd_ov9650-640x480 -p
   capability driver mx6s-csi card i.MX6S_CSI businfo platform:21c4000.csi
   cam set width 640 height 480
   ```

#### 3.1.10 UART Test

**Notes:**
- **The board provides three UARTs. UART1 is the debug UART and shares the function of the onboard RS-232 interface. UART2 and UART3 are general-purpose UARTs.**

| **Carrier Board Silkscreen** | **Linux Device** |
| --- | --- |
| **UART2** | **ttymxc1** |
| **UART3** | **ttymxc2** |

- **The maximum tested baud rate for PC communication is 256000.**
- **UART supports 7 or 8 data bits and 1 or 2 stop bits.**
- **Hardware flow control is supported. See the hardware flow control application note.**
- **Parity is supported. See the parity testing application note.**

This example tests UART2 by exchanging data between the board and a PC serial terminal using a USB-to-TTL adapter.

1. Connect UART2 to the PC using the adapter and power on the board. Check the assigned COM port in Device Manager (COM3 in this example).

<<<<<<< HEAD
   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250527906_9c08081c_95f2_4d35_813f_c5f087f3b733.png)

2. Open the PC serial terminal and select the detected COM port. Configure 115200 baud, 8 data bits, 1 stop bit, no parity, and no flow control. Set it to transmit `abcdefg` every second, then open the port.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250528145_e7a09d17_fd66_4e09_a114_50f062158bd5.png)
=======
   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250527906_9c08081c_95f2_4d35_813f_c5f087f3b733.png)

2. Open the PC serial terminal and select the detected COM port. Configure 115200 baud, 8 data bits, 1 stop bit, no parity, and no flow control. Set it to transmit `abcdefg` every second, then open the port.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250528145_e7a09d17_fd66_4e09_a114_50f062158bd5.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

3. Run the board-side test program with matching serial settings. The program automatically transmits `abcdefgh`.

   ```text
   root@fl-imx6ull:~# fltest_cmd_uart /dev/ttymxc1 115200

   Welcome to TTYtest! Press Ctrl + 'c' to stop.

   /dev/ttymxc1,creat thread 1993839728 sucess
   /dev/ttymxc1,creat thread 1985451120 sucess
   sendTotal=    9 num =    1 send = abcdefgh
   recvTotal=   8 num =  1 recv = abcdefgh                //Data received from the serial terminal
   hex:0x61 0x62 0x63 0x64 0x65 0x66 0x67 0x68
   sendTotal=   18 num =    2 send = abcdefgh
   recvTotal=  16 num =  2 recv = abcdefgh
   hex:0x61 0x62 0x63 0x64 0x65 0x66 0x67 0x68
   ```

   The output confirms that UART2 receives data from the PC terminal.

<<<<<<< HEAD
   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250528474_753de3f3_586c_4552_a2b1_7d8a8646dcce.png)
=======
   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250528474_753de3f3_586c_4552_a2b1_7d8a8646dcce.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

   The PC terminal receives data from the board test program.

#### 3.1.11 USB-to-Quad-UART Test

**Notes:**
- **The XR21V1414 USB-to-UART driver is supported.**
- **The USB-to-quad-UART module is optional. Contact Forlinx sales for availability.**

1. Boot the board and connect the module to a USB host port. Check the terminal output:

   ```text
   root@fl-imx6ull:~# usb 1-1.1: new full-speed USB device number 4 using ci_hdrc
   cdc_xr_usb_serial 1-1.1:1.0: This device cannot do calls on its own. It is not a modem.
   cdc_xr_usb_serial 1-1.1:1.0: ttyXR_USB_SERIAL0: USB XR_USB_SERIAL device
   cdc_xr_usb_serial 1-1.1:1.2: This device cannot do calls on its own. It is not a modem.
   cdc_xr_usb_serial 1-1.1:1.2: ttyXR_USB_SERIAL1: USB XR_USB_SERIAL device
   cdc_xr_usb_serial 1-1.1:1.4: This device cannot do calls on its own. It is not a modem.
   cdc_xr_usb_serial 1-1.1:1.4: ttyXR_USB_SERIAL2: USB XR_USB_SERIAL device
   cdc_xr_usb_serial 1-1.1:1.6: This device cannot do calls on its own. It is not a modem.
   cdc_xr_usb_serial 1-1.1:1.6: ttyXR_USB_SERIAL3: USB XR_USB_SERIAL device
   ```

2. Run `lsusb` to inspect USB devices:

   ```text
   root@fl-imx6ull:~# lsusb
   Bus 001 Device 003: ID 0bda:b720
   Bus 001 Device 004: ID 04e2:1414                              //Adapter VID and PID
   Bus 001 Device 002: ID 0424:2514
   Bus 001 Device 001: ID 1d6b:0002  
   ```

   Check whether the device nodes have been created under `/dev`:

   ```text
   root@fl-imx6ull:~# ls /dev/ttyXRUSB*     
   ```

   Example output:

   ```text
   /dev/ttyXRUSB0  /dev/ttyXRUSB1  /dev/ttyXRUSB2  /dev/ttyXRUSB3
   ```

3. Identify the four UARTs and corresponding device nodes as shown:

<<<<<<< HEAD
   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250528833_46e1ed5d_af7f_4f55_b43c_690312d203c1.png)
=======
   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250528833_46e1ed5d_af7f_4f55_b43c_690312d203c1.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

4. Follow the procedure in Section 3.1.10, UART Test. [Source reference](<https://forlinx-book.yuque.com/okypkp/mqahl1/dobwbkp048bk4ipa#_3.1.10  UART串口测试>)

#### 3.1.12 FlexCAN Test

Connect CAN1 to CAN2 on the board, matching CAN_H to CAN_H and CAN_L to CAN_L.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250529152_734b42f4_e8d8_4425_86b2_4b4fe386fce7.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250529152_734b42f4_e8d8_4425_86b2_4b4fe386fce7.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

1. Configure CAN1:

   ```text
   root@fl-imx6ull:~# ifconfig can0 down                                     //Disable CAN1
   root@fl-imx6ull:~# ip link set can0 up type can bitrate 125000 triple-sampling on //Set the bit rate
   flexcan 2090000.can can0: writing ctrl=0x0e312085
   IPv6: ADDRCONF(NETDEV_CHANGE): can0: link becomes ready
   root@fl-imx6ull:~# ifconfig can0 up                                      //Enable CAN1
   ```

   Set `can0` to a bit rate of 125000 bit/s.

2. Configure CAN2:

   ```text
   root@fl-imx6ull:~# ifconfig can1 down                                    //Disable CAN2
   root@fl-imx6ull:~# ip link set can1 up type can bitrate 125000 triple-sampling on
   flexcan 2094000.can can1: writing ctrl=0x0e312085
   IPv6: ADDRCONF(NETDEV_CHANGE): can1: link becomes ready
   root@fl-imx6ull:~# ifconfig can1 up                                      //Enable CAN2
   ```

   Set `can1` to a bit rate of 125000 bit/s.

3. Configure CAN2 to receive data:

   ```text
   root@fl-imx6ull:~# candump can1  &
   [1] 755
   ```

4. Transmit data from CAN1:

   ```text
   root@fl-imx6ull:~# cansend can0 123#1234567891234567
   ```

   Verify that CAN2 receives the data:

   ```text
   root@fl-imx6ull:~#   can1  123   [8]  12 34 56 78 91 23 45 67
   ```

#### 3.1.13 LCD Tests

##### 3.1.13.1 Display Test

Select the LCD size and resolution in the U-Boot menu. Verify image alignment, color accuracy, and the absence of display artifacts.

##### 3.1.13.2 Backlight Test

1. Read the maximum backlight value (7).

   ```text
   root@fl-imx6ull:~# cat /sys/class/backlight/backlight/max_brightness
   7
   ```

2. Read the current backlight value (6).

   ```text
   root@fl-imx6ull:~# cat /sys/class/backlight/backlight/brightness
   6
   ```

3. Set the backlight value to 3.

   ```text
   root@fl-imx6ull:~# echo 3 > /sys/class/backlight/backlight/brightness
   ```

   Verify the new value:

   ```text
   root@fl-imx6ull:~# cat  /sys/class/backlight/backlight/brightness
   3
   ```

##### 3.1.13.3 Touchscreen Test

List input devices:

`goodix-ts` is the capacitive touchscreen device; `iMX6UL TouchScreen Controller` is the resistive touchscreen device.

```text
root@fl-imx6ull:~# export DISPLAY=:0.0
root@fl-imx6ull:~# DISPLAY=:0 xinput list
⎡ Virtual core pointer                          id=2    [master pointer  (3)]
⎜   ↳ Virtual core XTEST pointer                id=4    [slave  pointer  (2)]
⎜   ↳ iMX6UL TouchScreen Controller             id=6    [slave  pointer  (2)]
⎜   ↳ goodix-ts                                 id=7    [slave  pointer  (2)]
⎣ Virtual core keyboard                         id=3    [master keyboard (2)]
    ↳ Virtual core XTEST keyboard               id=5    [slave  keyboard (3)]
```

Display information for device ID 6 (resistive touchscreen):

```text
root@fl-imx6ull:~# DISPLAY=:0 xinput list-props 6
Device 'iMX6UL TouchScreen Controller':
        Device Enabled (113):   1
        Coordinate Transformation Matrix (114): 1.000000, 0.000000, 0.000000, 0.000000, 1.000000, 0.000000, 0.000000, 0.000000, 1.000000
        Device Accel Profile (234):     0
        Device Accel Constant Deceleration (235):       1.000000
        Device Accel Adaptive Deceleration (236):       1.000000
        Device Accel Velocity Scaling (237):    10.000000
        Device Product ID (238):        0, 0
        Device Node (239):      "/dev/input/event1"
        Evdev Axis Inversion (240):     0, 0
        Evdev Axis Calibration (241):   <no items>
        Evdev Axes Swap (242):  1
        Axis Labels (243):      "Abs X" (232), "Abs Y" (233)
        Button Labels (244):    "Button Unknown" (231), "Button Unknown" (231), "Button Unknown" (231), "Button Wheel Up" (119), "Button Wheel Down" (120)
        Evdev Scrolling Distance (245): 0, 0, 0
        Evdev Middle Button Emulation (246):    0
        Evdev Middle Button Timeout (247):      50
        Evdev Third Button Emulation (248):     0
        Evdev Third Button Emulation Timeout (249):     1000
        Evdev Third Button Emulation Button (250):      3
        Evdev Third Button Emulation Threshold (251):   20
        Evdev Wheel Emulation (252):    0
        Evdev Wheel Emulation Axes (253):       0, 0, 4, 5
        Evdev Wheel Emulation Inertia (254):    10
        Evdev Wheel Emulation Timeout (255):    200
        Evdev Wheel Emulation Button (256):     4
        Evdev Drag Lock Buttons (257):  0
```

**Note:** **The 8-inch and 10.4-inch resistive touchscreens (both 800 × 600) have different touch orientations when calibrated with `xinput_calibrate`. The 8-inch orientation is the default. For the 10.4-inch display, swap the X and Y axes as follows.**

Run:

```text
root@fl-imx6ull:~# DISPLAY=:0 xinput --set-prop 'iMX6UL TouchScreen Controller' 'Evdev Axes Swap' 1
```

Alternatively, run:

```text
root@fl-imx6ull:~# DISPLAY=:0 xinput set-prop '6' 'Evdev Axes Swap' 1
```

To enable the 10.4-inch touchscreen configuration by default, add the command to `/etc/rc.local` as shown:

```text
lcd_screen_arg() {
    geom=`fbset | grep geometry`
    w=`echo $geom | awk '{ print $2 }'`
    h=`echo $geom | awk '{ print $3 }'`
    echo -n "${w}x${h}"
}
LCD_SIZE=`lcd_screen_arg`
if [ "$LCD_SIZE" == "800x480" ] ; then
        DISPLAY=:0 xinput --set-prop 'iMX6UL TouchScreen Controller ' 'Evdev Axes Swap' 1
elif  [ "$LCD_SIZE" == "640x480" ] ; then
       DISPLAY=:0 xinput --set-prop ' iMX6UL TouchScreen Controller ' 'Evdev Axes Swap' 1
elif  [ "$LCD_SIZE" == "800x600" ] ; then
       DISPLAY=:0 xinput --set-prop ' iMX6UL TouchScreen Controller ' 'Evdev Axes Swap' 1
fi
```

##### 3.1.13.4 Standby and Resume

Enter standby mode:

```text
root@fl-imx6ull:~# echo "4" > /sys/class/graphics/fb0/blank
```

Resume from standby mode:

```text
root@fl-imx6ull:~# echo "0" > /sys/class/graphics/fb0/blank
```

#### 3.1.14 LED Test

LED1 and LED2 on the carrier board are user LEDs, corresponding to `led1` and `led2` under `/sys/class/leds`.

Display available triggers:

```text
root@fl-imx6ull:~# cat /sys/class/leds/led1/trigger
[none] rc-feedback nand-disk mmc0 timer oneshot heartbeat backlight gpio
```

`[none]` indicates that no trigger is selected for LED1. Write a supported trigger name to `trigger` to change the setting.

**Manual LED Control**

With the trigger set to `none`, control the LEDs using the following commands.

```text
root@fl-imx6ull:~# echo none > /sys/class/leds/led1/trigger
```

Turn on LED1:

```text
root@fl-imx6ull:~# echo 1 > /sys/class/leds/led1/brightness
```

Turn off LED1:

```text
root@fl-imx6ull:~# echo 0 > /sys/class/leds/led1/brightness
```

Turn on LED2:

```text
root@fl-imx6ull:~# echo 1 > /sys/class/leds/led2/brightness
```

Turn off LED2:

```text
root@fl-imx6ull:~# echo 0 > /sys/class/leds/led2/brightness
```

**Heartbeat LED Configuration**

Set the trigger to the system heartbeat:

```text
root@fl-imx6ull:~# echo heartbeat > /sys/class/leds/led1/trigger
```

LED1 now blinks in response to the system heartbeat.

#### 3.1.15 Database Test

SQLite3 is a lightweight embedded database with low resource consumption and no separate server process. The board includes SQLite 3.11.0.

```text
root@fl-imx6ull:~# sqlite3
SQLite version 3.11.0 2016-02-15 17:29:24
Enter ".help" for usage hints.
Connected to a transient in-memory database.
Use ".open FILENAME" to reopen on a persistent database.
sqlite>
```

Test SQLite:

```text
SQLite version 3.11.0 2016-02-15 17:29:24
Enter ".help" for usage hints.
Connected to a transient in-memory database.
Use ".open FILENAME" to reopen on a persistent database.
sqlite> create table tbl1 (one varchar(10), two smallint);                        //Create table tbl1
sqlite> insert into tbl1 values('hello!',10);                        //tbl1Insert hello! into the table|10
sqlite> insert into tbl1 values('goodbye', 20);                  //tbl1Insert goodbye into the table|20
sqlite> select * from tbl1;                                             //Query table tbl1
hello!|10
goodbye|20
sqlite>
```

Exit the database:

```text
sqlite> .exit                                              //Exit the database (or use .quit)                                                       
root@fl-imx6ull:~#
```

#### 3.1.16 CPU Frequency Scaling Test

The board supports command-line CPU frequency adjustment.

1. List the CPU frequency governors supported by the kernel:

   ```text
   root@fl-imx6ull:~# cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_available_governors
   interactive conservative userspace powersave ondemand performance
   ```

   The `userspace` governor allows user applications to adjust the CPU frequency.

2. List the available CPU frequencies:

   ```text
   root@fl-imx6ull:~# cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_available_frequencies
   198000 396000 528000 792000
   ```

3. Select the `userspace` governor and set the frequency to 792000:

   ```text
   root@fl-imx6ull:~# echo userspace > /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor
   root@fl-imx6ull:~# echo 792000 > /sys/devices/system/cpu/cpu0/cpufreq/scaling_setspeed
   ```

4. Read the current frequency:

   ```text
   root@fl-imx6ull:~# cat /sys/devices/system/cpu/cpu0/cpufreq/cpuinfo_cur_freq
   792000
   ```

#### 3.1.17 CPU Temperature

**Notes:**
- **The CPU junction temperature setting in U-Boot is 105 °C.**
- **With default kernel settings, the CPU reduces its frequency above 85 °C and restarts above 105 °C.**

Read the current CPU temperature:

```text
root@fl-imx6ull:~# cat /sys/class/thermal/thermal_zone0/temp
51890                                 //Temperature: 51.890 °C (51890/1000).
```

Read the kernel CPU throttling temperature threshold:

```text
root@fl-imx6ull:~#  cat /sys/devices/virtual/thermal/thermal_zone0/trip_point_0_temp
85000		                               //Temperature: 85 °C
```

Read the kernel CPU restart temperature threshold:

```text
root@fl-imx6ull:~#  cat /sys/devices/virtual/thermal/thermal_zone0/trip_point_1_temp
105000		                                //Temperature: 105 °C
```

#### 3.1.18 Bluetooth Test

The board integrates an RTL8723DU or RTL8723BU Wi-Fi and Bluetooth module. This section tests Bluetooth functionality.

Bluetooth testing is supported only by the Qt filesystem.

The tests use BlueZ 5.37.

1. Start the BlueZ daemon:

   ```text
   root@imx6ulevk:~# source /usr/bin/bt.sh
   Starting bluetooth
   bluetoothd
   ```

2. Configure Bluetooth:

   ```text
   root@imx6ulevk:~# bluetoothctl		                               //Open the BlueZ Bluetooth utility
   Agent registered
   [CHG] Controller 0C:CF:89:7C:79:E3 Pairable: yes
   [bluetooth]# power on	                                           //Enable the Bluetooth device
   Changing power on succeeded
   [CHG] Controller 0C:CF:89:7C:79:E3 Powered: yes
   [bluetooth]# pairable on	                                       //Enable pairing
   Changing pairable on succeeded
   [bluetooth]# discoverable on	                                   //Enable discoverability
   Changing discoverable on succeeded
   [CHG] Controller 0C:CF:89:7C:79:E3 Discoverable: yes
   [bluetooth]# agent on	                                           //Enable the agent
   Agent is already registered
   [bluetooth]# default-agent	                                       //Set the current agent as default
   Default agent request successful
   ```

##### 3.1.18.1 Passive Pairing

After configuration, scan for the board on the phone and select it to initiate pairing.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250529421_ed95f925_681c_49a2_9582_930412942af0.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250529421_ed95f925_681c_49a2_9582_930412942af0.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

Enter `yes` at the board-side prompt:

```text
[bluetooth]# rtk_btcoex: hci accept conn req
rtk_btcoex: connected, handle 0005, status 0x00
rtk_btcoex: Page success
rtk_btcoex: io capability request
[NEW] Device BC:2E:F6:57:30:68 honor
Request confirmation
[agent] Confirm passkey 500686 (yes/no):yes
```

Select pairing on the phone.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250529703_70e957fc_d8f5_423e_aff8_eb96bd3a70d9.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250529703_70e957fc_d8f5_423e_aff8_eb96bd3a70d9.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

The board displays another prompt:

```text
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 0000111f-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 Modalias: bluetooth:v010Fp107Ed1436
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 0000046a-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 00001105-0000-1000-8000-00805f9b34fb
... Nonessential output omitted ...
[agent] Authorize service 0000111e-0000-1000-8000-00805f9b34fb (yes/no):yes
```

Enter `yes` to complete pairing.

Remove the paired device:

```text
[honor]# devices	                                                  //List connected devices
Device BC:2E:F6:57:30:68 honor
[bluetooth]# remove BC:2E:F6:57:30:68	                              //Remove the device
Device has been removed
[honor]# rtk_btcoex: disconn cmpl evt: status 0x00, handle 0006, reason 0x16
rtk_btcoex: process disconn complete event.
Agent unregistered
[DEL] Controller 0C:CF:89:7C:79:E3 BlueZ 5.54 [default]
```

The output confirms removal.

##### 3.1.18.2 Active Pairing

Pairing can also be initiated from the board terminal.

```text
[bluetooth]# scan on	                                              //Scan for discoverable Bluetooth devices
rtk_btcoex: hci (periodic)inq start
Discovery started
[CHG] Controller 0C:CF:89:7C:79:E3 Discovering: yes
[NEW] Device BC:2E:F6:57:30:68 honor
[CHG] Device BC:2E:F6:57:30:68 RSSI: -50
[NEW] Device 58:85:A2:D0:1A:6C wjy
[bluetooth]# scan off	                                              //Stop scanning
rtk_btcoex: hci (periodic)inq cancel/exit
Discovery stopped
[CHG] Controller 0C:CF:89:7C:79:E3 Discovering: no
[CHG] Device 4A:EF:9B:E7:AB:CB TxPower is nil
[CHG] Device 4A:EF:9B:E7:AB:CB RSSI is nil
[CHG] Device 58:85:A2:D0:1A:6C RSSI is nil
[CHG] Device BC:2E:F6:57:30:68 RSSI is nil
[bluetooth]# pair BC:2E:F6:57:30:68		                              //Pair the Bluetooth device
Attempting to pair with BC:2E:F6:rtk_btcoex: hci create connection, start paging
57:30:68
rtk_btcoex: connected, handle 0001, status 0x00
rtk_btcoex: Page success
rtk_btcoex: io capability request
[CHG] Device BC:2E:F6:57:30:68 Connected: yes
Request confirmation
[agent] Confirm passkey 772652 (yes/no):yes
```

Accept the pairing request on the phone, enter `yes` on the board, and confirm pairing on the phone. The output confirms success.

```text
[CHG] Device BC:2E:F6:57:30:68 Modalias: bluetooth:v010Fp107Ed1436
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 0000046a-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 00001105-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 0000110a-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 0000110c-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 00001112-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 00001115-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 00001116-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 0000111f-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 0000112f-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 00001132-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 00001200-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 00001800-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 00001801-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 UUIDs: 0000fe35-0000-1000-8000-00805f9b34fb
[CHG] Device BC:2E:F6:57:30:68 ServicesResolved: yes
[CHG] Device BC:2E:F6:57:30:68 Paired: yes
Pairing successful
[honor]#
```

Enter `quit` to exit the command line.

```text
[honor]# quit
```

##### 3.1.18.3 File Reception

After establishing a Bluetooth connection, select a file on the phone and send it to the board via Bluetooth.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250529938_24a85dbc_fee0_435c_88d3_86216ee939b4.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250529938_24a85dbc_fee0_435c_88d3_86216ee939b4.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

After transfer, the received image is available in `/home/root/`.

```text
root@imx6ulevk:~# ls
IMG_20210710_103755.jpg  
```

##### 3.1.18.4 File Transmission

```text
root@imx6ulevk:~# obexctl	                                   //Start the obexd daemon
[NEW] Client /org/bluez/obex
[obex]# connect BC:2E:F6:57:30:68		                           //Connect to the target Bluetooth device
……
rtk_btcoex: rtk_vendor_cmd_to_fw: opcode 0xfc19
[NEW] Session /org/bluez/obex/client/session0 [default]
[NEW] ObjectPush /org/bluez/obex/client/session0
Connection successful
[BC:2E:F6:57:30:68]# send /home/root/IMG_20210710_103755.jpg		//Send the file
```

The phone displays an incoming file request.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250530318_f4aa4804_fc13_46cc_8f84_87070b6ba0f3.png)

Accept the request to begin the transfer.

![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250530606_3b4ddba5_e20f_4b0c_817c_179c917a83e7.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250530318_f4aa4804_fc13_46cc_8f84_87070b6ba0f3.png)

Accept the request to begin the transfer.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250530606_3b4ddba5_e20f_4b0c_817c_179c917a83e7.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

After transfer, the image is available on the phone.

#### 3.1.19 Application Autostart Configuration

Add applications to `/etc/rc.local` to launch them automatically at boot. See the application notes for configuration details.

---

## 4. GUI Functional Tests

**Notes:**
- **This chapter applies to systems using a display and the Qt filesystem. Skip it if Qt is not used.**

- **Ensure peripherals are connected and drivers are loaded. Complete the command-line tests before testing GUI functions.**

Qt test source path: User Materials/Linux/Test Programs/qt5.6 (original directory: `用户资料/Linux/测试程序/qt5.6`).

The test programs are included in the Forlinx demo image.

The Qt filesystem includes Qt 5.6.2 with X protocol support and the Matchbox desktop manager. On startup, the Forlinx logo and boot animation appear, followed by the Qt desktop.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250530880_5faee70e_b8a6_457c_a622_eecb25f1cb02.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250530880_5faee70e_b8a6_457c_a622_eecb25f1cb02.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

### 4.1 Ethernet Configuration

Click the mouse icon in the upper-right corner of the desktop, select **Preferences**, and click **Ethernet** on the left. DHCP is the default; static IP configuration is also available. Click the keyboard icon to enter settings.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250531115_354006f4_e594_454a_bcf0_a0260a43e7a4.png)

IP configuration interface:

![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250531390_7f4bc9f6_9463_4a6f_9aaa_a449385ab9bd.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250531115_354006f4_e594_454a_bcf0_a0260a43e7a4.png)

IP configuration interface:

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250531390_7f4bc9f6_9463_4a6f_9aaa_a449385ab9bd.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

**Configuration:** IP assignment mode. DHCP assigns addresses dynamically; MANUAL uses a static address.

**IP address:** Static IP address (manual mode only).

**Netmask:** Subnet mask (manual mode only).

**Gateway:** Default gateway (manual mode only).

### 4.2 Ping Test

Open the **Ping** application after configuring the network. Enter the target IP address or domain name in **hostname**, then click **ping**. The output shown below indicates a successful test.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250531666_30933239_15dc_4361_86ff_c4d51f65cb94.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250531666_30933239_15dc_4361_86ff_c4d51f65cb94.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

### 4.3 4G Module Test

The Huawei ME909 and Quectel EC20 modules are supported. Open **Qt5 4G** from the desktop to test mobile data connectivity.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250531993_02090b62_7476_470c_9240_c4bdfa6eed3e.png)

Connect the module and power on both the module and board. Select the installed module. This example uses EC20. Click **ec20** to connect. No output appears during connection setup; a notification appears when it completes.

![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250532233_8db015ad_c9ac_4654_a3d7_b6460b780329.png)

After connecting, enter an IP address on the same subnet in the IP field and run a ping test.

![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250532441_e912967f_42ef_4c23_93a4_66927c698a56.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250531993_02090b62_7476_470c_9240_c4bdfa6eed3e.png)

Connect the module and power on both the module and board. Select the installed module. This example uses EC20. Click **ec20** to connect. No output appears during connection setup; a notification appears when it completes.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250532233_8db015ad_c9ac_4654_a3d7_b6460b780329.png)

After connecting, enter an IP address on the same subnet in the IP field and run a ping test.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250532441_e912967f_42ef_4c23_93a4_66927c698a56.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

### 4.4 GPRS Module Test

**Note:** **The module communicates with the board via UART. Use a Forlinx GPRS module or a compatible third-party serial GPRS module.**

Connect the module to UART3, power on the module and board, and launch **Gprs**.

Select `ttymxc2`, configure the baud rate, data bits, parity, stop bits, and hardware flow control, then click **set**.

Enter the recipient's phone number in **Phone**. Click **call** or **msg-s** to test calling or SMS transmission.

Click **gprs** to establish a mobile data connection.

Click **Ping** to verify GPRS connectivity.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250532688_b15dc8ed_11a8_470a_ba28_36d948774b3b.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250532688_b15dc8ed_11a8_470a_ba28_36d948774b3b.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

### 4.5 Watchdog Test

Open the **Watchdog** application:

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250532892_c502e5e5_d906_45d3_af66_98efeeaabc49.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250532892_c502e5e5_d906_45d3_af66_98efeeaabc49.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

Select **feed dog** and click **open watchdog**. The application services the watchdog every 10 s, preventing a system reset.

Clear **feed dog** and click **open watchdog**. The system resets when **time files** reaches 60 s.

### 4.6 Wi-Fi Module Test

This test uses the onboard RTL8723BU module. Verify that the module is soldered to the board and the antenna is connected.

Open the Qt 5.6 **Wifi** application. Click the keyboard icon in the upper-right corner to enter credentials.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250533251_e9a31fc9_fbb5_4957_a233_6d61802d71c7.png)

**SSID** is the hotspot name, **PAWD** is the Wi-Fi password, and **IP** is the ping target. Enter the values and click **connect**. The assigned IP address appears on the left after connection. Click **Ping** to test connectivity.

![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250533574_22954c8e_8f31_485b_b998_8ecac36aa037.png)

### 4.7 Audio Playback and Recording Tests

![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250533881_6b77c698_14b4_4e65_afc7_553f1c1b5c0a.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250533251_e9a31fc9_fbb5_4957_a233_6d61802d71c7.png)

**SSID** is the hotspot name, **PAWD** is the Wi-Fi password, and **IP** is the ping target. Enter the values and click **connect**. The assigned IP address appears on the left after connection. Click **Ping** to test connectivity.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250533574_22954c8e_8f31_485b_b998_8ecac36aa037.png)

### 4.7 Audio Playback and Recording Tests

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250533881_6b77c698_14b4_4e65_afc7_553f1c1b5c0a.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

Open the **Audio** test application.

#### Recording Test

The board provides an onboard microphone (U16) and a standard 3.5 mm stereo microphone jack (MIC). The onboard microphone is used by default and disconnects automatically when an external microphone is connected.

Click **record**, speak into the microphone for several seconds, and click **stop**. A temporary file appears in the playlist. Click **play** to listen to the recording.

#### Playback Test

The WM8960 integrated Class-D amplifier outputs are routed to two white XH2.54-2P connectors, P5 and P6. They can drive two 8 Ω speakers with a maximum output power of 1 W. Use the headphone output, not the speaker output, to connect a higher-power external amplifier.

Connect headphones or speakers, click **add** to select an audio file, and click **play**. Audible playback confirms operation.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250534236_acb01684_4ada_4fd2_8118_28f76b65494c.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250534236_acb01684_4ada_4fd2_8118_28f76b65494c.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

### 4.8 RTC Test

**Note:** **Verify that the coin-cell battery is installed and its voltage is within the normal range.**

This test verifies that the RTC retains the time after a power cycle.

Open the **RTC** application:

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250534511_e1bbe509_c47a_4371_983d_1ac00230c942.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250534511_e1bbe509_c47a_4371_983d_1ac00230c942.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

Click **set** to adjust the system time and **save** to store it. Power off the board, wait, then power it on again. Reopen the RTC application and verify synchronization.

### 4.9 UART Test

This example tests UART2 (`ttymxc1`) by exchanging data between the board and a PC serial terminal.

1. Connect the board to the PC using a USB-to-TTL adapter and power on the board. Check the assigned COM port in Device Manager (COM9 in this example).

<<<<<<< HEAD
   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250534731_daae98ae_8943_4109_8955_d17c5467769e.png)

2. Open the PC serial terminal and configure 9600 baud, 8 data bits, 1 stop bit, no parity, and no flow control. Set periodic transmission of `abcdefg`, then open the port.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250535028_7000800a_dad8_48c3_bda1_1165a3ec6355.png)

3. Open **Qt5 SerialPort** on the Qt desktop, select the port, and configure matching serial parameters.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250535233_415ac081_1964_4737_b1ae_f3a95dca66f2.png)

4. Open the port and verify reception of PC data. Enter data in the transmit field and send it.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250535466_a45a8d76_8705_4e2d_a94b_7ea4ba430594.png)

5. Verify that the PC terminal receives the data sent by the Qt application, confirming UART2 transmission and reception.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250535718_e6a50147_364f_444c_a4ad_76cbe6b36ff2.png)
=======
   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250534731_daae98ae_8943_4109_8955_d17c5467769e.png)

2. Open the PC serial terminal and configure 9600 baud, 8 data bits, 1 stop bit, no parity, and no flow control. Set periodic transmission of `abcdefg`, then open the port.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250535028_7000800a_dad8_48c3_bda1_1165a3ec6355.png)

3. Open **Qt5 SerialPort** on the Qt desktop, select the port, and configure matching serial parameters.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250535233_415ac081_1964_4737_b1ae_f3a95dca66f2.png)

4. Open the port and verify reception of PC data. Enter data in the transmit field and send it.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250535466_a45a8d76_8705_4e2d_a94b_7ea4ba430594.png)

5. Verify that the PC terminal receives the data sent by the Qt application, confirming UART2 transmission and reception.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250535718_e6a50147_364f_444c_a4ad_76cbe6b36ff2.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

### 4.10 FlexCAN Test

The board provides two CAN interfaces. Connect CAN1 on the board to CAN1 on another board, matching CAN_H and CAN_L. Use an appropriate CAN test tool if required.

Open **Qt5 Can**. CAN1 and CAN2 correspond to `can0` and `can1`, respectively. Select `can0` to enable CAN1.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250535967_38a584d9_f998_441e_a3ab_251b82c89485.png)

Transmit `123456` from the board and `654321` from the other board. Verify reception of `654321` on the board.

![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250536188_5b3b75c9_85c4_498c_9df3_512ee0047023.png)

Verify reception of `123456` on the other board.

![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250536527_32c7d115_01c2_4eb8_bc03_26a18d1bae68.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250535967_38a584d9_f998_441e_a3ab_251b82c89485.png)

Transmit `123456` from the board and `654321` from the other board. Verify reception of `654321` on the board.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250536188_5b3b75c9_85c4_498c_9df3_512ee0047023.png)

Verify reception of `123456` on the other board.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250536527_32c7d115_01c2_4eb8_bc03_26a18d1bae68.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

### 4.11 RGB Display Backlight Test

Move the slider to adjust backlight brightness.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250536806_4af442b0_a59c_40fc_94e9_4bf8e966aeb2.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250536806_4af442b0_a59c_40fc_94e9_4bf8e966aeb2.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

### 4.12 LED Test

Open **LED test**. The user LEDs are initially off.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250537051_37e7871b_2d24_4b23_8099_52a805547895.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250537051_37e7871b_2d24_4b23_8099_52a805547895.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

Select the **LED1** checkbox to turn on LED1.

Select the **LED2** checkbox to turn on LED2.

---

## 5. System Flashing

The OKMX6ULL-S supports USB OTG and SD card flashing. Both flashing tools and factory images are included in the user materials/Linux/flashing tools directory (`用户资料/Linux/烧写工具`).

Individual images can be updated when only specific components have changed.

For kernel debugging, images can be transferred over the network and executed from board DRAM.

### 5.1 Required Images

**Notes:**
- **The 256 MB NAND SoM supports only the console filesystem, without Qt libraries or Qt display support.**
- **The eMMC SoM supports both Qt and console filesystems. The factory image and flashing tool use Qt by default.**
- **Factory image path: User Materials/Linux/Images (original directory: `User's documentation/Linux/image`).**

The supplied factory images include the bootloader, kernel, device tree, boot logo, filesystem, and kernel modules.

The required images depend on the SoM configuration:

| Image | eMMC SoM | 256 MB NAND SoM |
| --- | --- | --- |
| Bootloader | u-boot-imx6ull14x14evk_emmc.imx | u-boot-imx6ull14x14evk_nand.imx |
| Kernel image | zImage | zImage |
| Device tree image | okmx6ull-s-emmc.dtb | okmx6ull-s-nand.dtb |
| Boot logo | logo | logo |
| Filesystem | rootfs-console.tar | rootfs-console.tar |
| | rootfs-qt.tar | |
| Kernel modules (extracted into the filesystem during flashing) | modules.tar.bz2 | modules.tar.bz2 |

### 5.2 SD Card Flashing

This example uses the OKMX6ULL-S+(256M_256MNAND) to demonstrate NAND flashing. See Section 1.3, Flashing and Boot Configuration, for DIP switch settings. The eMMC procedure is identical except for the boot mode. [Source reference](<https://forlinx-book.yuque.com/okypkp/okmx6ull-s/stzhqdri4hqg3stq#LXcBq>)

#### 5.2.1 SD Flashing Card Creation

**Note:** **Create the flashing card in a virtual machine, not directly on a physical host.**

Copy `nand-burnsd` to an Ubuntu directory, such as `/home/forlinx/work`.

- `User documentation/Linux/flashing tools/nand-sdburn.tar.bz2`: 256 MB NAND filesystem.
- `User documentation/Linux/flashing tools/emmc-sdburn.tar.bz2`: 4 GB/8 GB eMMC filesystem.

1. Format the SD card as FAT32.

2. Extract `nand-burnsd.zip` and copy the contents to an Ubuntu directory, such as `/home/forlinx/work`.

3. Connect the SD card to the PC using a USB card reader. If VMware does not detect it, use the indicated icon to connect the USB device to the virtual machine.

<<<<<<< HEAD
   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250537261_bdd81e9c_ff96_4828_a716_4bc8697f04a9.png)
=======
   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250537261_bdd81e9c_ff96_4828_a716_4bc8697f04a9.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

4. After the virtual machine detects the SD card, close the directory window before flashing. Change to `/home/forlinx/work/nand-burnsd` and run the script:

   ```text
   forlinx@ubuntu:~/work/nand-burnsd$ sudo ./burn.sh
   ```

   The terminal lists host disks and USB storage devices. Select the SD card and press Enter.

**Note: Identify the correct device (`sda`, `sdb`, or `sdc`) by capacity. For example, an 8 GB device may be listed as 7761920 KB. Avoid connecting multiple USB drives to prevent selecting the wrong device.**

   Example:

   ```text
   ################################################################################

   This script will create a bootable SD card from custom or pre-built binaries.

   The script must be run with root permissions and from the bin directory of
   the SDK

   Example:
    $ sudo ./6ullsdburn.sh

   Formatting can be skipped if the SD card is already formatted and
   partitioned properly.

   ################################################################################

   Availible Drives to write images to: 
   #  major   minor    size   name 
   1:   8       16    7761920 sdb
   Enter Device Number: 1		//Select 1

   sdb was selected

   Checking the device is unmounted
    unmounted /dev/sdb1

   sdb1  sdb2   sdb3
   7757824

   ################################################################################

      Detected device has 1 partitions already

      Re-partitioning will allow the choice of 1 partitions

   ################################################################################

   Would you like to re-partition the drive anyways [y/n] : y		//Enter y, press Enter, and wait for card creation

   Now partitioning sdb ...

   ################################################################################

   		Now making 1 partitions

   ################################################################################

   1+0 records in
   1+0 records out
   1024 bytes (1.0 kB, 1.0 KiB) copied, 0.0428509 s, 23.9 kB/s
   DISK SIZE - 7948206080 bytes
   Checking that no-one is using this disk right now ... OK

   Disk /dev/sdb: 7.4 GiB, 7948206080 bytes, 15523840 sectors
   Units: sectors of 1 * 512 = 512 bytes
   Sector size (logical/physical): 512 bytes / 512 bytes
   I/O size (minimum/optimal): 512 bytes / 512 bytes

   >>> Created a new DOS disklabel with disk identifier 0x38224bb5.
   Created a new partition 1 of type 'W95 FAT32 (LBA)' and of size 500 MiB.
   /dev/sdb2: 
   New situation:

   Device     Boot Start     End Sectors  Size Id Type
   /dev/sdb1       20480 1044479 1024000  500M  c W95 FAT32 (LBA)

   The partition table has been altered.
   Calling ioctl() to re-read partition table.
   Syncing disks.

   ################################################################################

   		Partitioning Boot

   ################################################################################
   mkfs.fat 3.0.28 (2015-05-16)
   mkfs.fat: warning - lowercase labels might not work properly with DOS or Windows
   Mount the partitions 
   Emptying partitions 
   ################################################################################

   	Copying files now... will take minutes

   ################################################################################

   Copying boot partition
   copy sdrun/ target/ to SD
   Buring the u-boot.imx to sdcard
   129+0 records in
   129+0 records out
   132096 bytes (132 kB, 129 KiB) copied, 0.161529 s, 818 kB/s
   431+0 records in
   431+0 records out
   441344 bytes (441 kB, 431 KiB) copied, 0.422838 s, 1.0 MB/s
   Syncing....

   Un-mount the partitions 

   Remove created temp directories  

   Operation Finished
   ```

5. After creation, verify that the boot partition contains the `sdrun` and `target` directories.

<<<<<<< HEAD
   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250537934_10b51b33_fb10_44d4_aab0_9c962d13781a.png)
=======
   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250537934_10b51b33_fb10_44d4_aab0_9c962d13781a.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

#### 5.2.2 Flashing Card Contents

**Notes:**
- **The 256 MB NAND configuration supports only the console filesystem.**
- **The eMMC configuration uses the Qt filesystem by default. To use the console filesystem, rename `rootfs-console.tar.bz2` in the user materials/Linux/images directory to `rootfs.tar.bz2` and replace the corresponding file in `target`.**

The flashing card contains two directories, `sdrun` and `target`:

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250538105_c0400856_f824_4428_a75a_176c6438cf32.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250538105_c0400856_f824_4428_a75a_176c6438cf32.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

- `sdrun`: Contains files used to initiate system flashing. Modification is generally unnecessary.

- `target`: Contains images to be written to flash. To update an image, replace the corresponding file with one of the same name and flash the system again. The following table describes the NAND flashing card images.

| Image Filename | Description |
| --- | --- |
| u-boot-imx6ull14x14evk_nand.imx | Bootloader image |
| zImage | Kernel image |
| okmx6ull-s-nand.dtb | Device tree image |
| logo.bmp | Boot logo. Create a replacement BMP image named `logo.bmp` (see the application notes) and replace this file. |
| rootfs-console.tar.bz2 | Console filesystem without Qt libraries or GUI. To flash a custom filesystem, name it `rootfs_nogpu.tar.bz2` and replace the file. |
| modules.tar.bz2 | Kernel modules (extracted into the filesystem during flashing) |

#### 5.2.3 SD Card Flashing Procedure

Insert the prepared SD card and set DIP switches 3, 5, and 8 to ON and 1, 2, 4, 6, and 7 to OFF. The contents of `target` are written to NAND.

<<<<<<< HEAD
![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250538386_3cc0bf16_c6f2_4438_b483_39600b07921f.jpeg)

Wait for flashing to complete. The serial console displays the following output:

![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250538791_31a47052_641a_4f7d_9bfd_9f96cad079f6.png)
=======
![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250538386_3cc0bf16_c6f2_4438_b483_39600b07921f.jpeg)

Wait for flashing to complete. The serial console displays the following output:

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250538791_31a47052_641a_4f7d_9bfd_9f96cad079f6.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

LED1 on the carrier board also blinks.

Power off the board after flashing. Set DIP switches 4, 5, and 8 to ON and 1, 2, 3, 6, and 7 to OFF, then power on the board to boot from NAND.

### 5.3 USB OTG Flashing

#### 5.3.1 OTG Flashing Tool Overview

**Note:** **The eMMC flashing tool uses the Qt filesystem by default. For the console filesystem, rename `rootfs-console.tar.bz2` under `mfgtools/Profiles/Linux/OS Firmware/files/linux` to `rootfs-qt.tar.bz2`.**

USB OTG flashing uses NXP's `mfgtools` utility to flash U-Boot, kernel, DTB, and root filesystem images. The following table describes relevant files.

Paths are relative to the user materials/Linux/flashing tools/OTG flashing/mfgtools directory.

| Filename | Path | Description |
| --- | --- | --- |
| mx6ull-4gemmc-512mddr-qt5.6.vbs | mfgtools | Flash images for the eMMC SoM |
| mx6ull-256mnand-256mddr-cmd.vbs | mfgtools | Flash images for the 256 MB NAND SoM |
| ucl2.xml | Mfgtools\Profiles\Linux\OS Firmware | Defines flashing operations and steps; consult this file for individual image update commands. |
| Boot images | Mfgtools\Profiles\Linux\OS Firmwarefirmware | Files used to initiate flashing; generally require no modification. |
| Target flash images | Mfgtools\Profiles\Linux\OS Firmware\files\linux | Images written to flash. To flash custom images, replace the corresponding files using identical filenames. |

#### 5.3.2 OTG Flashing Procedure

**Note:** **Do not insert an SD card during USB OTG flashing.**

Flashing tool path: `User's documentation/Linux/tools/OTG/mfgtools.rar`.

`mx6ull-4gemmc-512mddr-qt5.6.vbs`: 4 GB eMMC + 512 MB DDR system.

`mx6ull-256mnand-256mddr-cmd.vbs`: 256 MB NAND + 256 MB DDR system.

This example flashes the 256 MB NAND configuration:

1. Copy the MfgTool archive to the Windows PC and extract it.

   Archive path: `用户资料/Linux/烧录工具/mfgtools.zip`.

2. Connect the 5 V power supply and move the power switch toward the power connector, as shown.

<<<<<<< HEAD
   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250539169_014d8913_fc05_4ce9_b33a_5825508363c8.png)

3. Set DIP switches 1 and 2 to ON. Other positions may be set arbitrarily.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250539525_9089cb30_5956_4842_8b2d_47d9d4569d2c.jpeg)

4. Double-click `mx6ull-256mnand-256mddr-cmd.vbs` to launch the preconfigured flashing script.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250539817_babeb5db_5815_47a6_906b_d1862f501580.png)

5. Connect the USB OTG cable as shown.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250540095_d01468ce_4b7c_42c6_a430_8856c41116b8.png)

   The device is automatically detected as HID:

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250540390_69848ea0_a2cd_4313_8e21_00c7b2ca7e2d.png)

6. Click **start** to begin flashing. If a formatting dialog appears, click **Cancel** or leave it untouched. Wait for flashing to complete.

   ![](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250540659_1a378d22_9ae2_4f4b_8573_2c383d788f9d.png)
=======
   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250539169_014d8913_fc05_4ce9_b33a_5825508363c8.png)

3. Set DIP switches 1 and 2 to ON. Other positions may be set arbitrarily.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250539525_9089cb30_5956_4842_8b2d_47d9d4569d2c.jpeg)

4. Double-click `mx6ull-256mnand-256mddr-cmd.vbs` to launch the preconfigured flashing script.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250539817_babeb5db_5815_47a6_906b_d1862f501580.png)

5. Connect the USB OTG cable as shown.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250540095_d01468ce_4b7c_42c6_a430_8856c41116b8.png)

   The device is automatically detected as HID:

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250540390_69848ea0_a2cd_4313_8e21_00c7b2ca7e2d.png)

6. Click **start** to begin flashing. If a formatting dialog appears, click **Cancel** or leave it untouched. Wait for flashing to complete.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-manual-en/1715250540659_1a378d22_9ae2_4f4b_8573_2c383d788f9d.png)
>>>>>>> 3e749791b0f657b98e607a5b50675c967f4b5499

7. When **Done** appears, click **stop**, then **Exit**. Power off the board. Set DIP switches 4, 5, and 8 to ON and 1, 2, 3, 6, and 7 to OFF. Power on the board to boot from NAND.

### 5.4 Individual Image Updates

#### 5.4.1 eMMC Image Updates

After booting, copy the replacement device tree to a USB drive and connect it to the board. List the USB drive contents in the serial console:

```text
root@fl-imx6ull:~# ls /run/media/sda1/ 
```

Example output:

```text
imx6ul-14x14-evk-c-emmc.dtb
logo.bmp
u-boot.imx
zImage
zImagebak
```

**U-Boot Update**

```text
root@fl-imx6ull:~# echo 0 > /sys/block/mmcblk1boot0/force_ro    //Enable writes
root@fl-imx6ull:~# dd if=/run/media/sda1/u-boot.imx of=/dev/mmcblk1boot0 bs=512 seek=2 
//Write the U-Boot image to the partition
758+0 records in
758+0 records out
388096 bytes (388 kB, 379 KiB) copied, 0.132975 s, 2.9 MB/s
root@fl-imx6ull:~# echo 1 > /sys/block/mmcblk1boot0/force_ro   //Disable writes
root@fl-imx6ull:~# mmc bootpart enable 1 1 /dev/mmcblk1   //Enable boot from partition 1
root@fl-imx6ull:~# sync   //Flush pending writes
root@fl-imx6ull:~# reboot    //Reboot
```

**Device Tree and Kernel Update**

```text
root@fl-imx6ull:~# cp /run/media/sda1/okmx6ull-s-emmc.dtb  /run/media/mmcblk1p1/ okmx6ull-s-emmc.dtb
root@fl-imx6ull:~# cp /run/media/sda1/zImage  /run/media/mmcblk1p1/zImage
root@fl-imx6ull:~# sync
root@fl-imx6ull:~# reboot
```

Reboot and select the corresponding DTB in U-Boot.

#### 5.4.2 NAND Image Updates

Use NXP's `kobs-ng` utility to update U-Boot in NAND flash.

Use `nandwrite`, included in the filesystem, to update the DTB, kernel, and logo. Copy the replacement DTB, logo, and `zImage` files to a directory on the board (for example, `/root`). Erase the old firmware in the corresponding partition, then write the replacement image with `nandwrite`.

After booting, copy the replacement device tree to a USB drive and connect it to the board. Use the following commands as applicable.

**U-Boot Update**

```text
root@fl-imx6ull:~# flash_erase /dev/mtd0 0 0			            //Erase the U-Boot partition
Erasing 256 Kibyte @ 7c0000 -- 100 % complete
root@fl-imx6ull:~# kobs-ng init -x /run/media/mmcblk0p1/u-boot.imx   //Write the U-Boot image
root@fl-imx6ull:~# sync
root@fl-imx6ull:~# reboot
```

**Kernel Update**

```text
root@fl-imx6ull:~# flash_erase /dev/mtd4 0 0
Erasing 128 Kibyte @ 7e0000 -- 100 % complete
root@fl-imx6ull:~# nandwrite -p /dev/mtd4 /run/media/sda1/target/zImage
Writing data to block 0 at offset 0x0
Writing data to block 1 at offset 0x20000
Writing data to block 2 at offset 0x40000
…
```

**Device Tree Update**

256 MB NAND configuration:

```text
root@fl-imx6ull:~# flash_erase /dev/mtd3 0 0
Erasing 128 Kibyte @ 2e0000 -- 100 % complete
root@fl-imx6ull:~# nandwrite -s 0x80000 -p /dev/mtd3 /run/media/sda1/target/okmx6ull-s-nand.dtb
Writing data to block 4 at offset 0x80000
```

1 GB NAND configuration:

```text
root@fl-imx6ull:~# flash_erase /dev/mtd3 0 0
Erasing 128 Kibyte @ 2e0000 -- 100 % complete
root@fl-imx6ull:~# nandwrite -p /dev/mtd3 /run/media/sda1/target/okmx6ull-s-1gnand.dtb
Writing data to block 0 at offset 0x0
```

**Boot Logo Update**

```text
root@fl-imx6ull:~# flash_erase /dev/mtd1 0 0
Erasing 128 Kibyte @ 1e0000 -- 100 % complete
root@fl-imx6ull:~# nandwrite -p /dev/mtd1 /run/media/sda1/target/logo.bmp
Writing data to block 0 at offset 0x0
Writing data to block 1 at offset 0x20000
Writing data to block 2 at offset 0x40000
```
