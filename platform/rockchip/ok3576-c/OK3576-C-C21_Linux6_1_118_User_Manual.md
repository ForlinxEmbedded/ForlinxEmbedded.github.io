# OK3576-C&C21 Linux 6.1.118 User's Manual_V1.0

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2026.05.08 | V1.0 | Initial release |

## Overview

This manual is designed to help users quickly familiarize themselves with the product, understand interface functions, and learn test methods. It mainly covers testing of development board interface functions, image flashing methods, and troubleshooting of common issues. Some commands are annotated during testing to ease understanding, focusing on practicality. For kernel compilation, application compilation, and development environment setup, refer to the *OK3576-C&C21_Linux6.1.118 User's Compilation Manual* provided by Forlinx.
This manual is divided into six parts:
+ Chapter 1 provides an overall overview of the product, briefly introducing interface resources, relevant driver paths in the kernel source code, supported flashing and boot methods, and explanations of key documentation sections;
+ Chapter 2 covers fast startup, which can be performed via serial port login or network login;
+ Chapter 3 covers desktop and Qt interface function tests;
+ Chapter 4 covers functional tests using the command line;
+ Chapter 5 covers multimedia tests, including camera playback and video hardware codec tests;
+ Chapter 6 covers image updates, mainly describing methods for updating the image to storage devices, so users can choose the appropriate flashing method according to their situation.
A description of some symbols and formats used in this manual:
| **Format** | **Meaning** |
| ⁉️ | Note or information that requires special attention; be sure to read carefully |
| 📚 | Relevant notes on the test chapters |
| 🛤️ | Indicates the relevant path |
| Blue on gray | Refers to commands entered at the command line (manual input required) |
| Black font on gray background | Serial port output after entering a command |
| **Bold black on gray background** | Key information in the serial port output |
| // | Interpretation of input instructions or output information |
| Username@Hostname | `root@rk3576-buildroot`: development board serial login account; `forlinx@ok3576`: development board remote login account; `forlinx@Linux`: Linux development environment account. Users can determine the environment for an operation from this information. |
Example: Check the loading status of the AW-CM358 module driver:
+ `root@rk3576-buildroot`: username `root`, hostname `rk3576-buildroot`, indicating that root is used to perform operations on the development board.
+ `//`: Interpretation of the command or printed information; do not enter it.
+ `lsmod`: Blue on gray indicates a command that must be entered manually.
+ **moal 602112 0**: Black font on a gray background is the output after entering the command; bold font indicates key information, here indicating that the module driver is loaded.

## Application Scope

This manual mainly applies to the Linux 6.1.118 operating system on the Forlinx OK3576-C&C21 platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## 1. OK3576 Development Board Description

### 1.1 OK3576 Development Board Description
The RK3576 is a low-power, high-performance processor based on the ARM64 architecture. It integrates 4 Cortex-A53 cores and 4 Cortex-A72 cores, a dedicated NEON coprocessor, and an NPU (Neural Processing Unit), and can be used in computers, mobile phones, personal mobile Internet devices, and digital multimedia equipment.

The SoM and carrier board of the Forlinx OK3576-C development platform are connected via board-to-board connectors. The main interfaces are shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231440836_a6b36198_981a_47d6_a7cd_43a4ae6fafb9.png)

**Front View**

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231441016_370a3cc1_e777_4477_b66b_b4e37a880985.png)

**Back View**

+ **Please Read:**

Hardware parameters are not described in this software manual. Before referring to this manual for software development, please read the *OK3576-C&C21 Hardware Manual* to understand product naming rules and the hardware configuration of the product you are using; this will help you use this product effectively.

