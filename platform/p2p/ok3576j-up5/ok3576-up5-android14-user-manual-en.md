# Android 14.0 User's Manual_V1.0
Document classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Overview

This manual helps users become familiar with the product quickly and understand its interface functions and test methods. It primarily describes interface testing, image flashing procedures, and troubleshooting methods for issues encountered during use. Comments are provided for selected commands to improve understanding. For kernel compilation, application compilation, and development environment setup, refer to Forlinx's *OK3576-UP5 Android 14 User Compilation Manual*.

This manual consists of five chapters:

+ Chapter 1 provides an overview of the product, including interface resources, relevant kernel driver paths, and key information in the documentation;
+ Chapter 2 describes quick startup, including serial login and U-Boot menu operations;
+ Chapter 3 covers Android function testing;
+ Chapter 4 describes image updates and flashing methods for storage devices;
+ Chapter 5 covers OTA upgrade testing.

Additionally, the manual includes explanations of some symbols and formats.

| **Format** | **Meaning** |
| :---- | --- |
| **Note** | Attention or important information that requires careful reading |
| 📚 | Additional information for a test section |
| 🛤️ | Related file or directory path |
| <font style="color:blue;background-color:#d7d7d7;">Blue text on grey back ground</font> | Command entered manually at the command line |
| <font style="color:black;background-color:#d7d7d7;">Black text on grey background</font> | Serial output after command execution |
| **<font style="color:black;background-color:#d7d7d7;">Bold black text on gray background</font>** | Key information in serial output |
| // | Explanation of an input command or output message |
| username@hostname | Console login account on the development board; used to identify the operating environment |


Example: Check whether the NXP AW9098 module driver is loaded.

```plain
forlinx@ubuntu:~/3576$ ls                                  //List files in this directory
OK3576-android-source  OK3576-android-source.tar.bz2
```

+ `forlinx@ubuntu`: The username is `forlinx` and the hostname is `ubuntu`, indicating operations in the Ubuntu development environment.
+ `//`: Explanation of a command or printed output; do not enter this text.
+ <font style="color:blue;background-color:#e5e5e5;">ls</font>: Blue text on a gray background indicates a command to enter manually.
+ **<font style="background-color:#e5e5e5;">OK3576-android-source</font>**: Output after command execution. Bold text identifies key information; here, it indicates that the NXP AW9098 module driver is loaded.

## Application Scope
This document applies primarily to the Android 14 operating system on the Forlinx OK3576-UP5 platform. Users of other platforms may use it as a reference, but differences may exist and may require adaptation.

## Documentation
The OK3576-UP5 development board provides software documentation for the Android operating system. This is the Android user manual and describes function testing and related information for Android 14. Use documentation that matches the image installed on the development board. Software and hardware documents and source code are available from the download links provided by the company.

**Documentation download site: Please contact sales to obtain download permission.**

**Note:**

