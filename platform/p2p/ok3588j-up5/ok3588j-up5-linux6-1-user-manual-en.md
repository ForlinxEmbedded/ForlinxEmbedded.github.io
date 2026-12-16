# Linux6.1_User's Manual_V1.0

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.
Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## Intended Readers

This document (this guide) is mainly intended for the following engineers: 

Software development engineers

## Application Scope

This document mainly applies to the Forlinx OK3588-UP5 platform with the Linux 6.1 operating system. Other platforms may also refer to it, but differences exist between platforms, so customers must adapt it to their own use.

## Revision History

|  **Date**  | **Manual Version** | **SoM Version** | **Carrier Board Version** | **Revision History** |
| :--------: | :----------------: | :-------------: | :-----------------------: | -------------------- |
| 04/12/2026 |        V1.0        |      V1.1       |      V1.2 and later       | Initial release      |

## Overview
This manual is intended to help users quickly become familiar with the product and understand its interface functions and test methods. It mainly describes how to test the interfaces of the development board, how to flash images, and how to troubleshoot problems encountered during use. Commands used in the tests are annotated for easier understanding, with an emphasis on practical, sufficient information. For kernel compilation, application compilation methods and development environment setup, please refer to the "OK3588-UP5 Linux User Compilation Manual" provided by Forlinx.

This manual consists of 8 parts:

+ Chapter 1 gives an overall overview of the product, briefly introducing the interface resources of the development board, CPU/GPU/NPU frequency descriptions, and kernel driver source paths;
+ Chapter 2 covers quick startup of the product, with two login options: serial port login and network login;
+ Chapter 3 covers desktop functions and Qt interface function tests;
+ Chapter 4 covers function tests performed from the command line;
+ Chapter 5 covers encoding/decoding tests, including video hardware encoding/decoding tests;
+ Chapter 6 covers camera tests, including camera support capabilities and playback test commands;
+ Chapter 7 covers display interface tests, including display interface support capabilities and display interface test commands;
+ Chapter 8 mainly describes how to update images to storage devices; users can select the appropriate flashing method according to their actual situation.

Notes on symbols and formats used in this manual:

| **Format** | **Meaning** |
| --- | --- |
| **Note** | Information requiring attention or special care; read it carefully |
| 📚 | Notes related to the test chapters |
| 🛤️ | Indicates a relevant path |
| <font style="color:#0000FF;"><font style="color:blue;background-color:#e5e5e5;">Blue font on gray background</font></font> | A command to be entered manually on the command line |
| <font style="color:#0000FF;"><font style="color:black;background-color:#e5e5e5;">Blue font on gray background</font></font> | Serial port output after a command is entered |
| **Bold black text on grey background** | Key information in the serial port output |
| // | Explanation of an input command or output information |
| username@hostname | root@OK3588-buildroot:~# : serial port and network login account information of the development board, and Ubuntu account information.<br />You can determine the environment in which a function is performed from this information. |


Example: check the loading status of the AW-CM358 module driver:

```bash
root@OK3588-up5-buildroot:~# lsmod                                  // View loaded modules
Module                  Size  Used by
moal                  806912  0
mlan                  602112  1 moal
```

+ root@OK3588-up5-buildroot: the username is root and the hostname is forlinx, indicating that operations are performed as the root user on the development board.
+ // : explanation of a command operation or printed information; it does not need to be entered.
+ <font style="color:#0000FF;"><font style="color:blue;background-color:#e5e5e5;">ls mode</font></font>: blue text on grey background, indicating a command that must be entered manually.
+ <font style="color:#0000FF;"><font style="color:black;background-color:#e5e5e5;">**moal                  602112  0**</font></font>: black text on grey background is the output after a command is entered; bold text is key information, here indicating that the module driver has been loaded.

## 1. OK3588-UP5 Board Introduction

### 1.1 OK3588-UP5 Development Board Introduction
The RK3588 is a low-power, high-performance processor based on the ARM64 architecture. It includes a quad-core Cortex-A55, a quad-core Cortex-A76, an independent NEON coprocessor, and a neural network processing unit (NPU). It can be used in computers, mobile phones, personal mobile Internet devices, and digital multimedia equipment.

The SoM and carrier board of the Forlinx OK3588-UP5 development platform are connected by connectors. 

The main interfaces are shown in the figures below:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_0.png)

**Front View**

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1787705265362_5b355cb6_f140_4778_ac9f_18f0cc5176e7.png)

**Rear View**

**Note: Hardware parameters are not described again in this software manual. Before using this manual for software development, please read the "OK3588-UP5 _Hardware Manual" under the "Hardware Documents\User Manual" path to learn the product naming rules and the hardware configuration of the product you are using; this will help you use this product.**

### 1.2 CPU/GPU/NPU Frequency Description
The RK3588J industrial-grade SoM frequencies are as follows:

**Note: For the industrial-grade RK3588J SoM, to better test the maximum performance of this SOC, it is set to operate in overclocking mode by default in the user documentation. (If there are no high-performance requirements, it is advised to switch it to the normal mode.)**

Based on the "Rockchip RK3588J Datasheet V1.5-20260106" manual

Table 3-2 Recommended operating conditions:

| Maximum CPU A76 frequency, Normal Mode① | 1.6 GHz |
| ----- | :---- |
| Maximum CPU A76 frequency, Overclocking Mode② | 2.0 GHz |
| Maximum CPU A55 frequency, Normal Mode① | 1.3 GHz |
| Maximum CPU A55 frequency, Overclocking Mode② | 1.7 GHz |
| Maximum GPU frequency, Normal Mode① | 700 MHz |
| Maximum GPU frequency, Overclocking Mode② | 850 MHz |
| Maximum NPU frequency, Normal Mode① | 800 MHz |
| Maximum NPU frequency, Overclocking Mode② | 950 MHz |

- 
  Normal mode means the chip operates at safe voltage and frequency. For industrial environments, it is strongly recommended to remain in normal mode to reasonably guarantee service life.

- Overclocking mode brings higher frequencies and a corresponding increase in voltage. Running in overclocking mode for a long time may shorten the chip's service life, especially under high-temperature conditions.


To switch to "Normal Mode", simply add `#include "rk3588j.dtsi"` to the include references in the kernel device tree. The path is: kernel/arch/arm64/boot/dts/rockchip/OK3588-UP5-common.dtsi

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1788251825210_a1c0142b_67d0_4413_816b_cbbb955f7fa2.png)

The RK3588 commercial-grade SoM frequencies are as follows:

Based on the "Rockchip RK3588 Datasheet V1.7-20231117.pdf" manual

`Table 3-2 Recommended operating conditions`

| Maximum CPU A76 frequency | 2.2-2.4 GHz |
| :---: | :---: |
| Maximum CPU A55 frequency | 1.8 GHz |
| Maximum GPU frequency | 1 GHz |
| Maximum NPU frequency | 1 GHz |