### 1.2 Introduction to Linux 6.1.118 System Software Resources
| **Device** | **Driver Source Code Location in Kernel** | **Device Name** |
| --- | --- | --- |
| LCD Backlight Driver | drivers/video/backlight/pwm_bl.c | /sys/class/backlight |
| USB Flash Drive | drivers/usb/storage/ | |
| USB Mouse | drivers/hid/usbhid/ | /dev/input/mice |
| Ethernet | drivers/net/ethernet/stmicro/stmmac | |
| SD/micro TF Card Driver | drivers/mmc/host/dw_mmc-rockchip.c | /dev/block/mmcblk1pX |
| eMMC Driver | drivers/mmc/host/dw_mmc-rockchip.c | /dev/block/mmcblk2pX |
| OV13855 | drivers/media/i2c/ov13855.c | /dev/videoX |
| LCD Controller | drivers/gpu/drm/rockchip/rockchip_drm_vop.c | |
| MIPI CSI | drivers/phy/rockchip/phy-rockchip-mipi-rx.c |  |
| MIPI DSI | drivers/phy/rockchip/phy-rockchip-inno-mipi-dphy.c |  |
| LCD Touch Driver | drivers/input/touchscreen/gt9xx/*  drivers/input/touchscreen/edt-ft5x06.c | /dev/input/eventX |
| RTC Driver | drivers/rtc/rtc-rx8010.c  drivers/rtc/rtc-pcf8563.c | /dev/rtc0 |
| Serial Port | drivers/tty/serial/8250/8250_dw.c | /dev/ttySX |
| Key Driver | drivers/input/keyboard/adc-keys.c | /dev/input/eventX |
| LED | drivers/leds/leds-gpio.c |  |
| I2S | sound/soc/rockchip/rockchip_i2s.c |  |
| Audio Driver | sound/soc/codecs/nau8822.c | /dev/snd/ |
| PMIC | drivers/mfd/rk806.c   drivers/regulator/rk860x-regulator.c |  |
| PCIE | drivers/pci/controller/pcie-rockchip.c |  |
| Watchdog | drivers/watchdog/dw_wdt.c | |
| SPI | drivers/spi/spi-rockchip.c |  |
| PWM | drivers/video/backlight/pwm_bl.c |  |


### 1.3 eMMC Memory Partition Table
The table below shows the eMMC partition information of the Linux operating system (one block is 512 bytes in the calculation):

| **Partition Index** | **Name** | **Offset/block** | **Size/block** | **Content** |
| :---: | :---: | :---: | :---: | :---: |
| N/A | security | 0x00000000 | 0x00004000 | MiniLoaderAll.bin |
| 1 | uboot | 0x00004000 | 0x00002000 | uboot.img |
| 2 | env | 0x00006000 | 0x00002000 | env.img |
| 2 | misc | 0x00008000 | 0x00002000 | misc.img |
| 3 | boot | 0x0000a000 | 0x00020000 | boot.img |
| 4 | recovery | 0x0002a000 | 0x00080000 | recovery.img |
| 5 | logo | 0x000aa000 | 0x00010000 | logo.img |
| 6 | userdata | 0x000ba000 | 0x00400000 | userdata.img |
| 7 | rootfs | 0x004ba000 | All remaining | rootfs.img |


You can use the `fdisk -l` command on the development board to view partition sizes:

```text
root@OK3576-C-buildroot:~# fdisk -l
Found valid GPT with protective MBR; using GPT

Disk /dev/mmcblk0: 120832000 sectors, 1656M
Logical sector size: 512
Disk identifier (GUID): d2350000-0000-4d78-8000-724e00000df3
Partition table holds up to 128 entries
First usable sector is 34, last usable sector is 120831966

Number  Start (sector)    End (sector)  Size Name
     1           16384           24575 4096K uboot
     2           24576           32767 4096K env
     3           32768           40959 4096K misc
     4           40960          172031 64.0M boot
     5          172032          696319  256M recovery
     6          696320          761855 32.0M logo
     7          761856         4956159 2048M userdata
     8         4956160       120831966 55.2G rootfs
Disk /dev/mmcblk0boot0: 4 MB, 4194304 bytes, 8192 sectors
```


## 2. Fast Startup

### 2.1 Preparations Before Startup
The OK3576 development board supports serial port login. Hardware preparations before startup:

+ 12 V–3 A DC power cable
+ Debug serial cable (for serial login)

The debug serial port on the development board is a Type-C USB receptacle. Users can connect the board to a PC with a USB-to-Type-C cable to view board status.

+ Display screen; connect a display according to the board interface (not required if no display is needed)

### 2.2 Installing the Debug Serial Driver
The debug serial port of the OK3576-C&C21 platform uses a Type-C interface with an onboard USB-to-UART chip, so customers do not need to purchase a separate USB-to-serial adapter. It is simple and convenient to use.

To install the driver, use the driver package `CP210x_VCP_Windows_XP_Vista.zip` provided under `User Materials \ 3-Tools \`.

After extraction, run `CP210xVCPInstaller_x64.exe` directly. To ensure the latest driver is installed, click driver uninstall first and then driver install.

### 2.3 Serial Port Login
#### 2.3.1 Serial Connection Settings
📚 **Note:**

+ **Serial port login user: The serial terminal automatically logs in as root**
+ **Serial settings: baud rate 115200, 8 data bits, 1 stop bit, no parity, no flow control**
+ **Hardware requirement: a Type-C cable connecting the PC and the development board**
+ **Software requirement: install terminal software on the Windows PC. There are many terminal programs; use any serial terminal software you are familiar with**

The following uses PuTTY as an example to introduce serial login:

Step 1: First confirm the COM port number connected to the PC, which can be checked in Device Manager. Use the port number actually recognized by your PC.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231442664_e0a65478_4f43_40bf_aacf_f3fdb90359d7.png)

Step 2: Open PuTTY and configure it; set the Serial line to the COM port in use on your PC and the baud rate to 115200.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231442750_176c07b6_e37c_4f86_bd73_608ffb2b39bd.png)

Step 3: After the above settings, you can enter the COM port used by the PC in Saved Sessions. The figure below takes COM24 as an example; save the settings so that next time you can directly click the saved port to open the serial terminal.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231442836_89613454_318d_45a9_b8fa_ad77432fc169.png)

#### 2.3.2 Serial Login
After configuring the terminal software on the PC, connect the PC and development board with the serial cable, then power on the board. You can view boot messages in the terminal software.

The boot information shown below indicates a successful boot; press Enter to create a command line:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231442940_a05fc69a_3e00_44f5_b240_66047fbd8414.png)

### 2.4 Network Login
#### 2.4.1 Network Connection Test
📚 **Note:**

+ **The NIC is configured with a static IP at the factory: 192.168.0.232. To change the static IP, refer to the "Ethernet Configuration" test chapter**
+ **The PC and the development board must be on the same subnet during the test**

Before network login, ensure the direct network connection between the PC and the development board is working. Use the `ping` command to test the connection. The procedure is as follows:

1. Connect `eth0` of the development board to the PC with an Ethernet cable and power on the board. After the kernel starts, the blue heartbeat LED on the SoM blinks and the NIC LED connected to the PC blinks rapidly once the interface is up. You can then test the network connection.

2. **Disable the PC firewall (this is a standard Windows operation and is not described here)** and open the Run command on the PC.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231443028_ad2abeba_3fcc_48b3_b3a8_ebbc82740347.png)

3. Open the administrator command prompt via `cmd` and use `ping` to test the network connection between the PC and the development board.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231443116_8ecdf076_8abc_46b9_bd1c_c4b8eccd5fa7.png)

#### 2.4.2 SSH Server
📚 **Note:**

+ **The NIC is configured with a static IP at the factory: 192.168.0.232. To change the static IP, refer to the "Ethernet Configuration" test chapter**
+ **Log in as root with no password**

1. Log in to the development board using SSH.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231443202_35b02811_c38e_4258_981d_830de2a76bcb.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231443324_b676e47a_3267_4dca_8540_fe767752b20a.png)

#### 2.4.3 SFTP
The OK3576 development board supports the SFTP service, which is enabled automatically at boot. The following describes how to transfer files using an FTP tool.

+ Path: `User Materials \ 3-Tools \ FileZilla*`. Install FileZilla on Windows and configure it as shown below.
+ **Note**: This function requires an Ethernet cable connected to the development board, with the host IP and the client on the same subnet and in the same LAN. **Username: root, no password.**
+ **Note**: The test below uses the board IP 192.168.0.232; modify it according to your actual setup.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231443407_af70b044_804e_4f45_af58_da5c96862d43.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231443512_29552cfe_25c9_4d4f_bfda_bc0204581b2d.png)

### 2.5 Display Switching
The OK3576 supports multiple display interfaces including HDMI, MIPI, and DP, and can drive three displays simultaneously with either mirrored or independent content. There are two ways to control display switching: dynamic control via the U-Boot menu, or specification in the kernel device tree.

#### 2.5.1 Dynamic Control via the U-Boot Menu
This method allows switching displays without recompiling and reflashing, based on the displays already supported.

Press `Ctrl+C` in the serial terminal during U-Boot autoboot to display the control options:

```bash
Writing to mmc(0)... done
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
3:Change kernel loglevel( level 1 )
---------------------------------------------
```

Enter `2` in the terminal to open the display control submenu:

```bash
---------------------------------------------
vp0==>hdmi vp1==>mipi vp2=>dp0
Select  display
0:Exit
1:vp0 display hdmi
2:vp1 display mipi
3:vp2 display dp0
---------------------------------------------
```

You can select among HDMI, MIPI, and DP displays. Press the corresponding option to toggle it on or off.

| **Terminal Input** | **Display Selection Parameter** | **Meaning** |
| :---: | :---: | :---: |
| 0 | Exit | Return to the previous menu |
| 1 | vp0 display hdmi | Enable HDMI display output |
| 2 | vp1 display mipi | Enable MIPI display output |
| 3 | vp2 display dp0 | Enable DP display output |


After selection, exit following the menu prompts and reboot. Pressing `0` prints a message change:

```bash
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
3:Change kernel loglevel( level 1 )
---------------------------------------------
```

Press `1` to reboot; the display options set in U-Boot take effect after reboot.

After selecting the display, you can also press the board reset button to reboot; the settings take effect after autoboot.

#### 2.5.2 Specifying in the Kernel Device Tree
This method does not require a serial terminal; the system image defaults to the desired configuration, making it suitable for mass production. However, the device tree must be modified manually and the system image regenerated.

⁉️ Note: This method has higher priority than the U-Boot display selection; once the device tree is modified, the U-Boot selection will not take effect.

The device tree path is: `arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi`

Open the device tree `.dtsi` file in the kernel source and find the following node:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231443605_d8c23eb5_c93d_4b34_b420_4b5b48ed8220.png)

This node is `disabled` by default; change it to `okay` to enable it, according to your display requirements.

Example:

Disable the HDMI display.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231443683_99ce2dbc_02ab_4491_95d6_5d98fd811819.png)

After saving, recompile to generate the image.

There are many types of MIPI displays; the existing timing and control words may not meet requirements, so you may need to modify `display-timings` under the `dsi` node yourself. However, the `status` property of all display-related nodes should be left at their default values; the program will control them automatically.

### 2.6 Adjusting the Kernel Log Level
The OK3576 supports dynamic control of the kernel log level via the U-Boot menu during the U-Boot stage.

Press `Ctrl+C` in the serial terminal during U-Boot autoboot to display the control options:

```bash
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
3:Change kernel loglevel( level 1 )
---------------------------------------------
```

The default kernel log level is 1. Press `3` to set the kernel log level to 7.

```bash
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
3:Change kernel loglevel( level 7 )
---------------------------------------------
```

Press `1` to reboot.

### 2.7 System Shutdown
In general, you can simply power off. However, during data storage or active operations, do not power off arbitrarily to avoid irreversible file damage that would require reflashing the firmware. To ensure all data is written, run the `sync` command to synchronize data before powering off.

⁉️ Note: For products designed based on the SoM, if unexpected power loss may cause abnormal system shutdown, consider adding power-loss protection measures in your design.


## 3. OK3576 Platform Interface Function Use and Test

The OK3576 platform has comprehensive Qt support. The desktop is demonstrated below.

### 3.1 Interface Function Overview
After the development board boots, the desktop is displayed as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231445231_1ad5a739_4709_4a41_9ae8_01f3f13ccca5.png)

### 3.2 Hardware Decoding Experience
Click the desktop icon to open the video player.


![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214228266_4c65bcfc_5268_4aa0_9b4e_5d9913205fc3.png)

Application icon

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231445338_d4356815_670b_4762_bbe2_e2e1451651f0.png)

**Note: Test video files are located in `/userdata/media/*.mp4`**
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214228874_3e037ce1_6b1a_4f20_b5b0_15b80728f417.png)

### 3.3 Music Playback Test
“musicplayer” is a simple audio test application that can be used to verify whether the sound card works properly, and also serves as a simple audio player.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214227676_b80f741f_452d_458d_8b73_d80b67053e45.png)

Application icon

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231445500_c9495779_70ff_45c8_8347_e421fbf584aa.png)

Click the button in the lower-left corner and select the test audio file `/userdata/piano2-CoolEdit.mp3`.

### 3.4 4G/5G Test
Note: This test requires an Internet-enabled SIM card. For details, refer to Section 4.4.18 4G EM05 Module Test.
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214229079_150b5f1d_396b_45b4_bf86_03973e783ed9.png)

The "4G/5G" test program is used to test the external 5G module (RM500U) on the OK3576. Before testing, power off the board, install the 5G module, insert the SIM card, then power on the board and open the test application.

The test also supports the 4G module (EM05). With the board powered off, install the 4G module and SIM card, then power on the system and open the test application.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214229267_90283dfc_46f2_4a86_93d8_f0620660106c.png)

Application icon

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231445624_0cb6fe56_b758_462e_a7ca_45156281f128.png)

Click the Start button. The program will automatically start dial-up, obtain an IP address, configure DNS, etc. Wait a few seconds; once the IP address is displayed, exit the application. Refer to the Browser Test chapter for verification: if the Forlinx Embedded official website opens normally, the connection is successful.

### 3.5 Network Configuration Test
The OK3576 provides the "Network" configuration application to select between `dhcp` and `static` modes. In `static` mode, you can configure the IP address, netmask, gateway, and DNS.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214232653_722a1602_c466_446c_9b06_565a0da24c53.png)

Application icon

The interface is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231445704_af0b4786_32fa_4834_873e_3a6d145fd4c2.png)

Select `eth0` or `eth1`, then select DHCP, and click "Setting" at the bottom of the interface to restart the network and obtain an IP address automatically.

Click STATIC to set a static IP. Enter the desired IP in the `ip` field, netmask in `netmask`, gateway in `geteway`, and DNS in `dns`.

After clicking Setting, Enable is checked automatically, indicating that the network interface is up. Unchecking it brings the interface down.

Enter a URL and click the ping button; the ping result is displayed in the box on the left, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231445809_e7b4f61f_f7ca_439b_aa0a_740bad82eb67.png)

Note: Information such as the IP set in STATIC mode is saved to the system configuration files, so the same network settings are used after every reboot. In DHCP mode, an IP address is dynamically assigned on each reboot.

### 3.6 Browser Test
“DemoBrowser” is a simple and practical web browser. Ensure the network is available and DNS works before accessing external websites. By default, the browser opens the Forlinx Embedded official website at startup.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214226648_2771740f_da63_4879_9913_03ba40e64139.png)

Application icon

**Note: An abnormal system time on the development board may cause certificate issues. Do not power off immediately after using the browser; run `sync` at the command line before powering off, otherwise the browser may exit abnormally and fail to run properly, requiring reflashing to recover.**
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214226871_0fc03104_21a8_41cc_91fb_dd11c845aad2.png)

The interface is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231445896_bc7e2841_1168_448d_903e_94b2e266f728.png)

Exit the browser via File -> Quit in the upper navigation bar.

### 3.7 Watchdog Test
“WatchDog” is an application used to test the watchdog function.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214229698_74c9df3e_0602_4147_b1cc_a78adc7a5c61.png)

Application icon

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231446027_f4352a4b_9fe6_4622_a6e5_36e48aec5d3d.png)

Click Start to enable feeding the watchdog periodically; the system will not reboot. When "feed dog" is unchecked, the system reboots after a 5-second countdown, indicating the watchdog works properly.

### 3.8 Key Test
“Keypad” is used to test the onboard keys of the platform:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214231838_9a47e29c_e792_46a9_ad17_e8ee94d589f0.png)

Application icon

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231446113_d67e4b10_45e9_4650_9d8c_29564c662a64.png)

The OK3576 platform maps the four physical keys V+, V-, MENU, and ESC to Volume Up, Volume Down, Menu, and Back respectively. When a key is pressed, the corresponding button in the test application turns blue, indicating normal operation.

### 3.9 RTC Test
The "RTC" application lets you view and set the current system time:


![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214232233_c20b7acc_55c0_45d7_b50a_3149c846ea40.png)

Application icon

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231446196_a5bd00dc_fac5_44ad_90e2_3ac27e1c496a.png)

After selecting Manual, you can set the time manually: select date and time, then click apply. With the RTC backup battery installed, the time is retained across power cycles.

Click Auto for network time synchronization, then click apply to complete synchronization.

### 3.10 Serial Port Test
Click the desktop icon to test the onboard UART interfaces of the OK3576 board.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231446290_306d8764_72cf_4c57_9af2_f0e04d61b695.png)

Application icon

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231446372_07f6fe4d_210b_4db0_a08f_974e02731442.png)

Interface display

The carrier board schematic of the OK3576 platform indicates four routed serial ports: UART0, UART4, UART5, and UART6. UART0 is the debug serial port, UART4 is the Bluetooth serial port, and UART5 and UART6 are RS485 ports.

The test uses UART5 and UART6 for RS485 loopback. Before testing, connect the A and B pins of both RS485 interfaces (A to A, B to B). The carrier board interfaces: UART5 corresponds to PIN12 and PIN11; UART6 corresponds to PIN10 and PIN9.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214230529_fa0dbbaf_c747_4962_8628_29af59f43202.png)

Test method:

Set `ttyS6` in the interface, baud rate `9600`, `8` data bits, `1` stop bit, and click apply. Once the parameters are set successfully, click the first button on the right to connect.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231446463_7873349e_698a_4b25_b08b_1b7963bba8cb.png)

Also log in to the development board via the serial port and enter `echo "forlinx_uart_test.1234567890..." > /dev/ttyS5` in the serial terminal. The test interface receives the data:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231446617_8347cbfb_6a9d_49e9_950b_fcee0a84da61.png)

Run `cat /dev/ttyS5` in the serial terminal, then click the input box under send in the application, type `abcdefg` using the keyboard, and click send. `ttyS5` will receive the message.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231446703_2fbc9636_b636_4005_a106_d71947580f71.png)

### 3.11 Backlight Test
“BackLight” is an application for adjusting LCD backlight:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214231371_bcbdb36a_6185_48fa_befb_cc14ebce017b.png)

Application icon

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231446794_b9015bd3_0227_4075_b395_4ed7f55fb3b9.png)

Application interface

Drag the slider in the interface to set the LCD backlight brightness.

### 3.12 Database Test
Click the desktop icon to test the database with Sqlite.


![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214233115_c6117ccb_4349_43f0_a2b9_4dce83d63b3f.png)

Application icon

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231446881_f17b2e43_97d3_4631_a4c0_e5640c0f2531.png)

### 3.13 System Information Test
Click the desktop icon to display system information.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231447024_7a9d5dc7_3bd7_4e33_a951_ad52c5f04e91.png)

Application icon

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231447150_25235b70_078c_4c8c_831b_e0f86ef34a31.png)


## 4. OK3576 Command Line Tool Application and Test

The OK3576 platform provides a rich set of command-line tools for users.

### 4.1 System Information Query
To view kernel and CPU information, enter the following command:

```bash
root@OK3576-C-buildroot:~# uname -a
Linux OK3576-C-buildroot 6.1.118 #1 SMP Fri Feb  6 02:29:31 UTC 2026 aarch64 GNU/Linux
```

To view environment variable information:

```bash
root@OK3576-C-buildroot:/# env
SHELL=/bin/bash
GST_V4L2_PREFERRED_FOURCC=NV12:YU12:NV16:YUY2
GST_VIDEO_CONVERT_PREFERRED_FORMAT=NV12:NV16:I420:YUY2
CHROMIUM_FLAGS=--enable-wayland-ime
GST_V4L2_USE_LIBV4L2=1
WESTON_DRM_MIN_BUFFERS=2
WL_OUTPUT_VERSION=3
GST_INSPECT_NO_COLORS=1
EDITOR=/bin/vi
MALI_SCHED_RT_THREAD_PRIORITY=95
WESTON_DRM_KEEP_RATIO=1
GST_DEBUG_NO_COLOR=1
PWD=/root
LOGNAME=root
WESTON_VNC_MIN_BUFFERS=4
HOME=/root
LANG=en_US.UTF-8
ADB_TCP_PORT=5555
LS_COLORS=rs=0:di=01;34:ln=01;36:mh=00:pi=40;33:so=01;35:do=01;35:bd=40;33;01:cd=40;33;01:or=40;31;01:mi=00:su=37;41:sg=30;43:ca=00:tw=30;42:ow=34;42:st=37;44:ex=01;32:*.tar=01;31:*.tgz=01;31:*.arc=01;31:*.arj=01;31:*.taz=01;31:*.lha=01;31:*.lz4=01;31:*.lzh=01;31:*.lzma=01;31:*.tlz=01;31:*.txz=01;31:*.tzo=01;31:*.t7z=01;31:*.zip=01;31:*.z=01;31:*.dz=01;31:*.gz=01;31:*.lrz=01;31:*.lz=01;31:*.lzo=01;31:*.xz=01;31:*.zst=01;31:*.tzst=01;31:*.bz2=01;31:*.bz=01;31:*.tbz=01;31:*.tbz2=01;31:*.tz=01;31:*.deb=01;31:*.rpm=01;31:*.jar=01;31:*.war=01;31:*.ear=01;31:*.sar=01;31:*.rar=01;31:*.alz=01;31:*.ace=01;31:*.zoo=01;31:*.cpio=01;31:*.7z=01;31:*.rz=01;31:*.cab=01;31:*.wim=01;31:*.swm=01;31:*.dwm=01;31:*.esd=01;31:*.avif=01;35:*.jpg=01;35:*.jpeg=01;35:*.mjpg=01;35:*.mjpeg=01;35:*.gif=01;35:*.bmp=01;35:*.pbm=01;35:*.pgm=01;35:*.ppm=01;35:*.tga=01;35:*.xbm=01;35:*.xpm=01;35:*.tif=01;35:*.tiff=01;35:*.png=01;35:*.svg=01;35:*.svgz=01;35:*.mng=01;35:*.pcx=01;35:*.mov=01;35:*.mpg=01;35:*.mpeg=01;35:*.m2v=01;35:*.mkv=01;35:*.webm=01;35:*.webp=01;35:*.ogm=01;35:*.mp4=01;35:*.m4v=01;35:*.mp4v=01;35:*.vob=01;35:*.qt=01;35:*.nuv=01;35:*.wmv=01;35:*.asf=01;35:*.rm=01;35:*.rmvb=01;35:*.flc=01;35:*.avi=01;35:*.fli=01;35:*.flv=01;35:*.gl=01;35:*.dl=01;35:*.xcf=01;35:*.xwd=01;35:*.yuv=01;35:*.cgm=01;35:*.emf=01;35:*.ogv=01;35:*.ogx=01;35:*.aac=00;36:*.au=00;36:*.flac=00;36:*.m4a=00;36:*.mid=00;36:*.midi=00;36:*.mka=00;36:*.mp3=00;36:*.mpc=00;36:*.ogg=00;36:*.ra=00;36:*.wav=00;36:*.oga=00;36:*.opus=00;36:*.spx=00;36:*.xspf=00;36:*~=00;90:*#=00;90:*.bak=00;90:*.old=00;90:*.orig=00;90:*.part=00;90:*.rej=00;90:*.swp=00;90:*.tmp=00;90:*.dpkg-dist=00;90:*.dpkg-old=00;90:*.ucf-dist=00;90:*.ucf-new=00;90:*.ucf-old=00;90:*.rpmnew=00;90:*.rpmorig=00;90:*.rpmsave=00;90:
WESTON_FREEZE_DISPLAY=/tmp/.freeze_weston
WAYLANDSINK_FORCE_DMABUF=1
GST_V4L2SRC_DEFAULT_DEVICE=/dev/video-camera0
QT_QPA_PLATFORM=wayland
USB_FW_VERSION=0x0310
TERM=xterm-color
USER=root
AUTOAUDIOSINK_PREFERRED=pulsesink
ADBD_SHELL=/bin/bash
GST_V4L2SRC_RK_DEVICES=_mainpath:_selfpath:_bypass:_scale
WESTON_DRM_MIRROR=1
SHLVL=1
USB_FUNCS=adb
WESTON_DISABLE_ATOMIC=1
USB_MANUFACTURER=Rockchip
USB_PRODUCT=rk3xxx
XDG_RUNTIME_DIR=/var/run
USB_VENDOR_ID=0x2207
PLAYBIN2_PREFERRED_AUDIOSINK=pulsesink
PATH=/usr/bin:/usr/sbin
GST_V4L2SRC_MAX_RESOLUTION=3840x2160
GST_VIDEO_DECODER_QOS=0
_=/usr/bin/env

```

### 4.2 CPU Frequency Scaling Test
The RK3576 uses a big.LITTLE architecture with 4 Cortex-A53 (little) cores and 4 Cortex-A72 (big) cores. Core numbering and frequency scaling rules are as follows:

| **Core Type** | **Core IDs** | **Frequency Scaling Policy** |
| --- | --- | --- |
| Cortex-A53 (little) | cpu0 ~ cpu3 | Share one frequency domain; changing any core's frequency changes the other three synchronously. |
| Cortex-A72 (big) | cpu4 ~ cpu7 | Share one frequency domain; changing any core's frequency changes the other three synchronously. |


**Note: The operating frequency of the A53 little cores must not be lower than that of the A72 big cores. Please observe this constraint when configuring.**

Take CPU4 frequency as an example:

All cpufreq governors supported in the current kernel:

```bash
root@OK3576-C-buildroot:~# cat /sys/devices/system/cpu/cpu4/cpufreq/scaling_available_governors
interactive conservative ondemand userspace powersave performance schedutil
```

| **Governor** | **Description** |
| --- | --- |
| interactive | Designed for mobile devices such as Android. |
| ondemand | Dynamically adjusts frequency based on current CPU usage. |
| conservative | Similar to ondemand, but frequency changes more smoothly, ramping up or down gradually instead of jumping directly to the maximum. |
| userspace | Hands frequency control to user-space programs. |
| powersave | Fixes the CPU frequency at the minimum. |
| performance | Fixes the CPU frequency at the maximum. |
| schedutil | Closely coupled with the Linux scheduler (CFS, etc.), using scheduler-provided CPU utilization (util_avg) to adjust frequency dynamically. |


Among them, `userspace` is the user mode, which allows other user programs to adjust CPU frequency.

Check the frequency levels currently supported by the CPU:

```bash
root@OK3576-C-buildroot:~# cat /sys/devices/system/cpu/cpu4/cpufreq/scaling_available_frequencies
408000 600000 816000 1008000 1200000 1416000 1608000 1800000 2016000 2112000
```

Set to userspace mode and change the frequency to 1416000:

Check the current frequency before modification:

```bash
root@OK3576-C-buildroot:~# cat /sys/devices/system/cpu/cpu4/cpufreq/cpuinfo_cur_freq
2112000
```

Modify the frequency:

```bash
root@OK3576-C-buildroot:~# echo userspace > /sys/devices/system/cpu/cpu4/cpufreq/scaling_governor
root@OK3576-C-buildroot:~# echo 1416000 > /sys/devices/system/cpu/cpu4/cpufreq/scaling_setspeed
```

Check the current frequency after modification:

```bash
root@OK3576-C-buildroot:~# cat /sys/devices/system/cpu/cpu4/cpufreq/cpuinfo_cur_freq
1416000
```

### 4.3 Temperature Test
Check the temperature value:

```bash
root@OK3576-C-buildroot:/# cat /sys/class/thermal/thermal_zone0/temp
45307
```

The temperature value is 45.3 °C.

### 4.4 DDR Test
```bash
root@OK3576-C-buildroot:/# memory_bandwidth.sh
```

The following takes OK3576-C as an example; the printed information is as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231448880_b0e78c82_3eb1_44c9_ad09_ae43ede984b3.png)

The write bandwidth of OK3576-C is about 1859 MB/s and the read bandwidth is about 3747 MB/s.

### 4.5 Key Test
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231448972_6447d8f3_bd0a_4a26_860c_e49d872e1eb1.png)

Use the `fltest_keytest` command-line tool to test keys. Currently `fltest_keytest` supports the four carrier board keys VOL+, VOL-, MENU, and ESC, with key codes 115, 114, 139, and 158 respectively.

Run the following command:

```bash
root@OK3576-C-buildroot:/# fltest_keytest
```

Press and release the keys in turn; the terminal outputs the following:

```bash
key115 Presse                                                         // VOL+ pressed
key115 Released                                                       // VOL+ released
key114 Presse                                                         // VOL- pressed
key114 Released                                                       // VOL- released
key139 Presse                                                         // MENU pressed
key139 Released                                                       // MENU released
key158 Presse                                                          // ESC pressed
key158 Released                                                        // ESC released
```

### 4.6 UART 485 Test
The carrier board schematic of the OK3576 platform indicates four routed serial ports: UART0, UART4, UART5, and UART6. UART0 is the debug serial port, UART4 is the Bluetooth serial port, and UART5 and UART6 are RS485 ports.

| **UART** | **Device Node** | **Description** |
| :---: | :---: | :---: |
| UART0 | | Debug serial port; cannot be used directly for this test |
| UART4 | /dev/ttyS4 | Used for Bluetooth; not routed separately; cannot be used directly for this test |
| UART5 | /dev/ttyS5 | RS485 |
| UART6 | /dev/ttyS6 | RS485 |


The test uses UART5 and UART6 for RS485 loopback. Before testing, connect the A and B pins of both RS485 interfaces (A to A, B to B). The carrier board interfaces: UART5 corresponds to PIN12 and PIN11; UART6 corresponds to PIN10 and PIN9.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214233983_62fe5bd5_29ce_453f_966d_ada949156ff8.png)

Log in to the development board using two terminals: one via the UART0 debug port and the other via SSH.

1. Start the receiver listener in the serial terminal:

```bash
root@OK3576-C-buildroot:~# cat /dev/ttyS5
```

2. Send data from the SSH terminal:

```bash
root@OK3576-C-buildroot:~# echo "hello RS485" > /dev/ttyS6
```

3. Observe the serial terminal:

```bash
root@OK3576-C-buildroot:~# cat /dev/ttyS5
hello RS485                   //Data received by the serial terminal
```

4. Reverse test: start the receiver in the SSH terminal:

```bash
root@OK3576-C-buildroot:~# cat /dev/ttyS6
```

5. Send from the serial terminal:

```bash
root@OK3576-C-buildroot:~# echo "hello RS485" > /dev/ttyS5
```

6. Observe the SSH terminal:

```bash
root@OK3576-C-buildroot:~# cat /dev/ttyS6
hello RS485   //Data received by the SSH terminal
```

### 4.7 Watchdog Test
The watchdog is commonly used in embedded systems. On OK3576, the watchdog device node is `/dev/watchdog`. Two test programs are provided; choose one according to your situation.

+ Start the watchdog, set the reset time to 10 s, and feed the watchdog periodically:

Use `fltest_watchdog`. This command opens the watchdog and feeds it, so the system will not reboot.

```bash
root@OK3576-C-buildroot:/# fltest_watchdog
Watchdog Ticking Away!
```

When you end the test program with `Ctrl+C`, feeding stops while the watchdog remains enabled, and the system resets after 10 s.

If you do not want a reset, enter the command to close the watchdog within 10 s after ending the program:

```bash
root@OK3576-C-buildroot:/# fltest_watchdog -d                                          //Disable the watchdog
```

+ Start the watchdog with a 10 s reset time and do not feed it:

Run `fltest_watchdogrestart`. This command opens the watchdog without feeding it, and the system reboots after 10 s.

```bash
root@OK3576-C-buildroot:/# fltest_watchdogrestart
```

**Note on the timeout mechanism: The timeout set from user space is not passed directly to the hardware. The Watchdog driver maintains an internal table of 16 preset timeout values and selects the closest value as the actual timeout according to the following rules.**

| **Requested Timeout** | **Final Watchdog Timeout** |
| :---: | :---: |
| timeout_request > 89 | timeout_set = timeout_request |
| 44 < timeout_request <= 89 | timeout_set = 89 |
| 22 < timeout_request <= 44 | timeout_set = 44 |
| 11 < timeout_request <= 22 | timeout_set = 22 |
| 5 < timeout_request <= 11 | timeout_set = 11 |
| 2< timeout_request <= 5 | timeout_set = 5 |
| timeout_request = 2 | timeout_set = 2 |
| timeout_request = 1 | timeout_set = 1 |


Therefore, when the application requests a timeout of 10 s, the actual final watchdog reset time is 11 s.

### 4.8 WIFI Test
+ **Note:**
+ **Network environments differ, so please configure according to your actual situation when performing this experiment.**

The OK3576 platform supports the AW-CM358 Wi-Fi/Bluetooth combo module.

Note: Only one mode (STA or AP) is supported at a time; STA and AP cannot run simultaneously.
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214229079_150b5f1d_396b_45b4_bf86_03973e783ed9.png)

#### 4.8.1 STA Mode
Configure as follows before using Wi-Fi:

Step 1:

Assume the Wi-Fi hotspot SSID is `ChinaNet-Jvgv` and the password is `asdasd123`.

Enter the following command in the development board terminal:

```bash
root@OK3576-C-buildroot:/# fltest_wifi.sh -i mlan0 -s "ChinaNet-Jvgv" -p asdasd123
```

In the command above,

| **Parameter** | **Meaning** |
| :---: | :---: |
| -i | Specifies the Wi-Fi device name; this parameter differs between Wi-Fi modules |
| -s | The actual SSID of the Wi-Fi hotspot to connect to |
| -p | The password of the Wi-Fi hotspot; if the hotspot has no password, write `NONE` after `-p` |


Step 2:

Check whether the external network can be pinged by entering the following command in the terminal:

```bash
root@OK3576-C-buildroot:~# ping www.forlinx.com
PING s-526319.gotocdn.com (211.149.226.120) 56(84) bytes of data.
64 bytes from 211.149.226.120: icmp_seq=1 ttl=53 time=32.7 ms
64 bytes from 211.149.226.120: icmp_seq=2 ttl=53 time=31.7 ms
64 bytes from 211.149.226.120: icmp_seq=3 ttl=53 time=31.6 ms
64 bytes from 211.149.226.120: icmp_seq=4 ttl=53 time=31.3 ms
64 bytes from 211.149.226.120: icmp_seq=5 ttl=53 time=31.3 ms
```

Press `Ctrl+C` to stop. If the ping succeeds, the network is working properly.

#### 4.8.2 AP Mode
Before using the hotspot function, connect and configure the Ethernet interface to ensure the network is available.

```bash
root@OK3576-C-buildroot:~# fltest_hostapd.sh
uap0: interface state ENABLED->DISABLED
uap0: AP-DISABLED
uap0: CTRL-EVENT-TERMINATING
nl80211: deinit ifname=uap0 disabled_11b_rates=0
HT (IEEE 802.11n) with WPA/WPA2 requires CCMP/GCMP to be enabled, disabling HT capabilities
root@OK3576-C-buildroot:~# uap0: interface state UNINITIALIZED->ENABLED
uap0: AP-ENABLED
uap0: IEEE 802.11 driver had channel switch: freq=2452, ht=0, vht_ch=0x0, he_ch=0x0, offset=0, width=0 (20 MHz (no HT)), cf1=2452, cf2=0
uap0: CTRL-EVENT-CHANNEL-SWITCH freq=2452 ht_enabled=0 ch_offset=0 ch_width=20 MHz (no HT) cf1=2452 cf2=0 dfs=0
```

Wi-Fi hotspot SSID: `OK3576_WIFI_2.4G_AP`

Wi-Fi hotspot password: `12345678`

A mobile phone can now connect to this hotspot to access the Internet.

### 4.9 Bluetooth Test
The AW-CM358 module on the OK3576 carrier board integrates Bluetooth. This section demonstrates data transfer between a mobile phone and the development board over Bluetooth 5.0. Note: Before testing Bluetooth, load the Wi-Fi module and firmware by following the previous "Wi-Fi Test" section.

1. Bluetooth configuration

```bash
root@OK3576-C-buildroot:~# bluetoothctl
hci0 new_settings: powered bondable ssp br/edr le secure-conn
Agent registered
[CHG] Controller 28:D0:43:15:2A:9E Pairable: yes
[bluetooth]# power on
Changing power on succeeded
[bluetooth]# pairable on
Changing pairable on succeeded
[bluetooth]# discoverable on
hci0 new_settings: powered connectable bondable ssp br/edr le secure-conn
hci0 new_settings: powered connectable discoverable bondable ssp br/edr le secure-conn
Changing discoverable on succeeded
[CHG] Controller 28:D0:43:15:2A:9E Discoverable: yes
[bluetooth]# agent on
Agent is already registered
[bluetooth]# default-agent
Default agent request successful
```

2. Passive pairing on the development board

Turn on Bluetooth search on your phone; a device named `OK3576-buildroot` appears. Select it to pair.

The following information is printed on the development board; enter `yes`.

```bash
[bluetooth]# default-agent
Default agent request successful
hci0 C8:BC:9C:7D:CA:3C type BR/EDR connected eir_len 5
[NEW] Device C8:BC:9C:7D:CA:3C C8-BC-9C-7D-CA-3C
hci0 C8:BC:9C:7D:CA:3C type BR/EDR connected eir_len 5
hci0 C8:BC:9C:7D:CA:3C type BR/EDR connected eir_len 5
hci0 C8:BC:9C:7D:CA:3C type BR/EDR connected eir_len 14
[CHG] Device C8:BC:9C:7D:CA:3C Name: Pura 70
[CHG] Device C8:BC:9C:7D:CA:3C Alias: Pura 70
hci0 C8:BC:9C:7D:CA:3C type BR/EDR connected eir_len 5
hci0 C8:BC:9C:7D:CA:3C type BR/EDR connected eir_len 5
hci0 C8:BC:9C:7D:CA:3C type BR/EDR connected eir_len 5
Request confirmation
[agent] Confirm passkey 018975 (yes/no): yes
hci0 new_link_key C8:BC:9C:7D:CA:3C type 0x05 pin_len 0 store_hint 1
hci0 device_flags_changed: C8:BC:9C:7D:CA:3C (BR/EDR)
     supp: 0x00000000  curr: 0x00000000
[CHG] Device C8:BC:9C:7D:CA:3C INFO: 0x0007 (7)
[CHG] Device C8:BC:9C:7D:CA:3C Bonded: yes
```

3. Viewing and removing connected devices:

```bash
[C8-BC-9C-7D-CA-3C]# devices
Device C8:BC:9C:7D:CA:3C Pura 70
[C8-BC-9C-7D-CA-3C]# remove C8:BC:9C:7D:CA:3C
[DEL] Player /org/bluez/hci0/dev_C8_BC_9C_7D_CA_3C/player0 [default]
hci0 C8:BC:9C:7D:CA:3C type BR/EDR connected eir_len 5
[DEL] Transport /org/bluez/hci0/dev_C8_BC_9C_7D_CA_3C/fd0
[DEL] Endpoint /org/bluez/hci0/dev_C8_BC_9C_7D_CA_3C/sep1
[DEL] Endpoint /org/bluez/hci0/dev_C8_BC_9C_7D_CA_3C/sep2
[DEL] Endpoint /org/bluez/hci0/dev_C8_BC_9C_7D_CA_3C/sep3
hci0 C8:BC:9C:7D:CA:3C type BR/EDR connected eir_len 5
hci0 C8:BC:9C:7D:CA:3C type BR/EDR connected eir_len 5
hci0 C8:BC:9C:7D:CA:3C type BR/EDR connected eir_len 5
hci0 C8:BC:9C:7D:CA:3C type BR/EDR connected eir_len 5
hci0 C8:BC:9C:7D:CA:3C type BR/EDR disconnected with reason 2
[CHG] Device C8:BC:9C:7D:CA:3C ServicesResolved: no
Device has been removed
[CHG] Device C8:BC:9C:7D:CA:3C INFO: 0x0008 (8)
[CHG] Device C8:BC:9C:7D:CA:3C Connected: no
[DEL] Device C8:BC:9C:7D:CA:3C Pura 70
[bluetooth]#
```

4. Development board receives files

After pairing succeeds, you can send files from the phone to the OK3576-C development board via Bluetooth.

Received files are saved in the `/root/` directory.

```bash
root@OK3576-C-buildroot:~# ls /root/*.jpg
/root/IMG_20251208_205724.jpg
```

5. Development board sends files

You can use the OK3576-C development board to send files to a phone, as follows:

```bash
root@OK3576-C-buildroot:~# fltest_obexctl.sh
[NEW] Client /org/bluez/obex
[obex]# connect C8:BC:9C:7D:CA:3C
Attempting to connect to C8:BC:9C:7D:CA:3C
[NEW] Session /org/bluez/obex/client/session0 [default]
[NEW] ObjectPush /org/bluez/obex/client/session0
Connection successful
[C8:BC:9C:7D:CA:3C]# send /userdata/piano2-CoolEdit.mp3
Attempting to send /userdata/piano2-CoolEdit.mp3 to /org/bluez/obex/client/session0
[NEW] Transfer /org/bluez/obex/client/session0/transfer0
Transfer /org/bluez/obex/client/session0/transfer0
[C8:BC:9Status: queued
[C8:BC:9Name: piano2-CoolEdit.mp3
[C8:BC:9Size: 101760
[C8:BC:9Filename: /userdata/piano2-CoolEdit.mp3
[C8:BC:9Session: /org/bluez/obex/client/session0
[CHG] Transfer /org/bluez/obex/client/session0/transfer0 Status: active
[CHG] Transfer /org/bluez/obex/client/session0/transfer0 Transferred: 8024 (@8KB/s 00:11)
```

⁉️ Note: Some phone manufacturers require received files to have an extension, otherwise the Android system rejects them. Please use files with extensions during testing.

### 4.10 RTC Function Test
+ **Note: Ensure that the coin-cell battery is installed on the board and its voltage is normal.**

The RTC test uses the `date` and `hwclock` tools to set software and hardware time, and checks whether the software clock reads and synchronizes with the RTC clock after the board is powered off and back on.

Set the time:

```bash
root@OK3576-C-buildroot:/# date -s "2025-12-12 17:23:00"       //Set the software time
Mon Dec 12 17:23:00 UTC 2025
root@OK3576-C-buildroot:/# hwclock -wu				        //Synchronize software time to hardware time
root@OK3576-C-buildroot:/# hwclock -r					        //Display the hardware time
Mon Dec 12 17:23:26 2025  0.000000 seconds
```

Then power off and power on the board again. After entering the system, read the system time; you can see that the time has been synchronized.

```bash
root@OK3576-C-buildroot:/# date
Mon Dec 12 17:23:50 UTC 2025
```

### 4.11 USB Mouse Test
Connect a USB mouse to a USB port on the OK3576 platform and enter the following command to view the kernel log:

```bash
root@OK3576-C-buildroot:~# dmesg | tail -10
```

The printed information is as follows:

```bash
[   13.057981] usb 6-1: new low-speed USB device number 2 using ohci-platform
[   13.302023] usb 6-1: New USB device found, idVendor=09da, idProduct=8736, bcdDevice= 1.01
[   13.302049] usb 6-1: New USB device strings: Mfr=1, Product=2, SerialNumber=0
[   13.302056] usb 6-1: Product: USB Mouse
[   13.302061] usb 6-1: Manufacturer: SIGMACHIP
[   13.310089] input: SIGMACHIP USB Mouse as /devices/platform/fd8c0000.usb/usb6/6-1/6-1:1.0/0003:09DA:8736.0001/input/input8
[   13.374320] hid-generic 0003:09DA:8736.0001: input,hidraw0: USB HID v1.10 Mouse [SIGMACHIP USB Mouse] on usb-fd8c0000.usb-1/input0
[   17.123416] platform mtd_vendor_storage: deferred probe pending
```

An arrow cursor appears on the screen and the mouse works normally.

When the USB mouse is unplugged, the serial terminal prints the following:

```bash
[  216.880580] usb 6-1: USB disconnect, device number 2
```

The arrow cursor disappears from the screen and the mouse is successfully removed.

### 4.12 USB 3.0
The OK3576 carrier board uses a USB 3.0 hub to provide 3 USB 3.0 host ports for connecting a USB mouse, USB keyboard, USB flash drive, etc., with hot-plug support. Mounting a USB flash drive is used as an example here; currently the USB flash drive test supports up to 32 GB, and capacities above 32 GB have not been tested.

The terminal prints information about the USB flash drive; because many types of USB drives exist, the displayed information may differ:

Step 1: After the development board boots, connect a USB flash drive to a USB host port on the board.

Enter the following command to view the kernel log:

```bash
root@OK3576-C-buildroot:~# dmesg | tail -10
```

Serial information:

```bash
[  609.687361] usb-storage 5-1:1.0: USB Mass Storage device detected
[  609.689206] scsi host0: usb-storage 5-1:1.0
[  610.724928] scsi 0:0:0:0: Direct-Access      USB      SanDisk 3.2Gen1 1.00 PQ: 0 ANSI: 6
[  610.744343] sd 0:0:0:0: [sda] 60125184 512-byte logical blocks: (30.8 GB/28.7 GiB)
[  610.745767] sd 0:0:0:0: [sda] Write Protect is off
[  610.745780] sd 0:0:0:0: [sda] Mode Sense: 43 00 00 00
[  610.746807] sd 0:0:0:0: [sda] Write cache: disabled, read cache: enabled, doesn't support DPO or FUA
[  610.755088]  sda: sda1
[  610.755622] sd 0:0:0:0: [sda] Attached SCSI removable disk
[  612.189451] FAT-fs (sda1): utf8 is not a recommended IO charset for FAT filesystems, filesystem will be case sensitive!
```

Step 2: Check the mount directory:

```bash
root@OK3576-C-buildroot:~# mount | grep "sda1"
/dev/sda1 on /run/media/sda1 type vfat (rw,relatime,gid=6,fmask=0007,dmask=0007,allow_utime=0020,codepage=936,iocharset=utf8,shortname=mixed,errors=remount-ro)
```

You can see that `/run/media/sda1` is the mount path of the USB storage device.

Step 3: Check the contents of the USB flash drive:

```bash
root@OK3576-C-buildroot:/# ls -l /run/media/sda1
drwxrwx--- 3 root disk      8192 Mar  4  2021  Music
```

Before performing read/write tests, pay attention to the CPU frequency.

Write test:

```bash
root@OK3576-C-buildroot:/# dd if=/dev/zero of=/run/media/sda1/test bs=1M count=500 conv=fsync
500+0 records in
500+0 records out
524288000 bytes (524 MB, 500 MiB) copied, 12.5819 s, 41.7 MB/s
```

4. Read test:

+ **Note:** To ensure accurate data, reboot the development board before testing the read speed.

```bash
root@OK3576-C-buildroot:/# dd if=/run/media/sda1/test of=/dev/null bs=1M
500+0 records in
500+0 records out
524288000 bytes (524 MB, 500 MiB) copied, 3.66646 s, 143 MB/s
```

5. After using the USB flash drive, run `umount` to unmount it before unplugging.

```bash
root@OK3576-C-buildroot:/# umount /run/media/sda1
```

+ **Note: Exit the USB flash drive mount path before plugging/unplugging the drive.**

### 4.13 LCD Backlight Adjustment
The backlight brightness range is 0–255, where 255 is maximum brightness and 0 turns off the backlight. Connect a MIPI display to MIPI DSI0 and power on the board. After entering the system, run the following commands in the terminal to test the backlight:

1. Check the current backlight value:

```bash
root@OK3576-C-buildroot:/# cat /sys/class/backlight/backlight/brightness
200                                           //The current backlight value is 200
```

2. Turn off the backlight:

```bash
root@OK3576-C-buildroot:/# echo 0 > /sys/class/backlight/backlight/brightness
```

3. Turn on the LCD backlight:

```bash
root@OK3576-C-buildroot:/# echo 125 > /sys/class/backlight/backlight/brightness
```

### 4.14 TF Card Test
+ **Note:**
+ **The TF card mount directory is `/run/media/`, with hot-plug support.**

1. Check the mount directory:

```bash
root@OK3576-C-buildroot:~#  mount | grep mmcblk1
/dev/mmcblk1p1 on /run/media/mmcblk1p1 type vfat (rw,relatime,fmask=0022,dmask=0022,codepage=936,iocharset=utf8,shortname=mixed,errors=remount-ro)
```

2. Write test:

```bash
root@OK3576-C-buildroot:/# dd if=/dev/zero of=/run/media/mmcblk1p1/test bs=1M count=100 conv=fsync
100+0 records in
100+0 records out
104857600 bytes (105 MB, 100 MiB) copied, 4.4581 s, 23.5 MB/s
```

3. Read test:

+ **Note:** To ensure accurate data, reboot the development board before testing the read speed.

```bash
root@OK3576-C-buildroot:/# dd if=/run/media/mmcblk1p1/test of=/dev/null bs=1M
100+0 records in
100+0 records out
104857600 bytes (105 MB, 100 MiB) copied, 1.17886 s, 88.9 MB/s
```

4. After using the TF card, run `umount` to unmount it before ejecting.

```bash
root@OK3576-C-buildroot:/# umount /run/media/mmcblk1p1
```

+ **Note: Exit the TF card mount path before plugging/unplugging the TF card.**

### 4.15 eMMC Test
The eMMC on the OK3576 platform runs at 200 MHz in HS400 mode by default. The following briefly tests eMMC read/write speed using an ext4 file system as an example.

First, you can check the current storage information of the development board:

```bash
root@OK3576-C-buildroot:~# memInfo.sh
-------------------------------------------------------------
Memory Information
-------------------------------------------------------------

               total        used        free      shared  buff/cache   available
Mem:         3993252      159044     3612368        7348      221840     3783176
Swap:              0           0           0

Filesystem      Size  Used Avail Use% Mounted on
/dev/root        27G  1.3G   24G   6% /
devtmpfs        1.9G     0  1.9G   0% /dev
tmpfs           2.0G     0  2.0G   0% /dev/shm
tmpfs           780M  1.8M  778M   1% /run
tmpfs           2.0G  4.0K  2.0G   1% /tmp
/dev/mmcblk0p7  2.0G  170M  1.8G   9% /userdata
```

Write test:

```bash
root@OK3576-C-buildroot:/# dd if=/dev/zero of=/test bs=1M count=500 conv=fsync
500+0 records in
500+0 records out
524288000 bytes (524 MB, 500 MiB) copied, 2.81396 s, 186 MB/s
```

Read test:

+ **Note:** To ensure accurate data, reboot the development board before testing the read speed.

```bash
root@OK3576-C-buildroot:/# dd if=/test of=/dev/null bs=1M
500+0 records in
500+0 records out
524288000 bytes (524 MB, 500 MiB) copied, 1.99774 s, 262 MB/s
```

### 4.16 Ethernet Configuration
OK3576-C&C21 has two onboard Gigabit Ethernet controllers. When Ethernet cables are connected, `eth0` is configured with a static IP by default and `eth1` uses dynamic IP allocation by default.

#### 4.16.1 Setting a Static IP
⁉️ Note: This method sets a fixed network IP. When using it, the NIC obtaining the corresponding IP is normal. If ping fails, note the issue of multiple NICs in the same subnet under Linux; configure routes according to your scenario, or simply use different subnets by default.

Note: The OK3576 board has two onboard Gigabit Ethernet controllers, `eth0` and `eth1`; the default IP of `eth0` is 192.168.0.232.

```bash
root@OK3576-C-buildroot:/# vi /etc/systemd/network/10-eth0.network
[Match]
Name=eth0
KernelCommandLine=!root=/dev/nfs
[Network]
Address=192.168.0.232/24
Gateway=192.168.0.1
DNS=114.114.114.114
```

`Name` specifies the NIC for which to set a fixed IP.

`Address` specifies the fixed IP address.

`Gateway` specifies the gateway.

`DNS` specifies the domain name server.

After configuring, restart the network service:

```bash
root@OK3576-C-buildroot:/# systemctl restart systemd-networkd
```

#### 4.16.2 Obtaining an IP Automatically
Note: This method sets `eth1` to obtain an IP automatically. To use `eth0`, set the `Name` field to `eth0`.

```bash
root@OK3576-C-buildroot:~# vi /etc/systemd/network/10-eth1.network   	  //Create the configuration file yourself
[Match]
Name=eth1
KernelCommandLine=!root=/dev/nfs
[Network]
DHCP=yes
```

After configuring, restart the network service:

```bash
root@OK3576-C-buildroot:~# systemctl restart systemd-networkd
```

### 4.17 Audio Playback and Recording Test
The OK3576 provides a NAU88C22YG codec with a standard 3.5 mm audio jack, a white XH2.0-2P connector P25, and a white PH2.0-4P connector P48; it can drive an 8 Ω speaker with a maximum output power of 1 W. Before the playback test, insert prepared headphones into the headphone jack or connect a speaker to the corresponding connector on the carrier board, then run the following command:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231449111_25559c30_8118_4ba2_afd1_d210a19a8952.png)

+ Note: Before the recording test, insert a prepared microphone into the 3.5 mm headphone jack.

```bash
//Audio playback test via headphones or speaker
root@OK3576-C-buildroot:/# gst-play-1.0 /userdata/piano2-CoolEdit.mp3
Press 'k' to see a list of keyboard shortcuts.
Now playing /userdata/piano2-CoolEdit.mp3
Redistribute latency...
Redistribute latency...
0:00:06.3 / 0:00:06.3
Reached end of play list.

// HDMI audio playback test
root@OK3576-C-buildroot:~# gst-play-1.0 /userdata/piano2-CoolEdit.mp3 --audiosink="alsasink device=hw:2,0"
Press 'k' to see a list of keyboard shortcuts.
Now playing /userdata/piano2-CoolEdit.mp3
Redistribute latency...
Redistribute latency...
0:00:06.3 / 0:00:06.3
Reached end of play list.

//Recording test; press ctrl + c to stop recording.
root@OK3576-C-buildroot:/# arecord -D hw:0,0 -d 5 -f cd -t wav mic.wav
Recording WAVE 'mic.wav' : Signed 16 bit Little Endian, Rate 44100 Hz, Stereo
Aborted by signal Interrupt...
root@OK3576-C-buildroot:/# ls      //The generated recording file mic.wav can be seen in the current directory
mic.wav
root@OK3576-C-buildroot:/# aplay -D plughw:0,0 mic.wav //Play the recorded sound through Speaker/Headphone
```

Without headphones, sound is played through the Speaker interface; connect a speaker to hear it. When headphones are plugged into the Headphone interface, sound is played through the headphones.

### 4.18 4G EM05 Module Test
The OK3576 supports 4G modules. Connect the 4G module and insert the SIM card before booting the development board, then power on the board.

+ **Note: Pay attention to the SIM card insertion direction (silkscreen marked on the carrier board), connect the antenna, and use a standard SIM card for testing.**

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231449671_f38010ef_84cf_4174_acd6_ef045d1965ef.png)![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231449805_6910f9e8_cec1_43b0_be48_e4d2b2586936.png)![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231449901_e6d91e4a_ac57_4c57_9bcf_2cc2c5eae35c.png)

1. After connecting the module and powering on the board and module, check the USB status with the `lsusb` command:

```bash
root@OK3576-C-buildroot:/# lsusb
Bus 002 Device 002: ID 04b4:6500
Bus 001 Device 001: ID 1d6b:0002
Bus 001 Device 004: ID 0000:3825
Bus 001 Device 003: ID 09da:2268
Bus 001 Device 002: ID 04b4:6502
Bus 002 Device 003: ID 0781:5591
Bus 002 Device 001: ID 1d6b:0003
Bus 001 Device 005: ID 2c7c:0125                            //VID and PID of the EM05 module
```

Check the device node status under `/dev`:

```bash
root@OK3576-C-buildroot:/# ls /dev/ttyUSB*
/dev/ttyUSB0  /dev/ttyUSB1  /dev/ttyUSB2  /dev/ttyUSB3
```

2. After the device is recognized, perform the dial-up Internet test.

```bash
root@OK3576-C-buildroot:~# quectelCM &
[1] 1256
root@OK3576-C-buildroot:~# [07-28_14:20:41:729] Quectel_QConnectManager_Linux_V1.6.0.24
[07-28_14:20:41:730] Find /sys/bus/usb/devices/1-1.4 idVendor=0x2c7c idProduct=0x125, bus=0x001, dev=0x003
[07-28_14:20:41:730] Auto find qmichannel = /dev/cdc-wdm0
[07-28_14:20:41:730] Auto find usbnet_adapter = wwan0
[07-28_14:20:41:730] netcard driver = qmi_wwan, driver version = 6.1.118
[07-28_14:20:41:730] Modem works in QMI mode
[07-28_14:20:41:735] cdc_wdm_fd = 7
[07-28_14:20:42:736] QmiWwanInit message timeout
[07-28_14:20:44:736] QmiWwanInit message timeout
[07-28_14:20:46:737] QmiWwanInit message timeout
[07-28_14:20:48:581] Get clientWDS = 5
[07-28_14:20:48:613] Get clientDMS = 1
[07-28_14:20:48:645] Get clientNAS = 2
[07-28_14:20:48:677] Get clientUIM = 1
[07-28_14:20:48:710] Get clientWDA = 1
[07-28_14:20:48:741] requestBaseBandVersion EM05CNFDR08A03M1G_ND
[07-28_14:20:48:870] requestGetSIMStatus SIMStatus: SIM_READY
[07-28_14:20:48:901] requestGetProfile[1] ctnet///0
[07-28_14:20:48:933] requestRegistrationState2 MCC: 460, MNC: 11, PS: Attached, DataCap: LTE
[07-28_14:20:48:965] requestQueryDataCall IPv4ConnectionStatus: DISCONNECTED
[07-28_14:20:48:965] ifconfig wwan0 0.0.0.0
[07-28_14:20:48:972] ifconfig wwan0 down
[07-28_14:20:49:029] requestSetupDataCall WdsConnectionIPv4Handle: 0x872ba940
[07-28_14:20:49:157] ifconfig wwan0 up
[07-28_14:20:49:169] busybox udhcpc -f -n -q -t 5 -i wwan0
udhcpc: started, v1.36.1
udhcpc: broadcasting discover
udhcpc: broadcasting discover
udhcpc: broadcasting discover
udhcpc: broadcasting discover
udhcpc: broadcasting discover
udhcpc: no lease, failing
[07-28_14:21:04:223] File:ql_raw_ip_mode_check Line:136 udhcpc fail to get ip address, try next:
[07-28_14:21:04:223] ifconfig wwan0 down
[07-28_14:21:04:229] echo Y > /sys/class/net/wwan0/qmi/raw_ip
[07-28_14:21:04:230] ifconfig wwan0 up
[07-28_14:21:04:237] busybox udhcpc -f -n -q -t 5 -i wwan0
udhcpc: started, v1.36.1
udhcpc: broadcasting discover
udhcpc: broadcasting select for 10.44.17.186, server 10.44.17.185
udhcpc: lease of 10.44.17.186 obtained from 10.44.17.185, lease time 7200
[07-28_14:21:04:294] deleting routers
[07-28_14:21:04:316] adding dns 222.222.202.202
[07-28_14:21:04:316] adding dns 222.222.222.222
[07-28_14:21:04:325] requestRegistrationState2 MCC: 460, MNC: 11, PS: Attached, DataCap: LTE
```

3. Ping a domain name to test:

```bash
root@OK3576-C-buildroot:~# ping -I wwan0 www.forlinx.com -c 3
PING s-526319.gotocdn.com (211.149.226.120) from 10.70.232.176 wwan0: 56(84) bytes of data.
64 bytes from 211.149.226.120: icmp_seq=1 ttl=47 time=76.6 ms
64 bytes from 211.149.226.120: icmp_seq=2 ttl=47 time=97.3 ms
64 bytes from 211.149.226.120: icmp_seq=3 ttl=47 time=56.4 ms

--- s-526319.gotocdn.com ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 8680ms
rtt min/avg/max/mdev = 56.427/76.786/97.334/16.700 ms
```

### 4.19 5G Quectel RM500U Module Test
The default supported 5G module model is the Quectel RM500U.

+ ⁉️ **Note: Pay attention to the SIM card insertion direction (silkscreen marked on the carrier board), connect the antenna, and use a standard SIM card for testing.**

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231450009_35fcd2d0_3b0c_4919_bcac_25382903cf58.png)![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231449805_6910f9e8_cec1_43b0_be48_e4d2b2586936.png)![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231449901_e6d91e4a_ac57_4c57_9bcf_2cc2c5eae35c.png)

1. After connecting the module and powering on the board and module, check the USB status with the `lsusb` command:

```bash
root@OK3576-C-buildroot:~# lsusb
Bus 002 Device 003: ID 0781:5591
Bus 002 Device 002: ID 04b4:6500
Bus 001 Device 001: ID 1d6b:0002
Bus 001 Device 002: ID 04b4:6502
Bus 002 Device 001: ID 1d6b:0003
Bus 002 Device 004: ID 2c7c:0900   //RM500U 5G module node
```

Check the device node status under `/dev`:

```bash
root@OK3576-C-buildroot:~# ls /dev/ttyUSB*
/dev/ttyUSB0  /dev/ttyUSB1  /dev/ttyUSB2  /dev/ttyUSB3  /dev/ttyUSB4
```

2. After the device is recognized, perform the dial-up Internet test.

```bash
root@OK3576-C-buildroot:~# quectelCM &
[1] 1660
root@OK3576-C-buildroot:~# [11-03_01:05:03:469] Quectel_QConnectManager_Linux_V1.6.0.24
[11-03_01:05:03:470] Find /sys/bus/usb/devices/2-1.4 idVendor=0x2c7c idProduct=0x900, bus=0x002, dev=0x003
[11-03_01:05:03:470] Auto find qmichannel = /dev/ttyUSB2
[11-03_01:05:03:470] Auto find usbnet_adapter = eth2
[11-03_01:05:03:470] netcard driver = cdc_ncm, driver version = 6.1.118
[11-03_01:05:03:470] Modem works in ECM_RNDIS_NCM mode
[11-03_01:05:03:477] atc_fd = 7
[11-03_01:05:03:478] AT> ATE0Q0V1
[11-03_01:05:03:479] AT< ATE0Q0V1
[11-03_01:05:03:492] AT< OK
[11-03_01:05:04:492] AT> AT+QCFG="NAT",1
[11-03_01:05:04:510] AT< OK
[11-03_01:05:04:510] AT> AT+QCFG="usbnet"
[11-03_01:05:04:512] AT< +QCFG: "usbnet",5
[11-03_01:05:04:512] AT< OK
[11-03_01:05:04:512] AT> AT+QNETDEVCTL=?
[11-03_01:05:04:514] AT< +QNETDEVCTL: (1-8),(0-3),(0,1)
[11-03_01:05:04:514] AT< OK
[11-03_01:05:04:514] AT> AT+CGREG=2
[11-03_01:05:04:518] AT< OK
[11-03_01:05:04:518] AT> AT+QNETDEVSTATUS=?
[11-03_01:05:04:522] AT< +QNETDEVSTATUS: (1-8)
[11-03_01:05:04:522] AT< OK
[11-03_01:05:04:522] AT> AT+CGMR
[11-03_01:05:04:524] AT< RM500UCNVAAR03A06M2G_01.001.01.001
[11-03_01:05:04:524] AT< OK
[11-03_01:05:04:524] AT> AT+CPIN?
[11-03_01:05:04:525] AT< +CPIN: READY
[11-03_01:05:04:525] AT< OK
[11-03_01:05:04:525] AT> AT+QCCID
[11-03_01:05:04:528] AT< +QCCID: 898604650119C1296786
[11-03_01:05:04:528] AT< OK
[11-03_01:05:04:529] requestGetICCID 898604650119C1296786
[11-03_01:05:04:529] AT> AT+CIMI
[11-03_01:05:04:530] AT< 460048592906786
[11-03_01:05:04:530] AT< OK
[11-03_01:05:04:530] requestGetIMSI 460048592906786
[11-03_01:05:04:530] AT> AT+COPS=3,0;+COPS?;+COPS=3,1;+COPS?;+COPS=3,2;+COPS?
[11-03_01:05:04:537] AT< +COPS: 0,0,"CHINA MOBILE",7
[11-03_01:05:04:540] AT< +COPS: 0,1,"CMCC",7
[11-03_01:05:04:543] AT< +COPS: 0,2,"46000",7
[11-03_01:05:04:543] AT< OK
[11-03_01:05:04:543] AT> AT+QNETDEVSTATUS=1
[11-03_01:05:04:615] AT< +QNETDEVSTATUS: 100.39.75.62,255.255.255.0,100.39.75.1,,111.11.11.3,111.11.1.3,2409:8d05:039b:6ead:0000:0000:0000:0001,,,,2409:8008:2000:0010:0000:0000:0000:0001,2409:8008:2000:0110:0000:0000:0000:0001
[11-03_01:05:04:616] AT< OK
[11-03_01:05:04:616] requestQueryDataCall err=0, call_state=2
[11-03_01:05:04:616] AT> AT+QNETDEVSTATUS=1
[11-03_01:05:04:677] AT< +QNETDEVSTATUS: 100.39.75.62,255.255.255.0,100.39.75.1,,111.11.11.3,111.11.1.3,2409:8d05:039b:6ead:0000:0000:0000:0001,,,,2409:8008:2000:0010:0000:0000:0000:0001,2409:8008:2000:0110:0000:0000:0000:0001
[11-03_01:05:04:678] AT< OK
[11-03_01:05:04:678] requestGetIPAddress 100.39.75.62
[11-03_01:05:04:678] requestGetIPAddress err=0
[11-03_01:05:04:678] ifconfig eth2 up
[11-03_01:05:04:688] busybox udhcpc -f -n -q -t 5 -i eth2
udhcpc: started, v1.36.1
udhcpc: broadcasting discover
udhcpc: broadcasting discover
udhcpc: broadcasting select for 192.168.42.2, server 192.168.42.1
udhcpc: lease of 192.168.42.2 obtained from 192.168.42.1, lease time 86400
[11-03_01:05:07:779] deleting routers
[11-03_01:05:07:805] adding dns 192.168.42.1
[11-03_01:05:22:807] AT> AT+QNETDEVSTATUS=1
[11-03_01:05:22:867] AT< +QNETDEVSTATUS: 100.39.75.62,255.255.255.0,100.39.75.1,,111.11.11.3,111.11.1.3,2409:8d05:039b:6ead:0000:0000:0000:0001,,,,2409:8008:2000:0010:0000:0000:0000:0001,2409:8008:2000:0110:0000:0000:0000:0001
[11-03_01:05:22:867] AT< OK
[11-03_01:05:22:867] requestQueryDataCall err=0, call_state=2
[11-03_01:05:37:883] AT> AT+QNETDEVSTATUS=1
[11-03_01:05:37:944] AT< +QNETDEVSTATUS: 100.39.75.62,255.255.255.0,100.39.75.1,,111.11.11.3,111.11.1.3,2409:8d05:039b:6ead:0000:0000:0000:0001,,,,2409:8008:2000:0010:0000:0000:0000:0001,2409:8008:2000:0110:0000:0000:0000:0001
[11-03_01:05:37:944] AT< OK
[11-03_01:05:37:945] requestQueryDataCall err=0, call_state=2
[11-03_01:05:52:948] AT> AT+QNETDEVSTATUS=1
[11-03_01:05:53:012] AT< +QNETDEVSTATUS: 100.39.75.62,255.255.255.0,100.39.75.1,,111.11.11.3,111.11.1.3,2409:8d05:039b:6ead:0000:0000:0000:0001,,,,2409:8008:2000:0010:0000:0000:0000:0001,2409:8008:2000:0110:0000:0000:0000:0001
[11-03_01:05:53:012] AT< OK
[11-03_01:05:53:013] requestQueryDataCall err=0, call_state=2
[11-03_01:06:08:028] AT> AT+QNETDEVSTATUS=1
[11-03_01:06:08:088] AT< +QNETDEVSTATUS: 100.39.75.62,255.255.255.0,100.39.75.1,,111.11.11.3,111.11.1.3,2409:8d05:039b:6ead:0000:0000:0000:0001,,,,2409:8008:2000:0010:0000:0000:0000:0001,2409:8008:2000:0110:0000:0000:0000:0001
[11-03_01:06:08:089] AT< OK
[11-03_01:06:08:089] requestQueryDataCall err=0, call_state=2
[11-03_01:06:23:104] AT> AT+QNETDEVSTATUS=1
[11-03_01:06:23:192] AT< +QNETDEVSTATUS: 100.39.75.62,255.255.255.0,100.39.75.1,,111.11.11.3,111.11.1.3,2409:8d05:039b:6ead:0000:0000:0000:0001,,,,2409:8008:2000:0010:0000:0000:0000:0001,2409:8008:2000:0110:0000:0000:0000:0001
[11-03_01:06:23:192] AT< OK
[11-03_01:06:23:193] requestQueryDataCall err=0, call_state=2
[11-03_01:06:38:208] AT> AT+QNETDEVSTATUS=1
[11-03_01:06:38:308] AT< +QNETDEVSTATUS: 100.39.75.62,255.255.255.0,100.39.75.1,,111.11.11.3,111.11.1.3,2409:8d05:039b:6ead:0000:0000:0000:0001,,,,2409:8008:2000:0010:0000:0000:0000:0001,2409:8008:2000:0110:0000:0000:0000:0001
[11-03_01:06:38:308] AT< OK
[11-03_01:06:38:309] requestQueryDataCall err=0, call_state=2
```

3. Ping a domain name to test:

```bash
root@OK3576-C-buildroot:~# ping -I eth2 www.forlinx.com -c 3
PING s-526319.gotocdn.com (211.149.226.120) from 192.168.42.2 eth2: 56(84) bytes of data.
64 bytes from 211.149.226.120: icmp_seq=1 ttl=47 time=87.9 ms
64 bytes from 211.149.226.120: icmp_seq=2 ttl=47 time=74.2 ms
64 bytes from 211.149.226.120: icmp_seq=3 ttl=47 time=71.6 ms

--- s-526319.gotocdn.com ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 8755ms
rtt min/avg/max/mdev = 71.647/77.914/87.931/7.157 ms
```

### 4.20 RKNPU Test
The Linux file system provides NPU demonstration programs, which can be run for testing:

```bash
root@OK3576-C-buildroot:~# rknn_common_test /usr/share/model/RK3576/mobilenet_v1.rknn /usr/share/model/cat_224x224.jpg
rknn_api/rknnrt version: 2.3.2 (429f97ae6b@2025-04-09T09:09:27), driver version: 0.9.8
model input num: 1, output num: 1
input tensors:
  index=0, name=input, n_dims=4, dims=[1, 224, 224, 3], n_elems=150528, size=150528, fmt=NHWC, type=INT8, qnt_type=AFFINE, zp=0, scale=0.007812
output tensors:
  index=0, name=MobilenetV1/Predictions/Reshape_1, n_dims=2, dims=[1, 1001, 0, 0], n_elems=1001, size=2002, fmt=UNDEFINED, type=FP16, qnt_type=AFFINE, zp=0, scale=1.000000
custom string:
Begin perf ...
   0: Elapse Time = 4.98ms, FPS = 200.96
---- Top5 ----
0.415283 - 283
0.175781 - 282
0.158813 - 286
0.060303 - 278
0.043427 - 279
```

### 4.21 CAN Test
**Note! The current RK3576 CAN has a byte-alignment issue with DMA, so CAN cannot use DMA. If you need to use CAN on RK3576, note the following two points:**

**1. CAN Initialization**

To use the standard CAN protocol (non-CAN-FD), the following two configurations are required:

+ **Device Tree Configuration**

Locate the `can0` and `can1` nodes in `rk3576.dtsi` and add the following properties:

```plain
rockchip,rx-max-data = <4>;
```

+ **Disable CAN-FD and Configure the Baud Rate**

```bash
root@OK3576-C-buildroot:~# ip link set can0 down
root@OK3576-C-buildroot:~# ip link set can0 type can bitrate 100000 fd off
root@OK3576-C-buildroot:~# ip -details -statistics link show can0
root@OK3576-C-buildroot:~# ip link set can0 up
```

If using the CAN-FD protocol, the above device tree modification is not needed; directly refer to the subsequent CAN-FD configuration section.

**2. CAN-FD FIFO Overflow**

When communicating over CAN-FD with CPU load above 85% and a large CAN-FD data volume, the receive FIFO may overflow, causing dropped or erroneous frames. If this occurs, consider reducing the system CPU load or switching to a real-time kernel to improve real-time responsiveness. The real-time kernel patch is located in `docs/Patches/Real-Time-Performance/` under the SDK root directory; select the appropriate patch for verification testing.

**CAN-FD Test**

The OK3576-C platform has two CAN bus interfaces. CAN wiring: connect the H terminal of CAN to the H terminal of the other CAN device, and the L terminal to the L terminal.

Short-circuit CAN0 and CAN1, as shown:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214235546_083fb982_828e_4f08_98bb_8f9e5a3b1438.png)

Run the following commands in the development board terminal:

1. Check CAN network devices:

```bash
root@OK3576-C-buildroot:~# ifconfig -a
can0      Link encap:UNSPEC  HWaddr 00-00-00-00-00-00-00-00-00-00-00-00-00-00-00-00
          NOARP  MTU:16  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:10
          RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)
          Interrupt:78

can1      Link encap:UNSPEC  HWaddr 00-00-00-00-00-00-00-00-00-00-00-00-00-00-00-00
          NOARP  MTU:16  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:10
          RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)
          Interrupt:79

eth0      Link encap:Ethernet  HWaddr 12:45:CF:E7:2E:A2
          UP BROADCAST MULTICAST  MTU:1500  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)
          Interrupt:80

eth1      Link encap:Ethernet  HWaddr 12:45:CF:E7:2E:E6
          inet6 addr: fe80::1045:cfff:fee7:2ee6/64 Scope:Link
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:4618 errors:0 dropped:118 overruns:0 frame:0
          TX packets:24 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:844082 (824.2 KiB)  TX bytes:4082 (3.9 KiB)
          Interrupt:82

lo        Link encap:Local Loopback
          inet addr:127.0.0.1  Mask:255.0.0.0
          inet6 addr: ::1/128 Scope:Host
          UP LOOPBACK RUNNING  MTU:65536  Metric:1
          RX packets:17 errors:0 dropped:0 overruns:0 frame:0
          TX packets:17 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:5633 (5.5 KiB)  TX bytes:5633 (5.5 KiB)

mlan0     Link encap:Ethernet  HWaddr 58:02:05:1D:11:25
          BROADCAST MULTICAST  MTU:1500  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)

p2p0      Link encap:Ethernet  HWaddr 5A:02:05:1D:11:25
          BROADCAST MULTICAST  MTU:1500  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)

uap0      Link encap:Ethernet  HWaddr 5A:02:05:1D:12:25
          BROADCAST MULTICAST  MTU:1500  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)
```

2. Set the CAN0 and CAN1 parameters:

```bash
root@OK3576-C-buildroot:/# ip link set can0 down
root@OK3576-C-buildroot:/# ip link set can0 type can bitrate 1000000 sample-point 0.8 dbitrate 2000000 sample-point 0.8 fd on
root@OK3576-C-buildroot:/# ip link set can1 down
root@OK3576-C-buildroot:/# ip link set can1 type can bitrate 1000000 sample-point 0.8 dbitrate 2000000 sample-point 0.8 fd on
```

Set the baud rate of `can0` and `can1` to 500000.

3. Bring up the CAN devices:

```bash
root@OK3576-C-buildroot:/# ip link set can0 up
root@OK3576-C-buildroot:/# echo 4096 > /sys/class/net/can0/tx_queue_len
root@OK3576-C-buildroot:/# ip link set can1 up
root@OK3576-C-buildroot:/# echo 4096 > /sys/class/net/can1/tx_queue_len
```

4. Client sends data and server receives data:

`can0` acts as the server (run the following commands on the server first):

```bash
root@OK3576-C-buildroot:/# candump can0&
```

`can1` acts as the client (client sends data):

```bash
root@OK3576-C-buildroot:/# cansend can1 1F334455#1122334455667788
```

### 4.22 TYPE-C Test
OK3576-C&C21 includes one TYPE-C interface with automatic HOST/DEVICE mode detection. In Device mode it can be used for firmware flashing, ADB file transfer, and debugging. In Host mode, a TYPE-C to Host adapter allows ordinary USB devices to be connected.

Device mode:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214235121_28bd722d_f2f4_4e7f_8f27_7b7e00f4a327.png)

Host mode:

Connect a USB flash drive and check the insertion information.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231449208_372e1c86_a6bf_47bb_85eb_4c5659c01e84.png)

### 4.23 PCIE Test
OK3576-C&C21 has one PCIe 2.0 interface.

Insert the PCIe module into the PCIe slot on the carrier board before powering on the system. After boot, `lspci` shows that the device is enumerated successfully.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231449298_ccdaaa1a_54db_40a0_bc55_de2e7bc87dd5.png)

Because there are many types of PCIe devices, the kernel may not support a device by default; you may need to add and compile the corresponding driver.

Taking a PCIe SSD as an example, `ls /dev` shows the following `nvme` nodes:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231449403_e394e3f9_f22d_4469_89fe_9a89f54cac16.png)

Check the mount directory:

```bash
root@OK3576-C-buildroot:/# ls /run/media/
nvme0n1p1
```

Use `dd` to test the disk speed:

Write:

```bash
root@OK3576-C-buildroot:/# dd if=/dev/zero of=/run/media/nvme0n1p1/test bs=1M count=100 conv=fsync
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231449486_1837626a_03e4_48ae_a01a_57333533c7d9.png)

Read:

```bash
root@OK3576-C-buildroot:/# dd if=/run/media/nvme0n1p1/test of=/dev/null bs=1M
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231449578_d2dfdc66_a646_4ae1_823b_dca1b3e913fe.png)

### 4.24 SQLite3 Test
SQLite3 is a lightweight, ACID-compliant relational database management system with low resource usage. The OK3576-C development board ports SQLite version 3.21.0.

```bash
root@OK3576-C-buildroot:~# sqlite3
SQLite version 3.44.2 2023-11-24 11:41:44
Enter ".help" for usage hints.
Connected to a transient in-memory database.
Use ".open FILENAME" to reopen on a persistent database.
sqlite> create table tbl1 (one varchar(10), two smallint);//Create table tbl1
sqlite> insert into tbl1 values('hello!',10);//Insert data into table tbl1
sqlite> insert into tbl1 values('goodbye', 20);//Insert data into table tbl1goodbye|20
sqlite> select * from tbl1;//Query the contents of table tbl1
hello!|10
goodbye|20
sqlite> delete from tbl1 where one = 'hello!';//Delete data
sqlite> select * from tbl1;//Query the contents of table tbl1
goodbye|20
sqlite> .quit //Exit the database (or use the .exit command)
```

### 4.25 ADC Test
The OK3576-C&C21 development board provides 8 ADC channels internally, with `saradc2`, `saradc4`, `saradc5`, `saradc6`, and `saradc7` available on port P18. You can use a jumper cap to connect to the adjacent adjustable resistor for testing. The ADC pin hardware diagram is shown below; the chip currently uses a 1.8 V reference voltage corresponding to a 12-bit ADC maximum value of 4096. Select `saradc4` for testing and use a jumper cap to connect PIN3 and PIN4 of port P18.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214234240_0c30d0ad_ed41_40ae_aaa4_96e802c801ef.png)

Check the adjustable resistor value:

```bash
root@OK3576-C-buildroot:/# cd /sys/bus/iio/devices/iio:device0
root@OK3576-C-buildroot:/sys/bus/iio/devices/iio:device0# cat in_voltage4_raw
1095
```

### 4.26 GPIO Test
The carrier board schematic of the OK3576 platform shows expanded IO pins at P17 on the carrier board.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1726214236474_4de50a3c_a5f8_4478_bf1f_e47929ad1cc0.png)

Take `GPIO_P17` PIN as an example for testing:

```bash
root@OK3576-C-buildroot:/# cat /sys/kernel/debug/gpio  | grep i2c
gpiochip6: GPIOs 485-508, parent: i2c/2-0023, 2-0023, can sleep:	//IO expander chip detected

root@OK3576-C-buildroot:/# fltest_extgpio.sh GPIO_P17 1	//Set GPIO_P17 high
root@OK3576-C-buildroot:/# fltest_extgpio.sh GPIO_P17 0	//Set GPIO_P17 low
```

**Note**: `fltest_extgpio.sh` can only test pins of the IO expander chip; for OK3576 SoC GPIO pins, use the `fltest_gpio.sh` script.

### 4.27 Adding a Boot Startup Script
+ **Temporarily add a startup script:**

1. Modify `/etc/forlinx.sh`:

```bash
root@OK3576-C-buildroot:~# cat /etc/forlinx.sh
#! /bin/sh
if [ -d "/userdata/aging_test" ];then
        chmod 755 /userdata/aging_test/*
        /userdata/aging_test/aging.sh &
fi

# user command

exit 0
```

2. Reboot the board to verify.

+ **Add a startup script to the flashing image:**

Modify `buildroot/board/rockchip/common/base/etc/forlinx.sh`.

Recompile, repackage, and flash the image (the prebuilt file system must be removed; refer to Section 4.2.1 of the User Compilation Manual).

### 4.28 Replacing the Boot Logo
The OK3576 supports replacing the custom boot logo without recompiling the image.

Put the U-Boot stage `logo.bmp` and kernel stage `logo_kernel.bmp` on a USB flash drive (the same image can be used for both stages). Example image: 480x272 (resolutions may differ), bit depth 24 (bit depth must be the same). Insert the USB flash drive into a USB port on the OK3576.

```bash
root@OK3576-C-buildroot:~# cd /run/media/sda1/
root@OK3576-C-buildroot:/run/media/sda1# ls
logo.bmp   logo_kernel.bmp
```

Then run the following command to flash the logo into the system:

```bash
root@OK3576-C-buildroot:/run/media/sda1# cat logo.bmp > logo.img
root@OK3576-C-buildroot:/run/media/sda1# truncate -s %512 logo.img
root@OK3576-C-buildroot:/run/media/sda1# cat logo_kernel.bmp >> logo.img
root@OK3576-C-buildroot:/run/media/sda1# dd if=logo.img of=/dev/mmcblk0p6
1531+1 records in
1531+1 records out
783926 bytes (784 kB, 766 KiB) copied, 0.0718396 s, 10.9 MB/s
root@OK3576-C-buildroot:/run/media/sda1# reboot
```

After reboot, you will see that the logo has been replaced.


## 5. OK3576 Platform Multimedia Test

The audio/video application-layer software on the OK3576 platform uses GStreamer, which supports hardware codecs. All examples in this section use the GStreamer command line. If you need a player with a GUI, you can also use Qt's multimedia classes, which also support hardware codecs; refer to the Qt Tests chapter.

The OK3576 platform has an internal Video Processing Unit (VPU) supporting hardware encoding/decoding of the following video formats:

Video Decoding: H.264, H.265, VP9, AV1, AVS2.

Video Encoding: H.264, H.265.

Table of hardware codec parameters for the OK3576 platform:

| Video Decoder | Format | Profile | Resolution & Frame rate |
| :---: | :---: | :---: | :---: |
| | H.265 | main 10 | 8K@30fps or 4K@120fps |
| | H.264 | main 10 | 4K@60fps |
| | VP9 | Profile 0/2 | 8K@30fps or 4K@120fps |
| | AV1 | Profile 0/2 | 8K@30fps or 4K@120fps |
| | AVS2 | main 10 | 8K@30fps or 4K@120fps |
| Video Encoder | H.264 | multi-stream | 4K@60fps |
| | H.265 | multi-stream | 4K@60fps |


### 5.1 Audio and Video Playback Experience
#### 5.1.1 Playing Audio and Video with gst-play
`gst-play-1.0` is an audio/video player based on GStreamer that automatically selects the appropriate plugins for playback according to the hardware, and is very easy to run.

```bash
root@OK3576-C-buildroot:/# gst-play-1.0 /userdata/media/1080p_30fps_h265-30S.mp4
//Play a video file with sound and test audio through headphones
Press 'k' to see a list of keyboard shortcuts.
Now playing /userdata/media/1080p_30fps_h265-30S.mp4
Redistribute latency...
Redistribute latency...
mpp[1692]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1692]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1692]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1692]: mpp: unable to create enc vp8 for soc rk3576 unsupported
mpp[1692]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1692]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1692]: H265D_PARSER: extradata is encoded as hvcC format
Redistribute latency...
Redistribute latency...
Redistribute latency...
0:00:02.6 / 0:00:30.0
```

#### 5.1.2 Playing Video with gst-launch
```bash
root@OK3576-C-buildroot:/# gst-launch-1.0 filesrc location=/userdata/media/1080p_30fps_h265-30S.mp4 ! qtdemux ! queue ! h265parse ! mppvideodec ! waylandsink
//Play video only
mpp[1726]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1726]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1726]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1726]: mpp: unable to create enc vp8 for soc rk3576 unsupported
mpp[1726]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
mpp[1726]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
mpp[1726]: H265D_PARSER: extradata is encoded as hvcC format
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
0:00:01.6 / 0:00:30.0 (5.6 %)
```

#### 5.1.3 Playing Audio with gst-launch
```bash
root@OK3576-C-buildroot:/# gst-launch-1.0 filesrc location=/userdata/piano2-CoolEdit.mp3 ! id3demux ! mpegaudioparse ! mpg123audiodec ! alsasink
//Play audio only and test through headphones
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstAudioSinkClock
handling interrupt..3 (88.5 %)

```

#### 5.1.4 Playing Video and Audio with gst-launch
```bash
root@OK3576-C-buildroot:/# gst-launch-1.0 filesrc location=/userdata/media/1080p_30fps_h265-30S.mp4 ! qtdemux name=dec dec. ! queue ! h265parse ! mppvideodec ! waylandsink dec.! queue ! decodebin ! alsasink
mpp[1766]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1766]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1766]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1766]: mpp: unable to create enc vp8 for soc rk3576 unsupported
mpp[1766]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
mpp[1766]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
mpp[1766]: H265D_PARSER: extradata is encoded as hvcC format
Redistribute latency...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstAudioSinkClock
0:00:02.6 / 0:00:30.0 (8.9 %)
```

### 5.2 Video Hardware Encoding
#### 5.2.1 Video Hardware Encoding H.264
```bash
root@OK3576-C-buildroot:/# gst-launch-1.0 mp4mux name=mux ! filesink location=test.mp4  videotestsrc num-buffers=600 ! video/x-raw,framerate=60/1,width=1920,height=1080,format=NV12 ! mpph264enc ! h264parse !  mux.video_0 -e
mpp[1782]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1782]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1782]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1782]: mpp: unable to create enc vp8 for soc rk3576 unsupported
mpp[1782]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
mpp[1782]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is PREROLLING ...
mpp[1782]: mpp_enc: MPP_ENC_SET_RC_CFG bps 15552000 [14580000 : 16524000] fps [60:60] gop 60
mpp[1782]: h264e_api_v2: MPP_ENC_SET_PREP_CFG w:h [1920:1080] stride [1920:1088]
mpp[1782]: mpp_enc: mode cbr bps [14580000:15552000:16524000] fps fix [60/1] -> fix [60/1] gop i [60] v [0]
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
handling interrupt..0 (64.0 %)
```

#### 5.2.2 Video Hardware Encoding H.265
```bash
root@OK3576-C-buildroot:/# gst-launch-1.0 mp4mux name=mux ! filesink location=test.mp4 videotestsrc num-buffers=600 ! video/x-raw,framerate=60/1,width=1920,height=1080,format=NV12 ! mpph265enc ! h265parse !  mux.video_0 -e
mpp[1793]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1793]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1793]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1793]: mpp: unable to create enc vp8 for soc rk3576 unsupported
mpp[1793]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
mpp[1793]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is PREROLLING ...
mpp[1793]: mpp_enc: MPP_ENC_SET_RC_CFG bps 15552000 [14580000 : 16524000] fps [60:60] gop 60
mpp[1793]: h265e_api: h265e_proc_prep_cfg MPP_ENC_SET_PREP_CFG w:h [1920:1080] stride [1920:1088]
mpp[1793]: mpp_enc: mode cbr bps [14580000:15552000:16524000] fps fix [60/1] -> fix [60/1] gop i [60] v [0]
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
handling interrupt..0 (22.3 %)
```

### 5.3 Video Hardware Decoding
#### 5.3.1 Decoding and Playing H.264 Format Video
```bash
root@OK3576-C-buildroot:/# gst-launch-1.0 filesrc location=/userdata/media/1080p_30fps_h264-30S.mp4 ! qtdemux ! h264parse ! mppvideodec ! waylandsink
mpp[1821]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1821]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1821]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1821]: mpp: unable to create enc vp8 for soc rk3576 unsupported
mpp[1821]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
mpp[1821]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
mpp[1821]: h264d_api: is_avcC=1
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
handling interrupt..0 (15.0 %)
```

#### 5.3.2 Decoding and Playing H.264 Format Video with Audio
```bash
root@OK3576-C-buildroot:/# gst-launch-1.0 filesrc location=/userdata/media/1080p_30fps_h264-30S.mp4 ! qtdemux name=demux demux.video_0 ! queue ! h264parse ! mppvideodec  ! waylandsink demux.audio_0 ! queue ! aacparse ! faad ! alsasink
mpp[1832]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1832]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1832]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1832]: mpp: unable to create enc vp8 for soc rk3576 unsupported
mpp[1832]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
mpp[1832]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
mpp[1832]: h264d_api: is_avcC=1
Redistribute latency...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstAudioSinkClock
handling interrupt..0 (16.0 %)
```

#### 5.3.3 Decoding and Playing H.265 Format Video
```bash
root@OK3576-C-buildroot:/# gst-launch-1.0 filesrc location=/userdata/media/1080p_30fps_h265-30S.mp4 ! qtdemux ! h265parse ! mppvideodec ! waylandsink
mpp[1851]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1851]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1851]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1851]: mpp: unable to create enc vp8 for soc rk3576 unsupported
mpp[1851]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
mpp[1851]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
mpp[1851]: H265D_PARSER: extradata is encoded as hvcC format
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
handling interrupt..0 (5.6 %)
```

#### 5.3.4 Decoding and Playing H.265 Format Video with Audio
```bash
root@OK3576-C-buildroot:/# gst-launch-1.0 filesrc location=/userdata/media/1080p_30fps_h265-30S.mp4 ! qtdemux name=demux demux.video_0 ! queue ! h265parse ! mppvideodec  ! waylandsink demux.audio_0 ! queue ! aacparse ! faad ! alsasink
mpp[1862]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1862]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1862]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1862]: mpp: unable to create enc vp8 for soc rk3576 unsupported
mpp[1862]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
mpp[1862]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
mpp[1862]: H265D_PARSER: extradata is encoded as hvcC format
Redistribute latency...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstAudioSinkClock
handling interrupt..0 (23.7 %)
```

#### 5.3.5 Decoding and Playing VP9 Format Video
```bash
root@OK3576-C-buildroot:~# gst-launch-1.0 filesrc location=/userdata/media/1080p_60fps_vp9-30S.mp4  ! qtdemux ! vp9parse ! mppvideodec ! waylandsink
mpp[1672]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1672]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1672]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1672]: mpp: unable to create enc vp8 for soc rk3576 unsupported
mpp[1672]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
mpp[1672]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is PREROLLING ...
mpp[1672]: mpp_buf_slot: mismatch v_stride 1088 - 1080
mpp[1672]: mpp_buf_slot: mismatch size_total 3885465 - 3856896
mpp[1672]: mpp_buf_slot: mismatch v_stride 1088 - 1080
mpp[1672]: mpp_buf_slot: mismatch size_total 3885465 - 3856896
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
0:00:09.3 / 0:00:30.0 (31.1 %)
```

#### 5.3.6 Decoding and Playing VP9 Format Video with Audio
```bash
root@OK3576-C-buildroot:~# gst-launch-1.0 filesrc location=/userdata/media/1080p_60fps_vp9-30S.mp4 ! qtdemux name=demux demux.video_0 ! queue ! vp9parse ! mppvideodec ! waylandsink demux.audio_0 ! queue ! aacparse ! faad ! alsasink device=plughw:2,0
mpp[1684]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1684]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1684]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1684]: mpp: unable to create enc vp8 for soc rk3576 unsupported
mpp[1684]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
mpp[1684]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is PREROLLING ...
Redistribute latency...
mpp[1684]: mpp_buf_slot: mismatch v_stride 1088 - 1080
mpp[1684]: mpp_buf_slot: mismatch size_total 3885465 - 3856896
Redistribute latency...
mpp[1684]: mpp_buf_slot: mismatch v_stride 1088 - 1080
mpp[1684]: mpp_buf_slot: mismatch size_total 3885465 - 3856896
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstAudioSinkClock
0:00:01.7 / 0:00:30.0 (5.9 %)
```

### 5.4 Camera Test
The OK3576 supports OV13855 MIPI cameras and UVC cameras. First test the UVC camera, using the Logitech C270 as an example. Plug the USB camera into the development board; the UVC driver will be installed automatically.

#### 5.4.1 UVC Camera Test
##### 5.4.1.1 Camera Recognition Detection and Format Support Queries
Camera recognition detection

```bash
root@OK3576-C-buildroot:~# v4l2-ctl --list-devices
rkisp-statistics (platform: rkisp):
        /dev/video61
        /dev/video62

rkcif-mipi-lvds (platform:rkcif-mipi-lvds):
        /dev/media0

rkcif-mipi-lvds1 (platform:rkcif-mipi-lvds1):
        /dev/media1

rkcif-mipi-lvds2 (platform:rkcif-mipi-lvds2):
        /dev/media2

rkcif-mipi-lvds3 (platform:rkcif-mipi-lvds3):
        /dev/media3

rkcif-mipi-lvds4 (platform:rkcif-mipi-lvds4):
        /dev/media4

rkisp_mainpath (platform:rkisp-vir0):
        /dev/video55
        /dev/video56
        /dev/video57
        /dev/video58
        /dev/video59
        /dev/video60
        /dev/video63
        /dev/media5

rkvpss_scale0 (platform:rkvpss-vir0):
        /dev/video65
        /dev/video66
        /dev/video67
        /dev/video68
        /dev/media6

USB Camera: USB Camera (usb-xhci-hcd.0.auto-1.1):
        /dev/video69
        /dev/video70
        /dev/media7
```

Format support query

```bash
root@OK3576-C-buildroot:~# v4l2-ctl --list-formats-ext -d /dev/video69
ioctl: VIDIOC_ENUM_FMT
        Type: Video Capture

        [0]: 'MJPG' (Motion-JPEG, compressed)
                Size: Discrete 1280x720
                        Interval: Discrete 0.033s (30.000 fps)
                Size: Discrete 800x600
                        Interval: Discrete 0.033s (30.000 fps)
                Size: Discrete 640x480
                        Interval: Discrete 0.033s (30.000 fps)
                Size: Discrete 352x288
                        Interval: Discrete 0.033s (30.000 fps)
                Size: Discrete 320x240
                        Interval: Discrete 0.033s (30.000 fps)
                Size: Discrete 176x144
                        Interval: Discrete 0.033s (30.000 fps)
                Size: Discrete 160x120
                        Interval: Discrete 0.033s (30.000 fps)
        [1]: 'YUYV' (YUYV 4:2:2)
                Size: Discrete 1280x720
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 800x600
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 640x480
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                Size: Discrete 352x288
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                Size: Discrete 320x240
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                Size: Discrete 176x144
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                Size: Discrete 160x120
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
```

##### 5.4.1.2 Camera Capture Format Queries and Modifications
Camera capture format query

```bash
root@OK3576-C-buildroot:~# v4l2-ctl -V -d /dev/video69
Format Video Capture:
        Width/Height      : 1280/720
        Pixel Format      : 'MJPG' (Motion-JPEG)
        Field             : None
        Bytes per Line    : 0
        Size Image        : 1843200
        Colorspace        : sRGB
        Transfer Function : Rec. 709
        YCbCr/HSV Encoding: ITU-R 601
        Quantization      : Default (maps to Full Range)
        Flags             :
```

Camera capture format modification

```bash
root@OK3576-C-buildroot:~# v4l2-ctl -v width=1280,height=720,pixelformat=YUYV -d /dev/video69 //Change to YUYV
root@OK3576-C-buildroot:~# v4l2-ctl -V -d /dev/video69              //Query the capture format
Format Video Capture:
        Width/Height      : 1280/720
        Pixel Format      : 'YUYV' (YUYV 4:2:2)
        Field             : None
        Bytes per Line    : 2560
        Size Image        : 1843200
        Colorspace        : sRGB
        Transfer Function : Rec. 709
        YCbCr/HSV Encoding: ITU-R 601
        Quantization      : Default (maps to Limited Range)
        Flags             :

```

##### 5.4.1.3 Camera Image Preview and Taking Pictures
Camera image preview

```bash
root@OK3576-C-buildroot:~# gst-launch-1.0 v4l2src device=/dev/video69 ! videoconvert ! waylandsink
Setting pipeline to PAUSED ...
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
Redistribute latency...
0:00:04.6 / 99:99:99.
```

Taking a picture with the camera

```bash
root@OK3576-C-buildroot:~# gst-launch-1.0 v4l2src device=/dev/video69 num-buffers=1 ! videoconvert ! video/x-raw,format=NV12,width=640,height=480 ! mppjpegenc ! filesink location=/pic.jpg
mpp[1733]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1733]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1733]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1733]: mpp: unable to create enc vp8 for soc rk3576 unsupported
mpp[1733]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
mpp[1733]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1733]: mpp: Only rk3588's h264/265/jpeg and rk3576's h264/265 encoder can use frame parallel
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
mpp[1733]: mpp_enc: MPP_ENC_SET_RC_CFG bps 1152000 [1080000 : 1224000] fps [30:30] gop 30
Redistribute latency...
Got EOS from element "pipeline0".
Execution ended after 0:00:00.296976026
Setting pipeline to NULL ...
Freeing pipeline ...
//After completion, check the generated pic.jpg file in the root directory
```

#### 5.4.2 OV13855 Test
##### 5.4.2.1 Camera Recognition Detection and Format Support Queries
```bash
root@OK3576-C-buildroot:~# v4l2-ctl --list-devices
//Check device nodes
rkisp-statistics (platform: rkisp):
        /dev/video61
        /dev/video62

rkcif (platform:rkcif-mipi-lvds):
        /dev/video0
        /dev/video1
        /dev/video2
        /dev/video3
        /dev/video4
        /dev/video5
        /dev/video6
        /dev/video7
        /dev/video8
        /dev/video9
        /dev/video10
        /dev/media0

rkcif-mipi-lvds1 (platform:rkcif-mipi-lvds1):
        /dev/media1

rkcif-mipi-lvds2 (platform:rkcif-mipi-lvds2):
        /dev/media2

rkcif-mipi-lvds3 (platform:rkcif-mipi-lvds3):
        /dev/media3

rkcif-mipi-lvds4 (platform:rkcif-mipi-lvds4):
        /dev/media4

rkisp_mainpath (platform:rkisp-vir0):
        /dev/video55
        /dev/video56
        /dev/video57
        /dev/video58
        /dev/video59
        /dev/video60
        /dev/video63
        /dev/media5

rkvpss_scale0 (platform:rkvpss-vir0):
        /dev/video65
        /dev/video66
        /dev/video67
        /dev/video68
        /dev/media6
```

##### 5.4.2.2 Viewing Supported Formats
```bash
root@OK3576-C-buildroot:~# v4l2-ctl --list-formats-ext -d /dev/video55
//Check the formats and resolutions supported by the camera
ioctl: VIDIOC_ENUM_FMT
        Type: Video Capture Multiplanar

        [0]: 'UYVY' (UYVY 4:2:2)
                Size: Stepwise 32x32 - 800x600 with step 8/8
        [1]: 'NV16' (Y/UV 4:2:2)
                Size: Stepwise 32x32 - 800x600 with step 8/8
        [2]: 'NV61' (Y/VU 4:2:2)
                Size: Stepwise 32x32 - 800x600 with step 8/8
        [3]: 'NV21' (Y/VU 4:2:0)
                Size: Stepwise 32x32 - 800x600 with step 8/8
        [4]: 'NV12' (Y/UV 4:2:0)
                Size: Stepwise 32x32 - 800x600 with step 8/8
        [5]: 'NM21' (Y/VU 4:2:0 (N-C))
                Size: Stepwise 32x32 - 800x600 with step 8/8
        [6]: 'NM12' (Y/UV 4:2:0 (N-C))
                Size: Stepwise 32x32 - 800x600 with step 8/8
```

##### 5.4.2.3 Camera Preview
```bash
root@OK3576-C-buildroot:~# gst-launch-1.0 v4l2src device=/dev/video55 ! videoconvert ! waylandsink
Setting pipeline to PAUSED ...
Using mplane plugin for capture
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
Redistribute latency...
handling interrupt.9.
Interrupt: Stopping pipeline ...
Execution ended after 0:00:01.048441098
Setting pipeline to NULL ...
Freeing pipeline ...
```

##### 5.4.2.4 Taking Pictures with the Camera
```bash
root@OK3576-C-buildroot:/# gst-launch-1.0 v4l2src device=/dev/video55 num-buffers=1 ! videoconvert ! video/x-raw,format=NV12,width=640,height=480 ! mppjpegenc ! filesink location=/pic.jpg
mpp[1689]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1689]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1689]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1689]: mpp: unable to create enc vp8 for soc rk3576 unsupported
mpp[1689]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
Using mplane plugin for capture
mpp[1689]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1689]: mpp: Only rk3588's h264/265/jpeg and rk3576's h264/265 encoder can use frame parallel
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
mpp[1689]: mpp_enc: MPP_ENC_SET_RC_CFG bps 4608000 [4320000 : 4896000] fps [120:120] gop 120
Redistribute latency...
Got EOS from element "pipeline0".
Execution ended after 0:00:00.151738936
Setting pipeline to NULL ...
Freeing pipeline ...


root@OK3576-C-buildroot:/# ls
//Check whether pic.jpg was generated; it can be copied to a PC for viewing
bin            boot              crond.pid     dev  home  lib    linuxrc     media    mnt  opt      proc           root  sbin  sys     test      tmp       usr  vendor  busybox.fragment  crond.reboot  etc  info  lib64  lost+found  mic.wav  oem  pic.jpg  rockchip-test  run   srv   system  test.mp4  userdata  var
```

#### 5.4.3 OV5645 Test
**Camera Device Nodes**

CAM2: rkcif-mipi-lvds1

CAM3: rkcif-mipi-lvds2

CAM4: rkcif-mipi-lvds4

CAM5: rkcif-mipi-lvds3

Take testing CAM2 as an example:

##### 5.4.3.1 Camera Recognition Detection
```bash
root@OK3576-C-buildroot:~# v4l2-ctl --list-devices
rkisp-statistics (platform: rkisp):
        /dev/video61
        /dev/video62

rkcif-mipi-lvds (platform:rkcif-mipi-lvds):
        /dev/media0

rkcif (platform:rkcif-mipi-lvds1):
        /dev/video11
        /dev/video12
        /dev/video13
        /dev/video14
        /dev/video15
        /dev/video16
        /dev/video17
        /dev/video18
        /dev/video19
        /dev/video20
        /dev/video21
        /dev/media1

rkcif-mipi-lvds2 (platform:rkcif-mipi-lvds2):
        /dev/media2

rkcif-mipi-lvds3 (platform:rkcif-mipi-lvds3):
        /dev/media3

rkcif-mipi-lvds4 (platform:rkcif-mipi-lvds4):
        /dev/media4

rkisp_mainpath (platform:rkisp-vir0):
        /dev/video55
        /dev/video56
        /dev/video57
        /dev/video58
        /dev/video59
        /dev/video60
        /dev/video63
        /dev/media5

rkvpss_scale0 (platform:rkvpss-vir0):
        /dev/video65
        /dev/video66
        /dev/video67
        /dev/video68
        /dev/media6
```

##### 5.4.3.2 Viewing Supported Formats
```bash
  root@OK3576-C-buildroot:~# v4l2-ctl --list-formats-ext -d /dev/video11

ioctl: VIDIOC_ENUM_FMT
        Type: Video Capture Multiplanar

        [0]: 'NV16' (Y/UV 4:2:2)
                Size: Stepwise 64x64 - 1920x1080 with step 8/8
        [1]: 'NV61' (Y/VU 4:2:2)
                Size: Stepwise 64x64 - 1920x1080 with step 8/8
        [2]: 'NV12' (Y/UV 4:2:0)
                Size: Stepwise 64x64 - 1920x1080 with step 8/8
        [3]: 'NV21' (Y/VU 4:2:0)
                Size: Stepwise 64x64 - 1920x1080 with step 8/8
        [4]: 'YUYV' (YUYV 4:2:2)
                Size: Stepwise 64x64 - 1920x1080 with step 8/8
        [5]: 'YVYU' (YVYU 4:2:2)
                Size: Stepwise 64x64 - 1920x1080 with step 8/8
        [6]: 'UYVY' (UYVY 4:2:2)
                Size: Stepwise 64x64 - 1920x1080 with step 8/8
        [7]: 'VYUY' (VYUY 4:2:2)
                Size: Stepwise 64x64 - 1920x1080 with step 8/8
```

##### 5.4.3.3 Camera Preview
```bash
root@OK3576-C-buildroot:~# gst-launch-1.0 v4l2src device=/dev/video11 ! videoconvert ! waylandsink
Setting pipeline to PAUSED ...
Using mplane plugin for capture
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
Redistribute latency...
0:00:04.3 / 99:99:99.
```

### 5.5 waylandsink Positioning Test
The display part of the tests in this chapter uses the `waylandsink` plugin of GStreamer. By default, the video or camera window pops up randomly on the desktop. If you need it to appear at a specific position, you can specify coordinate parameters.

Coordinates (0,0), width 480, height 360.

```bash
root@OK3576-C-buildroot:/#
gst-launch-1.0 filesrc location=/userdata/media/1080p_30fps_h265-30S.mp4 ! qtdemux ! h265parse ! mppvideodec ! waylandsink  "render-rectangle=<0,0,480,360>"
```


## 6. System Flashing

The OK3576-C&C21 development board currently supports OTG flashing. The corresponding flashing tools are provided in the User Materials.

### 6.1 OTG System Flashing
#### 6.1.1 OTG Driver Installation
+ Path: `User Materials \ 3-Tools \ DriverAssitant_v5.13.zip`

Extract the file at the path above to any directory and run it with administrator privileges.

Open `DriverInstall.exe`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231453848_4a461bc3_2b1e_456c_b9ac_238e722fcf39.png)

Click "Driver Install".

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231454095_721f3cce_393d_4326_ac7c_e5c78a803ab6.png)

#### 6.1.2 OTG Full Flashing Test
##### 6.1.2.1 RKDevTool Flashing Test
**Note: You must use RKDevTool_Release V3.37 or later for flashing.**

+ Path: `User Materials \ 3-Tools \ RKDevTool_Release_v3.37.zip`

This is a development tool provided by Rockchip. Before use, extract it to a path containing only ASCII characters. Connect the development board's TYPE-C0 port to the host with a Type-C cable, hold down the recovery button on the board, then briefly press the reset button; release the recovery button about two seconds later. Rockchip Development Tool will indicate that a loader device has been found.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1753348198195_8aa2eddc_e547_41b7_9d83_c30324af1575.png)

+ Note: To identify the device, the recovery button must be held down when the development board powers on.
+ Note: In theory, the extraction directory of Rockchip Development Tool can be arbitrary, but some users have reported that it must be an all-English path. If the tool does not look like the figure below after opening, consider extracting it to an all-English directory.
+ Note: When performing OTG flashing, connect the OTG cable to the Type-C port of the board, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1750318796237_22e349ae_0114_48aa_9d91_8d325204fb91.png)

Open Rockchip Development Tool:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231454264_beac68b8_cedc_48b9_99f1_7b93889bd9b2.png)

Click the "Upgrade Firmware" tab, then click the "Firmware" button to select the complete upgrade image `update.img`. The program will parse the firmware, so wait a moment.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231454505_6bd90d3f_9ed5_4088_9639_48795ca51e90.png)

Click "Advanced Function" -> "Erase All" to perform the erase operation.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231454697_01271a45_0e03_4d64_8f43_007a32c6a0b2.png)

Click "Upgrade Firmware" -> "Upgrade" to start the upgrade.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231454844_a70d880a_4887_4928_9d21_16d856681952.png)

##### 6.1.2.2 FactoryTool Flashing Test
FactoryTool is used for batch OTG flashing in production. It does not need to read the image, supports batch flashing, and can flash certain larger image files. If RKDevTool compatibility is insufficient, you may also try this method. Before use, extract it to an all-English path, connect the development board and host with a Type-C cable, hold down the recovery button, then briefly press the reset button; release the recovery button about two seconds later. Rockchip Development Tool will indicate that a loader device has been found.

+ Note: To identify the device, the recovery button must be held down when the development board powers on.
+ Note: In theory, the extraction directory can be arbitrary, but some users have reported that it must be an all-English path. If the tool does not look like the figure below after opening, consider extracting it to an all-English directory.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231454972_623811d2_4b6f_42e4_97c9_ef20c33c4da7.png)

Click to select the firmware, then click "Start"; when a loader device is detected, flashing starts automatically.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231455099_149488d1_2283_4bcc_9837_63447e32a886.png)

Downloading firmware:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231455178_fa58f51c_8979_412c_9c17_a92bda6d1995.png)

Upgrade succeeded. The system will not reboot automatically; power cycle the board to start, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231455265_314b6f31_48ad_47c2_8189_9a6af0b833d2.png)

#### 6.1.3 OTG Step-by-Step Flashing Test
During development, performing a full flash every time is time-consuming. This section introduces how to flash an individual partition using the OTG flashing tool.

+ Note: To identify the device, the recovery button must be held down when the development board powers on.

First, after building `OK3576-linux-source`, individual partition images can be found in the `rockdev` directory.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231455372_9339d0c0_98a0_4100_8e55_f679f1a9789e.png)

Take flashing the `userdata` partition alone as an example to demonstrate the procedure.

Connect the development board and host with a Type-C cable, hold down the recovery button and press the reset button, then release the recovery button about two seconds later. The system will indicate that a loader device has been found. Change the name field in the last row to `userdata`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231455494_db1d68d2_7d16_448d_9cde_513860e1934d.png)

Click the "Device Partition Table" button to read the partition addresses automatically.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231455628_7ef801b4_0feb_46b2_a2ae_63a6147fdb1c.png)

A prompt asks whether to update the download address; click "Yes" and the partition table is read successfully.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231455752_00d4ac58_99ef_477e_b6db_64aaa9ae81df.png)

Click the area to the right of the partition to select the partition image and check the partition.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231455878_0f2dfc69_1542_4581_b748_d0d45fab0849.png)

Click "Run" to flash automatically and reboot.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231455974_35ca06c4_6f7c_4963_b765_741ca8352d75.png)

**MASKROM Mode Introduction**

If the loader is damaged and Loader mode cannot be entered, hold down the maskrom button (next to the RTC battery) and press the reset button to enter maskrom mode for flashing.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1753348268538_3803338d_4526_4661_ae3c_2fc0c9a41306.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231456102_0ee9cba4_5d34_4eb7_a5b2_6f270a62553d.png)

The system will indicate that a maskrom device has been found. The flashing procedure is the same as Loader mode; it is best to flash using `update.img`.

+ Note: In maskrom mode, do not click "Device Partition Table"; it is an invalid operation.

### 6.2 TF Card System Flashing
TF Card Creation and Flashing Test

Note: The maximum tested TF card capacity is 32 GB; using a TF card larger than 32 GB may cause flashing to fail.

Copy `SDDiskTool_v1.78.zip` from the User Materials tools directory to any directory on Windows, extract it, and run `SD_Firmware_Tool.exe` with administrator privileges.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231456207_7ef38922_ae68_44c3_b4e8_77cb65d72ff3.png)

Select the disk device, check "Firmware Upgrade", and select `update.img`. Click "Start" to create the flashing card.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231456313_f04a3bf0_700c_4ece_a033_e0186c82c846.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231456436_bedae16a_17dd_40a0_b3ac_eb6e664d072e.png)

Insert the TF card into the development board and power it on; the system automatically enters the flashing process.

The serial terminal displays `root@ok3576-recovery`, indicating that the system has entered the recovery system and the flashing program is running in the background. You can confirm with `ps -ef | grep -i update`; `/usr/bin/rkupdate` is the flashing program. Wait several minutes; the larger the file system image, the longer flashing takes.

```shell
root@ok3576-recovery:/# ps -ef | grep -i update
  431 root     /usr/bin/rkupdate Version 1.0 9 /mnt/sdcard/sdupdate.img 1
  633 root     grep -i update
root@ok3576-recovery:/#
```

After flashing completes, both the display and serial port show:

Please remove SD CARD!!!, wait for reboot.

At this point, remove the TF card and the system reboots automatically (do not power off directly).

During mass production, you can judge whether flashing is complete from the heartbeat LED on the SoM. The heartbeat LED changes during flashing as follows:

1. Kernel boot stage: heartbeat LED mode, regular intermittent blinking.

2. Flashing preparation stage: eMMC indicator LED off.

3. Flashing in progress: eMMC indicator LED steadily on.

4. Flashing complete: heartbeat LED mode, regular intermittent blinking.

Flashing status serial information:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1778231456565_b365ed9a_7802_47d2_a41a_735e0a26e93f.png)

If the system does not reboot automatically after removing the TF card, a manual reboot can also complete the flashing. Please be patient during flashing.


#### Graphical Interface
If you are unsure whether flashing is normal, you can also judge via the graphical interface. A MIPI interface display must be connected. After inserting the TF card and powering on the board, the Forlinx logo flashes first, then the flashing process is displayed, as shown below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1781079166091_43cb4ff4_2b0a_46bc_b0e8_30f960450d38.png)

After flashing completes, the following is displayed:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C-C21_Linux6_1_118_User_Manual/1781079209142_410fe067_fff8_4d8e_9632_99a3b329a658.png)

Flashing progress can be judged from the white progress bar.


### 6.3 Video Demonstration
[Yuque card: click the link to view](https://www.yuque.com/docs/268875075#jq5JJ)