- **The OK3576-UP5 board ships with a Linux system. Before using Android, flash the Android image. For flashing instructions, refer to Chapter 4, “[Flashing the System](#04_flashing-the-system).” After flashing, use the procedure in “[Serial Login](#232-serial-login)” to check the kernel version;**

- **For more information, refer to the OK3576-UP5 user documentation. Unless otherwise noted, paths in this document are relative to the OK3576-UP5 documentation package.**


## Revision History
| **Date** | **Manual Version** | **SoM Version** | **Carrier Board Version** | **Revision History** |
| :---: | :---: | :---: | :---: | --- |
| 16/12/2026 | V1.0 | V1.1 | V1.2 and above | Initial release  |


## 1. OK3576 Development Board Introduction

### 1.1 OK3576 Development Board Overview
The RK3576 is a low-power, high-performance processor based on the ARM64 architecture. It includes four Cortex-A53 cores, four Cortex-A72 cores, a dedicated NEON coprocessor, and an NPU for neural network processing. It is suitable for computers, smartphones, personal mobile internet devices, and digital multimedia equipment.

The Forlinx OK3576-UP5 SoM and carrier board are connected by connectors. 

The key debugging interfaces are shown below:
![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/board_interface_en.png)

**<font style="color:#df2a3f;">The 2 GB RAM version of the OK3576-UP5 may have less than 100 MB of memory available when running a complete Android 14 system. Trim unnecessary system services according to intended use to avoid insufficient-memory issues.</font>**

📚**Note: Hardware parameters are not described in this software manual. Before using this manual for software development, read the *OK3576-UP5 User's Hardware Manual* (available through the same download process as the software documentation). It explains the product naming convention and hardware configuration of your board.**

### 1.2 **Android 14** Software Resources and Features
| **Device** | **Kernel Source Location** | **Device Node** |
| --- | --- | --- |
| LCD backlight | drivers/video/backlight/pwm_bl.c | /sys/class/backlight |
| USB flash drive | drivers/usb/storage/ |  |
| USB mouse | drivers/hid/usbhid/ | /dev/input/mice |
| Ethernet | drivers/net/ethernet/stmicro/stmmac |  |
| SD/microSD card | drivers/mmc/host/dw_mmc-rockchip.c | /dev/block/mmcblk1pX |
| eMMC | drivers/mmc/host/dw_mmc-rockchip.c | /dev/block/mmcblk2pX |
| OV13855 | drivers/media/i2c/ov13855.c | /dev/videoX |
| LCD controller | drivers/gpu/drm/rockchip/rockchip_drm_vop.c |  |
| MIPI CSI | drivers/phy/rockchip/phy-rockchip-mipi-rx.c |  |
| MIPI DSI | drivers/phy/rockchip/phy-rockchip-inno-mipi-dphy.c |  |
| LCD touch controller | drivers/input/touchscreen/gt9xx/*drivers/input/touchscreen/edt-ft5x06.c | /dev/input/eventX |
| RTC real-time clock | drivers/rtc/rtc-rx8010.cdrivers/rtc/rtc-pcf8563.c | /dev/rtc0 |
| UART | drivers/tty/serial/8250/8250_dw.c | /dev/ttySX |
| Keypad | drivers/input/keyboard/adc-keys.c | /dev/input/eventX |
| LED | drivers/leds/leds-gpio.c |  |
| I2S | sound/soc/rockchip/rockchip_i2s.c |  |
| Audio codec | sound/soc/codecs/rk817_codec.c | /dev/snd/ |
| PMIC | drivers/mfd/rk808.c |  |
| PCIE | drivers/pci/controller/pcie-rockchip.c |  |
| Watchdog | drivers/watchdog/dw_wdt.c |  |
| SPI | drivers/spi/spi-rockchip.c |  |
| PWM | drivers/video/backlight/pwm_bl.c |  |


### 1.3 eMMC Partition Table
The table below shows the eMMC partition layout for the Android operating system. Each block is 512 bytes.

| **Partition Index** | **Name** | **Offset (block)** | **Size (block)** | **Content** |
| :---: | :---: | :---: | :---: | :---: |
| N/A | security | 0x00000000 | 0x00004000 | MiniLoaderAll.bin |
| 1 | uboot | 0x00004000 | 0x00002000 | uboot.img |
| 2 | misc | 0x00008000 | 0x00002000 | misc.img |
| 3 | dtbo | 0x0000a000 | 0x00002000 | dtbo.img |
| 4 | vbmeta | 0x0000c000 | 0x00000800 | vbmeta.img |
| 5 | boot | 0x0000c800 | 0x00020000 | boot.img |
| 6 | recovery | 0x0002c800 | 0x00030000 | recovery.img |
| 7 | baseparameter | 0x001fcc00 | 0x00000800 | baseparameter.img |
| 8 | super | 0x001fd400 |  | super.img |


## 2. Quick Startup

### 2.1 Startup Preparation
The OK3576 development board supports serial login. Prepare the following hardware before startup:

+ 12 V/2 A or 12 V/3 A DC power cable
+ Debug serial cable (for serial login)

The debug serial port on the board uses a Type-C connector. Connect the board to a PC with a USB-A-to-Type-C cable to monitor the board status.

### 2.2 Installing the Debug Serial Port Driver
The debug serial port on the OK3576 platform uses a Type-C interface labeled `DEBUG` on the carrier board. A USB-to-UART chip is integrated on the board, so no external USB-to-UART adapter is required. Install the serial port driver before use. ADB and flashing functions use the Type-C interface labeled `P40` on the carrier board and require the OTG driver.

🛤️ Serial port driver: `3-Tools\CP210x_Windows_Drivers.zip`.

🛤️ OTG driver: `3-Tools\DriverAssitant_v5.13.zip`.

### 2.3 Serial Login
#### 2.3.1 Serial Connection Settings
+ **Serial terminal login:** The terminal automatically logs in as `root` without a password.
+ **Serial settings:** Baud rate 115200, 8 data bits, 1 stop bit, no parity, no flow control.
+ **Hardware requirement:** A Type-C cable is required to connect the PC and development board.
+ **Software requirement:** A terminal program must be installed on the Windows PC.

The following procedure uses PuTTY as an example.

Step 1: Determine the serial port number assigned to the PC by checking Device Manager. Use the port number detected by the PC.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1726214204730_e2277f30_f460_4c2b_8965_b807e4ac62ef.png)

Step 2: Open PuTTY and configure the serial connection. Set **Serial line** to the COM port detected on the PC and set the baud rate to 115200.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793550889_bac1185f_f1dd_415f_b4bf_d93afae08225.png)

Step 3: Enter the PC COM port in **Saved Sessions**, as shown below using COM24 as an example. Save the configuration. To reopen the connection later, select the saved port.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793550972_3992b27b_5d24_4265_a91d_09ea3caae604.png)

#### 2.3.2 Serial Login
After configuring the terminal software on the PC, connect the PC and development board with the serial cable. Connect the power supply and power on the board. Startup information will appear in the terminal.

### 2.4 U-Boot Menu
The U-Boot menu on the OK3576 can switch between supported displays without rebuilding or reflashing the system.

#### 2.4.1 Dynamically Control Display Output from the U-Boot Menu
During U-Boot startup, press the Spacebar in the serial terminal to display the control options:

```plain
Hit key to stop autoboot('SPACE'):  0
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
---------------------------------------------
```

Enter `2` in the terminal to open the display control submenu:

```plain
---------------------------------------------
vp0>hdmi vp1>mipi vp2=>dp0
Select  display
0:Exit
1:vp0 display: hdmi
2:vp1 display: mipi
3:vp2 display: dp0
4:primary display: DSI
5:display density: 170
---------------------------------------------
```

Enter `1`, `2`, or `3` to control the HDMI, MIPI, or DP display. When an option is set to `off`, output to that display is disabled.

Enter `4` to select the primary display. Select the display used by the actual product. The default is DSI, that is, the MIPI display.

Enter `5` to set the DPI. In a multi-display configuration, all displays use the DPI of the primary display. 

For DPI calculation, refer to [https://www.zelyo.cn/tools/Pixelcal/Pixelcal.html](https://www.zelyo.cn/tools/Pixelcal/Pixelcal.html).

For example, to disable DP output, enter `3`.

Enter `2` in the terminal to open the display control submenu:

```plain
---------------------------------------------
vp0>hdmi vp1>mipi vp2=>off
Select  display
0:Exit
1:vp0 display hdmi
2:vp1 display mipi
3:vp2 display off         # DP display output disabled
4:primary display: DSI
5:display density: 170
---------------------------------------------
```

### 2.5 Shutting Down the System
The power supply can normally be disconnected directly. However, if data is being stored or a function is in use, do not disconnect power unexpectedly because files may be irreversibly damaged and the firmware may need to be reflashed. If necessary, run `sync` to complete data synchronization before disconnecting power.

To shut down Android, press and hold **KEY3**, then select **Power off**.

Pressing and holding **KEY3** for 6 seconds forces a power-off.

On the development board, **KEY3** corresponds to **PWRON**.
On the development board, **KEY1** corresponds to **V+**.

**Note: If a product based on this SoM may experience unexpected shutdown due to power loss, consider implementing power-loss protection in the product design.**

## 3. Android Function Use and Testing

### 3.1 Home Screen
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793552561_c48281ee_e47d_4c7f_b609_48790a594bc9.png)

### 3.2 App Drawer
Swipe up on the home screen to open the app drawer.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793552677_75a59f28_f261_4f0c_8a82_1b52dee819df.png)

**Note: Minor differences may appear after software updates. Screenshots are for reference only and do not represent every future software version.**

### 3.3 Setting the Language
Open **Settings** from the app drawer, then tap **System**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793552868_417f92c1_4736_4a8d_ba47_e1ed36ce58a9.png)

Tap **Languages** to open the language settings screen.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793552954_cf56ef45_9f32_4748_a692_4754a77700b6.png)

Select the desired language.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793553046_a4d626e6_d765_463d_92b3_d132870d4fbd.png)

### 3.4 Viewing Images and Videos
Copy the images and videos to a microSD card and insert the card into the development board.

Open **Gallery** from the app drawer.

Configure permissions:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793553146_33879878_9e84_496a_ac86_253f6a4102b8.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793553248_5e73bd9f_419a_42bf_8059_495dcae541cd.png)

### 3.5 Audio Test
Copy the audio files to a microSD card and insert the card into the development board.

Open **Music** from the app drawer.

Tap **Songs** to open the song list.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793553329_b6dad9e4_c883_4380_a34a_eb8258e0b300.png)

Tap a song to open the playback screen.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793553406_e7ede4f5_3bfc_4622_a85d_e25ba6ba5bbf.png)

Use the **VOL+** and **VOL-** buttons on the carrier board to adjust the volume.

### 3.6 Recording (Microphone Input Supported)
Open **Recorder** from the app drawer.

Tap the round button to start recording. The meter moves according to the input sound level.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793553485_b0c67714_47e7_49c5_b143_b4bd61998220.png)

Tap the square button to stop recording, then tap **Save**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793553585_255b9924_53ca_4385_a677_f57c4a914fa7.png)

Tap the ![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793553665_5074b3ec_8add_4e87_9fd8_afd11a911166.jpg) button at the bottom to view previously recorded audio files.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793553748_afa445dd_80dc_4b5b_abfb_979684bf1433.png)

Tap an audio file to begin playback.

### 3.7 Adjusting the Volume
Open **Settings** from the app drawer, then tap **Sound and vibration**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793553821_b6088547_e46a_4b58_b651_b15473fd8d50.png)

Use this screen to adjust the volume for each category. The **VOL-** and **VOL+** buttons on the carrier board also adjust media volume.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793553979_a43c885d_5372_4b9d_a925_ca4b454bdc38.png)

### 3.8 Display Settings
Open **Settings** from the app drawer, then tap **Display**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793554081_74b123f7_8fb5_4e9c_968a_0d6201bd4a3f.png)

Tap **Brightness** to adjust the MIPI display brightness.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793554155_82dbcca5_6cb7_4b31_a082_addf98e4a375.png)

The OK3576 is configured to keep the screen on indefinitely at the factory. To enable automatic screen timeout, tap **Screen timeout** and select a period.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793554235_de014591_cbe9_4910_bf8b_7b2949b70497.png)

If the screen receives no input for the configured timeout, it enters sleep mode. Briefly press **PWRON** on the carrier board to wake it.

### 3.9 Setting the Time (RTC)
Open **Settings** from the app drawer, then tap **System**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793554426_00ddef62_bf53_4eda_8a8e_8fe2daa8af9c.png)

Tap **Date & time**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793554530_2dfa19ed_41a8_4bd6_8e64_8c8300b20d13.png)

Disable **Set time automatically** to use the RTC time. You can change the date and time here. The RTC continues updating while the board is powered off if a coin-cell battery is installed.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793554621_3ed5f4c2_21f3_4b0e_a837_11cfdba84e05.png)

### **3.10** **Ethernet Test**
The OK3576 includes two onboard Gigabit Ethernet interfaces (ETH0 and ETH1). Additional network adapters can be added through PCIe.

**Network priority: Ethernet > Wi-Fi > mobile network**

Connect an Ethernet cable, open **Settings** from the app drawer, and tap **Network & internet**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793554699_89b780a1_0d97_4931_9ad6_030e437ff67d.png)

Tap **Ethernet**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793554820_d030f45d_04f5_4f82_aa2d_0ac146ee1c00.png)

The default IP acquisition method is DHCP.

To configure a static IP, tap **Ethernet IP mode** and select **Static**. IPv4 is supported.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793554894_bea8217c_d889_4396_acc1_04abaac94511.png)

Tap **CONNECT** to complete the configuration.

After the connection succeeds, open **Lightning** from the app drawer.

Enter `www.forlinx.net` in the address bar to test network access.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/Image_20261222115224.png)

### 3.11 Wi-Fi Test
📚**Note:**

-  **Network priority: Ethernet > Wi-Fi > mobile network;**

-  **Disconnect the Ethernet cable during the Wi-Fi test.**


Open **Settings** from the app drawer, then tap **Network & internet**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793555074_f748f1d9_5a9d_47be_bb7a_79b091bf30e2.png) 

Tap **Internet**.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1718940864025_06484d1e_2829_47f5_a6b2_0f4fad4621f4.png)

Enable **WLAN**, select the SSID, and enter the password.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1718940864282_5bdbecbd_046b_46de_858f_b19ec4f40b3c.png)

After the connection succeeds, open **Lightning** from the app drawer.

Enter `www.forlinx.net` in the address bar to test network access.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/Image_20261222115224.png)

### 3.12 Wi-Fi Hotspot Test
The OK3576 can share Ethernet or mobile network access through Wi-Fi. Connect an Ethernet cable first and verify that Ethernet access works.

Open **Settings** from the app drawer, then tap **Network & internet**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793555438_b7431df0_34f1_4a00_b3df_55f4ecfd20ed.png) 

Tap **Hotspot & tethering**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793555529_55b79eac_ff36_4eeb_9794_affd6c390ef7.png) 

Tap **WLAN hotspot**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793555674_277cb8d6_c054_4641_816d_066ae556ad04.png) 

Enable the WLAN hotspot and configure the hotspot name and password.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793555792_730b98ba_cec5_4392_8941_22e1e9d137df.png) 

After a smartphone connects to the hotspot, it should have internet access.

### **3.13** 4G/5G Module Test
📚**Note:**

- **Network priority: Ethernet > Wi-Fi > mobile network;**
- **When using a 4G module, set switch S2 to ON.**

The OK3576 carrier board supports 4G modules (EM05) and 5G modules (RM500U). Before testing, power off the development board, install the 4G/5G module, insert the SIM card in the correct orientation, and then power on the development board.

Open **Settings** from the app drawer, then tap **Network & internet**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793555884_d0c647ac_2c88_436f_8c91_d9b30b98c50c.png)

The board should now show a successful connection to China Unicom.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1718940866665_05981542_30f0_4e0c_b6a8_6724a66c585f.png)

After the connection succeeds, open **Lightning** from the app drawer.

Enter `www.forlinx.net` in the address bar to test network access.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/Image_20261222115224.png) 

### 3.14 Bluetooth Test
📚**Note: iPhone Bluetooth connections are not currently supported.**

Bluetooth testing on the OK3576 platform uses a combined Wi-Fi/Bluetooth module. The board operates as a Bluetooth master device.

The following procedure describes a Bluetooth mouse test:

Open **Settings** from the app drawer, then tap **Connected devices**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793556196_80eaf4e4_b491_4d45_b69a_281bc5dadc6c.png)

Tap **Pair new device**, and put the Bluetooth mouse into pairing mode.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793556289_f28501f0_7db8_420e_97b8_01a3af1b402d.png) 

Tap the Bluetooth mouse in the device list.

Tap **Pair**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793556490_82474c46_38de_4c75_9e22_b7838e5e8693.png) 

After the connection succeeds, a mouse pointer appears on the desktop.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793556617_5622736c_6a8d_4a3d_abf4_92bd78489c87.png)

### **3.15** Button Test (Sleep and Wake)
The development board provides eight buttons: VOL+, VOL-, MENU, ESC, HOME, PWRON, RESET, and Maskroom.

| **Button** | **Function** |
| --- | --- |
| Recovery/VOL+ | Volume up |
| VOL- | Volume down |
| PWRON | Sleep/wake and power on/off |
| Maskroom | Enter Maskrom mode together with RESET |
| RESET | Reset |
| MENU | Open menu, home screen settings, widgets, and wallpapers |
| ESC | Back |

The board is configured not to enter sleep automatically. Shortly press PWRON to turn off the screen and enter sleep mode. Do not connect wake sources such as USB OTG to the carrier board, and do not expect sleep mode while the Type-C port is connected to a PC. The sleep-mode console output is shown below:
![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1796966899641_a8cf0989_60e4_4310_9d92_ca32e9ba1642.png)

Check the CPU state: `on` means enabled and `off` means disabled.

```plain
console:/ # cat /sys/devices/system/cpu/online
0-7
console:/ # cat /sys/devices/system/cpu/offline

console:/ #
```

In sleep mode, briefly press PWRON again to wake the CPU. Press and hold PWRON to shut down the development board.

The functions of the remaining buttons are straightforward; test them as needed.

### 3.16 MicroSD and USB Storage Test
This test covers microSD and USB storage devices. The following procedure uses a microSD card as an example.

Open **Settings** from the app drawer and tap **Storage** to view internal storage and inserted storage devices.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793556715_3ea077b9_1d4f_498e_a4bb_27f8317e892c.png) 

Select the microSD card.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793556828_69dd204e_f5a7_48c2_ab82_04d7d9478483.png) 

Tap **Files** to manage files on the microSD card.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793556923_038df4b5_3781_4d78_9ee4_25874caabec8.png) 

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793557028_cf70e90f_3edc_4ddd_b2dd_6bf298d2851e.png)

### 3.17 USB Mouse Test
After the system starts, connect a USB mouse to a USB host port. A pointer appears on the screen, and the Android system can be operated with the mouse.

### 3.18 USB OTG Interface Test
The OK3576 development board supports USB OTG.

Connect the development board to a PC through the Type-C port. The PC should detect the board as shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1718940872870_c63a428a_532c_47f4_878a_630f552f06dc.png) 

Open **Settings** from the app drawer, then tap **Connected devices**.

Tap **USB**.

Tap **File transfer**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793557669_0b94ea97_8387_412a_a1e7_602ddf166380.png) 

Open **This PC** on the computer. The `ok3576_up5` device appears and files can be transferred to or from the development board.

![Windows device recognition showing the ok3576_up5 removable device](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/windows_device_recognition_en.png)

### 3.19 UART Test
The OK3576 carrier board schematic exposes UART0, UART4, UART5, UART2, and UART8. UART0 is the debug serial port, UART4 is the Bluetooth serial port, UART5 and UART2 are RS-485 ports, and UART8 is a TTL serial port.

| **UART** | **Device Node** | **Description** |
| --- | --- | --- |
| UART0 |  | Debug serial port; not available for this test |
| UART4 | /dev/ttyS4 | Used by Bluetooth; not separately exposed for this test |
| UART5 | /dev/ttyS5 | RS-485 |
| UART2 | /dev/ttyS2 | RS-485 |
| UART8 | /dev/ttyS8 | TTL |


This test uses UART5 and UART6 for RS-485 loopback testing. Before testing, connect A to A and B to B on the two RS-485 interfaces. The carrier-board connectors are shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793557922_bdf0e3c7_4cef_4dad_9f6d_73e85b69a974.jpg) 

Open **SerialPortTest** from the app drawer and tap **Setup**.

Set **Device** to `ttyS5`.

Set **Baud rate** to `115200`.

Set **Display format** to `char`.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793558062_b3253ec7_5dbc_4645_9b74_1ffd9a42fe33.png) 

Tap **CONSOLE** in the previous menu to test sending and receiving data.

Open ttyS6 in the command terminal and send data.

```plain
console:/ # stty -F /dev/ttyS6 raw speed 115200
115200
console:/ # echo 123 > /dev/ttyS6
console:/ #
```

The app now receives data from ttyS6, as shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1718940874004_57297b44_a639_4f3c_8085_b55823a4aaf3.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1718940874230_15709e28_b324_4fec_8ac8_c4d39c97d49e.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1718940874414_b8f2501b_6f8a_47b6_add9_3053bc10fc40.png)

Open ttyS6 in the command terminal and receive data.

```plain
console:/ # stty -F /dev/ttyS6 raw speed 115200
115200
console:/ # cat /dev/ttyS6
```

Enter the data to send in the app's **Emission** text field and tap **SEND**, as shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793558266_d022d091_083d_4a92_bb96_02256f7c8787.png) 

The command terminal receives data from ttyS5.

```plain
console:/ # stty -F /dev/ttyS6 raw speed 115200
115200
console:/ # cat /dev/ttyS6
qwer
```

### 3.20 Camera Test
The system supports OV13855 cameras (connected to P33), OV5645 cameras (connected to P13, P14, or P15), and UVC cameras (connected to a USB interface).

Open **Camera** from the app drawer and configure the required permissions.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1718940878930_a2a62514_7da5_475c_ab45_b021f234801d.png) 

Preview screen

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793558539_f3e19655_c103_4fac_af2d_80d0957cbf93.png) 

Swipe right on the preview screen to switch between photo and video modes.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1718940880055_4ec30317_f3cd_43e1_b53e_ccd7d1323346.png) 

Swipe left on the preview screen and tap the first icon ![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793558787_2554f9e2_5f7e_4bb1_a655_a82b4d14ac6f.jpg) to switch cameras. This Camera app supports two cameras.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793558870_3b802f26_7610_4e5f_97cf_59fa25690afc.png) 

Open **MultipleCamera** from the app drawer to display multiple camera feeds simultaneously at 640 × 480.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793558952_69756fa3_4fb1_4d50_bc6b_83a2b92701c5.png)

### 3.21 HDMI and eDP Resolution Test
The OK3576 platform supports dynamic HDMI resolution configuration.

The OK3576 CPU provides three Video Ports: VP0 supports up to 4K@120 Hz at 10-bit and connects to HDMI; VP1 supports up to 2560 × 1600@60 Hz at 10-bit and connects to DSI (MIPI display); and VP3 supports up to 1920 × 1080@60 Hz and connects to eDP (Type-C). The Video Port-to-output-interface mapping can be changed in the device tree.

Open **Settings** from the app drawer, then tap **Display**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793559053_5cbce303_afc3_402a_a2af_0f5c23ad6d7c.png) 

Tap **HDMI**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793559222_079b57bf_abec_4e08_a63c_72d3727f04dc.png) 

Configure the HDMI display parameters on this screen.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793559334_14816cdf_7983_4c11_b3d9_d85b9c11a777.png) 

### 3.22 Factory Reset
The OK3576 platform supports a factory reset.

Open **Settings** from the app drawer, then tap **System**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793559460_b0463266_bbc4_4c6c_a10c_b444e1fafe97.png) 

Tap **Reset options**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793559579_a278a245_4314_4060_9d60_c0a76b74a15d.png) 

Select the data to reset based on your requirements and wait for the OK3576 to restore the default factory state. Do not disconnect power during the reset.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793559703_46fea020_f43f_4ddd_8b8f_33a9a935c62f.png)

### 3.23 Installing an APK from a microSD Card
Copy the APK file to a microSD card, then open the card directory in the **Files** app as described earlier.

Tap the APK file. In the dialog, tap **Settings**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793559837_b37e61f6_777d_45d6_b56a_1850df6384a2.png) 

Enable **Allow from this source**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793560003_96b9ca87_69d2_4c9d_a35a_d0f849762361.png) 

### 3.24 Root Access Test
Open **Settings** from the app drawer, then tap **About tablet**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793560151_161a89d3_c264_46b9_9b37_ee6ed0c8ee32.png) 

Tap **Build number** seven times.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793560294_35b28567_cd91_4a13_a2fb_631d16ac6ae3.png) 

Return to the previous menu and tap **System**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793560486_c2d6392d_ed5a_4823_b56b_adca9b606f29.png) 

Tap **Developer options**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793560588_ac300f3b_dbdb_4d1e_8fce_e7fa0cbc4147.png) 

Locate **Root authorization**.

This switch controls root access in the following contexts:

- Obtaining root privileges with `su` in the serial terminal;
- Obtaining root privileges with `adb root`;
- Obtaining root privileges by system apps.

Open **RootChecker** from the app drawer to test whether a system app can obtain root privileges.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793560946_7f89af88_5cba_4570_a7e8_f095581163a5.png) 

### 3.25 Screen Lock Test
**Note: The OK3576 does not lock the screen by default.**

Open **Settings** from the app drawer, then tap **Security & privacy**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793561092_c28be54f_8aaa_40aa_91be_bf9388de4d8f.png) 

Tap **Device unlock**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793561289_be5887d6_f06a_4f8e_a0c5_01d26f3b52d2.png) 

Tap **Screen lock**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793561434_4b823bfb_7725_47f1_afdd_f0480dd3fdf2.png) 

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793561629_ade5032a_3c87_48ce_84e2_a853fa496c5e.png)

### **3.26** CAN Test
The OK3576-UP5 provides two CAN buses and does not support CAN FD.

CAN parameters can be configured in **Settings** or in the **CAN** app.

Open **Settings** from the app drawer, then tap **Network & internet**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793561733_71af9355_d6e6_4b38_bab7_1e6350a37e60.png) 

Tap **CAN**.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793561992_ace50021_3eb8_4d1e_bdbd_f4e0f98c7bef.png) 

Set the baud rate for CAN0 and CAN1.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793562256_d624c6b5_3fa7_4721_afcd_4845d2400587.png) 

Short H to L on both CAN0 and CAN1 for the loopback test.

Open the **CAN** app from the app drawer.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793562535_8afacedf_d364_490d_9c46_5394844fc868.png) 

Tap **SETTING** to configure the CAN parameters, then tap **CAN_ON** to enable CAN.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793562633_c11a7c5d_4cc9_4dfd_84c3_844cb7376d2d.png) 

At this point, run `cangen` in the command terminal (root privileges are required). Data appears in the app.

```plain
console:/ # cangen -vv -n 5 can1
  can1  720   [1]  50
  can1  3A9   [5]  F0 83 11 7A C0
  can1  497   [7]  6E 47 E2 7D F2 82 A1
  can1  58A   [8]  F4 52 01 19 37 A5 2B 18
  can1  778   [4]  0D 0D 59 32
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793562750_32937def_d743_49e2_a2bb_3c75af90b949.png) 

Run `candump` in the command terminal. Enter hexadecimal data in the text field at the bottom of the app and tap **SEND**. The command terminal receives the data.

```plain
console:/ # candump can1
  can1  123   [8]  12 34 56 78 12 34 56 78
  can1  123   [8]  12 34 56 78 12 34 56 78
  can1  123   [8]  12 34 56 78 12 34 56 78
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793562859_28c0cad8_f596_4c23_823d_213b5debb926.png) 

### 3.27 Watchdog Test
Open **WatchdogTest** from the app drawer.

Set the timeout and tap **Start** to enable the watchdog. Tap **Feed** to refresh the watchdog. If the watchdog is not fed within the timeout, the development board resets.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793562962_258a302b_bf83_4e89_b7c7_1885b9e6a5b2.png) 

### 3.28 ADC Test
Open **ADCTest** from the app drawer. The displayed value is the ADC reading.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793563106_dfc810b1_5ec2_46ba_9345_444b90088861.png) 

### 3.29 GPIO Test
The OK3576-UP5 GPIOs are divided into CPU-direct GPIOs and expanded I/O GPIOs.

CPU-direct GPIOs use the name `GPIOx_yz`, where x = 0–4, y = A–D, and z = 0–7.

`pin_number = x × 32 + (y - 'A') × 8 + z`

Expanded I/O GPIOs use the name `Pxy`, where x = 0–2 and y = 0–7.

`pin_number = 485 + x × 8 + y`

Examples:

GPIO1_D5 (CPU-direct):

`pin_number = 1 × 32 + (D - A) × 8 + 5 = 61`

P12 (expanded):

`pin_number = 485 + 1 × 8 + 2 = 495`

Open **GPIOTest** from the app drawer. Enter the calculated `pin_number` in the text field and tap **Open** to enable the GPIO. The GPIO can then be read or set to 1 or 0.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793563247_3b62d3f1_5699_489c_af01_f01f031a524e.png) 

### 3.30 U-Boot Menu
Open **UbootMenu** from the app drawer to configure display on/off, the primary display, DPI, and related settings.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793563343_8a230a4e_7984_4764_a55f_984bbeb80bf6.png) 

### 3.31 Silent Installation
Open **SilentInstallDemo** from the app drawer and tap **Install silent** to silently install `/storage/emulated/0/Android/data/com.forlinx.SilentInstallDemo/files/test.apk`. Place the APK at this location in advance. Users can modify the SilentInstallDemo source code to implement silent installation as needed.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793563460_58994a8e_d898_4e77_9543_870228667bc2.png)

### 3.32 SPI Interface Test
Open **FltestSpiDemo** from the app drawer. Connect the SPI MISO and MOSI lines, select the corresponding SPI interface for **Device**, select the SPI mode, and tap **OPEN** to open the SPI send/receive page.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1796966900069_bbd08e95_5f0c_4b5f_8ae2_9642e080b719.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1796966900129_73d6ff57_823a_400e_b4f4_f4d39eea3a5b.png)

On the SPI send/receive test page, enter `12345678456` in **Send Data** and tap **TRANSFER**.
The sent text `12345678456` appears in **Received Data**, indicating that the test passed.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1796966900201_e07b5f8d_594a_4ec1_b33a_5d18e14d9061.png)



## 4. Flashing the System

### 4.1 Flashing the System over OTG
#### 4.1.1 Installing the OTG Driver
🛤️ Path: `3-Tools\DriverAssitant_v5.13.zip`

Extract the file to any directory and run it with administrator privileges.

Open `DriverInstall.exe`.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/33_L1841_1787727807326_0455b4d2_d755_4729_98bc_d225de82ed41.png)

Click **Install Driver**.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/34_L1845_1787727807596_1db60625_96f0_487b_a52c_98653b6ba06a.png)

#### **4.1.2** OTG Flashing Test
**4.1.2.1 RKDevTool Flashing Test**

🛤️ Path: `3-Tools\RKDevTool_v3.30_for_window.zip`

RKDevTool is a development utility provided by Rockchip. Before use, extract it to a path containing only English characters. Connect the development board to the host through the Type-C port labeled Typc0. Press and hold the board's **Recovery** button, press **Reset** to reset the system, and release **Recovery** approximately two seconds later. RKDevTool should detect a Loader device.

 ![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793565386_ec93e535_b051_4a3d_89c2_af3ca1099564.png)**Note: **

- **To detect the device, keep the Recovery button pressed while the development board is powered on;**

-  **Although the extraction directory should not normally affect RKDevTool, some users have reported that a path containing only English characters is required. If the interface differs from the one shown below, extract the utility to an English-only path.**


Open RKDevTool:

![image-070](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/image_070.png)

Click the **Upgrade Firmware** tab, then click **Firmware** and select the complete upgrade image `update.img`. Wait while the utility parses the firmware.

![image-080](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/image_080_1797920490856.png)

Click **Advanced Function** -> **Erase All** to erase the device.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/image_071.png)

Click **Upgrade Firmware** -> **Upgrade** to begin flashing.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/image_072.png)

**MASKROM Mode**

If Loader mode is unavailable because Loader is damaged, press and hold the red **Maskroom** button and press the reset button to enter Maskrom mode.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/image_073.png) 

RKDevTool should detect a Maskrom device. The flashing procedure is the same as in Loader mode. Using `update.img` is recommended.

**Note: **

- **In Maskrom mode, do not click Device Partition Table; this action is invalid;**
-  **Flashing an individual image in Maskrom mode does not clear U-Boot environment variables.**

- **Flashing an Individual Image.**


Use this function when a single image needs to be flashed. It is available only in Loader mode.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/image_080.png) 

- Click the **Download Image** tab;
- Click **Device Partition Table** to read the image partition locations;
- Select the checkboxes for the images to flash individually;
- Click the path field to select each image;
- Click **Run** to start flashing;
- Reboot the board after flashing completes.

**4.1.2.2 FactoryTool Flashing Test**

FactoryTool is used for batch OTG flashing in production. It does not need to parse an image and supports batch flashing and some larger image files. If RKDevTool is not compatible with a specific file or workflow, try FactoryTool. Before use, extract it to a path containing only English characters. Connect the development board to the host through Type-C, press and hold **Recovery**, press **Reset** to reset the system, and release **Recovery** approximately two seconds later. The Rockchip utility should detect a Loader device.

  **Note:** 

- **To detect the device, keep the Recovery button pressed while the development board is powered on;**

-  **Although the extraction directory should not normally affect the utility, some users have reported that a path containing only English characters is required. If the interface differs from the one shown below, extract the utility to an English-only path.**

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1719278372564_b2d07d5e_1a3a_489b_833e_a89f8b946368.png)

Click **Firmware**, click **Run**, and FactoryTool automatically begins flashing when a Loader device is detected.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/1719278373317_68796c78_84ac_4218_92c9_0a30ec517c45.png)

### 4.2 Flashing the System from a microSD Card
Creating and using a bootable microSD card

  ![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793565386_ec93e535_b051_4a3d_89c2_af3ca1099564.png) **Note: Testing shows that microSD cards up to 16 GB are supported. Cards of 32 GB or larger may fail to flash.**

Copy `SDDiskTool_v1.69.zip` from the tools directory in the documentation package to any directory on Windows. Run `SD_Firmware_Tool.exe` with administrator privileges.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/sd_tool_0_explorer_en.png) 

Select the disk device, enable **Firmware Upgrade**, and select `update.img`. Click **Start**.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-manual-en/sd_tool_5_created_en.png) 

Insert the microSD card into the development board and power on the board. The system automatically begins the flashing process. After flashing completes, the screen and serial terminal display:

Please remove SD CARD!!!, wait for reboot.

At this point, remove the microSD card. The system restarts automatically. Do not disconnect power directly.

During batch production, flashing status can be determined from the heartbeat LED on the SoM. Its states are:

1. Kernel startup: The heartbeat LED blinks regularly at intervals.

2. Flash preparation: The eMMC indicator is off.

3. Flashing: The eMMC indicator remains on.

4. Flash complete: The heartbeat LED blinks regularly at intervals.

If the board does not restart automatically after the microSD card is removed, restart it manually. Wait patiently while flashing is in progress.

## 5. System OTA Upgrade Test

OTA (over-the-air) upgrade is the standard software upgrade method provided by Android. The current system supports two OTA methods: local full-package upgrade and network upgrade.

OTA packages are divided into full and incremental packages. A full package contains the complete system. An incremental package contains only the differences between V1.0 and V2.0 and can upgrade V2.0 only when V1.0 is already installed on the development board.

For the build procedure, refer to the *OK3576-UP5 Android 14 User Compilation Manual*.

**<font style="color:#df2a3f;">OTA upgrades may fail on the 2 GB RAM version of the OK3576-UP5 because of insufficient available memory. Users of this model should trim unnecessary system services according to actual usage requirements.</font>**

### 5.1 OTA Upgrade
#### 5.1.1 Local Upgrade
Copy the generated full or incremental OTA package to the root directory of a USB drive or microSD card, or to `/storage/emulated/0`. The system detects the package automatically and opens an upgrade dialog.

The following procedure uses ADB:

```bash
adb root
adb remount
adb push ok3576_up5-ota-eng.root.zip /storage/emulated/0/update.zip
```

After uploading the OTA package with ADB, restart the development board to trigger package detection.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793568208_703b6412_01c4_48c4_b33b_774c7c79d1f8.png)

Tap **Install**.

The debugging window prints the following information:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793568499_cd64dd67_8f70_4804_a9cc_fd572e141bd3.jpg) 

The board then reboots into Recovery mode and applies the OTA package automatically. Do not disconnect power. After the upgrade completes, the board reboots to the Android home screen.

After the system restarts, a dialog confirms that the upgrade succeeded.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-C_Android_14_User_Manual/1730793568604_7d8daa3f_b9df_4cc8_ae55_a392366727f3.png) 

Tap **Yes**.

Verify that the Android system has been updated.

**Note: The firmware upgrade prompt after reboot is expected if `update.zip` is present. Remove `update.zip` if the firmware upgrade dialog is no longer required.**

#### 5.1.2 Remote Upgrade
**1. Server:**

This implementation uses a static HTTP server. The server root directory must contain `cmd.json`. The board sends a GET request for `cmd.json`, then determines whether an upgrade is required.

The `cmd.json` file has the following format:

```json
{
    "products": [
        {
            "name": "OK3576-UP5",
            "version": "1.0",
            "path": "./update.zip"
        },
        {
            "name": "OK3576J-C",
            "version": "1.1",
            "path": "./update.zip"
        }

    ]
}
```

+ The `products` array can contain multiple products.
    - `name`: Unique product name.
    - `version`: Version number in `x.y` format (provided as a decimal-style string).
    - `path`: Relative image path.

**2. Board:**

`device/rockchip/rk3576/ok3576_up5/ok3576_up5.mk`

+ `ro.vendor.ota.host=192.168.1.39:8000`
    - OTA server
+ `ro.vendor.ota.product.name=OK3576-UP5`
    - Product name, corresponding to `cmd.json`
+ `ro.vendor.ota.product.version=1.0`
    - Version, corresponding to `cmd.json`
    - Before upgrading, the board compares the current version with the server image version and updates only when the server version is newer.
        * The system does not verify the actual version in `update.zip`; it relies on `cmd.json`. Ensure that `cmd.json` and `update.zip` match.

`vendor/forlinx/FLUpdate/`

+ OTA remote upgrade
    - Detect network status. If Ethernet or Wi-Fi is connected successfully, connect to the server and read `cmd.json`.
    - Determine whether an upgrade is required according to `cmd.json`.
    - If an upgrade is required, download the image to `/storage/emulated/0/update_dl.zip`.

**3. HTTP Server:**

`gohttpserver_1.1.4_windows_amd64` is a simple HTTP server.

[https://github.com/codeskyblue/gohttpserver](https://github.com/codeskyblue/gohttpserver)

It meets the OTA requirements. For usage instructions, refer to the [README](https://github.com/codeskyblue/gohttpserver#readme).