### 1.3 Linux 6.1 System Software Resources
| **Chip or Device** | **Driver Path** | **Device Node** |
| --- | --- | --- |
| GPIO_LED | kernel/drivers/leds/leds-gpio.c | /sys/class/leds//brightness |
| GPIO_KEY | kernel/drivers/input/keyboard/gpio_keys.c | /dev/input/eventX |
| ADC_KEY | kernel/drivers/input/keyboard/adc-keys.c | /dev/input/eventX |
| ADC pin | kernel/drivers/iio/adc/rockchip_saradc.c | /sys/bus/iio/devices/iio:devic eX/in_voltageX_raw |
| I2C screen touch | kernel/drivers/input/touchscreen/edt-ft5x06.c kernel/drivers/input/touchscreen/goodix.c | /dev/input/eventX |
| RTC | kernel/drivers/rtc/rtc-rx8010.c                    kernel/drivers/rtc/rtc-pcf8563.c | /dev/rtcX |
| PMIC_RK806 | kernel/drivers/mfd/rk808.c | /sys/class/mfd/ |
| SPI | kernel/drivers/spi/spi-rockchip.c |  |
| UART | kernel/drivers/tty/serial/8250/8250_dw.c | /dev/ttySX |
| TF/SD | kernel/drivers/mmc/host/dw_mmc-rockchip.c | /dev/mmcblkXpY |
| EMMC | kernel/drivers/mmc/host/dw_mmc-rockchip.c | /dev/mmcblkXpY |
| CODEC_NAU8822 | kernel/sound/soc/rockchip/rockchip_multicodecs.c | /dev/snd/ |
| PCIE | kernel/drivers/pci/controller/pcie-rockchip.c |  |
| PCIe SSD | kernel/drivers/nvme/host/pci.c | /dev/nvmeXnYpZ |
| PCIe network card | kernel/drivers/net/ethernet/realtek/r8168/* | /sys/class/net/ethX |
| OV13855 | kernel/drivers/media/i2c/ov13855.c | /dev/videoX |
| HDMI_IN | kernel/drivers/media/platform/rockchip/hdmirx/rk_hdmirx.c | /dev/videoX |
| LCD controller | kernel/drivers/gpu/drm/rockchip/rockchip_drm_vop.c |  |
| MIPI_DSI | kernel/drivers/gpu/drm/drm_mipi_dsi.c | /dev/dri/cardX |
| HDMI screen | kernel/drivers/gpu/drm/rockchip/dw_hdmi-rockchip.c | /dev/dri/cardX |
| eDP screen | kernel/drivers/gpu/drm/rockchip/analogix_dp-rockchip.c | /dev/dri/cardX |
| DP screen | kernel/drivers/gpu/drm/rockchip/dw-dp.c | /dev/dri/cardX |
| RGB screen | kernel/drivers/gpu/drm/rockchip/rockchip_rgb.c | /dev/dri/cardX |
| Screen backlight | kernel/drivers/video/backlight/pwm_bl.c | /sys/class/backlight/backlight-*/brightness |
| PWM pin | kernel/drivers/pwm/pwm-rockchip.c | /sys/class/pwm/pwmchipX/pwmX/* |
| MAC driver | kernel/drivers/net/ethernet/stmicro/stmmac/dwmac-rk.c | /sys/class/net/ethX |
| RTL8211 PHY driver | kernel/drivers/net/phy/realtek.c | /sys/class/net/ethX |
| USB interface driver | kernel/drivers/phy/rockchip/phy-rockchip-inno-usb2.c kernel/drivers/usb/dwc3/core.c |  |
| USB flash drive storage | kernel/drivers/usb/storage/* | /dev/sd[a-z]X |
| USB Gadget | kernel/drivers/usb/gadget/* |  |
| USB mouse/keyboard | kernel/drivers/hid/usbhid/hiddev.c kernel/drivers/hid/usbhid/hid-core.c | /dev/input/eventX |
| USB screen touch | kernel/drivers/hid/hid-multitouch.c kernel/drivers/hid/hid-generic.c | /dev/input/eventX |
| USB network card chip | kernel/drivers/net/usb/r8152.c | /sys/class/net/ethX |
| USB serial chip | kernel/drivers/usb/serial/pl2303.c kernel/drivers/usb/serial/cp210x.c | /dev/ttyUSBX |
| USB camera | kernel/drivers/media/usb/uvc/uvc_v4l2.c | /dev/videoX |
| Watchdog | kernel/drivers/watchdog/dw_wdt.c | /dev/watchdogX |

## 2. Quick Start

### 2.1 Preparations Before Power-On
The OK3588 development board provides two system login methods: serial port login and network login. Hardware preparations before powering on the system:

+ 12V3A DC power cable
+ Type-C debug serial cable (the debug serial port on the development board is a Type-C USB interface; users can connect the development board to a PC with a USB-to-Type-C cable to check the board status)
+ Network cable (for SSH network login)
+ Screen: connect the screen according to the interfaces of the development board (to view the system display)

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1797305544788_3_1797312204085.png)

### 2.2 Installing the Debug Serial Port Driver
The debug serial port of the OK3588-UP5 platform uses a Type-C interface with an on-board USB-to-UART chip, so customers do not need to buy a USB-to-serial debug tool; it is extremely simple and convenient to use.

🛤️ Path: `User Materials\3-Tools\USB-to-Serial Driver.zip`

After extraction, double-click xrusbser_ver2200_installer.EXE; the following interface appears.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351313278_31e8cea1_be9a_4848_8e4b_9b8be76302a2.png)

Click "Next".

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351313373_06404340_7a23_43c8_9de1_666a73813f03.png)

Click "Finish".

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351313500_82519009_9258_4a29_8256_98d1b3d99ae8.png)

### 2.3 Serial Port Login
#### 2.3.1 Serial Connection Settings
**Note:**

+ **Hardware requirements: a Type-C cable is needed to connect the PC and the development board;**
+ **Software requirements: a terminal emulator must be installed on the Windows PC; there are many terminal programs, and you may use the serial terminal software you are familiar with;**
+ **Serial port settings: baud rate 115200, 8 data bits, 1 stop bit, no parity, no flow control;**
+ **The serial terminal automatically logs in as the root user; the password is root.**

The following uses the PuTTY terminal program as an example to introduce the serial login method:

1. First confirm the serial port number connected to the computer: check the serial port number in Device Manager, and use the port number actually recognized by the computer.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1718954727852_9c9b1c4a_e1c9_4599_b47f_7248258645a1.png)

2. Open PuTTY settings; set Serial line to the COM number used by the computer and select a baud rate of 115200.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351313651_00068a65_4382_44c2_8b0a_ba47a778411c.png)

3. After the above settings, you can enter the COM number used by the computer in Saved Sessions. The figure below uses COM42 as an example; save the settings, then when opening the serial port again simply select the saved port number and click "Open".

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351313721_43e7e2e6_0605_4661_ba93_536054545061.png)

#### 2.3.2 Serial Port Login
After the terminal software on the PC is configured, connect the PC and the development board with the serial cable, connect the power supply, and power on the board. The boot information can be seen in the terminal software.

The following boot information indicates a successful boot; press Enter to create a new command line:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351313823_daf9a2aa_5f22_4157_a731_677e65109b20.png)

### 2.4 Network Login
#### 2.4.1 Network Connection Test
**Note:**

+ **At the factory, the network card is configured with a static IP by default: 192.168.0.232. For how to change the permanent static IP, refer to the `Ethernet Configuration` test chapter; to change the temporary static IP, refer to the commands below;**

```bash
root@OK3588-UP5-buildroot:~# ifconfig eth0 192.168.0.232
```

+ **During the test, the computer and the development board must be on the same network segment.**

Before network login, first make sure the direct network connection between the computer and the development board is normal; you can use the ping command to test the connection status. The specific procedure is as follows:

1. Connect eth0 of the development board to the computer with a network cable and power on the board. After the kernel starts, the blue heartbeat LED on the SoM blinks; once the network card connected to the computer starts normally, its LED blinks rapidly, and the network connection can then be tested.
2. **Turn off the computer firewall (how to turn off the firewall is not described here; it is a general computer operation)**, press Win+R to open the Run window, enter cmd, and click OK.

​        ![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/Image_20261215141310.png) 

3. Use the ping command to test the network connection between the computer and the development board.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1718954728585_22cc0ffd_0558_45ae_90c2_d581345a261a.png)

If data is returned, the network connection is normal.

#### 2.4.2 SSH Server
**Note:**

+ **At the factory, the network card is configured with a static IP by default: 192.168.0.232. For how to change the static IP, refer to the `Ethernet Configuration` test chapter;**
+ **Log in as the root user; no password.**

Log in to the development board using SSH

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351314042_c79ad4a6_df3a_45d9_aace_66ffb640ffe9.png)

Click "Accept".

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351314112_3d3a708b_6763_4f34_b3bf_dd6f61ce786d.png)

After the window opens, enter the account root and the password root.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351314198_ae580892_f4f7_47d5_b731_914bd24c59cb.png)

#### 2.4.3 SFTP
🛤️ Path: `User Materials\3-Tools\FileZilla_3.24.0.0_win64-setup.exe`

The OK3588 development board supports the SFTP service and it is enabled automatically at startup. Once the IP address is set, the board can act as an SFTP server. The following describes how to transfer files with an FTP tool.

Install and open the FileZilla tool in Windows, then click to open the Site Manager.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1718954729099_282246fe_f588_46d3_b4ea_4c670fb661bc.png)

**Note:**

- **This function requires the development board to be connected with a network cable, and the host IP must be set to the same network segment as the client so that the host and client are on the same LAN. The username is root and the password is root (no password);**
-  **The following test uses the development board IP 192.168.0.232; modify it according to the actual situation.**

Once connected, the PC directory and the development board directory structure are displayed.

### 2.5 Screen Switching
The OK3588 supports multiple screen interfaces such as MIPI DSI, HDMI, eDP and DP, and supports simultaneous same-screen and different-screen display on four screens. Currently there are three screen switching control methods: dynamic control via the U-Boot menu, specification in the kernel device tree, and control via the DisplayHwConfig application.

The OK3588 contains 4 display controllers, i.e. 4 VPs, and supports up to 4 screens displayed simultaneously. The maximum resolution of VP0 is 7680x4320; VP1 4096x4320; VP2 4096x4320; VP3 2048x1080.

For the specific interface hardware corresponding to the display interfaces, refer to the interface figures in the **Development Board Introduction** chapter.

#### 2.5.1 Dynamic Control via the U-Boot Menu
With this method, screens can be switched on the basis of already supported screens without recompiling and reflashing.

During U-Boot auto-start, press `ctrl+c` in the serial terminal to bring up the control options:

```bash
Hit key to stop autoboot('CTRL+C'):  0
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
3:Change kernel loglevel( level 1 )
---------------------------------------------
```

Enter 2 in the terminal to enter the screen control submenu:

```bash
---------------------------------------------
hdmi0 and edp0 share same port, only one can be used.
hdmi1 and edp1 share same port, only one can be used.
only four VPs internally, so up to four interfaces can be activated
hdmi edp dp can only be displayed on VP0 or VP1 or VP2.
dsi0 dsi1 can only be displayed on VP2 or  VP3.
rgb can only be displayed on VP3.

Select  display
  0:Exit
  1: hdmi0 => VP0
  2: hdmi1 =>
  3: edp0  =>
  4: edp1  =>
  5: dp0   =>
  6: dp1   => VP1
  7: mipi0 => VP2
  8: mipi1 => VP3
  9: rgb   =>
  a: primary display  => MIPI0
  b: primary display resolution => 1920x1080p60
  c: display type => sync
---------------------------------------------
```

**Note: It is best not to set HDMI as the primary screen; hot-plugging HDMI after the system has booted causes the Qt application to exit.**

From the comments in the U-Boot menu, we can learn the rules of the U-Boot display menu settings:

```plain
1. hdmi0 and edp0 use the same port; only one of the two can be used at a time.
2. Hdmi1 and edp1 use the same port; only one of the two can be used at a time.
3. There are only four VPs internally, so at most four interfaces can be activated.
4. hdmi, edp and dp can only be displayed on VP0, VP1 or VP2.
5. dsi0 and dsi1 can only be displayed on VP2 or VP3.
6. rgb can only be displayed on VP3.
```

When setting the display, enter the number corresponding to a display interface and a VP will be assigned to that interface. Entering it again cycles through the VPs available to that port, or turns off the VP assigned to the port.

After making the selection, press the number 1 to perform a restart; the screen options set in the U-Boot stage take effect after the restart. Alternatively, after making the selection, press the reset key on the development board to restart, and they take effect after auto-start.

#### 2.5.2 Specification in the Kernel Device Tree
This method does not require a serial terminal; the system image defaults to the desired configuration, making it suitable for mass production. However, the device tree must be modified manually and the system image regenerated once.

**Note: This method has higher priority than U-Boot screen selection; after modifying the device tree, the U-Boot selection will not take effect.**

The device tree path is: `kernel/arch/arm64/boot/dts/rockchip/OK3588-UP5-common.dtsi` 

In the kernel source, open the device dtsi file and find the following node:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351314501_a0223b1d_a188_42f0_802f_0530a965c5ff.png)

This node is **disabled** by default; change it to okay to enable the node. Modify it according to the screen requirements.

**Parameter Description:**

| **Parameter** | **Meaning** |
| :---: | :---: |
| status | Describes the node status: disabled closes the node, okay enables the node |
| HDMI0 | Specifies the VP assigned to HDMI0 |
| HDMI1 | Specifies the VP assigned to HDMI1 |
| EDP0 | Specifies the VP assigned to EDP0 |
| EDP1 | Specifies the VP assigned to EDP1 |
| DP0 | Specifies the VP assigned to DP0 |
| DP1 | Specifies the VP assigned to DP1 |
| MIPI0 | Specifies the VP assigned to MIPI0 |
| MIPI1 | Specifies the VP assigned to MIPI1 |
| primary_display | Specifies the primary display |
| primary_display_resolution | Specifies the resolution used when HDMI is the primary display |
| disp_type | Specifies same-screen or different-screen display; same-screen display by default. |


You can change the setting parameters as needed; after saving, the image must be recompiled and generated.

Comment description of the node:

```bash
1. hdmi0 and edp0 use the same port; only one of the two can be used at a time.
2. Hdmi1 and edp1 use the same port; only one of the two can be used at a time.
3. There are only four VPs internally, so at most four interfaces can be activated.
4. hdmi, edp and dp can only be displayed on VP0, VP1 or VP2.
5. dsi0 and dsi1 can only be displayed on VP2 or VP3.
```

Therefore the optional parameters for HDMI0/1, EDP0/1 and DP0/1 are: "VP0", "VP", "VP2", "OFF".

The optional parameters for DP0/1 are: "VP2", "VP3".

The primary_display parameter depends on the display interface to which a VP is actually assigned.

The optional disp_type parameters are "sync" for same-screen display and "async" for different-screen display.

**Note:**

- **When modifying the device tree, follow the rules in the comments to avoid conflicts. The driver does not check whether the forlinx-control configuration complies with the rules; incorrect settings will cause display abnormalities;**

- **For display interfaces set to "OFF", they may be commented out, deleted or retained. Not all four VPs need to be set.**

**Setting Example**:

Assign VP0 to HDMI0 and VP1 to HDMI1; VP2 is unused. Set the primary display to HDMI0.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351314601_3eca831d_f0d3_4f4c_837c_d785119a3442.png)

After saving, recompile to generate the image.

### 2.6 Print Level Adjustment
The OK3588 supports dynamic control of the kernel print level through the U-Boot menu during the U-Boot stage.

#### 2.6.1 Dynamic Control via the U-Boot Menu
During U-Boot auto-start, press `ctrl+c` in the serial terminal to bring up the control options:

```bash
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
3:Change kernel loglevel( level 1 )
---------------------------------------------
```

The default kernel print level is 1; press the number 3 to set the kernel print level to 7:

```bash
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
3:Change kernel loglevel( level 7 )
---------------------------------------------
```

Press the number 1 to perform a restart.

### 2.7 eMMC Storage Partition Table

The table below shows the eMMC storage partition information of the Linux operating system (one block is 512 bits for calculation):

| **Partition Index** | **Name** | **Offset/block** | **Size/block** | **Content** |
| :---: | :---: | :---: | :---: | :---: |
| N/A | security | 0x00000000 | 0x00004000 | MiniLoaderAll.bin |
| 1 | uboot | 0x00004000 | 0x00002000 | uboot.img |
| 2 | env | 0x00006000 | 0x00002000 | env.img |
| 3 | misc | 0x00008000 | 0x00002000 | misc.img |
| 4 | boot | 0x0000a000 | 0x00020000 | boot.img |
| 5 | recovery | 0x0002a000 | 0x00040000 | recovery.img |
| 6 | logo | 0x0006a000 | 0x00010000 | logo.img |
| 7 | userdata | 0x0007a000 | 0x00400000 | userdata.img |
| 8 | rootfs | 0x0047a000 | 0x00040000 | rootfs.img |


Use the `fdisk -l` command on the development board to view partition sizes:

```bash
root@OK3588-UP5-buildroot:~# fdisk -l
Found valid GPT with protective MBR; using GPT

Disk /dev/mmcblk0: 120832000 sectors, 1656M
Logical sector size: 512
Disk identifier (GUID): b91c0000-0000-4504-8000-296c0000134b
Partition table holds up to 128 entries
First usable sector is 34, last usable sector is 120831966

Number  Start (sector)    End (sector)  Size Name
     1           16384           24575 4096K uboot
     2           24576           32767 4096K env
     3           32768           40959 4096K misc
     4           40960          172031 64.0M boot
     5          172032          434175  128M recovery
     6          434176          499711 32.0M logo
     7          499712         4694015 2048M userdata
     8         4694016       120831935 55.3G rootfs
```

Use the `df -Th` command on the development board to view partition sizes:

```bash
root@OK3588-UP5-buildroot:~# df -Th
Filesystem     Type      Size  Used Avail Use% Mounted on
/dev/root      ext4       55G  2.0G   51G   4% /
devtmpfs       devtmpfs  3.7G     0  3.7G   0% /dev
tmpfs          tmpfs     3.9G     0  3.9G   0% /dev/shm
tmpfs          tmpfs     1.6G  2.1M  1.6G   1% /run
tmpfs          tmpfs     3.9G  4.0K  3.9G   1% /tmp
/dev/mmcblk0p7 ext4      1.9G  284M  1.6G  16% /userdata
```

Use the `free -h` command on the development board to view memory size:

```bash
root@OK3588-UP5-buildroot:~# free -h
               total        used        free      shared  buff/cache   available
Mem:           7.7Gi       194Mi       7.3Gi       7.0Mi       196Mi       7.4Gi
Swap:             0B          0B          0B
```

### 2.8 System Shutdown
Generally, you can simply turn off the power. If there are operations such as data storage or function use, do not cut the power casually during the operation, otherwise files may be irreversibly damaged and the firmware will have to be reflashed. To ensure data is fully written, enter the `sync` command to complete data synchronization before turning off the power.

**Note: For products that users design based on the SoM, if an accidental power loss may cause an abnormal system shutdown, measures such as power-loss protection can be added to the design.**

## 3. GUI Function Test

The OK3588 platform provides very complete support for Qt, especially for multimedia-related classes such as video decoding and playback, camera, and video recording, all of which can achieve the best results by combining hardware encoding/decoding with OpenGL.

Qt version: `Qt5.15.11`

🛤️ Executable file path on the development board: `/usr/bin/*`

🛤️ Executable source path: `User Materials\5-Examples and Patches\qt_demos`

### 3.1 GUI Function Introduction
After the development board boots, the desktop is displayed as follows:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351316344_463429f7_4a31_4674_bad8_d8c902ce592c.png)

### 3.2 Hardware Decoding Experience
Click the desktop icon to open the video player `video player`

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351316425_0676a655_ce3d_46a8_b9de_5e48d636e8bc.png)

Click the application icon:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1789725290558_60bc6ab2_f7f2_4c66_b7a8_91fc85806450.png)

**Note: The directory containing the test video files is: /userdata/media/*.mp4**

### 3.3 OpenGL Test
The OK3588 supports OpenGL ES3.2; click the desktop icon to perform the OpenGL test

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351316606_01358464_aa36_4f36_9a07_0d3bd1d8398a.png)

Click the application icon:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351316684_672ffdbf_959f_46ca_ae9e_3fb01a47f498.png)

### 3.4 Music Playback Test
`musicplayer` is a simple audio test application that can be used to check whether the sound card works properly, and can also be used as a simple audio player.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1719278341970_5c6cd369_0684_4285_9340_adfa65217a71.png)

Click the application icon and the following interface appears

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351316756_28a3b672_db71_4ba2_8ae1_a6428a27311b.png)

Click the button in the lower left corner and select the test audio `/usrdata/piano2-CoolEdit.mp3`

If there is no sound, set the following parameters via the serial port:

```bash
root@OK3588-UP5-buildroot:~#  amixer -c rockchipnau8822 sset 'Headphone' 60% on
root@OK3588-UP5-buildroot:~# amixer -c rockchipnau8822 sset 'hp switch' on
```

**Note: The default sound card output is nau8822 output. To use HDMI output, use the following command on the serial port:**

```bash
root@OK3588-buildroot:~# gst-play-1.0 /userdata/piano2-CoolEdit.mp3 --audiosink="alsasink device=plughw:2,0"
```

To view the node corresponding to the sound card, use the command:

```bash
root@OK3588-UP5-buildroot:~# aplay -l
**** List of PLAYBACK Hardware Devices ****
card 1: rockchipnau8822 [rockchip-nau8822], device 0: dailink-multicodecs nau8822-hifi-0 [dailink-multicodecs nau8822-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
card 2: rockchiphdmi0 [rockchip-hdmi0], device 0: rockchip-hdmi0 i2s-hifi-0 [rockchip-hdmi0 i2s-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
card 3: rockchipdp1 [rockchip,dp1], device 0: rockchip,dp1 spdif-hifi-0 [rockchip,dp1 spdif-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
```

### 3.5 4G/5G Test
**Note: This test requires inserting a SIM card with Internet access; for the specific procedure, refer to the 4G/5G chapter of the Command-Line Function Tests in this manual.**

The `4G/5G` test program is used to test the OK3588 external 5G module (RM500U). Before the test, power off the development board, connect the 5G module, insert the SIM card, start the board and open the test application.

This test also supports the 4G module (EM05-CE). With the power off, insert the 4G module and SIM card; after powering on and the system starts, open the test application.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1719278342369_aae4c7ce_35ea_4a39_9d07_a58b76a04fb3.png)

After clicking the application icon:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351316868_c47e047e_04c1_4268_b83d_9c813f903b9b.png)

Click the connect button; the program automatically enters the dialing process and obtains the IP and sets DNS, etc. After waiting patiently for a few seconds, click the ping button to perform the test.

### 3.6 Network Configuration Test
The OK3588 can use the `Network` network configuration application to select between dhcp and static modes; static mode can configure the IP address, subnet mask, gateway and DNS.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351316939_e9ddaf90_0ee5_4931_9372_e65ecb79bc66.png)

Click the application icon:

The DHCP mode interface is as follows:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351317009_4286ad7a_c56a_408d_8ada_7de0be61d8ed.png)

Select DHCP, select the network card device to be configured in interface, check Enable below, and click Setting to restart the network and obtain an IP address automatically.

The STATIC mode interface is as follows:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351317142_0cb3af17_3fa0_4ec0_b6b1_71d7321c309f.png)

Select the network card device to be configured in interface, enter the IP to be set in the IP field, the subnet mask in the Netmask field, the gateway in the Gataway field, and DNS in the DNS field.

**Note: The IP and other information set in STATIC mode is saved to the relevant system configuration files, so the network information set here is used after every restart; for network information configured in DHCP mode this does not need to be considered, as an IP address is dynamically assigned at each restart.**

### 3.7 Browser Test
`DemoBrowser` is a simple and practical web browser. Make sure the network is available when using it, and make sure DNS is available before accessing the Internet. When the browser starts, it visits the official Forlinx Embedded website by default:

**Note: An abnormal time on the development board can cause certificate problems. When using the browser, do not turn off the power immediately, or use the sync command on the command line before turning off the power; otherwise the browser may exit abnormally and fail to run properly, which can only be resolved by reflashing.**

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351317260_e7c1248e_e6b3_4560_8e9a_57e446bfea36.png)

Click the application icon:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1718954745936_2b14cb7c_5b24_4d52_b285_03c603531ff6.png)

**Note: Click File->Quit at the top to exit the browser.**

### 3.8 Watchdog Test
`Watchdog` is an application used to test whether the watchdog function works properly

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351317433_94b90a68_9cef_44a3_8ec9_4fb0e2505c4f.png)

Click the application icon:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351317519_4e22b6e4_494e_4a39_b789_3a1a6158d282.png)

Check Feed dog and click the Start button; the watchdog function is then started and the program feeds the watchdog, so the system does not reboot under normal conditions;

Uncheck Feed dog and click the Start button; the watchdog function starts normally but the program does not feed the watchdog. About 5 s after clicking, the system reboots, indicating that the watchdog function works properly.

### 3.9 Keypad Test
`Keypad` is used to test whether the platform's built-in keys are available:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351317596_36ef4a69_0516_4fee_8d2b_f81dae4bdea8.png)

Click the application icon:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351317679_fc41b2e4_0eae_4806_9e73_57453a6e3e43.png)

The OK3588 platform configures the 4 physical keys V+, V-, HOME, MENU and ENTER by default as the volume+ key, volume- key, HOME key, MENU key and ENTER key. When a key is pressed, the corresponding key in the test application turns blue, indicating that the key function works properly.

### 3.10 RTC Test
With the `RTC` application, you can view and set the current system time:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351317762_d0889285_df9c_476d_a194_aa2c3378f0d1.png)

Click the application icon:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351317844_34ea013d_5a0d_459b_b7d3_fd22004a47eb.png)

In Manual mode you can set the desired time; after setting, click the apply button to complete the setting.

With the RTC backup battery installed, power off and restart the development board to confirm that the RTC clock setting succeeded.

### 3.11 UART Test
The `Terminal` application is a tool for testing the on-board UART interfaces of the OK3588.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351317916_32c9f1d5_a689_4d01_a745_a9f2bd72e2a4.png)

The schematic of the OK3588 carrier board shows 3 serial ports brought out: UART2, UART4 and UART9, of which UART2 is the debug serial port and UART9 is the 485 serial port. The default device names of UART4 and UART9 on the development board are ttyS4 and ttyS9 respectively. 

| **UART** | **Device Node** | **Description** |
| :---: | :---: | :---- |
| UART2 | /dev/ttyS2 | Debug serial port; cannot be used directly for this test. |
| UART5 | /dev/ttyS5 | RS485 |
| UART7 | /dev/ttyS7 | RS485 |
| UART9 | /dev/ttyS9 | TTL level, brought out on P3, can be used for testing. |


This test uses UART9 (ttyS9) and performs the serial port test in loopback mode. According to the development board schematic, short the TX and RX pins of UART9, corresponding to PIN20 and PIN22 respectively.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351317992_63c44538_d18b_4eff_b962_5e01900855a6.png)

After shorting, open the test program.

Click the settings on the right, select the serial port, baud rate and other parameters, and click apply. The parameters are set successfully. Then click the first button on the right to connect.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351318102_9494f664_8a1d_4c91_a594_37954c3f9783.jpg)

Click "1" on the keyboard to send automatically; because of the short, the received "1" is also displayed on the terminal.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351318256_8529a108_54ad_46a0_a218_67b19579034c.png)

### 3.13 Backlight Test
`BackLight` is the LCD backlight adjustment application:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351318382_8ae72085_54df_4385_aeda_a7e316314d4f.png)

Click the application icon:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351318551_d13dae64_3911_4853_bb99_2e285296067e.png)

Drag the slider in the interface to set the LCD backlight brightness. The minimum brightness in the APP is set to 5 and the maximum to 200. If the brightness you need is outside this range, adjust it on the command line or refer to `04_Command-Line Function Tests/LCD Backlight Adjustment Function`.

### 3.14 Ping Test
`Ping` is a GUI version of the commonly used network test command ping:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351318721_567f2723_b77d_49f5_b45a_a4c26d96eca8.png)

Click the application icon

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351318807_2f54cfb0_df02_4286_a1d4_391e8f7d4825.png)

Enter the target IP to ping in the hostname field; after clicking the ping key, the result field shows the ping result. Click stop to stop the ping test, and click clear to clear the information in result.

### 3.15 Same-Screen and Different-Screen Display
**Note:**

- **Same-screen display is the default; for different-screen display, change the disp_type attribute to async in the UBOOT menu;**
-  **In different-screen mode, if multiple displays are configured but no monitor is connected, the Qt display will appear on the adjacent screen; you need to detect in Qt whether a screen is connected.**

Click the desktop icon `QtMultScreen` to test multi-screen different-screen display.

Enable multiple screens according to the UBOOT menu configuration chapter, and set HDMI as the primary screen.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351318980_06679843_ea48_459c_9847_a444a7852570.png)

After clicking the "show" button, a window pops up on the other screen; the Qt window can be moved on the other screen with the mouse.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351319111_7cecfcea_40b5_46d5_b1e5_8835c8863570.png)

### 3.16 Database Test
`Sqlite` is the Sqlite database test application

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351319202_550cd790_6e32_4637_8db3_1b2eb54dfba9.png)

Click the application icon:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351319416_a5b2526d_fcdc_401c_a923_12b27e906621.png)

### 3.17 Tftp System Upgrade
 **Note:**

- **In the current version, the rootfs.img file for the upgrade cannot be larger than 1.6 GB;**
-  **tftp udp transfer is used, with port number 69;**

-  **Install the tftpd server tool Tftpd64.4.64.exe.**


🛤️ Installation package path: `User Materials/3-Tools/Tftpd64.4.64.exe`

Install and open Tftpd64.4.64.exe to perform the test

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351319583_e2fa93bc_924e_4aaa_83e0_872fd89bdb5a.png)

**CurrentDirectory**: select the path where the OK3588-UP5 partition firmware is stored.

**Server interfaces**: select the local IP address,

**Note: Please turn off the Windows firewall; customers should verify the tftp file download test themselves.**

1. Open the desktop `TftpUpdate` application

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1787727031662_55c533c0_e877_49eb_8535_40deadf7df4a.png)

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351320372_cb5508d6_34a6_46c0_9c41_92614e6c5650.png)

Fill it in according to the actual situation. Select the firmware to be updated.

Click `Tftp:Off` to change it to `Tftp:On`; restart the board.

The serial port print information is as follows:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351320656_ca522624_bf9d_4cbf_9126_1c4740d585b0.png)

### 3.18 UbootMenu
![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351320846_32399cad_be82_4786_9b9e_ba02cde099c4.png)

Click the application icon to enter:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1789725295581_0f06e653_50ba_4e80_86df_23e18431c64f.png)

### 3.19 Different-Screen Touch
Configure the OK3588 in different-screen mode and connect two MIPI displays; touching each MIPI screen does not affect the other.

**Note:**

- **This function is supported only when MIPI is set as the primary screen first;**
- **When HDMI0 is set as the primary screen and MIPI1 as the secondary screen, touching MIPI1 affects the primary screen.**

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351321180_01971e73_4b5f_4962_b944_b9c62ce98167.png)

## 4. Command Line Function Test

The OK3588-UP5 platform has a rich set of built-in command-line tools for users.

🛤️ Executable file path on the development board: `/usr/bin/*`

🛤️ Executable source path: `User Materials\5-Examples and Patches\cmd_demos`

### 4.1 System Information Query
To view the kernel version and hostname, enter the following command:

```bash
root@OK3588-UP5-buildroot:~# uname -a
Linux OK3588-UP5-buildroot 6.1.141 #1 SMP Fri Jul 17 18:02:14 HKT 2026 aarch64 GNU/Linux
```

To view environment variable information:

```bash
root@OK3588-UP5-buildroot:~# env
SHELL=/bin/bash
GST_V4L2_PREFERRED_FOURCC=NV12:YU12:NV16:YUY2
GST_VIDEO_CONVERT_PREFERRED_FORMAT=NV12:NV16:I420:YUY2
CHROMIUM_FLAGS=--enable-wayland-ime
GST_V4L2_USE_LIBV4L2=1
GST_INSPECT_NO_COLORS=1
EDITOR=/bin/vi
MALI_SCHED_RT_THREAD_PRIORITY=95
GST_DEBUG_NO_COLOR=1
PWD=/root
LOGNAME=root
HOME=/root
LANG=en_US.UTF-8
WESTON_DRM_PRIMARY=DSI-1
ADB_TCP_PORT=5555
LS_COLORS=rs=0:di=01;34:ln=01;36:mh=00:pi=40;33:so=01;35:do=01;35:bd=40;33;01:cd=40;
33;01:or=40;31;01:mi=00:su=37;41:sg=30;43:ca=00:tw=30;42:ow=34;42:st=37;44:ex=01;
32:*.tar=01;31:*.tgz=01;31:*.arc=01;31:*.arj=01;31:*.taz=01;31:*.lha=01;31:*.lz4=01;
31:*.lzh=01;31:*.lzma=01;31:*.tlz=01;31:*.txz=01;31:*.tzo=01;31:*.t7z=01;31:*.zip=01;
31:*.z=01;31:*.dz=01;31:*.gz=01;31:*.lrz=01;31:*.lz=01;31:*.lzo=01;31:*.xz=01;
31:*.zst=01;31:*.tzst=01;31:*.bz2=01;31:*.bz=01;31:*.tbz=01;31:*.tbz2=01;31:*.tz=01;
31:*.deb=01;31:*.rpm=01;31:*.jar=01;31:*.war=01;31:*.ear=01;31:*.sar=01;31:*.rar=01;
31:*.alz=01;31:*.ace=01;31:*.zoo=01;31:*.cpio=01;31:*.7z=01;31:*.rz=01;31:*.cab=01;
31:*.wim=01;31:*.swm=01;31:*.dwm=01;31:*.esd=01;31:*.avif=01;35:*.jpg=01;35:*.jpeg=01;
35:*.mjpg=01;35:*.mjpeg=01;35:*.gif=01;35:*.bmp=01;35:*.pbm=01;35:*.pgm=01;35:*.ppm=01;
35:*.tga=01;35:*.xbm=01;35:*.xpm=01;35:*.tif=01;35:*.tiff=01;35:*.png=01;35:*.svg=01;
35:*.svgz=01;35:*.mng=01;35:*.pcx=01;35:*.mov=01;35:*.mpg=01;35:*.mpeg=01;35:*.m2v=01;
35:*.mkv=01;35:*.webm=01;35:*.webp=01;35:*.ogm=01;35:*.mp4=01;35:*.m4v=01;35:*.mp4v=01;
35:*.vob=01;35:*.qt=01;35:*.nuv=01;35:*.wmv=01;35:*.asf=01;35:*.rm=01;35:*.rmvb=01;
35:*.flc=01;35:*.avi=01;35:*.fli=01;35:*.flv=01;35:*.gl=01;35:*.dl=01;35:*.xcf=01;
35:*.xwd=01;35:*.yuv=01;35:*.cgm=01;35:*.emf=01;35:*.ogv=01;35:*.ogx=01;35:*.aac=00;
36:*.au=00;36:*.flac=00;36:*.m4a=00;36:*.mid=00;36:*.midi=00;36:*.mka=00;36:*.mp3=00;
36:*.mpc=00;36:*.ogg=00;36:*.ra=00;36:*.wav=00;36:*.oga=00;36:*.opus=00;36:*.spx=00;
36:*.xspf=00;36:*~=00;90:*#=00;90:*.bak=00;90:*.old=00;90:*.orig=00;90:*.part=00;
90:*.rej=00;90:*.swp=00;90:*.tmp=00;90:*.dpkg-dist=00;90:*.dpkg-old=00;90:*.ucf-dist=00;90:*.ucf-new=00;90:*.ucf-old=00;90:*.rpmnew=00;90:*.rpmorig=00;90:*.rpmsave=00;90:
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
QT_IM_MODULE_CONFIG=child
XDG_RUNTIME_DIR=/var/run
USB_VENDOR_ID=0x2207
PLAYBIN2_PREFERRED_AUDIOSINK=pulsesink
PATH=/usr/bin:/usr/sbin
GST_V4L2SRC_MAX_RESOLUTION=3840x2160
GST_VIDEO_DECODER_QOS=0
_=/usr/bin/env
```

### 4.2 Frequency Scaling Test
**Note: The quad-core A55 corresponds to CPU0, CPU1, CPU2 and CPU3; the quad-core A76 corresponds to CPU4, CPU5, CPU6 and CPU7. This procedure uses CPU0 as an example; in practice CPU1, CPU2 and CPU3 change together, while operating CPU4, CPU5, CPU6 and CPU7 individually does not affect the others.**

1. All cpufreq governor types supported by the current kernel:

```bash
root@OK3588-UP5-buildroot:~# cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_available_governors
interactive conservative ondemand userspace powersave performance schedutil
```

Among them, userspace means user mode, in which other user programs are allowed to adjust the CPU frequency.

2. View the frequency steps supported by the current CPU:

```bash
root@OK3588-UP5-buildroot:~# cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_available_frequencies
408000 600000 816000 1008000 1200000 1296000 1416000 1608000 1704000
```

3. Set the current mode to user mode and change the frequency to 1704000:

```bash
root@OK3588-UP5-buildroot:~# echo userspace > /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor
root@OK3588-UP5-buildroot:~# echo 1704000 > /sys/devices/system/cpu/cpu0/cpufreq/scaling_setspeed
```

4. Check whether the frequency after modification is 1704000:

```bash
root@OK3588-UP5-buildroot:~# cat /sys/devices/system/cpu/cpu0/cpufreq/cpuinfo_cur_freq
1704000
```

**Note:**

- **The current command only configures the A55 cores; it does not configure frequency scaling for the A76 cores. For A76 core frequency scaling, refer to the frequency scaling test above;**
-  **To achieve the goal of downclocking, you must first downclock the A76 cores before lowering the A55 core frequency.**


```bash
root@OK3588-UP5-buildroot:~# cat /sys/devices/system/cpu/cpu0/cpufreq/cpuinfo_cur_freq
1704000
root@OK3588-UP5-buildroot:~# echo userspace > /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor
root@OK3588-UP5-buildroot:~# echo userspace > /sys/devices/system/cpu/cpu4/cpufreq/scaling_governor
root@OK3588-UP5-buildroot:~# echo userspace > /sys/devices/system/cpu/cpu6/cpufreq/scaling_governor
root@OK3588-UP5-buildroot:~# echo 1008000 > /sys/devices/system/cpu/cpu6/cpufreq/scaling_setspeed
root@OK3588-UP5-buildroot:~# echo 1008000 > /sys/devices/system/cpu/cpu4/cpufreq/scaling_setspeed
root@OK3588-UP5-buildroot:~# echo 1008000 > /sys/devices/system/cpu/cpu0/cpufreq/scaling_setspeed
root@OK3588-UP5-buildroot:~# cat /sys/devices/system/cpu/cpu0/cpufreq/cpuinfo_cur_freq
1008000
```

5. Forlinx provides a command for quickly switching to user mode; use the `setgovernor.sh` command:

```bash
root@OK3588-UP5-buildroot:~# cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_available_governors
interactive conservative ondemand userspace powersave performance schedutil
root@OK3588-UP5-buildroot:~# setgovernor.sh userspace
root@OK3588-UP5-buildroot:~# cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor
userspace
root@OK3588-UP5-buildroot:~# setgovernor.sh ondemand
root@OK3588-UP5-buildroot:~# cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor
ondemand
```

### 4.3 Temperature Test
View the temperature value

```bash
root@OK3588-UP5-buildroot:~# cat /sys/class/thermal/thermal_zone0/temp
44384
```

It can be seen that the CPU temperature is 44.3℃.

### 4.4 DDR Test
```bash
root@OK3588-UP5-buildroot:~# memory_bandwidth.sh
```

Taking the OK3588-UP5 as an example, the print information is as follows:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351323283_1ada25d7_ae48_4265_959d_143c709090b9.png)

The DDR write bandwidth of the OK3588-UP5 is about 4500M/s and the read bandwidth is about 7658M/s.

### 4.5 Keypad Test
Use the `fltest_keytest` command-line tool for the keypad test. Currently `fltest_keytest` supports testing 5 keys on the carrier board: VOL+ (KEY1), VOL- (KEY2), MENU (K1), ENTER (K2) and HOME (K3), with key codes 115, 114, 139, 28 and 158 respectively.

Execute the following command:

```bash
root@OK3588-UP5-buildroot:~# fltest_keytest
Available devices:
/dev/input/event2:    adc-keys
```

Now press and release the keys in sequence; the terminal may output the following:

```bash
key115 Presse
key115 Released
key114 Presse
key114 Released
key139 Presse
key139 Released
key28 Presse
key28 Released
key158 Presse
key158 Released
```

### 4.6 UART 485 Test
The schematic of the OK3588-UP5 platform carrier board shows 4 serial ports brought out: UART2, UART5, UART7 and UART9, of which UART2 is the debug serial port, UART5 and UART7 are 485 serial ports, and UART9 is a TTL serial port. 

| **UART** | **Device Node** | **Description** |
| --- | --- | --- |
| UART2 | /dev/ttyS2 | Debug serial port; cannot be used directly for this test |
| UART5 | /dev/ttyS5 | RS485 |
| UART7 | /dev/ttyS7 | RS485 |
| UART9 | /dev/ttyS9 | TTL level, brought out on P3, can be used for testing |

#### 4.6.1 UART Test

This test uses UART9 (ttyS9) and requires a loopback serial port test (connected with a jumper cap/DuPont wire). According to the development board schematic, short the RX and TX pins of UART9, corresponding to PIN20 and PIN22 respectively.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351323516_a4685384_f9f9_4d21_bf44_15b326eaa448.png)

After shorting, open the test program.

```bash
root@OK3588-UP5-buildroot:~# fltest_uarttest -d /dev/ttyS9
Welcome to uart test
Send test data:
forlinx_uart_test.1234567890...
Read Test Data finished,Read:
forlinx_uart_test.1234567890...
```

If the serial port prints the above content after execution, the serial communication is basically normal.

#### 4.6.2 485 Interface Test
The test uses the two RS485 interfaces UART5 and UART7 to test against each other. Before the test, connect the A and B pins of the two RS485 interfaces, A to A and B to B. The carrier board connectors of the two RS485 interfaces are as follows: UART5 corresponds to PIN2 and PIN3 of P29, and UART7 corresponds to PIN2 and PIN3 of P31:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786350641605_1c00da47_70d5_4d40_b0a4_550bab994775.png)

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786350641683_b4fbae59_b991_4a32_98dc_17f92dce00ed.png)

Use two terminals to log in to the development board: one is the UART0 debug port, the other uses SSH login.

1. Start receive monitoring in the serial terminal

```bash
root@OK3588-UP5-buildroot:~# cat /dev/ttyS7 &
[1] 1182
```

2. Send data from the SSH terminal

```bash
root@OK3588-UP5-buildroot:~# echo asdsa > /dev/ttyS5
asdsa                 
```

3. Observe the serial terminal

```bash
root@OK3588-UP5-buildroot:~# asdsa                     // Data received by the serial terminal
```

4. Reverse test: start receiving in the SSH terminal

```bash
root@OK3588-UP5-buildroot:~# cat /dev/ttyS5 &
[1] 1182
```

5. Send from the serial terminal

```bash
root@OK3588-UP5-buildroot:~# echo asdsa > /dev/ttyS7
```

6. Observe the SSH terminal

```bash
root@OK3588-UP5-buildroot:~# asdsa                    // Data received by the SSH terminal
```

### 4.7 Watchdog Test
The watchdog is a function frequently used in embedded systems. The device node of the watchdog in the OK3588-UP5 is `/dev/watchdog`. This test provides two test programs; users can choose one according to the actual situation.

Start the watchdog, set the reset time to 10 s, and feed the watchdog periodically

Using `fltest_watchdog`, this command opens the watchdog and feeds it, so the system does not reboot

```bash
root@OK3588-UP5-buildroot:~# fltest_watchdog
Watchdog Ticking Away!
```

When `ctrl+c` is used to end the test program, feeding stops and the watchdog remains open, so the system resets after 10 s;

If you do not want a reset, enter the command to close the watchdog within 10 s after ending the program:

```bash
root@OK3588-UP5-buildroot:~# fltest_watchdog -d
Watchdog card disabled.
```

Start the watchdog, set the reset time to 10 s, and do not feed it

Execute `flteset_watchdogrestart`; this command opens the watchdog but does not feed it, so the system reboots after 10 s.

```bash
root@OK3588-UP5-buildroot:~# fltest_watchdogrestart
Restart after 10 seconds
```

### 4.8 RTC Function Test
**Note: Before testing the RTC, make sure a coin cell battery is installed on the board and the battery voltage is normal.**

The RTC test mainly uses the `date` and `hwclock` tools to set the software and hardware clocks, and tests whether the software clock reads the RTC clock in sync when the board is powered off and on again.

Set the software time.

```bash
root@OK3588-UP5-buildroot:~# date -s "2025-10-27 10:05:02"		
Mon Oct 27 10:05:02 CST 2025
```

Synchronize the software time to the hardware time.

```bash
root@OK3588-UP5-buildroot:~# hwclock -wu						
```

Display the hardware time

```bash
root@OK3588-UP5-buildroot:~# hwclock -r							
Mon Oct 27 10:05:10 2025  0.000000 seconds
```

Then power the board off and on again; after entering the system, read the system time and you can see that the time has been synchronized.

```bash
root@OK3588-UP5-buildroot:~# date
Mon Oct 27 10:06:01 CST 2025
```

### 4.9 USB Test
The OK3588-UP5 supports one USB2.0 and one USB3.0 interface. Users can connect a USB mouse, USB keyboard, USB flash drive or other devices to any on-board USB HOST interface, and hot-plugging of these devices is supported. Here, mounting a USB flash drive is used as an example. Currently USB flash drives up to 32 GB have been tested; those above 32 GB have not been tested.

The terminal prints information about the USB flash drive; since there are many kinds of USB flash drives, the displayed information may vary.

#### 4.9.1 USB Flash Drive Test
1. After the development board boots, connect a USB flash drive to the USB host interface of the development board.

Enter the following command to view the kernel print

```bash
root@OK3588-UP5-buildroot:/# dmesg | tail -10
```

Serial port information:

```bash
[   92.800361] usb 5-1: USB disconnect, device number 2
[   98.572633] usb 5-1: new high-speed USB device number 3 using ehci-platform
[   98.730787] usb 5-1: New USB device found, idVendor=346d, idProduct=5678, bcdDevice= 2.00
[   98.730794] usb 5-1: New USB device strings: Mfr=1, Product=2, SerialNumber=3
[   98.730797] usb 5-1: Product: Disk 2.0
[   98.730800] usb 5-1: Manufacturer: USB
[   98.730802] usb 5-1: SerialNumber: 2201121206579328262
[   98.731092] usb-storage 5-1:1.0: USB Mass Storage device detected
[   98.731385] usb-storage 5-1:1.0: Quirks match for vid 346d pid 5678: 520
[   98.731519] scsi host0: usb-storage 5-1:1.0
```

2. View the mount directory:

```bash
root@OK3588-UP5-buildroot:~# mount | grep "sda1"
/dev/sda1 on /run/media/sda1 type vfat (rw,relatime,gid=6,fmask=0007,dmask=0007,allow_utime=0020,codepage=936,iocharset=utf8,shortname=mixed,errors=remount-ro)
```

It can be seen that /run/media/sda1 is the mount path of the USB storage device.

3. View the contents of the USB flash drive:

```bash
root@OK3588-UP5-buildroot:~# ls -l /run/media/sda1/
total 524304384
drwxr-xr-x  2 root root     16384 Nov 26  2021 'System Volume Information'
-rwxr-xr-x  1 root root 524288000 Aug  2 15:09  test
```

4. Write test; the write speed depends on the specific storage device:

```bash
root@OK3588-UP5-buildroot:~# dd if=/dev/zero of=/run/media/sda1/test bs=1M count=500 conv=fsync
500+0 records in
500+0 records out
524288000 bytes (524 MB, 500 MiB) copied, 28.1033 s, 18.7 MB/s
```

5. Read test:

**Note: To ensure accurate data, restart the development board and then test the read speed again.**

```bash
root@OK3588-UP5-buildroot:~# dd if=/run/media/sda1/test of=/dev/null bs=1M iflag=direct
500+0 records in
500+0 records out
524288000 bytes (524 MB, 500 MiB) copied, 21.5043 s, 24.4 MB/s
```

6. After using the USB flash drive, use `umount` to unmount it before removing it

```bash
root@OK3588-UP5-buildroot:~# umount /run/media/sda1
```

**Note: Exit the USB flash drive mount path before unplugging or plugging the drive.**

#### 4.9.2 USB Mouse Test
Connect a USB mouse to the USB interface of the OK3588-UP5 platform and enter the following command to view the kernel print

```bash
root@OK3588-UP5-buildroot:/# dmesg | tail -10
```

The print information is as follows:

```bash
[  100.167482] FAT-fs (sda1): utf8 is not a recommended IO charset for FAT filesystems, filesystem will be case sensitive!
[  100.171233] FAT-fs (sda1): Volume was not properly unmounted. Some data may be corrupt. Please run fsck.
[  243.358813] usb 5-1: USB disconnect, device number 3
[  276.902129] usb 6-1: new low-speed USB device number 2 using ohci-platform
[  277.129962] usb 6-1: New USB device found, idVendor=09da, idProduct=8736, bcdDevice= 1.01
[  277.129977] usb 6-1: New USB device strings: Mfr=1, Product=2, SerialNumber=0
[  277.129984] usb 6-1: Product: USB Mouse
[  277.129989] usb 6-1: Manufacturer: SIGMACHIP
[  277.137456] input: SIGMACHIP USB Mouse as /devices/platform/fc8c0000.usb/usb6/6-1/6-1:1.0/0003:09DA:8736.0001/input/input9
[  277.194321] hid-generic 0003:09DA:8736.0001: input,hidraw0: USB HID v1.10 Mouse [SIGMACHIP USB Mouse] on usb-fc8c0000.usb-1/input0
```

An arrow cursor now appears on the screen; the mouse can be used normally.

When the USB mouse is unplugged, enter the following command to view the kernel print

```bash
root@OK3588-UP5-buildroot:/# dmesg | tail -5
```

The serial terminal prints the following:

```bash
[  277.129984] usb 6-1: Product: USB Mouse
[  277.129989] usb 6-1: Manufacturer: SIGMACHIP
[  277.137456] input: SIGMACHIP USB Mouse as /devices/platform/fc8c0000.usb/usb6/6-1/6-1:1.0/0003:09DA:8736.0001/input/input9
[  277.194321] hid-generic 0003:09DA:8736.0001: input,hidraw0: USB HID v1.10 Mouse [SIGMACHIP USB Mouse] on usb-fc8c0000.usb-1/input0
[  309.874386] usb 6-1: USB disconnect, device number 2
```

The arrow cursor disappears from the screen and the mouse has been removed successfully.

### 4.10 Screen Backlight Adjustment
The backlight brightness setting range is (0—200); 200 is the highest brightness and 0 turns off the backlight. After connecting a MIPI screen to mipi dsi0, power on and boot. After entering the system, enter the following commands in the terminal for the backlight test.

View the types that support backlight adjustment

```bash
root@OK3588-UP5-buildroot:~# ls /sys/class/backlight/
backlight-dsi0  backlight-edp1
```

The following uses dsi0 as an example:

+ View the current screen backlight value:

```bash
root@OK3588-UP5-buildroot:~# cat /sys/class/backlight/backlight-dsi0/brightness
200
```

+ Turn off the backlight:

```bash
root@OK3588-UP5-buildroot:~# echo 0 > /sys/class/backlight/backlight-dsi0/brightness
```

+ Turn on the backlight:

```bash
root@OK3588-UP5-buildroot:~# echo 200 > /sys/class/backlight/backlight-dsi0/brightness
```

### 4.11 TF Card Test
**Note: The SD card mount directory is `/run/media/`; hot-plugging is supported, and FAT32, exFAT, ext4 and other formats are currently supported.**

1. Insert the TF card into the TF card slot on the carrier board of the development board and enter the following command

```bash
root@OK3588-UP5-buildroot:~# dmesg | tail -10
```

Under normal conditions the following information is printed

```bash
[  402.220373] dwmmc_rockchip fe2c0000.mmc: Successfully tuned phase to 260
[  402.220382] mmc1: new ultra high speed SDR104 SDHC card at address 59b4
[  402.220742] mmcblk1: mmc1:59b4 SDU1  14.8 GiB
[  402.221588]  mmcblk1: p1
[  402.433397] FAT-fs (mmcblk1p1): utf8 is not a recommended IO charset for FAT filesystems, filesystem will be case sensitive!
[  402.452127] FAT-fs (mmcblk1p1): Volume was not properly unmounted. Some data may be corrupt. Please run fsck.
[  407.962695] mmc1: card 59b4 removed
[  409.799149] mmc_host mmc1: Bus speed (slot 0) = 400000Hz (slot req 400000Hz, actual 400000HZ div = 0)
[  410.604212] dwmmc_rockchip fe2c0000.mmc: Unexpected CMD11 timeout
[  410.616840] mmc1: Skipping voltage switch
```

2. View the mount directory:

```bash
root@OK3588-UP5-buildroot:~# mount | grep "mmcblk1p1"
/dev/mmcblk1p1 on /run/media/mmcblk1p1 type vfat (rw,relatime,gid=6,fmask=0007,dmask=0007,allow_utime=0020,codepage=936,iocharset=utf8,shortname=mixed,errors=remount-ro)
```

3. Write test:

```bash
root@OK3588-UP5-buildroot:~# dd if=/dev/zero of=/run/media/mmcblk1p1/test bs=1M count=500 conv=fsync
500+0 records in
500+0 records out
524288000 bytes (524 MB, 500 MiB) copied, 29.8505 s, 17.6 MB/s
```

4. Read test:

**Note: To ensure accurate data, restart the development board and then test the read speed again.**

```bash
root@OK3588-UP5-buildroot:~# dd if=/run/media/mmcblk1p1/test of=/dev/null bs=1M
500+0 records in
500+0 records out
524288000 bytes (524 MB, 500 MiB) copied, 7.93527 s, 66.1 MB/s
```

5. After using the TF card, use umount to unmount the TF card before ejecting it

```bash
root@OK3588-UP5-buildroot:~# umount /run/media/mmcblk1p1
```

**Note: Exit the TF card mount path before unplugging or plugging the TF card.**

### 4.12 eMMC Test
The eMMC of the OK3588-UP5 platform runs in HS400 mode with a 200 MHz clock by default. The following briefly tests the eMMC read/write speed, taking the ext4 file system as an example.

First, view the current storage information of the development board:

```bash
root@OK3588-UP5-buildroot:~# memInfo.sh
-------------------------------------------------------------
Memory Information
-------------------------------------------------------------

               total        used        free      shared  buff/cache   available
Mem:         8044968      191376     7651788        7568      201804     7763124
Swap:              0           0           0

Filesystem      Size  Used Avail Use% Mounted on
/dev/root        55G  1.4G   51G   3% /
devtmpfs        3.7G     0  3.7G   0% /dev
tmpfs           3.9G     0  3.9G   0% /dev/shm
tmpfs           1.6G  2.1M  1.6G   1% /run
tmpfs           3.9G  4.0K  3.9G   1% /tmp
/dev/mmcblk0p7  1.9G  284M  1.6G  16% /userdata
```

Write test:

```bash
root@OK3588-UP5-buildroot:~# dd if=/dev/zero of=/test bs=1M count=500 conv=fsync
500+0 records in
500+0 records out
524288000 bytes (524 MB, 500 MiB) copied, 2.77809 s, 189 MB/s
```

Read test:

**Note: To ensure accurate data, restart the development board and then test the read speed again.**

```bash
root@OK3588-UP5-buildroot:~# dd if=/test of=/dev/null bs=1M
500+0 records in
500+0 records out
524288000 bytes (524 MB, 500 MiB) copied, 2.10588 s, 249 MB/s
```

### 4.13 Ethernet Configuration
The OK3588-UP5 has two on-board Gigabit network cards. When a network cable is connected, eth0 is configured with a static IP by default at the factory and eth1 is not set.

#### 4.13.1  Network Card Information View 
1. Use the ifconfig command to view network card information

```bash
root@OK3588-UP5-buildroot:~# ifconfig
eth0      Link encap:Ethernet  HWaddr 6A:64:D1:D6:C4:30
          inet addr:192.168.0.232  Bcast:192.168.0.255  Mask:255.255.255.0
          inet6 addr: fd43:8ff2:374:0:6864:d1ff:fed6:c430/64 Scope:Global
          inet6 addr: fda2:e684:2119:0:6864:d1ff:fed6:c430/64 Scope:Global
          inet6 addr: fd5d:4c21:e8f4:0:6864:d1ff:fed6:c430/64 Scope:Global
          inet6 addr: fe80::6864:d1ff:fed6:c430/64 Scope:Link
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:585 errors:0 dropped:0 overruns:0 frame:0
          TX packets:61 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:49304 (48.1 KiB)  TX bytes:5598 (5.4 KiB)
          Interrupt:72

lo        Link encap:Local Loopback
          inet addr:127.0.0.1  Mask:255.0.0.0
          inet6 addr: ::1/128 Scope:Host
          UP LOOPBACK RUNNING  MTU:65536  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)
```

2. Use the ethtool command to view network card link status, speed, duplex, auto-negotiation and other information.

```bash
root@OK3588-UP5-buildroot:~# ethtool eth0
Settings for eth0:
        Supported ports: [ TP    MII ]
        Supported link modes:   10baseT/Half 10baseT/Full
                                100baseT/Half 100baseT/Full
                                1000baseT/Full
        Supported pause frame use: Symmetric Receive-only
        Supports auto-negotiation: Yes
        Supported FEC modes: Not reported
        Advertised link modes:  10baseT/Half 10baseT/Full
                                100baseT/Half 100baseT/Full
                                1000baseT/Full
        Advertised pause frame use: Symmetric Receive-only
        Advertised auto-negotiation: Yes
        Advertised FEC modes: Not reported
        Link partner advertised link modes:  10baseT/Full
                                             100baseT/Full
                                             1000baseT/Full
        Link partner advertised pause frame use: No
        Link partner advertised auto-negotiation: Yes
        Link partner advertised FEC modes: Not reported
        Speed: 1000Mb/s
        Duplex: Full
        Auto-negotiation: on
        master-slave cfg: preferred slave
        master-slave status: slave
        Port: MII
        PHYAD: 1
        Transceiver: external
        Supports Wake-on: ug
        Wake-on: d
        Current message level: 0x0000003f (63)
                               drv probe link timer ifdown ifup
        Link detected: yes
```

#### 4.13.2 Setting a Static IP Address
**Note: **

- **This method sets a fixed network IP. After using this method, it is normal if the network card obtains the corresponding network IP. If ping fails, pay attention to the problem of multiple network cards on the same network segment under Linux; configure routes according to the scenario requirements, or simply use different network segments by default;**
- **The OK3588-UP5 has two on-board Gigabit network cards, eth0 and eth1; the default IP of eth0 is 192.168.0.232.**

```bash
root@OK3588-UP5-buildroot:/# vi /etc/systemd/network/10-eth0.network  // Open the configuration file
[Match]
Name=eth0
KernelCommandLine=!root=/dev/nfs
[Network]
Address=192.168.0.232/24
Gateway=192.168.0.1
DNS=114.114.114.114
```

+ Name is used to specify the network card whose IP is to be fixed.
+ Address is used to specify the IP address to be fixed.
+ Gateway is used to specify the gateway.
+ DNS is used to specify the domain name resolution server.

After the settings are complete, restart the network service

```bash
root@OK3588-UP5-buildroot:~# systemctl restart systemd-networkd
```

#### 4.13.3 Obtaining a Dynamic IP Address
**Note: This method sets eth1 to obtain an IP automatically. To use eth0, simply set the Name field to eth0.**

```bash
root@OK3588-UP5-buildroot:~# vi /etc/systemd/network/10-eth1.network   	  // Open the configuration file
[Match]
Name=eth1
KernelCommandLine=!root=/dev/nfs
[Network]
DHCP=yes
```

After the settings are complete, restart the network service

```bash
root@OK3588-UP5-buildroot:~# systemctl restart systemd-networkd
```

#### 4.13.4 Test Network Performance
🛤️ Path: `User Materials/3-Tools/iperf3.21_64.zip`

Extract iperf3.21_64.zip to any path on the PC and enter the iperf3.21_64\iperf3.21 directory.

On the PC, enter the directory containing iperf3.exe, hold Shift and right-click the mouse, select "Open PowerShell window here", and execute the .\iperf3.exe -s command.

```bash
PS C:\Users\Administrator\iperf use\iperf-3.1.3-win64> .\iperf3.exe -s
-----------------------------------------------------------
Server listening on 5201
-----------------------------------------------------------
Accepted connection from 192.168.0.232, port 51612
[  5] local 192.168.0.100 port 5201 connected to 192.168.0.232 port 51620
[ ID] Interval           Transfer     Bandwidth
[  5]   0.00-1.00   sec   113 MBytes   948 Mbits/sec
[  5]   1.00-2.00   sec   113 MBytes   949 Mbits/sec
[  5]   2.00-3.00   sec   113 MBytes   949 Mbits/sec
[  5]   3.00-4.00   sec   113 MBytes   949 Mbits/sec
[  5]   4.00-5.00   sec   113 MBytes   949 Mbits/sec
[  5]   5.00-6.00   sec   113 MBytes   949 Mbits/sec
[  5]   6.00-7.00   sec   113 MBytes   949 Mbits/sec
[  5]   7.00-8.00   sec   113 MBytes   949 Mbits/sec
[  5]   8.00-9.00   sec   113 MBytes   949 Mbits/sec
[  5]   9.00-10.00  sec   113 MBytes   949 Mbits/sec
[  5]  10.00-10.00  sec   197 KBytes   768 Mbits/sec
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bandwidth
[  5]   0.00-10.00  sec  0.00 Bytes  0.00 bits/sec                  sender
[  5]   0.00-10.00  sec  1.11 GBytes   949 Mbits/sec                  receiver
-----------------------------------------------------------
Server listening on 5201
-----------------------------------------------------------
```

Traffic test on the development board:

```bash
root@OK3588-UP5-buildroot:~# iperf3 -c 192.168.0.100 -i 1 -t 10	// 192.168.0.100 is the IP address of the PC
Connecting to host 192.168.0.100, port 5201
[  5] local 192.168.0.232 port 51620 connected to 192.168.0.100 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]   0.00-1.00   sec   114 MBytes   953 Mbits/sec    0    220 KBytes
[  5]   1.00-2.00   sec   113 MBytes   950 Mbits/sec    0    220 KBytes
[  5]   2.00-3.00   sec   113 MBytes   948 Mbits/sec    0    220 KBytes
[  5]   3.00-4.00   sec   113 MBytes   950 Mbits/sec    0    220 KBytes
[  5]   4.00-5.00   sec   113 MBytes   948 Mbits/sec    0    220 KBytes
[  5]   5.00-6.00   sec   113 MBytes   950 Mbits/sec    0    220 KBytes
[  5]   6.00-7.00   sec   113 MBytes   949 Mbits/sec    0    220 KBytes
[  5]   7.00-8.00   sec   113 MBytes   950 Mbits/sec    0    220 KBytes
[  5]   8.00-9.00   sec   113 MBytes   949 Mbits/sec    0    220 KBytes
[  5]   9.00-10.00  sec   113 MBytes   949 Mbits/sec    0    220 KBytes
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-10.00  sec  1.11 GBytes   950 Mbits/sec    0             sender
[  5]   0.00-10.00  sec  1.11 GBytes   949 Mbits/sec                  receiver

iperf Done.
```

The traffic speed of the eth0 Gigabit network card is tested at about 950 MBits/sec, which meets the network test performance requirements.

### 4.14 WIFI Test
**Note: Because network environments differ, configure the settings according to the actual situation when testing WIFI.**

The OK3588-UP5 platform supports two types of WIFI/Bluetooth combo modules: AW-XM458 and AW-CM276MA.

**Note: At any given time, only one mode (STA mode or AP mode) is supported; running STA mode and AP mode simultaneously is not supported.**

WiFi module installation method:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1789961065646_ee54c90a_14ab_45d1_91c2_657f0e2f7eb5.png)

### 4.14.1 STA Mode
Before using the wifi function, configure it with the following steps:

1. Assume the WIFI hotspot SSID is forlinx and the password is 123456.

Enter the following commands in the development board terminal:

```bash
root@OK3588-UP5-buildroot:~# fltest_wifi.sh -i mlan0 -s forlinx  -p 123456
killall: dnsmasq: no process killed
wifi mlan0
ssid forlinx
pasw 123456
waiting...
try to connect again...
udhcpc: started, v1.37.0
udhcpc: broadcasting discover
udhcpc: broadcasting discover
udhcpc: broadcasting select for 10.10.21.153, server 10.10.23.254
udhcpc: lease of 10.10.21.153 obtained from 10.10.23.254, lease time 1800
deleting routers
adding dns 119.29.29.29
adding dns 114.114.114.114
Finshed!
```

In the commands above,

| **Parameter** |                         **Meaning**                          |
| :-----------: | :----------------------------------------------------------: |
|      -i       | Parameters differ for different wifi modules; specifies the WIFI device name |
|      -s       |         The actual wifi hotspot name to connect to.          |
|      -P       | The following parameter Password refers to the password of the actual wifi hotspot to connect to; if the hotspot has no password, write NONE after -p. |


2. Check whether the external network can be pinged by entering the following command in the terminal:

```bash
root@OK3588-UP5-buildroot:~# ping www.forlinx.com
PING s-526319.gotocdn.com (211.149.226.120) 56(84) bytes of data.
64 bytes from 211.149.226.120: icmp_seq=1 ttl=53 time=32.2 ms
64 bytes from 211.149.226.120: icmp_seq=2 ttl=53 time=34.0 ms
64 bytes from 211.149.226.120: icmp_seq=3 ttl=53 time=33.5 ms
64 bytes from 211.149.226.120: icmp_seq=4 ttl=53 time=36.4 ms
64 bytes from 211.149.226.120: icmp_seq=5 ttl=53 time=33.5 ms
64 bytes from 211.149.226.120: icmp_seq=6 ttl=53 time=33.5 ms
64 bytes from 211.149.226.120: icmp_seq=7 ttl=53 time=36.2 ms
64 bytes from 211.149.226.120: icmp_seq=8 ttl=53 time=36.4 ms

--- s-526319.gotocdn.com ping statistics ---
8 packets transmitted, 8 received, 0% packet loss, time 13358ms
rtt min/avg/max/mdev = 32.204/34.447/36.408/1.518 ms
```

To stop, press Ctrl+C. If the ping succeeds, the network is now available for normal use

#### 4.14.2 AP Mode
**Before using the hotspot function, first connect and configure the Ethernet port and make sure it can access the Internet.**

1. Configure the hotspot

```bash
root@OK3588-UP5-buildroot:~# fltest_hostapd.sh
uap0: interface state ENABLED->DISABLED
uap0: AP-STA-DISCONNECTED a6:04:03:96:22:dd
uap0: AP-DISABLED
uap0: CTRL-EVENT-TERMINATING
nl80211: deinit ifname=uap0 disabled_11b_rates=0
root@OK3588-UP5-buildroot:~# uap0: interface state UNINITIALIZED->ENABLED
uap0: AP-ENABLED
uap0: STA a6:04:03:96:22:dd IEEE 802.11: authenticated
uap0: STA a6:04:03:96:22:dd IEEE 802.11: associated (aid 1)
uap0: AP-STA-CONNECTED a6:04:03:96:22:dd
uap0: STA a6:04:03:96:22:dd WPA: pairwise key handshake completed (WPA)
uap0: EAPOL-4WAY-HS-COMPLETED a6:04:03:96:22:dd
uap0: STA a6:04:03:96:22:dd WPA: group key handshake completed (WPA)
```

WIFI hotspot name: OK3588_WIFI_2.4G_AP

WIFI hotspot password: 12345678

A mobile phone can now connect to this hotspot and access the Internet.

### 4.15 Playback/Recording Test
OK3588-UP5 provides the NAU88C22YG chip, with one standard 3.5 mm audio jack (P38) and two PH2.0-2PS white connectors (P36, P37). It can drive an 8Ω speaker with a maximum output power of 1 W. Before the playback test, plug prepared headphones into the headphone jack, or plug a speaker into the corresponding connector on the carrier board for testing.

#### 4.15.1 HDMI Audio Playback
1. View the playback sound card

```bash
root@OK3588-UP5-buildroot:~# aplay -l
**** List of PLAYBACK Hardware Devices ****
card 1: rockchipnau8822 [rockchip-nau8822], device 0: dailink-multicodecs nau8822-hifi-0 [dailink-multicodecs nau8822-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
card 2: rockchiphdmi0 [rockchip-hdmi0], device 0: rockchip-hdmi0 i2s-hifi-0 [rockchip-hdmi0 i2s-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
card 3: rockchipdp1 [rockchip,dp1], device 0: rockchip,dp1 spdif-hifi-0 [rockchip,dp1 spdif-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
```

2. Play audio over HDMI

```bash
root@OK3588-UP5-buildroot:/# gst-play-1.0 /userdata/piano2-CoolEdit.mp3 --audiosink="alsasink device=plughw:rockchiphdmi0,0"
```

#### 4.15.2 SPKOUT Audio Playback
1. View the playback sound card

```bash
root@OK3588-UP5-buildroot:~# aplay -l
**** List of PLAYBACK Hardware Devices ****
card 1: rockchipnau8822 [rockchip-nau8822], device 0: dailink-multicodecs nau8822-hifi-0 [dailink-multicodecs nau8822-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
card 2: rockchiphdmi0 [rockchip-hdmi0], device 0: rockchip-hdmi0 i2s-hifi-0 [rockchip-hdmi0 i2s-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
card 3: rockchipdp1 [rockchip,dp1], device 0: rockchip,dp1 spdif-hifi-0 [rockchip,dp1 spdif-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
```

2. Set playback parameters

```bash
root@OK3588-UP5-buildroot:~# amixer -c rockchipnau8822 sset 'Headphone' 60% on
root@OK3588-UP5-buildroot:~# amixer -c rockchipnau8822 sset 'hp switch' on
```

3. Play audio over SPKOUT

```bash
root@OK3588-UP5-buildroot:~# gst-play-1.0 /userdata/piano2-CoolEdit.mp3 --audiosink="alsasink device=plughw:rockchipnau8822,0"
```

Plug headphones into the SPKOUT connector to hear the audio.

#### 4.15.3 MIC Input
1. View the recording sound card

```bash
root@OK3588-UP5-buildroot:~# arecord -l
**** List of CAPTURE Hardware Devices ****
card 0: rockchiphdmiin [rockchip,hdmiin], device 0: rockchip,hdmiin i2s-hifi-0 [rockchip,hdmiin i2s-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
card 1: rockchipnau8822 [rockchip-nau8822], device 0: dailink-multicodecs nau8822-hifi-0 [dailink-multicodecs nau8822-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
```

2. Record with the MIC

```bash
root@OK3588-UP5-buildroot:~# arecord -D hw:rockchipnau8822,0 -d 5 -f cd -t wav test1.wav
Recording WAVE 'test1.wav' : Signed 16 bit Little Endian, Rate 44100 Hz, Stereo
```

3. Play the MIC recording

```bash
root@OK3588-UP5-buildroot:~# aplay test1.wav
Playing WAVE 'test1.wav' : Signed 16 bit Little Endian, Rate 44100 Hz, Stereo
```

#### 4.15.4 HDMI IN Audio Test
Insert the PC HDMI cable into the HDMI RX connector and play sound on the PC; the following uses loopback mode for the test:

1. Record the HDMI input audio

```bash
root@OK3588-UP5-buildroot:~# arecord -D hw:rockchiphdmiin,0 -d 3 -f cd -t wav test1.wav
```

2. Play the recorded audio over HDMI output

```bash
root@OK3588-UP5-buildroot:~# aplay  -D hw:rockchiphdmi0,0 -f cd test1.wav
```

3. HDMI IN → HDMI OUT real-time loopback test

```bash
root@OK3588-UP5-buildroot:/userdata# arecord -D plughw:rockchiphdmiin,0 -f S16_LE -r 44100 -c 2 --buffer-size=2048 --period-size=1024 | aplay -D plughw:rockchiphdmi0,0 --buffer-size=2048 --period-size=1024
Recording WAVE 'stdin' : Signed 16 bit Little Endian, Rate 44100 Hz, Stereo
Playing WAVE 'stdin' : Signed 16 bit Little Endian, Rate 44100 Hz, Stereo
```

### 4.16 4G Quectel EM05-CE Module Test
The OK3588-UP5 supports the 4G module EM05-CE. Connect the 4G module and insert the SIM card before starting the development board, then start the board.

**Note: During the test, pay attention to the SIM insertion direction (there is a silkscreen mark on the carrier board), connect the antenna, and use a Micro SIM card for the test.**

4G module installation method:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1789961140861_6683c426_04a8_4324_bfd5_4549d9e5abb1.png)

SIM card type:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351323644_1bdf754b_81f3_4d53_b7f8_fd8160e1c052.jpg)

SIM card insertion direction:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1789961156904_b283468a_30ec_4f71_ade6_4900091432c6.png)

1. After the module is connected and the development board and module are powered on, use the lsusb command to view the USB status

```bash
root@OK3588-UP5-buildroot:~# lsusb
Bus 005 Device 001: ID 1d6b:0002 Linux 6.1.141 ehci_hcd EHCI Host Controller
Bus 003 Device 001: ID 1d6b:0001 Linux 6.1.141 ohci_hcd Generic Platform OHCI controller
Bus 002 Device 002: ID 04b4:6502
Bus 001 Device 001: ID 1d6b:0002 Linux 6.1.141 xhci-hcd xHCI Host Controller
Bus 006 Device 001: ID 1d6b:0003 Linux 6.1.141 xhci-hcd xHCI Host Controller
Bus 004 Device 001: ID 1d6b:0001 Linux 6.1.141 ohci_hcd Generic Platform OHCI controller
Bus 002 Device 003: ID 2c7c:0125 Quectel EM05-CN   // VID and PID of EM05
Bus 002 Device 001: ID 1d6b:0002 Linux 6.1.141 ehci_hcd EHCI Host Controller
```

2. View the device nodes

```bash
root@OK3588-UP5-buildroot:~# ls /dev/ttyUSB*
/dev/ttyUSB0  /dev/ttyUSB1  /dev/ttyUSB2  /dev/ttyUSB3
```

3. Once the device is recognized successfully, the dial-up Internet test can be performed.

```bash
root@OK3588-UP5-buildroot:~# quectelCM &
[1] 1320
root@OK3588-buildroot:~# [01-24_22:46:46:004] Quectel_QConnectManager_Linux_V1.6.0.24
[01-24_22:46:46:004] Find /sys/bus/usb/devices/5-1 idVendor=0x2c7c idProduct=0x125, bus=0x005, dev=0x002
[01-24_22:46:46:005] Auto find qmichannel = /dev/cdc-wdm0
[01-24_22:46:46:005] Auto find usbnet_adapter = wwan0
[01-24_22:46:46:005] netcard driver = qmi_wwan, driver version = 6.1.118
[01-24_22:46:46:005] Modem works in QMI mode
[01-24_22:46:46:007] cdc_wdm_fd = 7
[01-24_22:46:46:091] Get clientWDS = 5
[01-24_22:46:46:124] Get clientDMS = 1
[01-24_22:46:46:155] Get clientNAS = 2
[01-24_22:46:46:187] Get clientUIM = 1
[01-24_22:46:46:219] Get clientWDA = 1
[01-24_22:46:46:251] requestBaseBandVersion EM05CNFDR08A03M1G_ND
[01-24_22:46:46:379] requestGetSIMStatus SIMStatus: SIM_READY
[01-24_22:46:46:411] requestGetProfile[1] 3gnet///0
[01-24_22:46:46:444] requestRegistrationState2 MCC: 460, MNC: 1, PS: Attached, DataCap: LTE
[01-24_22:46:46:476] requestQueryDataCall IPv4ConnectionStatus: DISCONNECTED
[01-24_22:46:46:476] ifconfig wwan0 0.0.0.0
[01-24_22:46:46:478] ifconfig wwan0 down
[01-24_22:46:46:538] requestSetupDataCall WdsConnectionIPv4Handle: 0x86d1b800
[01-24_22:46:46:667] ifconfig wwan0 up
[01-24_22:46:46:670] busybox udhcpc -f -n -q -t 5 -i wwan0
udhcpc: started, v1.36.1
udhcpc: broadcasting discover
udhcpc: broadcasting select for 10.98.203.144, server 10.98.203.145
udhcpc: lease of 10.98.203.144 obtained from 10.98.203.145, lease time 7200
[01-24_22:46:46:836] deleting routers
[01-24_22:46:46:849] adding dns 202.99.160.68
[01-24_22:46:46:849] adding dns 202.99.166.4
```

4. Ping domain name test

```bash
root@OK3588-UP5-buildroot:~# ping -I wwan0 www.forlinx.com -c 3
PING s-526319.gotocdn.com (211.149.226.120) from 10.98.203.144 wwan0: 56(84) bytes of data.
64 bytes from 211.149.226.120: icmp_seq=1 ttl=50 time=312 ms
64 bytes from 211.149.226.120: icmp_seq=2 ttl=50 time=200 ms
64 bytes from 211.149.226.120: icmp_seq=3 ttl=50 time=81.7 ms

--- s-526319.gotocdn.com ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 8841ms
rtt min/avg/max/mdev = 81.694/197.930/312.431/94.205 ms
```

### 4.17 5G Quectel RM500U-5G Module Test
OK3588-UP5 supports the 5G module RM500U. Connect the 5G module and insert the SIM card before starting the development board, then start the board.

**Note: During the test, pay attention to the SIM card insertion direction (there is a silkscreen mark on the carrier board), connect the antenna, and use a Micro SIM card for the test.**

5G module installation method:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1789961190638_e767e261_bd05_4f0a_9910_3a044a8169fc.png)

SIM card type:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351323827_78a7d0fc_bc3c_4e55_ba5b_c21edb9bb4b5.jpg)

SIM card installation method:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1789961254014_c1ec7fe6_c2bd_41c7_a1d3_49adda88a3be.png)

1. After the module is connected and the development board and module are powered on, use the lsusb command to view the USB status

```bash
root@OK3588-UP5-buildroot:~# lsusb
Bus 005 Device 001: ID 1d6b:0002 Linux 6.1.141 ehci_hcd EHCI Host Controller
Bus 003 Device 001: ID 1d6b:0002 Linux 6.1.141 ehci_hcd EHCI Host Controller
Bus 002 Device 002: ID 04b4:6500
Bus 001 Device 001: ID 1d6b:0002 Linux 6.1.141 xhci-hcd xHCI Host Controller
Bus 006 Device 001: ID 1d6b:0001 Linux 6.1.141 ohci_hcd Generic Platform OHCI controller
Bus 004 Device 001: ID 1d6b:0001 Linux 6.1.141 ohci_hcd Generic Platform OHCI controller
Bus 002 Device 003: ID 2c7c:0900 Quectel RM500U-CNV   // RM500U 5G module node
Bus 002 Device 001: ID 1d6b:0003 Linux 6.1.141 xhci-hcd xHCI Host Controller
Bus 003 Device 002: ID 04b4:6502
```

2. View the device nodes

```bash
root@OK3588-UP5-buildroot:~# ls /dev/ttyUSB*
/dev/ttyUSB0  /dev/ttyUSB1  /dev/ttyUSB2  /dev/ttyUSB3  /dev/ttyUSB4
```

3. Once the device is recognized successfully, the dial-up Internet test can be performed.

```bash
root@OK3588-UP5-buildroot:~# quectelCM &
[1] 1357
root@OK3588-buildroot:~# [01-24_22:54:18:540] Quectel_QConnectManager_Linux_V1.6.0.24
[01-24_22:54:18:540] Find /sys/bus/usb/devices/2-1 idVendor=0x2c7c idProduct=0x900, bus=0x002, dev=0x002
[01-24_22:54:18:541] Auto find qmichannel = /dev/ttyUSB2
[01-24_22:54:18:541] Auto find usbnet_adapter = eth2
[01-24_22:54:18:541] netcard driver = cdc_ncm, driver version = 6.1.118
[01-24_22:54:18:541] Modem works in ECM_RNDIS_NCM mode
[01-24_22:54:18:543] atc_fd = 7
[01-24_22:54:18:544] AT> ATE0Q0V1
[01-24_22:54:18:553] AT< OK
[01-24_22:54:19:553] AT> AT+QCFG="NAT",1
[01-24_22:54:19:571] AT< OK
[01-24_22:54:19:571] AT> AT+QCFG="usbnet"
[01-24_22:54:19:575] AT< +QCFG: "usbnet",5
[01-24_22:54:19:575] AT< OK
[01-24_22:54:19:575] AT> AT+QNETDEVCTL=?
[01-24_22:54:19:575] AT< +QNETDEVCTL: (1-8),(0-3),(0,1)
[01-24_22:54:19:575] AT< OK
[01-24_22:54:19:576] AT> AT+CGREG=2
[01-24_22:54:19:578] AT< OK
[01-24_22:54:19:578] AT> AT+QNETDEVSTATUS=?
[01-24_22:54:19:579] AT< +QNETDEVSTATUS: (1-8)
[01-24_22:54:19:579] AT< OK
[01-24_22:54:19:579] AT> AT+CGMR
[01-24_22:54:19:580] AT< RM500UCNVAAR03A06M2G_01.001.01.001
[01-24_22:54:19:580] AT< OK
[01-24_22:54:19:580] AT> AT+CPIN?
[01-24_22:54:19:581] AT< +CPIN: READY
[01-24_22:54:19:581] AT< OK
[01-24_22:54:19:581] AT> AT+QCCID
[01-24_22:54:19:582] AT< +QCCID: 89860124801390444928
[01-24_22:54:19:582] AT< OK
[01-24_22:54:19:582] requestGetICCID 89860124801390444928
[01-24_22:54:19:582] AT> AT+CIMI
[01-24_22:54:19:583] AT< 460013273321298
[01-24_22:54:19:583] AT< OK
[01-24_22:54:19:583] requestGetIMSI 460013273321298
[01-24_22:54:19:583] AT> AT+COPS=3,0;+COPS?;+COPS=3,1;+COPS?;+COPS=3,2;+COPS?
[01-24_22:54:19:587] AT< +COPS: 0,0,"CHN-UNICOM",7
[01-24_22:54:19:590] AT< +COPS: 0,1,"CUCC",7
[01-24_22:54:19:594] AT< +COPS: 0,2,"46001",7
[01-24_22:54:19:594] AT< OK
[01-24_22:54:19:594] AT> AT+QNETDEVSTATUS=1
[01-24_22:54:19:662] AT< +CME ERROR: 3
[01-24_22:54:19:662] requestQueryDataCall err=0, call_state=1
[01-24_22:54:19:662] ifconfig eth2 0.0.0.0
[01-24_22:54:19:667] ifconfig eth2 down
[01-24_22:54:19:672] AT> AT+QNETDEVCTL=1,1,0
[01-24_22:54:19:916] AT< OK
[01-24_22:54:19:916] AT> AT+QNETDEVSTATUS=1
[01-24_22:54:19:983] AT< +QNETDEVSTATUS: 10.152.154.83,255.255.255.0,10.152.154.1,,202.99.160.68,202.99.166.4,2408:841e:52e0:8e25:1884:a2db:f42c:dd27,,,,2408:8888:0000:8888:0000:0000:0000:0008,2408:8899:0000:8899:0000:0000:0000:0008
[01-24_22:54:19:983] AT< OK
[01-24_22:54:19:983] requestSetupDataCall err=0
[01-24_22:54:19:983] AT> AT+QNETDEVSTATUS=1
[01-24_22:54:20:042] AT< +QNETDEVSTATUS: 10.152.154.83,255.255.255.0,10.152.154.1,,202.99.160.68,202.99.166.4,2408:841e:52e0:8e25:1884:a2db:f42c:dd27,,,,2408:8888:0000:8888:0000:0000:0000:0008,2408:8899:0000:8899:0000:0000:0000:0008
[01-24_22:54:20:042] AT< OK
[01-24_22:54:20:042] requestGetIPAddress 10.152.154.83
[01-24_22:54:20:042] requestGetIPAddress err=0
[01-24_22:54:20:043] AT> AT+QNETDEVSTATUS=1
[01-24_22:54:20:118] AT< +QNETDEVSTATUS: 10.152.154.83,255.255.255.0,10.152.154.1,,202.99.160.68,202.99.166.4,2408:841e:52e0:8e25:1884:a2db:f42c:dd27,,,,2408:8888:0000:8888:0000:0000:0000:0008,2408:8899:0000:8899:0000:0000:0000:0008
[01-24_22:54:20:118] AT< OK
[01-24_22:54:20:118] requestQueryDataCall err=0, call_state=2
[01-24_22:54:20:118] ifconfig eth2 up
[01-24_22:54:20:123] busybox udhcpc -f -n -q -t 5 -i eth2
udhcpc: started, v1.36.1
udhcpc: broadcasting discover
udhcpc: broadcasting select for 192.168.42.2, server 192.168.42.1
udhcpc: lease of 192.168.42.2 obtained from 192.168.42.1, lease time 86400
```

4. Ping domain name test

```bash
root@OK3588-UP5-buildroot:~# ping -I usb0 www.forlinx.com -c 3
PING s-526319.gotocdn.com (211.149.226.120) from 192.168.42.2 eth2: 56(84) bytes of data.
[01-24_22:49:20:156] AT> AT+QNETDEVSTATUS=1
64 bytes from 211.149.226.120: icmp_seq=1 ttl=52 time=922 ms
64 bytes from 211.149.226.120: icmp_seq=2 ttl=52 time=60.1 ms
64 bytes from 211.149.226.120: icmp_seq=3 ttl=52 time=60.0 ms

--- s-526319.gotocdn.com ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 9644ms
```

### 4.18 RKNPU Test
The Linux file system already contains rknpu2 examples; the following uses `mobilenet_v1.rknn` as an example for the test:

```bash
root@OK3588-UP5-buildroot:~# /usr/bin/rknn_common_test /usr/share/model/RK3588/mobilenet_v1.rknn /usr/share/model/dog_224x224.jpg
rknn_api/rknnrt version: 2.3.2 (429f97ae6b@2025-04-09T09:09:27), driver version: 0.9.8
model input num: 1, output num: 1
input tensors:
  index=0, name=input, n_dims=4, dims=[1, 224, 224, 3], n_elems=150528, size=150528, fmt=NHWC, type=INT8, qnt_type=AFFINE, zp=0, scale=0.007812
output tensors:
  index=0, name=MobilenetV1/Predictions/Reshape_1, n_dims=2, dims=[1, 1001, 0, 0], n_elems=1001, size=2002, fmt=UNDEFINED, type=FP16, qnt_type=AFFINE, zp=0, scale=1.000000
custom string:
Begin perf ...
   0: Elapse Time = 2.84ms, FPS = 352.11
---- Top5 ----
0.884766 - 156
0.054016 - 155
0.003677 - 205
0.002974 - 284
0.000189 - 285
```

Test command analysis:

```bash
/usr/bin/rknn_common_test									# Test demo
/usr/share/model/RK3588/mobilenet_v1.rknn 					# rknn model
/usr/share/model/dog_224x224.jpg						    # Image to recognize
```

The test uses a lightweight image classification network and describes the library version for calling RKNPU and the input (output) tensors. For the mapping between class IDs and class names, refer to the labels.txt file of mobelnet_v1. The final TOP5 classification results mean:

```bash
----Confidence---------Class ID----------------Corresponding ImageNet class
    88.5%			 156                  Borzoi
    5.4%             155                  Shih-Tzu
    0.37%            205                  Labrador Retriever
    0.30%            284                  Siamese Cat
    0.02%            285                  Egyptian Cat
```

The inference result considers it 88.5% likely to be a Borzoi.

The image used in this test is as follows:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351323939_ccdaa89c_93c7_476f_81d8_5d66fff0f3a6.jpg)

### 4.19 Type-C Test
The OK3588-UP5 has 2 Type-C interfaces with automatic HOST/DEVICE mode detection. Device mode can be used for flashing, ADB file transfer and debugging; Host mode accepts ordinary USB devices.

#### 4.19.1 Host Mode
Connect a USB flash drive and view the insertion information.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351324030_7a686b8d_e65c_48f4_b1ba_19a43dd2aecf.png)

#### 4.19.2 Device Mode
Connect the Type-C0 interface of the development board to a PC with a USB data cable; the development board is recognized by the PC as a slave device. You can interact with it or transfer files via ADB.

🛤️ Path: `User Materials/3-Tools/platform-tools-latest-windows.zip`

Extract platform-tools-latest-windows.zip to any path on the PC and enter the platform-tools-latest-windows/platform-tools directory.

Hold Shift and right-click the mouse, then select "Open a command window here".

Use the adb shell command to interact with the development board:

```bash
PS C:\platform-tools-latest-windows\platform-tools> adb shell
root@OK3588-UP5-buildroot:/# ls
bin               crond.pid     etc     info   linuxrc     mnt   rockchip-test  sbin  system  userdata  vendor
boot              crond.reboot  home    lib    lost+found  opt   root           srv   test    usr
busybox.fragment  dev           ictest  lib64  media       proc  run            sys   tmp     var
root@OK3588-UP5-buildroot:/# exit
logout
```

Use the adb push or adb pull command to transfer files:

```bash
C:\platform-tools-latest-windows\platform-tools> adb push iperf3.exe /root
iperf3.exe: 1 file pushed. 25.5 MB/s (468748 bytes in 0.017s)
```

```bash
C:\platform-tools-latest-windows\platform-tools> adb pull /root/iperf3.exe ./
/root/iperf3.exe: 1 file pulled. 25.7 MB/s (468748 bytes in 0.017s)
```

### 4.20 PCIE Test
The OK3588-UP5 board has one PCIE2.0X2 interface and two PCIE 3.0 x2 interfaces

Insert the PCIe module into the PCIe slot of the carrier board before powering on the system. After power-on and boot, lspci shows that the corresponding device has been enumerated successfully.

```bash
root@OK3588-UP5-buildroot:~# lspci
00:00.0 PCI bridge: Rockchip Electronics Co., Ltd RK3588 (rev 01)
01:00.0 Non-Volatile memory controller: Realtek Semiconductor Co., Ltd. RTS5765DL NVMe SSD Controller (DRAM-less) (rev 01)
```

Since there are many types of PCIe devices, some may not be supported by the kernel by default and the corresponding device driver needs to be added and compiled manually.

Taking a PCIe SSD as an example, ls /dev shows the following nvme nodes:

```bash
root@OK3588-UP5-buildroot:~# ls /dev/nvme0*
/dev/nvme0 /dev/nvme0n1 /dev/nvme0n1p1
```

View the mount directory

```bash
root@OK3588-UP5-buildroot:~# ls /run/media/
nvme0n1p1
```

Write test:

```bash
root@OK3588-UP5-buildroot:~# dd if=/dev/zero of=/run/media/nvme0n1p1/test bs=1M count=100 conv=fsync
100+0 records in
100+0 records out
104857600 bytes (105 MB, 100 MiB) copied, 0.295438 s, 355 MB/s
```

Read test:

 **Note: To ensure accurate data, restart the development board and then test the read speed again.**

```bash
root@OK3588-UP5-buildroot:~# dd if=/run/media/nvme0n1p1/test of=/dev/null bs=1M
100+0 records in
100+0 records out
104857600 bytes (105 MB, 100 MiB) copied, 0.161351 s, 650 MB/s
```

### 4.21 SQLite3 Test
SQLite3 is a lightweight database and an ACID-compliant relational database management system with low resource usage. The OK3588-UP5 development board has sqlite3 version 3.44.2 ported to it.

```bash
root@OK3588-UP5-buildroot:~# sqlite3
SQLite version 3.44.2 2023-11-24 11:41:44
Enter ".help" for usage hints.
Connected to a transient in-memory database.
Use ".open FILENAME" to reopen on a persistent database.
sqlite> create table tbl1 (one varchar(10), twwo smallint);	      // Create the tbl1 table
sqlite> insert into tbl1 values('hello!',10);	                    // Insert data hello!|10 into the tbl1 table
sqlite> insert into tbl1 values('goodbye',20);	                  // Insert data goodbye|20 into the tbl1 table
sqlite> select * from tbl1;	                                      // Query the contents of the tbl1 table
hello!|10
goodbye|20
sqlite> delete from tbl1 where one = 'hello!';	                  // Delete data
sqlite> select * from tbl1;	                                      // Query the contents of the tbl1 table
goodbye|20
sqlite> .quit			                                                // Exit the database (or use the .exit command)
```

### 4.22 ADC Test
The OK3588-UP5 development board provides 8 ADC channels; an adjustable resistor is connected to the saradc2, saradc3 and saradc4 channels. saradc2 is selected for the test. The ADC pin hardware diagram is shown below; input voltage is applied to pin 1 of P12. The chip currently uses a 1.8 V reference voltage corresponding to the 12-bit ADC maximum value of 4096.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351324209_550aa7aa_19be_4dc3_a210_b86f0e68fe89.png)

Corresponding relationship:

| **GPADC_A** | **saradc2** |
| :---: | :---: |
| **GPADC_B** | **saradc3** |
| **GPADC_C** | **saradc4** |


**Test adjustable resistor values:**

```bash
root@OK3588-UP5-buildroot:~# cat /sys/bus/iio/devices/iio:device0/in_voltage2_raw
3207
```

### 4.23 SPI Test

The schematic of the OK3588-UP5 platform carrier board shows two SPI interfaces brought out: SPIA and SPIB. The default device names of SPIA and SPIB on the development board are spidev0.0 and spidev1.0 respectively. 

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351324281_e40ad1e8_afac_4bf7_81f9_08bb0dc449fc.png)

**After shorting, open the test program.**

```bash
root@OK3588-UP5-buildroot:~# fltest_spidev_test -D /dev/spidev0.0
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

### 4.24 CAN Test
The OK3588-UP5 platform has one CAN bus interface. CAN wiring: connect the CAN H terminal to the H terminal of the other CAN device; connect the CAN L terminal to the L terminal of the other CAN device; connect the CAN GND terminal to the GND terminal of the other CAN device.

Short CAN0 to CAN0 of the other CAN device and execute the following commands in the development board terminal

1. Set CAN0 with a baud rate of 500K.

```bash
root@OK3588-UP5-buildroot:/# ip link set can0 down
root@OK3588-UP5-buildroot:~# ip link set can0 type can bitrate 50000
root@OK3588-UP5-buildroot:~# ifconfig can0 up
```

2. CAN0 of this device acts as the server (the server executes the following commands first):

```bash
root@OK3588-UP5-buildroot:~# candump can0&
[1] 1253
```

3. CAN0 of the other device acts as the client (the client sends data):

```bash
root@OK3588-UP5-buildroot:~# cansend can0 123#1122334aabbccd  	   \\Send standard frame
root@OK3588-UP5-buildroot:~# cansend can0 00895441#1122334aabbccd  \\Send extended frame
```

4. The server device receives the data:

```bash
root@OK3588-UP5-buildroot:~#   can0  123   [7]  11 22 33 4A AB BC CD
  can0  00895441   [7]  11 22 33 4A AB BC CD
```

### 4.25 Sleep/Wake Test
The OK3588-UP5 platform supports sleep and wake-up.

Short-press the power key (KEY3); the effect is as follows:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351324374_782d98eb_6e06_405a_aadd_1d3d5ac0385f.png)

Short-press the power key (KEY3) again to wake up:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351324469_49c92d1d_60b4_41aa_92a2_b6cc1f617ad9.png)

### 4.26 Adding a Startup Script
#### 4.26.1 Temporarily Adding a Startup Script
1. Create a startup script in the `/etc/init.d/` directory

```bash
root@OK3588-UP5-buildroot:~# cat /etc/forlinx.sh
#! /bin/sh
# env

# user command

exit 0
```

Save and exit

2. Restart the board to verify

#### 4.26.2 Adding a Startup Script in the Flashed Image
For the startup function you want to implement, modify the file at the source path `buildroot/board/rockchip/common/base/etc/forlinx.sh`, then recompile, repackage and flash the image.

### 4.27 Boot LOGO Replacement

The OK3588-UP5 supports replacing a custom boot LOGO directly without compiling the image.

Put logo.bmp for the uboot stage and logo_kernel.bmp for the kernel stage onto a USB flash drive (the same image can be used for both stages); the images used in the example:

480x272 (resolutions may differ), bit depth: 24 (bit depth must be the same). Insert the USB flash drive into a USB interface of the OK3588.

```bash
root@OK3588-UP5-buildroot:~# cd /run/media/sda1/
root@OK3588-UP5-buildroot:/run/media/sda1# ls
logo.bmp   logo_kernel.bmp
```

Then execute the following command to flash the LOGO into the system

```bash
root@OK3588-UP5-buildroot:~# cat logo.bmp > logo.img
root@OK3588-UP5-buildroot:~# truncate -s %512 logo.img
root@OK3588-UP5-buildroot:~# cat logo_kernel.bmp >> logo.img
root@OK3588-UP5-buildroot:~# dd if=logo.img of=/dev/mmcblk0p6
1531+1 records in
1531+1 records out
783926 bytes (784 kB, 766 KiB) copied, 0.0710316 s, 11.0 MB/s
root@OK3588-UP5-buildroot:~# sync
root@OK3588-UP5-buildroot:~# reboot
```

After restarting, you will find that the LOGO has been replaced.

5. OK3588-UP5 Encoding Decoding Test

### 5.1 Encoding/Decoding Function Introduction
The application-layer software for the audio and video part of the OK3588-UP5 platform uses GStreamer and supports hardware encoding/decoding. All examples in this section are based on GStreamer commands. If you need a player with a graphical interface, you can also use the Qt multimedia classes, which likewise support hardware encoding/decoding; see the Qt test chapter.

The OK3588-UP5 platform contains a Video Processing Unit (VPU) that supports hardware encoding/decoding of the following video formats:

**Video decoding:** H264, H265, VP8, VP9, etc., up to 8K@60fps

**Video encoding:** H264, H.265, up to 8K@30fps

Hardware encoding/decoding parameter table of the OK3588 platform:

| **Video Decoder** | **Format** | **Profile** | **Resolution** | **Frame rate** |
| :---: | :---: | :---: | :---: | :---: |
|  | H.265 | main 10 | 7680x4320 | 60 fps |
|  | H.264 | main 10 | 7680x4320 | 30 fps |
|  | VP9 | Profile 0/2 | 7680x4320 | 60 fps |
|  | VP8 | version2 | 1920x1080 | 60 fps |
|  | VC1 |  | 1920x1080 | 60 fps |
|  | MPEG-2 |  | 1920x1080 | 60 fps |
|  | MPEG-1 |  | 1920x1080 | 60 fps |
|  | H.263 |  | 720x576 | 60 fps |
| Video Encoder | H.264 | BP/MP/HP@level4.2 | 7680x4320 | 30 fps |
|  | H.265 | MP@level4.1 | 7680x4320 | 30 fps |

### 5.2 Audio and Video Playback Experience

#### 5.2.1 Playing Video and Audio with the gst-play Player
Gplay is an audio/video player implemented on GStreamer. It automatically selects suitable plugins for audio/video playback based on the hardware, and is very simple to run.

```bash
root@OK3588-UP5-buildroot:~# gst-play-1.0 /userdata/media/1080p_60fps_h265-30S.mp4
Press 'k' to see a list of keyboard shortcuts.
Now playing /userdata/media/1080p_60fps_h265-30S.mp4
Redistribute latency...
Redistribute latency...
Redistribute latency...
Redistribute latency...
Redistribute latency...
0:00:01.6 / 0:00:30.0
```

#### 5.2.2 Playing Video with gst-launch
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location= /userdata/media/1080p_60fps_h265-30S.mp4 ! qtdemux ! queue ! h265parse ! mppvideodec ! waylandsink
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
^Chandling interrupt. (5.4 %)
Interrupt: Stopping pipeline ...
Execution ended after 0:00:01.682503766
Setting pipeline to NULL ...
Freeing pipeline ...
```

#### 5.2.3 Playing Audio with gst-launch
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location=/userdata/piano2-CoolEdit.mp3 ! id3demux ! mpegaudioparse ! mpg123audiodec ! alsasink device=plughw:rockchipnau8822,0
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstAudioSinkClock
^Chandling interrupt. (22.0 %)
```

#### 5.2.4 Playing Video and Audio with gst-launch
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location= /userdata/media/1080p_60fps_h265-30S.mp4 ! qtdemux name=dec dec. ! queue ! h265parse ! mppvideodec ! waylandsink dec. ! queue ! decodebin ! alsasink device=plughw:rockchipnau8822,0
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
Redistribute latency...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstAudioSinkClock
^Chandling interrupt. (4.0 %)
Interrupt: Stopping pipeline ...
Execution ended after 0:00:01.208889844
Setting pipeline to NULL ...
Freeing pipeline ...
```

### 5.3 Video Hardware Encoding
The OK3588-UP5 supports video encoding up to 8K@60fps/H.265 and 8K@60fps/H.264

#### 5.3.1 H.264 Video Hardware Encoding
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 videotestsrc num-buffers=600 ! video/x-raw,framerate=30/1,width=7680,height=4320 ! mpph264enc ! h264parse ! mp4mux ! filesink location=test.mp4
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
^Chandling interrupt. (18.7 %)
Interrupt: Stopping pipeline ...
Execution ended after 0:00:07.712368223
Setting pipeline to NULL ...
Freeing pipeline ...
```

#### 5.3.2 H.265 Video Hardware Encoding
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 videotestsrc num-buffers=600 ! video/x-raw,framerate=30/1,width=7680,height=4320 ! mpph265enc ! h265parse ! mp4mux ! filesink location=test.mp4
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
0:00:00.8 / 0:00:20.0 (4.3 %)
```

#### 5.3.3 JPEG Hardware Encoding
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 videotestsrc num-buffers=1 ! video/x-raw,framerate=1/1,width=7680,height=4320 ! mppjpegenc ! jpegparse ! queue ! filesink location=test.jpeg
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
Got EOS from element "pipeline0".
Execution ended after 0:00:00.029465149
Setting pipeline to NULL ...
Freeing pipeline ...
```

### 5.4 Video Hardware Decoding
The OK3588-UP5 supports H264, H265, VP8 and VP9 video hardware decoding; the H264 decoder supports 8K@30fps and the H265 decoder supports 8K@60fps.

The OK3588 uses the mppvideodec component for video hardware decoding; its output formats are NV12, I420 and YV12.

#### 5.4.1 Decoding and Playing H264 Video
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location=/userdata/media/1080p_60fps_h264-30S.mp4 ! qtdemux ! h264parse ! mppvideodec ! waylandsink
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
0:00:04.4 / 0:00:30.0 (14.7 %)
```

#### 5.4.2 Decoding and Playing H264 Video with Audio
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location=/userdata/media/1080p_60fps_h264-30S.mp4 ! qtdemux name=demux demux.video_0 ! queue ! h264parse ! mppvideodec ! waylandsink demux.audio_0 ! queue ! aacparse ! faad ! alsasink
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
Redistribute latency...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstAudioSinkClock
0:00:03.8 / 0:00:30.0 (12.7 %)
```

#### 5.4.3 Decoding and Playing H265 Video
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location=/userdata/media/4k_60fps_h265-30S.mp4 ! qtdemux ! h265parse ! mppvideodec ! waylandsink
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
0:00:04.2 / 0:00:30.0 (14.0 %)
```

#### 5.4.4 Decoding and Playing H265 Video with Audio
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location=/userdata/media/4k_60fps_h265-30S.mp4 ! qtdemux name=demux demux.video_0 ! queue ! h265parse ! mppvideodec ! waylandsink demux.audio_0 ! queue ! aacparse ! faad ! alsasink
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
Redistribute latency...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstAudioSinkClock
0:00:03.1 / 0:00:30.0 (10.6 %)
```

#### 5.4.5 Decoding and Playing VP9 Video
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location=/userdata/media/1080p_60fps_vp9-30S.mp4 ! qtdemux ! vp9parse ! mppvideodec ! waylandsink
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
0:00:03.0 / 0:00:30.0 (10.3 %)
```

#### 5.4.6 Decoding and Playing VP9 Video with Audio
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location=/userdata/media/1080p_60fps_vp9-30S.mp4 ! qtdemux name=demux demux.video_0 ! queue ! vp9parse ! mppvideodec ! waylandsink demux.audio_0 ! queue ! aacparse ! faad ! alsasink device=plughw:rockchipnau8822,0
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstAudioSinkClock
0:00:02.2 / 0:00:30.0 (7.7 %)
```

#### 5.4.7 Decoding and Playing VP8 Video
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location=/userdata/media/1080p_30fps_vp8.mp4 ! matroskademux ! queue ! mppvideodec ! waylandsink
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
0:00:03.9 / 0:00:30.1 (13.3 %)
```

#### 5.4.8 Decoding and Playing VP8 Video with Audio
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location=/userdata/media/1080p_30fps_vp8.mp4 typefind=true ! video/webm ! matroskademux name=dec dec. ! queue ! mppvideodec ! waylandsink dec. ! queue ! decodebin ! audioconvert ! audioresample ! alsasink device=plughw:rockchipnau8822,0
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstAudioSinkClock
0:00:03.5 / 0:00:30.1 (11.9 %)
```

## 6. Camera Test

### 6.1 Camera Interface Introduction

The OK3588-UP5 supports 4 MIPI CSI camera interfaces, compatible with the OV13855 and OV5645 models. The corresponding relationship of each interface is as follows:

| **Camera Interface** | **Supported MIPI Camera Models** |
| :---: | :---: |
| P33 | OV13855 |
| P15 | OV5645 |
| P14 | OV5645 |
| P13 | OV5645 |


### 6.2 UVC Camera Test
The OK3588-UP5 supports the OV13855 MIPI camera and also supports UVC cameras. First let's test a UVC camera; here a Logitech C270 is used for the test. Insert the USB camera into the development board and the uvc driver will be installed automatically.

#### **6.2.1 Camera Detection and Supported Format Query**

Camera recognition and detection

```bash
root@OK3588-UP5-buildroot:~# v4l2-ctl --list-devices
rk_hdmirx (fdee0000.hdmirx-controller):
        /dev/video53

UVC Camera (046d:0825) (usb-fc880000.usb-1):
        /dev/video54
        /dev/video55
        /dev/media5
```

Supported format query

```bash
root@OK3588-UP5-buildroot:~# v4l2-ctl --list-formats-ext -d /dev/video54
ioctl: VIDIOC_ENUM_FMT
        Type: Video Capture

        [0]: 'YUYV' (YUYV 4:2:2)
                Size: Discrete 640x480
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 160x120
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 176x144
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 320x176
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 320x240
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 352x288
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 432x240
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 544x288
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 640x360
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 752x416
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 800x448
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 800x600
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 864x480
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 960x544
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 960x720
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 1024x576
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 1184x656
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 1280x720
                        Interval: Discrete 0.133s (7.500 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 1280x960
                        Interval: Discrete 0.133s (7.500 fps)
                        Interval: Discrete 0.200s (5.000 fps)
        [1]: 'MJPG' (Motion-JPEG, compressed)
                Size: Discrete 640x480
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 160x120
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 176x144
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 320x176
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 320x240
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 352x288
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 432x240
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 544x288
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 640x360
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 752x416
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 800x448
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 800x600
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 864x480
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 960x544
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 960x720
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 1024x576
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 1184x656
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 1280x720
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)
                Size: Discrete 1280x960
                        Interval: Discrete 0.033s (30.000 fps)
                        Interval: Discrete 0.040s (25.000 fps)
                        Interval: Discrete 0.050s (20.000 fps)
                        Interval: Discrete 0.067s (15.000 fps)
                        Interval: Discrete 0.100s (10.000 fps)
                        Interval: Discrete 0.200s (5.000 fps)

```

#### **6.2.2 Camera Capture Format Query**
Camera capture format query

```bash
root@OK3588-UP5-buildroot:~# v4l2-ctl -V -d /dev/video54
Format Video Capture:
        Width/Height      : 640/480
        Pixel Format      : 'YUYV' (YUYV 4:2:2)
        Field             : None
        Bytes per Line    : 1280
        Size Image        : 614400
        Colorspace        : sRGB
        Transfer Function : Rec. 709
        YCbCr/HSV Encoding: ITU-R 601
        Quantization      : Default (maps to Limited Range)
        Flags             :
```

#### 6.2.3 Camera Image Preview and Photo Capture
Camera image preview

```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0  v4l2src device=/dev/video54 ! videoconvert ! video/x-raw,format=NV12,width=640,height=480  ! waylandsink
Setting pipeline to PAUSED ...
mpp[1407]: mpp_platform: client 4 driver is not ready!
mpp[1407]: mpp_platform: client 12 driver is not ready!
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
Redistribute latency...
handling interrupt.9.
Interrupt: Stopping pipeline ...
Execution ended after 0:00:04.743885529
Setting pipeline to NULL ...
Freeing pipeline ...
```

Camera photo capture

```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 v4l2src device=/dev/video54 num-buffers=1 ! videoconvert ! video/x-raw,format=NV12,width=640,height=480 ! mppjpegenc ! filesink location=pic.jpg
mpp[1414]: mpp_platform: client 4 driver is not ready!
mpp[1414]: mpp_platform: client 12 driver is not ready!
mpp[1414]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1414]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1414]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1414]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
mpp[1414]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
mpp[1414]: mpp_enc: set prep cfg w:h [640:480] stride [640:480] fmt 0 rotate 0 mirror 0
mpp[1414]: mpp_enc: set rc cbr bps [1152000:1224000:1080000] fps [30:1:fix] - [30:1:fix] gop 30
mpp[1414]: mpp_enc: set jpeg qfactor [80:1:99]
Redistribute latency...
Got EOS from element "pipeline0".
Execution ended after 0:00:00.526208894
Setting pipeline to NULL ...
Freeing pipeline ...
```

### 6.3 OV13855 Test

For raw sensors such as the OV13855, each sensor corresponds to 5 device nodes:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1788251794281_b429bb98_316f_4f55_85a3_5a37953792f6.png)

`Mainpath:` refers to an output node of the Rockchip ISP, which can output full-resolution images; it is generally used for taking photos and capturing Raw images.

`Self Path:` refers to an output node of the Rockchip ISP, which can output a maximum resolution of 1080p; it is generally used for preview.

`Statistics:` 3A statistics

`Input-params`: 3A parameter settings

The test method for the OV13855 is basically the same as that for a UVC Camera. The tests in this section use the OV13855 as an example.

`P33：`platform:rkisp0-vir0

#### 6.3.1 Camera Recognition and Detection
```bash
root@OK3588-UP5-buildroot:~# v4l2-ctl --list-devices
rk_hdmirx (fdee0000.hdmirx-controller):
        /dev/video53

rkisp-statistics (platform: rkisp):
        /dev/video51
        /dev/video52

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

rkcif (platform:rkcif-mipi-lvds2):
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

rkcif-mipi-lvds3 (platform:rkcif-mipi-lvds3):
        /dev/media2

rkcif-mipi-lvds4 (platform:rkcif-mipi-lvds4):
        /dev/media3

rkisp_mainpath (platform:rkisp0-vir0):
        /dev/video44
        /dev/video45
        /dev/video46
        /dev/video47
        /dev/video48
        /dev/video49
        /dev/video50
        /dev/media4
```

#### 6.3.2  View Supported Formats
```bash
root@OK3588-UP5-buildroot:~# v4l2-ctl --list-formats-ext -d /dev/video44
ioctl: VIDIOC_ENUM_FMT
        Type: Video Capture Multiplanar

        [0]: 'UYVY' (UYVY 4:2:2)
                Size: Stepwise 32x32 - 4224x3136 with step 8/8
        [1]: 'NV16' (Y/UV 4:2:2)
                Size: Stepwise 32x32 - 4224x3136 with step 8/8
        [2]: 'NV61' (Y/VU 4:2:2)
                Size: Stepwise 32x32 - 4224x3136 with step 8/8
        [3]: 'NV21' (Y/VU 4:2:0)
                Size: Stepwise 32x32 - 4224x3136 with step 8/8
        [4]: 'NV12' (Y/UV 4:2:0)
                Size: Stepwise 32x32 - 4224x3136 with step 8/8
        [5]: 'NM21' (Y/VU 4:2:0 (N-C))
                Size: Stepwise 32x32 - 4224x3136 with step 8/8
        [6]: 'NM12' (Y/UV 4:2:0 (N-C))
                Size: Stepwise 32x32 - 4224x3136 with step 8/8
```

#### 6.3.3 Camera Preview
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 v4l2src device=/dev/video44 ! videoconvert ! video/x-raw,format=NV12,width=1920,height=1080 ! autovideosink sync=false
Setting pipeline to PAUSED ...
Using mplane plugin for capture
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
Redistribute latency...
handling interrupt.9.
Interrupt: Stopping pipeline ...
Execution ended after 0:00:08.615007047
Setting pipeline to NULL ...
Freeing pipeline ...
```

#### 6.3.4 Camera Photo Capture
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 v4l2src device=/dev/video44 num-buffers=1 ! video/x-raw,format=NV12,width=640,height=480 ! mppjpegenc ! filesink location=pic.jpg
mpp[1453]: mpp_platform: client 4 driver is not ready!
mpp[1453]: mpp_platform: client 12 driver is not ready!
mpp[1453]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1453]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1453]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1453]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
Using mplane plugin for capture
mpp[1453]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
mpp[1453]: mpp_enc: set prep cfg w:h [640:480] stride [640:480] fmt 0 rotate 0 mirror 0
mpp[1453]: mpp_enc: set rc cbr bps [1152000:1224000:1080000] fps [30:1:fix] - [30:1:fix] gop 30
mpp[1453]: mpp_enc: set jpeg qfactor [80:1:99]
Redistribute latency...
Got EOS from element "pipeline0".
Execution ended after 0:00:00.054022688
Setting pipeline to NULL ...
Freeing pipeline ...
```

#### 6.3.5 Record H264 Video
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 v4l2src device=/dev/video44 num-buffers=100 ! video/x-raw,format=NV12, width=640,height=480 ! tee name=t ! queue ! mpph264enc ! queue ! h264parse ! qtmux ! filesink location=13855_h264.mp4 t. ! queue ! waylandsink
Setting pipeline to PAUSED ...
Using mplane plugin for capture
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
Redistribute latency...
Redistribute latency...
Redistribute latency...
Got EOS from element "pipeline0".
Execution ended after 0:00:06.892603226
Setting pipeline to NULL ...
Freeing pipeline ...
```

#### 6.3.6 Play H264 Video
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location=13855_h264.mp4 ! qtdemux ! queue ! h264parse ! mppvideodec ! waylandsink
Setting pipeline to PAUSED ...
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
mpp[1834]: h264d_api: is_avcC=1
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
^Chandling interrupt. (37.6 %)
Interrupt: Stopping pipeline ...
Execution ended after 0:00:02.530370525
Setting pipeline to NULL ...
Freeing pipeline ...
```

### 6.4 OV5645 Test
**Camera Corresponding Nodes**

`P15 ：`rkcif-mipi-lvds2

`P14 ：`rkcif-mipi-lvds3

`P13 ：`rkcif-mipi-lvds4

Take testing P14 as an example

#### 6.4.1 Camera Recognition and Detection
```bash
root@OK3588-UP5-buildroot:~# v4l2-ctl --list-devices
rk_hdmirx (fdee0000.hdmirx-controller):
        /dev/video53

rkisp-statistics (platform: rkisp):
        /dev/video51
        /dev/video52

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

rkcif (platform:rkcif-mipi-lvds2):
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

rkcif (platform:rkcif-mipi-lvds3):
        /dev/video22
        /dev/video23
        /dev/video24
        /dev/video25
        /dev/video26
        /dev/video27
        /dev/video28
        /dev/video29
        /dev/video30
        /dev/video31
        /dev/video32
        /dev/media2

rkcif-mipi-lvds4 (platform:rkcif-mipi-lvds4):
        /dev/media3

rkisp_mainpath (platform:rkisp0-vir0):
        /dev/video44
        /dev/video45
        /dev/video46
        /dev/video47
        /dev/video48
        /dev/video49
        /dev/video50
        /dev/media4
```

#### 6.4.2 View Supported Formats
```bash
root@OK3588-UP5-buildroot:~# v4l2-ctl --list-formats-ext -d /dev/video22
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

#### 6.4.3 Camera Preview
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 v4l2src device=/dev/video22 ! video/x-raw, format=NV12, width=1920,height=1080, framerate=30/1 ! waylandsink
Setting pipeline to PAUSED ...
Using mplane plugin for capture
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
Redistribute latency...
0:00:03.8 / 99:99:99.
```

#### 6.4.4 Camera Photo Capture
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 v4l2src device=/dev/video22 num-buffers=1 !   video/x-raw,format=NV12,width=1920,height=1080 !   jpegenc !   filesink location="picture.jpg11"
Setting pipeline to PAUSED ...
Using mplane plugin for capture
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
Redistribute latency...
Got EOS from element "pipeline0".
Execution ended after 0:00:00.081941421
Setting pipeline to NULL ...
Freeing pipeline ...
```

#### 6.4.5 Record H264 Video
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 v4l2src device=/dev/video22 num-buffers=100 ! video/x-raw,format=NV12, width=640,height=480 ! tee name=t ! queue ! mpph264enc ! queue ! h264parse ! qtmux ! filesink location=5645_h264.mp4 t. ! queue ! waylandsink
mpp[1435]: mpp_platform: client 4 driver is not ready!
mpp[1435]: mpp_platform: client 12 driver is not ready!
mpp[1435]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1435]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1435]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1435]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
Using mplane plugin for capture
mpp[1435]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
mpp[1435]: mpp_enc: set prep cfg w:h [640:480] stride [640:480] fmt 0 rotate 0 mirror 0
mpp[1435]: mpp_enc: set rc cbr bps [1152000:1224000:1080000] fps [30:1:fix] - [30:1:fix] gop 30
mpp[1435]: mpp_enc: mode cbr bps [1080000:1152000:1224000] fps fix [30/1] -> fix [30/1] gop i [30] v [0]
Redistribute latency...
Redistribute latency...
Redistribute latency...
Got EOS from element "pipeline0".
Execution ended after 0:00:03.418850305
Setting pipeline to NULL ...
Freeing pipeline ...
```

#### 6.4.6 Play H264 Video
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location=5645_h264.mp4 ! qtdemux ! queue ! h264parse ! mppvideodec ! waylandsink
mpp[1451]: mpp_platform: client 4 driver is not ready!
mpp[1451]: mpp_platform: client 12 driver is not ready!
mpp[1451]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1451]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1451]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1451]: mpp_info: mpp version: unknown mpp version for missing VCS info
Setting pipeline to PAUSED ...
mpp[1451]: mpp_info: mpp version: unknown mpp version for missing VCS info
Pipeline is PREROLLING ...
Redistribute latency...
Redistribute latency...
mpp[1451]: h264d_api: is_avcC=1
Pipeline is PREROLLED ...
Prerolled, waiting for async message to finish...
Setting pipeline to PLAYING ...
Redistribute latency...
New clock: GstSystemClock
Got EOS from element "pipeline0".
Execution ended after 0:00:03.333628755
Setting pipeline to NULL ...
Freeing pipeline ...
```

### 6.5 HDMI IN Test
#### 6.5.1 HDMI IN Supported Format Query
Camera recognition and detection

```bash
root@OK3588-UP5-buildroot:~# v4l2-ctl --list-devices
rk_hdmirx (fdee0000.hdmirx-controller):
        /dev/video73
```

Supported format query

```bash
root@OK3588-UP5-buildroot:~# v4l2-ctl --list-formats-ext -d /dev/video73
ioctl: VIDIOC_ENUM_FMT
        Type: Video Capture Multiplanar

        [0]: 'BGR3' (24-bit BGR 8-8-8)
        [1]: 'NV24' (Y/UV 4:4:4)
        [2]: 'NV16' (Y/UV 4:2:2)
        [3]: 'NV12' (Y/UV 4:2:0)
```

#### 6.5.2 Camera Capture Format Query
Camera capture format query

```bash
root@OK3588-UP5-buildroot:~# v4l2-ctl -V -d /dev/video73
Format Video Capture Multiplanar:
        Width/Height      : 1920/1080
        Pixel Format      : 'BGR3' (24-bit BGR 8-8-8)
        Field             : None
        Number of planes  : 1
        Flags             : premultiplied-alpha, set-csc, 0x000000fc
        Colorspace        : sRGB
        Transfer Function : Default
        YCbCr/HSV Encoding: Unknown (0x000000ff)
        Quantization      : Limited Range
        Plane 0           :
           Bytes per Line : 5760
           Size Image     : 6220800
```

#### 6.5.3 Camera Image Preview
```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0  v4l2src device=/dev/video73 ! videoconvert ! kmssink
Setting pipeline to PAUSED ...
Using mplane plugin for capture
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
Redistribute latency...
0:00:03.7 / 99:99:99.**Note: In the current version, do not use waylandsink for display; encoding with gst-launch-1.0 will stutter.**
```

## 7. Display Interface Test

### 7.1 Display Interface Introduction
The OK3588-UP5 is based on the RK3588 VOP2 (Video Output Processor 2.0) unified display architecture and supports multiple display interfaces including HDMI, eDP, MIPI DSI and DP. It can drive up to 4 independent display outputs simultaneously.

### 7.2 Display Controller Overview
The RK3588 VOP2 contains 4 Video Ports (VPs); each VP can independently drive one display output:

| **Video Port** | **Maximum Resolution** | **Connectable Display Interfaces** |
| :---: | :---: | :---: |
| VP0 | 7680×4320@60Hz | HDMI0、eDP0、DP0、DP1、MIPI DSI0、MIPI DSI1 |
| VP1 | 4096×4320@60Hz | HDMI0、HDMI1、eDP0、eDP1、DP0、DP1、MIPI DSI0、MIPI DSI1 |
| VP2 | 4096×4320@60Hz | HDMI0、HDMI1、eDP0、eDP1、DP0、DP1、MIPI DSI0、MIPI DSI1、RGB |
| VP3 | 2048×1080@60Hz | MIPI DSI0、MIPI DSI1、RGB |

**Note: The HDMI and DP interfaces of the RK3588 support 8K output, but 8K mode occupies both VP0 and VP1. If the product needs to support 8K display, do not connect any other display interface to VP1.**

The connection relationship between **RK3588 VPs** and the display interfaces is as follows:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351330423_e167b2bb_b675_40a5_893f_5dfbf7365bc3.png)

### 7.3 Display Interface Specifications
The maximum output resolutions and protocol standards of the RK3588 display interfaces are as follows:

| **Display Interface** | **Maximum Output Resolution** | **Protocol Standard** |
| :---: | :---: | :---: |
| HDMI | 7680×4320@60Hz | Dual HDMI, supports the HDMI 2.1 protocol standard |
| DP | 7680×4320@30Hz | Dual DP, supports the DP 1.4 protocol standard |
| eDP | 3840x2160@60Hz | Dual eDP, supports the DP 1.2a and eDP 1.3 protocol standards |
| MIPI DSI | 3840x2160@60Hz | Dual MIPI, supports DSI v1.1, DCS v1.1, DPHY v2.0, CPHY v1.1 |
| RGB | 1920×1080@60Hz | Supports BT.656 / BT.1120 |


### 7.4 Display Interface Tests
Users can refer to Section 2.5 Screen Switching to perform and verify tests of each display interface.

### 7.5 waylandsink Fixed-Position Test
The display parts of the tests in this chapter all use the waylandsink plugin in GStreamer. By default, the video or Camera window pops up at a random position on the desktop; if you need it to appear at a specific position, you can specify coordinate parameters.

Coordinates (0,0), width 480, height 360.

```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 filesrc location=/userdata/media/1080p_60fps_h265-30S.mp4 ! qtdemux ! h265parse ! mppvideodec ! waylandsink  "render-rectangle=<0,0,480,360>"
```

## 8. Flashing the System

The OK3588-UP5 development board currently supports two flashing methods: OTG and TF card. Corresponding flashing tools are provided in the user materials, and users can choose either method to flash the image.

### 8.1 Factory Image
The user materials provide image files verified by Forlinx at the factory, making it convenient for users to test system flashing and restore factory settings.

🛤️ Path: `User Materials\2-Source Code and Images\0-Images\update.img`

### 8.2 Flashing the System via OTG
#### 8.2.1 OTG Driver Installation
🛤️ Path: `User Materials\3-Tools\DriverAssitant_v5.13.zip`

Extract the file from the above path to any directory and run it with administrator privileges.

Open the DriverInstall.exe program and click "Driver Installation".

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_80_1797317138771.png)

When the driver is installed successfully, click "OK".

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_81.png)

#### 8.2.2 Full OTG Flashing Test
**8.2.2.1 RKDevTool Flashing Test**

**Note: You must use RKDevTool_Release V3.37 or later for flashing.**

🛤️ Path: `User Materials\3-Tools\RKDevTool_Release_v3.37.zip`

This is a development tool provided by Rockchip. Before use, extract it to a path containing only English characters, and connect the PC host to the TYPE-C0 port of the development board with a Type-C cable.

**Flashing in loader mode:**

Hold down the recovery key on the development board without releasing it, then press the reset key once to reset the system; release the recovery key after about two seconds. The Rockchip development tool will prompt that a loader device has been found.

**Note:**

- **For device recognition, the recovery key must be held down while the development board is powered on;**
- **In theory the extraction directory of the Rockchip development tool can be arbitrary, but some users have reported that it must contain only English characters. If the tool does not look like the figure below when opened, try extracting it to an all-English path.**

Open the Rockchip development tool:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_82_1797317250077.png)

Click "Advanced Function" -> "Erase All" to perform the erase operation.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_83_1797317334556.png)

Click the "Upgrade Firmware" tab, then click the "Firmware" button to select the complete upgrade image update.img. The program will parse the firmware, so wait a moment. Once the firmware is loaded, click "Upgrade".

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_84_1797317847256.png)

**8.2.2.2 FactoryTool Flashing Test**

FactoryTool is used for batch OTG flashing in factory production. It does not need to read the image and can flash in batches; it can also flash some larger image files. If RKDevTool compatibility is insufficient, this method can also be tried. Before use, extract it to a path containing only English characters, connect the development board to the host with a Type-C cable, hold down the recovery key on the development board without releasing it, then press the reset key once to reset the system; release the recovery key after about two seconds. The Rockchip development tool will prompt that a loader device has been found.

**Note:**

- **For device recognition, the recovery key must be held down while the development board is powered on;**
- **In theory the extraction directory can be arbitrary, but some users have reported that the Rockchip development tool must be extracted to a path containing only English characters. If the tool does not look like the figure below when opened, try extracting it to an all-English path.**

🛤️ Path: `User Materials\3-Tools\FactoryTool_v1.91.zip`

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_85_1797317873732.png)

Click to select the firmware.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_86_1797317896554.png)

Click Start; when a loader device is detected, flashing will begin automatically.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_87.png)

Downloading firmware:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_88_1797317932799.png)

The upgrade succeeds; the system will not reboot, so power it off and on again to start, as shown below:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_89_1797317947562.png)

#### 8.2.3 Step-by-Step OTG Flashing Test
During the R&D phase, performing a full flash every time is very time-consuming, so this section introduces how to flash individual partitions with the OTG flashing tool.

**Note: For device recognition, the recovery key must be held down while the development board is powered on.**

First, after the OK3588-linux-release compilation is complete, the individual partition images can be found in the rockdev directory.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351333959_bf347d3f_4fae_421b_8676_e9b54edae421.png)

Take flashing the userdata partition alone as an example to demonstrate the flashing method.

Connect the development board to the host with a Type-C cable, hold down the recovery key without releasing it, then press the reset key to reset the system; release the recovery key after about two seconds. The system will prompt that a loader device has been found.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_95_1797318023410.png)

Click the Device Partition Table" button to read the partition addresses automatically.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_92_1797318045467.png)

When prompted whether to update the download addresses, click "Yes"; "Read partition table succeeded" will be reported:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_93_1797318069669.png)

Check the partition and click the area to the right of the partition to select the partition image.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_94_1797318100725.png)

Click the "Run" button to flash automatically and restart.

**Flashing in MASKROM mode:**

If the loader is damaged and Loader mode cannot be entered, hold down the maskrom key on the carrier board (next to the RTC battery holder on the carrier board), then press the reset key to enter maskrom mode for flashing.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_96_1797318155209.png)

The system will then prompt that a maskrom device has been found. The flashing process is the same as in loader mode; it is best to use update.img for flashing.

**Note: In maskrom mode, do not click "Device Partition Table"; it is an invalid operation.**

### 8.3 Flashing the System via TF Card
TF card creation and flashing test

+ **Note:**
+ **Tests show the maximum TF card capacity is 16 GB; using a TF card of 32 GB or larger may cause flashing to fail;**
+ **Flashing via TF card also enters the command line as root@buildroot; please wait patiently for flashing to complete.**

🛤️ Tool path: `User Materials/3-Tools/SDDiskTool_v1.78.zip`

Copy SDDiskTool_v1.78.zip to any directory in Windows. Run SD_Firmware_Tool.exe with administrator privileges.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_97_1797318174731.png)

Select the disk device, check `Firmware Upgrade`, select update.img, and click Start to create.

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_98_1797318208817.png)

Format the TF card and click "Yes".

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_99_1797318282223.png)

When card creation succeeds, click "OK".

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1796977826333_100_1797318331006.png)

Insert the TF card into the development board and start it; the system will automatically enter the flashing process. When flashing is complete, both the screen and the serial port will prompt:

`Please remove SD CARD!!!, wait for reboot.`

At this point, remove the TF card and the system will restart automatically (do not power off directly).

In mass production, the heartbeat LED on the SoM can be used to judge whether flashing is complete. The heartbeat LED changes during flashing as follows:

1. Kernel boot stage: heartbeat LED mode, regular intermittent blinking.
2. Flashing preparation stage: eMMC indicator LED, off.
3. Flashing in progress stage: eMMC indicator LED, steadily on.
4. Flashing complete stage: heartbeat LED mode, regular intermittent blinking.

Serial port information about the flashing status:

![Image](https://www.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6-1-user-manual-en/1786351334826_432350cf_33fc_4433_a2bd_bd7ef0079891.png)

If the system does not restart automatically after the TF card is removed, a manual restart also completes the flashing. Please wait patiently during the flashing process.

