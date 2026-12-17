# Linux 6.1_User's Compilation Manual_V1.0

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.
Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## Intended Readers

This manual is intended for:

Software development engineers

## Application Scope

This manual applies to the Forlinx OK3588-UP5 platform running Linux 6.1. Adapt the instructions as necessary when using other platforms.

## Revision History

|  **Date**  | **Manual Version** | **SoM Version** | **Carrier Board Version** | **Revision History** |
| :--------: | :----------------: | :-------------: | :-----------------------: | -------------------- |
| 04/12/2026 |        V1.0        |      V1.1       |      V1.2 and above       | Initial release      |

## Overview

This manual describes how to set up a Linux development environment and cross-compile software for Forlinx Embedded development boards.

For users new to the platform, Forlinx recommends the preconfigured development environment to reduce setup time.

Linux can be installed on a physical machine as a standalone or dual-boot system, or in a virtual machine (VM). This manual covers Ubuntu installation in a VM. For general VM use, at least 6 GB of host RAM and 2 GB of guest RAM are recommended to maintain Windows performance. 
See Section 4.2 for build-specific memory requirements.

This manual is divided into five chapters:

+ Chapter 1 describes the installation of VMware. The version used is VMware® Workstation 17 Pro v17.0.0. Users must install VMware before using the Ubuntu development environment.
+ Chapter 2 describes how to load the Ubuntu development environment provided by Forlinx. The environment is 64-bit Ubuntu 22.04.
+ Chapter 3 covers the creation and configuration of a new 64-bit Ubuntu 22.04 development environment.
+ Chapter 4 describes how to compile the source code for the development board.
+ Chapter 5 explains how to compile C and Qt applications.

The following describes some symbols and formats used in this manual:

| **Format** | **Meaning** |
| --- | --- |
| **Note** | Notes or information that requires special attention; be sure to read carefully |
| 📚 | Notes related to test chapters |
| 🛤️ | Indicates a relevant path |
| <font style="color:blue;background-color:#d7d7d7;">Blue font on grey background</font> | A command entered on the command line; must be typed manually |
| <font style="color:black;background-color:#d7d7d7;">Black  font on gray back ground</font> | Serial port output after a command is entered |
| **<font style="color:black;background-color:#d7d7d7;">Bold black font on grey background</font>** | Key information in the serial port output |
| // | Explanation of an input command or output message |
| username@hostname | For example, `root@OK3588-buildroot:~#`: development board serial port and network login account information; Ubuntu account information. <br />You can identify the environment in which an operation is performed from this information |

Example: after packaging the filesystem, use `ls` to view the generated files:

```bash
forlinx@ubuntu:~/3588$ ls //list the files in this directory
OK3588-linux-source.tar.bz2 OK3588-linux-source.tar.bz2.00 OK3588-linux-source.tar.bz2.01 OK3588-linux-source.tar.bz2.02 OK3588-linux-source.tar.bz2.03 OK3588-linux-source.tar.bz2.04
```

+ `forlinx@ubuntu`: the username is `forlinx` and the hostname is `ubuntu`, indicating that the operation is performed in the Ubuntu development environment.
+ `//`: an explanation of the operation; it does not need to be typed.
+ <font style="color:blue;background-color:#d7d7d7;">ls mode</font>: gray background with blue text, indicating a command that must be typed manually.
+ **OK3588-linux-source.tar.bz2**: gray background with black text is the output after the command is entered; bold text is key information — here, the packaged filesystem.
+ For details, refer to the OK3588-UP5 user materials. In this document, directories mentioned in the user materials use the OK3588-UP5 user materials directory as the root.

## 1. VMware Workstation Installation

This chapter covers installation of VMware Workstation 17 Pro v17.0.0.

### 1.1 VMware Workstation Download

Register for a Broadcom account, sign in, and download VMware Workstation Pro from [https://support.broadcom.com/group/ecx/downloads](https://support.broadcom.com/group/ecx/downloads).

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351236198_c2c485fc_7660_4c2b_8652_4b0df234ef77.png)

Search for **VMware Workstation** and select VMware Workstation Pro in the results.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351236345_41174115_357d_4f59_9da9_4849cbebe864.png)

Download the required version of VMware Workstation Pro.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351236437_ee4b136b_dcae_480d_9170_c75fc927503b.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351236539_a121e471_c41d_4981_884d_b49a67f1fe6f.png)

Click **Yes**, fill in your personal information, and then click **Yes**.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351236772_1fd92e6f_480e_4eee_b292_0fbf6c68b36d.png)

### 1.2 VMware Workstation Installation

1. Double-click the downloaded installer and click **Next** in the installation wizard.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/2.png)

2. Select **I accept the terms in the license agreement** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/3.png)

3. Select the installation directory and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/4.png)

4. Select the product update and customer experience improvement program options, and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/5.png)

5. Select the option to create shortcuts and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/6.png)

6. Click **Install**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/7.png)

7. Wait for the installation to complete.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/8.png)

8. When the installation is complete, click **Finish**; alternatively, click **License** and enter your license key.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/9.png)

## 2. Pre-configured Ubuntu Development Environment

> **Note:**
>
> + **Beginners are advised to use the virtual machine environment already prepared by Forlinx, which has the cross compiler and Qt environment installed. After reading this chapter, you can skip directly to the compilation chapters.**
> + **The default user of the provided development environment is `forlinx`, and the password is `forlinx`.**
> + **You can obtain the software and hardware documents, source code, and development environment from the network drive link provided by our company. You need to obtain download permission from sales before you can download them yourself.**

### 2.1 Development Environment Download and Verification

The supplied development environment is based on Ubuntu 22.04.

VMware supports both preconfigured and newly created virtual machines. This section covers the preconfigured environment.

Download the development environment provided by Forlinx. Calculate the MD5 checksum of each archive and compare it with the supplied checksum file. Download the archive again if the values do not match.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351239248_fd56aead_7af4_47fe_afe1_d476b1415c92.png)

1. Hold down the **Shift** key, right-click an empty area of the folder, and select **Open PowerShell window here** to open the window shown below.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351239391_0e6f2158_5242_4c39_8c0f_de16e79da320.png)

2. Enter the command `certutil -hashfile <filename> md5` to verify each archive in turn, and compare the result with the MD5 values in the `checksums.md5` file. If a checksum does not match, download the source again from the network drive.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351239487_bb7c6065_4e5a_4502_ae59_341ed07978e4.png)

3. After verifying the checksums, select all archives and extract them to the current directory.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351239573_8b060822_fa0d_48ba_8ba2_faf31b9b7336.png)

### 2.2 Development Environment Startup

1. Open VMware Workstation and click **Open a Virtual Machine**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/11.png)

2. Browse to the extracted `OK35XX-linux6.1-VM17-ubuntu22.04` directory, select **OK35XX.vmx**, and click **Open**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351239739_7c148c4d_32dd_49c2_9495_9f983576f73e.png)

3. After loading, click **Power on this virtual machine**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/12.png)

4. Click **I copied it**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1719278549304_2128d94e_45fa_4091_83c8_678157602b7b.png)

5. Log in with the default username `forlinx` and password `forlinx`.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351240002_7e44a76c_fc17_4a1c_9f68_a86c7a9fdd17.png)

   The system display is shown below.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1779074935696_ad89ca8a_9c1c_4538_8541_0b0c4bc19fbe.png)

## 3. New Ubuntu Development Environment Setup

> **Note: Forlinx recommends the preconfigured virtual machine for new users. Skip this chapter if you do not need to create a new development environment.**

### 3.1 Ubuntu System Setup

#### 3.1.1 Ubuntu Virtual Machine Creation

1. Open VMware Workstation and click **Create a New Virtual Machine**. Select **Custom (advanced)** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1719278531825_28237039_37c8_4a5f_8597_f64b71e7e312.png)

2. Select the hardware compatibility **Workstation 17.x** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1719278532008_920d71ea_3371_425c_9b27_a15b1789fdf9.png)

3. Select **Install the operating system later** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1730771137989_9e9d0e8c_e015_469c_8a26_8317cb9b1097.png)

4. Select **Linux** as the operating system and **Ubuntu 64-bit** as the version, then click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/16.png)

5. Specify the virtual machine name and installation path, then click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/17.png)

6. Set the number of processors to **4** and the number of cores per processor to **1**, then click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/18.png)

7. Set the virtual machine memory to **16384 MB** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/19.png)

8. Select **Use network address translation (NAT)** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/20.png)

9. Select **LSI Logic** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/21.png)

10. Select **SCSI** and click **Next**.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/22.png)

11. Select **Create a new virtual disk** and click **Next**.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/23.png)

12. Set the maximum disk size to **200 GB**, select **Split virtual disk into multiple files**, and click **Next**.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/24.png)

13. Use the default name and click **Next**.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/25.png)

14. Click **Finish**.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/26.png)

Review the virtual machine configuration in VMware Workstation.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/27.png)

The virtual machine is now ready for Ubuntu installation.

The next section describes Ubuntu installation in the virtual machine.

#### 3.1.2 Ubuntu Installation

##### 3.1.2.1 Ubuntu Image Download

Download the 64-bit Ubuntu 22.04.5 image, `ubuntu-22.04.5-desktop-amd64.iso`, from [https://releases.ubuntu.com/jammy/](https://releases.ubuntu.com/jammy/).

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351243303_8c320e35_6dde_4820_a351_44e78da724d3.png)

##### 3.1.2.2 Ubuntu Image Installation

1. Click **Edit virtual machine settings**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/28.png)

   The virtual machine settings menu appears, as shown below.

2. Click **CD/DVD (SATA)**, select **Use ISO image file**, browse to and select the previously downloaded `ubuntu-22.04.5-desktop-amd64.iso` image, and then click **OK**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/29.png)

3. Ensure network connectivity, then click **Power on this virtual machine** to start Ubuntu installation.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/30.png)

5. After the virtual machine starts, wait for the installation screen shown below to appear and click **Install Ubuntu** on the right.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351244157_27338450_3dd2_422e_bbd2_2607e2def408.png)

6. Select the preferred language and click **Continue**. The default language is English and can be changed later.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351244251_843fad95_fd60_457b_b414_46b5b030a91b.png)

7. Select **Normal installation** and click **Continue**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351244351_cdd6abd4_0e53_4bd0_b4cc_6eff81ce63a3.png)

8. Select **Erase disk and install Ubuntu** and click **Install Now**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351244444_9c6549f2_4beb_4e86_bc59_3bccd6047e97.png)

9. Click **Continue**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351244531_fc7ac72a_7dea_4e59_8d28_256353e2c215.png)

10. Enter **Shanghai** and click **Continue**.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1796691705118_a686e8e1_f622_445e_9eaf_1eacccb821e7.png)

11. Set your name, computer name, account, password, and confirm password, then click **Continue**.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351244736_58891a44_f216_497f_8a70_e1d4fd204deb.png)

12. When the installation is complete, the system screen is shown below. Click the `forlinx` account and enter the password `forlinx`.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351244837_c642b486_dd2f_443d_9cff_f6d7e3e70118.png)

You will then enter the system desktop.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351244971_529a5f99_8e1d_4419_911d_9b0f57442d1b.png)

#### 3.1.3 Basic Ubuntu Configuration

After installing Ubuntu 22.04, some configuration is required.

##### 3.1.3.1 open-vm-tools Installation

Install open-vm-tools to enable clipboard sharing and file drag-and-drop between the Windows host and the virtual machine. Right-click the desktop and select **Open in Terminal**.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351245112_d26027e8_0cca_404b_8b67_ccf4e09fdb58.png)

```plain
forlinx@ubuntu:~$ sudo apt-get update                        //update the download source information
forlinx@ubuntu:~$ sudo apt-get install open-vm-tools open-vm-tools-desktop //install open-vm-tools
```

After installing open-vm-tools, restart the virtual machine. Click **View** in the menu bar, then **Resize Guest Display**, then **Autofit Guest** to enable full-screen display.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351245234_3f1f97b0_a0a1_4cd8_92f8_30a0678bf1fc.png)

##### 3.1.3.2 Basic Settings

Use the Ubuntu settings interface shown below to configure the system.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351245406_b778a8fb_61fa_4dda_a74c_4f360b94b713.png)

#### 3.1.4 Ubuntu Network Configuration

##### 3.1.4.1 NAT Mode

Before using the network, make sure the virtual machine can connect to the Internet. Click **Edit Virtual Machine Settings**.

Change the network adapter's network connection mode to **NAT mode**.

![Image](33.png)

In NAT mode, the virtual machine can obtain its IP address dynamically and access external networks through the host network connection.

Open Settings:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351245766_d6340c53_122a_4d6a_b593_0dfce48cd561.png)

Configure the network:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351245870_6d92621b_c27a_4ad2_b89d_f1368a1c7c3f.png)

Set the network to obtain an IP address automatically, set DNS to `8.8.8.8`, and click **Apply**.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351245969_ae58f7a1_d3c1_4b76_a5bf_627de336f582.png)

##### 3.1.4.2 Bridged Mode

For the TFTP and SFTP setups described in this manual, use bridged mode. Configure the Ubuntu and host IP addresses on the same subnet.

Change the network adapter's network connection mode to **Bridged mode**.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/34.png)

Open Settings:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351245766_d6340c53_122a_4d6a_b593_0dfce48cd561.png)

Configure the network:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351246508_4d1fc906_b51e_429a_904c_3366984cdc70.png)

Configure a static IP address on the same subnet as the host PC.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351246841_e481d060_7228_49c3_bb39_283e80f3f2d0.png)

**Note: The IP addresses and DNS values in this section are examples only. Adjust them to match your network configuration.**

#### 3.1.5 USB Flash Drive Connection

Open the virtual machine settings, select the USB controller, set compatibility to USB 3.1, and click **OK**. This setting enables USB 3.1 devices to connect to the virtual machine.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/vm_settings_en.png)

After starting the virtual machine, insert the USB flash drive. Right-click the USB drive icon in VMware Workstation and select **Connect**.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351247015_e28c2dcc_0ac1_4f35_a3a4_e2bb151548a9.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351247151_fabcada4_71b4_4a59_afa1_d73370491cbd.png)

Click the USB drive icon to enter the USB drive directory.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351247245_d5f05072_6f3c_4b5e_9f0c_716a6130638b.png)

#### 3.1.6 Basic Library Installation

Ensure Internet connectivity, then install the required packages using the following commands.

```bash
forlinx@ubuntu:~$ sudo apt-get update                        //update the download source information
forlinx@ubuntu:~$ sudo apt-get install build-essential       //provides the list of software packages required for compilation
forlinx@ubuntu:~$ sudo apt-get install libncurses*           //used to generate text-based user interfaces
forlinx@ubuntu:~$ sudo apt-get install lzop                  //compression/decompression tool based on the Lzo library
forlinx@ubuntu:~$ sudo apt-get install net-tools             //network configuration tool
```

#### 3.1.7 OK3588 Linux Build Dependencies

```bash
forlinx@ubuntu:~$ sudo apt-get update                        //update the apt-get download source
forlinx@ubuntu:~$ sudo apt-get install openssh-server vim git fakeroot libsqlite3-dev
#install the essential tool packages
forlinx@ubuntu:~$ sudo apt-get update && sudo apt-get install git ssh make gcc \
libssl-dev liblz4-tool expect expect-dev g++ patchelf chrpath gawk texinfo chrpath \
diffstat binfmt-support qemu-user-static live-build bison flex fakeroot \
cmake gcc-multilib g++-multilib unzip device-tree-compiler ncurses-dev \
libgucharmap-2-90-dev bzip2 expat gpgv2 cpp-aarch64-linux-gnu libgmp-dev \
libmpc-dev bc python-is-python3 python2 gettext scons
```

These packages are required when setting up a new OK3588 Linux build environment. Skip this step if you are not setting up the environment.

### 3.2 Cross-Compilation Toolchain Installation

🛤️ Path: `User Materials/2-Source Code and Images/2-Cross Compiler/aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz`

Copy the archive to `/home/forlinx/` in the development environment and extract it:

```bash
forlinx@ubuntu:~$ tar -zvxf aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz
```

Enter the `aarch64-buildroot-linux-gnu_sdk-buildroot` directory and run `relocate-sdk.sh`:

```bash
forlinx@ubuntu:~/aarch64-buildroot-linux-gnu_sdk-buildroot$ ./relocate-sdk.sh
```

### 3.3 Qt Creator Installation

1. Copy `qt-creator-opensource-linux-x86_64-4.7.0.run` to a directory under the current user’s home directory and run the following commands.

   🛤️ Path: `User Materials/3-Tools/qt-creator-opensource-linux-x86_64-4.7.0.run`

   ```bash
   forlinx@ubuntu:~$ chmod +x qt-creator-opensource-linux-x86_64-4.7.0.run
   forlinx@ubuntu:~$ ./qt-creator-opensource-linux-x86_64-4.7.0.run
   ```

2. A graphical installation window will appear. Click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351247350_6d92729e_f9ba_4eba_9fe9_0e0b6eca3984.png)

3. If you already have a Qt account, enter your account and password in the Login field. If you do not have a Qt account, enter your email address, password, and confirmation password in the Sign-up section, select the service terms, and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351247462_b86a32fc_32be_43d1_8bbc_91b31e4dea3e.png)

4. Click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351247562_87802ab7_63c2_4d68_9844_30e549769077.png)

5. Select the installation path or retain the default, then click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351247791_2dd9c550_c431_4b0b_98ef_066e880eedbf.png)

6. Select the complete installation and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351247887_272cbdf6_9d26_49ab_994f_11222e79fa8c.png)

7. Accept the license agreement and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351247974_e133fa5a_4f73_41e1_b3ef_9c10f79eb9ac.png)

8. Click **Install** to begin the installation.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351248155_1fe62c0e_1780_4e01_91dd_0998725729e0.png)

9. Launch Qt Creator and click **Finish**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351248300_1f85048e_1699_4c76_b79c_cd016f8e6017.png)

Qt Creator opens automatically. To launch it in the background from a terminal, run the following commands using your installation path:

```bash
forlinx@ubuntu:~$ cd /home/forlinx/qtcreator-4.7.0/bin
forlinx@ubuntu:~$ ./qtcreator &
```

The startup screen is shown below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351248396_5db82c9d_2ccc_47c3_ae46_3e892fb94f6d.png)

## 4. SDK Source Code Compilation and Development

### 4.1 Build Preparation

#### 4.1.1 Development Environment Specifications

+ Development environment OS: Ubuntu 22.04, 64-bit
+ Qt Creator version: Qt Creator 4.7.0 Based on Qt 5.15.11
+ Cross-compilation toolchain: aarch64-linux-gnu
+ Bootloader version used on the development board: u-boot-2017.09
+ Kernel version used on the development board: linux-6.1
+ Qt version ported to the development board: Qt 5.15.11

#### 4.1.2 Source Code Transfer and Extraction

🛤️ Program source code: `User Materials/2-Images and Source Code/1-Source Code/OK3588-linux-source.tar.bz2.*`

Enter the working directory, combine the split archives, and extract the source code:

```bash
forlinx@ubuntu:~$ cd /home/forlinx/work                                                //switch to the working directory
forlinx@ubuntu:~/work$ cat OK3588-linux-source.tar.bz2.* > OK3588-linux-source.tar.bz2
forlinx@ubuntu:~/work$ tar -xvf OK3588-linux-source.tar.bz2                            //extract the archive at the current location
```

Wait for extraction to complete.

#### 4.1.3 Source Code Directory Structure

```plain
forlinx@ubuntu:~/work/OK3588-linux-source$ tree -L 1
.
├── app                                                 //test sample source code
├── buildroot                                           //buildroot system related
├── build.sh -> device/rockchip/common/scripts/build.sh //build script
├── common -> device/rockchip/common                    //
├── debian                                              //debian system related
├── device                                              //
├── docs                                                //Rockchip development documents
├── external                                            //third-party libraries and external components
├── hal                                                 //
├── kernel -> kernel-6.1                                //
├── kernel-6.1                                          //kernel source code
├── Makefile -> device/rockchip/common/Makefile         //
├── output                                              //output directory
├── prebuilts                                           //prebuilt
├── README.md -> device/rockchip/common/README.md       //project description file
├── rkbin                                               //DDR initialization code
├── rkflash.sh -> device/rockchip/common/scripts/rkflash.sh //
├── rtos                                                //rtos system related
├── tools                                               //tools
├── u-boot                                              //u-boot source code
├── ubuntu                                              //ubuntu file image
└── yocto                                               //yocto system related
```

#### 4.1.4 Common Source Code File Paths

| File | Path |
| --- | --- |
| Default u-boot configuration file | OK3588-linux-source/u-boot/configs/OK3588-C_defconfig |
| Camera configuration device tree file | OK3588-linux-source/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-UP5-Camera.dtsi |
| Platform common configuration device tree file | OK3588-linux-source/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-UP5-common.dtsi |
| Top-level device tree file | OK3588-linux-source/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-UP5-linux.dts |
| Kernel configuration file | OK3588-linux-source/kernel-6.1/arch/arm64/configs/OK3588-UP5-linux_defconfig |
| Default buildroot configuration file | OK3588-linux-source/buildroot/configs/rockchip_ok3588-up5_defconfig |
| Partition table configuration file | OK3588-linux-source/device/rockchip/rk3588/parameter.txt |

### 4.2 Source Code Compilation

> **Note:**
>
> + **After extracting the kernel source code for the first time, you must perform a full build of the source code.**
> + **After the full build, you can perform individual builds as needed.**
> + **Compiling this source code requires 8 GB or more of development environment RAM. Do not modify the configuration of the VM image we provide.**

#### 4.2.1 Full Build

The source directory contains the `build.sh` script for a full build. Navigate to the source directory:

```bash
forlinx@ubuntu:~$ cd /home/forlinx/work/OK3588-linux-source
```

Run the full build command from the source directory:

```bash
forlinx@ubuntu:~/work/OK3588-linux-source$ ./build.sh
```

**Note: The SDK uses a prebuilt filesystem by default, located at `OK3588-linux-source/prebuilts/forlinx/rk3588/buildroot/rootfs.ext4`. If you need to build the filesystem yourself, simply delete or move this file.**

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351250181_a2a05504_fde4_4bcc_af20_8263264d70bd.png)

After a successful build, the system images are generated in the `rockdev` directory.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351250274_2d9772a2_8c77_4f64_8b94_a20eeab7a3cc.png)

Generated file descriptions:

| File | Description |
| --- | --- |
| boot.img | Composed of resource.img and kernel.img, contains the device tree and kernel |
| env.img | Environment variable image file |
| MiniLoaderAll.bin | miniloader image file |
| misc.img | Miscellaneous image file |
| parameter.txt | Partition table configuration file |
| recovery.img | System recovery image file |
| rootfs.img | Filesystem image file |
| uboot.img | uboot image file |
| update.img | Complete image file |
| userdata.img | User data image file |

> **Note: `update.img` is packaged for full flashing via OTG or TF card; the other files are used for step-by-step flashing. See the flashing operation in Chapter 6 of the user manual.**

#### 4.2.2 Image File Flashing

Use `update.img` for full flashing via OTG or TF card. Images generated by individual builds are not automatically included in `update.img`; flash the corresponding partitions individually. See the system flashing chapter in the user manual.

#### 4.2.3 Build Artifact Cleanup

> **Note: Use caution. This step deletes the intermediate files and image files produced by the build.**

Run the build script from the source directory:

```bash
forlinx@ubuntu: ~/work/OK3588-linux-source$ ./build.sh cleanall
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351250346_12678c8b_aeb1_4f51_8ddf_0de8c3180c14.png)

This operation clears all intermediate files but does not affect the source files, including source files that have been modified.

### 4.3 User-Defined Configuration and Compilation

#### 4.3.1 U-Boot Configuration and Build

Command to build U-Boot individually:

```plain
forlinx@ubuntu:~/work/OK3588-linux-source$ ./build.sh uboot
```

Flash `OK3588-linux-source/u-boot/uboot.img` individually.

#### 4.3.2 Kernel Configuration and Build (CH341 Driver Example)

##### Method 1: Graphical Configuration

**Shortcut keys**

| Key | Function |
| --- | --- |
| **↑ ↓** | Move up/down |
| **← →** | Switch the bottom buttons left/right |
| **Enter** | Enter a submenu |
| **Esc** | Return to the previous level / exit |
| **Y** | Selected (built into the kernel), shown as `[*]` or `[*]` |
| **N** | Not selected, shown as `[ ]` or `< >` |
| **M** | Selected (built as a module), shown as `[M]` or `<M>` |
| **Space** | Cycle through Y/N/M |
| **/** | Search for a configuration item |
| **?** | Show help |
| **Z** | Show hidden options (dependencies not met) |

**Meaning of symbols**

| Symbol | Meaning | Description |
| --- | --- | --- |
| `[ ]` | Not selected | The feature is not compiled |
| `[*]` | Built in | Compiled into the kernel (bool type) |
| `< >` | Not selected | Can be compiled as a module (tristate type) |
| `<*>` | Built in | Compiled into the kernel (tristate type) |
| `<M>` | Module | Compiled as a `.ko` module |
| `(value)` | String/number | A configurable value can be entered |
| `--->` | Submenu | Press Enter to enter |
| `---` | Not selectable | Dependencies not met or forcibly selected |

**Main menu categories**

```plain
General setup                    #general kernel configuration (version, compression, namespaces)
Processor type and features      #CPU architecture, SMP, NUMA, memory model
Power management options         #power management
CPU Power Management             #CPU frequency and idle management
Executable file formats          #ELF, script support
Memory Management options        #memory management, huge pages, swap
Networking support               #network protocol stack, netfilter
Device Drivers                   #device drivers (the largest category)
  ├─ Block devices               #hard disks, loop devices
  ├─ Network device support      #NIC drivers
  ├─ Input device support        #keyboards, mice, touchscreens
  ├─ Graphics support            #GPU, DRM, Framebuffer
  ├─ USB support                 #USB host/device drivers
  └─ ...
File systems                     #ext4, btrfs, NFS, FUSE
Kernel hacking                   #debugging options, kernel log level
Security options                 #SELinux, AppArmor, kernel hardening
Cryptographic API                #encryption algorithm support
Library routines                 #CRC, compression libraries
```

Back up the existing `xxx_defconfig` before modifying it.

```bash
forlinx@ubuntu:~/work/OK3588-linux-source$ cp kernel/arch/arm64/configs/OK3588-UP5-linux_defconfig kernel/arch/arm64/configs/OK3588-UP5-linux_defconfig-backup
```

Complete a full build before configuring the kernel. Run the following command from the source directory:

```bash
forlinx@ubuntu:~/work/OK3588-linux-source$ ./build.sh kconfig
```

After adding or modifying the configuration, save and exit. You can then build directly.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351250426_cef443a4_5fe3_4bf7_ba49_489fad192420.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351250506_972df5e4_9b72_44b6_8ca2_8538b16ef54f.png)

Press **/**, enter `USB_SERIAL_CH341`, and press Enter to view the configuration option.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351250609_49691f3f_8406_40f4_95ad_9af64a435ebe.png)

Press 1 to open the configuration menu.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351250695_150f6937_b55b_4ba9_821a_11ec1ef650d3.png)

The CH341 option is initially disabled. Select it using the space bar. `<*>` builds the driver into the kernel, while `<M>` builds it as a loadable kernel module. Built-in drivers cannot be unloaded after boot; modules can be loaded dynamically at startup and unloaded manually.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351250778_589dc8da_f57b_42c2_a5f9_28d834b04ea1.png)

Select `< Save >`, press Enter, select OK, and exit.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351250855_9eb25f90_5dba_4488_a8fb_9a1be23746cf.png)

##### Method 2: Default Configuration File Modification

Add the CH341 configuration `USB_SERIAL_CH341` to the development board kernel configuration.

```plain
forlinx@ubuntu:~/work/OK3588-linux-source$ vi kernel/arch/arm64/configs/OK3588-UP5-linux_defconfig
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351250963_9b9d5e75_286e_4cc0_85ed_ef2ff0fbf62e.png)

Add the `USB_SERIAL_CH341` configuration directly to the configuration file.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351251071_80573abf_dae9_47c8_bafa_46415ee7c45e.png)

After completing either configuration method, build the kernel and device tree and replace the corresponding image on the development board.

```bash
forlinx@ubuntu:~/work/OK3588-linux-source$ ./build.sh kernel
```

Flash `OK3588-linux-source/kernel/boot.img` individually.

#### 4.3.3 Buildroot Configuration and Build (gdbserver Example)

> **Note: **
>
> - **A prebuilt filesystem image is included in the source code.**
>
>   **`OK3588-linux-source/prebuilts/forlinx/rk3588/buildroot/rootfs.ext4`. Using this image can significantly shorten the time required to generate the system image. If you need to modify the contents or configuration of the filesystem (rootfs), you must remove this `rootfs.ext4` image. After removal, run the build script and Buildroot will recompile and generate a new root filesystem image;**
>
> - **Before adding a feature, you need to determine the name of the corresponding feature macro in Buildroot. There are two ways: search layer by layer according to the Buildroot structure, or search the web directly for the name corresponding to the feature. For gdbserver, we first searched the web and found that the macro for the GDB feature is `BR2_PACKAGE_GDB`, then searched for `BR2_PACKAGE_GDB` in Buildroot and enabled GDBSERVER under this configuration.**

##### Method 1: Graphical Configuration

Interface operations:

| Key | Function |
| --- | --- |
| **Arrow keys ↑↓** | Move the cursor up/down |
| **Enter** | Enter a submenu / select an item |
| **Space** | Toggle the option state (`[ ]` → `[*]` → `< >` → ``) |
| **Esc Esc** | Return to the previous menu / exit |
| **/** | Search for a configuration item (enter a keyword) |
| **?** | Show help for the current option |
| **Tab** | Switch between the bottom buttons (Select / Exit / Help / Save / Load) |

Meaning of symbols:

| Symbol | Meaning |
| --- | --- |
| `[ ]` | Not selected (not compiled) |
| `[*]` | Selected (compiled into the system) |
| `(value)` | String/number configuration item |
| `--->` | Has a submenu |
| `(NEW)` | A newly added configuration item |

Menu categories:

```plain
Target options          #target architecture (ARM/x86/MIPS, etc.), CPU model
Build options           #build options, download paths, number of parallel builds
Toolchain               #toolchain selection (internal/external), C library type (glibc/musl/uclibc)
System configuration    #hostname, root password, init system, /dev management
Kernel #kernel configuration (use a custom kernel or the Buildroot built-in one)
Target packages         #application packages (busybox/network tools/libraries/GUI, etc.)
  ├─ Audio and video applications   #ffmpeg, gstreamer, alsa-utils
  ├─ Networking applications        #openssh, iperf3, nginx
  ├─ Debugging, profiling and benchmark       #gdb, strace
  └─ ...
Filesystem images       #output format (ext4/squashfs/tar/cpio/initramfs)
Bootloaders             #U-Boot/Grub configuration
Host utilities          #host-side tools (genimage/mtools, etc.)
Legacy config           #deprecated old configuration items
```

Back up the existing `xxx_defconfig` before modifying it.

```bash
forlinx@ubuntu:~/work/OK3588-linux-source$ cp buildroot/configs/rockchip_ok3588-up5_defconfig buildroot/configs/rockchip_ok3588-up5_defconfig-backup
```

Complete a full build before configuring Buildroot. Run the following command from the source directory:

```bash
forlinx@ubuntu:~/work/OK3588-linux-source$ ./build.sh bconfig
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351251166_d5341e2f_78ca_4ab6_833f_a7ced27121e7.png)

The following page appears after running the command.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351251281_782947ed_a078_47ce_bd8d_3b6fad4a2d5d.png)

Press **/**, enter `BR2_PACKAGE_GDB`, and press Enter to view the GDB configuration option.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351251359_b8630df0_cff7_40d5_9be8_f0d976750a71.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351251518_a06be968_11ad_4545_a580_e79946fe6999.png)

Press 1 to open the configuration menu.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351251596_92d3879a_9b6d_4c41_9ef1_c17364b04e22.png)

Select gdb using the space bar. The `[*]` indicator confirms that the option is enabled.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351251679_7cbf8ccc_1793_466e_88a4_35a6660d4a1b.png)

When gdb is enabled (`[*]`), gdbserver is automatically selected (`-*-`). Select `< Save>`, press Enter, select OK, and exit.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351251770_6bffa6f5_d9d9_41e6_8174_4c5ff9748f72.png)

##### Method 2: Default Configuration File Modification

Add the GDB configuration `BR2_PACKAGE_GDB` to the development board Buildroot configuration.

```plain
forlinx@ubuntu:~/work/OK3588-linux-source$ vi buildroot/configs/rockchip_ok3588-up5_defconfig
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351251873_fb67367d_085b_4372_96eb_7f41829215c0.png)

Open the configuration file and add the GDB configuration. Once the GDB configuration is added, the GDBSERVER feature is automatically included.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351251957_3dcfdfba_657d_4ca3_9ac6_334ed84fb749.png)

After enabling the feature, build Buildroot individually.

```plain
forlinx@ubuntu:~/work/OK3588-linux-source$ ./build.sh buildroot
```

Flash `OK3588-linux-source/buildroot/output/rockchip_ok3588-up5/images/rootfs.ext4` individually.

#### 4.3.4 System Partition Size Configuration

Partition table configuration file path: `OK3588-linux-source/device/rockchip/rv3588/parameter.txt`

The contents are shown below.

```plain
FIRMWARE_VER: 1.0
MACHINE_MODEL: RK3588
MACHINE_ID: 007
MANUFACTURER: RK3588
MAGIC: 0x5041524B
ATAG: 0x00200800
MACHINE: 0xffffffff
CHECK_MASK: 0x80
PWR_HLD: 0,0,A,0,1
TYPE: GPT
GROW_ALIGN: 0
CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(env),0x00002000@0x00008000(misc),0x00020000@0x0000a000(boot),0x00040000@0x0002a000(recovery),0x00010000@0x0006a000(logo),0x00400000@0x0007a000(userdata),-@0x0047a000(rootfs:grow)
uuid:rootfs=614e0000-0000-4b53-8000-1d28000054a9
uuid:boot=7A3F0000-0000-446A-8000-702F00006273
```

For the uboot partition, the value before `@` specifies its size and the value after `@` specifies its starting address. The next partition starts at the sum of the preceding partition’s starting address and size. Each block is 512 bytes.

0x00002000 * 512 bytes = 8192 * 512 bytes = 4,194,304 bytes

4,194,304 ÷ 1024 = 4096 KB

4096 ÷ 1024 = 4 MB

The uboot partition size is therefore 4 MB.

> **Note: After adjusting the size of a partition, you must adjust the starting addresses of the subsequent partitions in turn. After configuration, perform a full build or run the complete image packaging command.**

#### 4.3.5 Complete Image Packaging

To make the changes take effect, package `update.img`:

```plain
forlinx@ubuntu:~/work/OK3588-linux-source$ ./build.sh updateimg
```

Perform a full flash using `OK3588-linux-source/output/update/Image/update.img`.

## 5. Application Compilation and Development

### 5.1 Cross-Compiler Relocation

> **Note: If you have already compiled the source code, you can use the compiler in the source code. This document uses the cross compiler in the user materials for demonstration.**

🛤️ Cross compiler path: `User Materials/2-Source Code and Images/2-Cross Compiler/aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz`

Copy the cross compiler to the `/home/forlinx` directory.

```bash
forlinx@ubuntu:~$ ls
aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz
```

Extract the archive first, then run the following command to relocate the cross compiler:

```plain
forlinx@ubuntu:~/aarch64-buildroot-linux-gnu_sdk-buildroot$ ./relocate-sdk.sh
```

### 5.2 Application Compilation, Execution, and Debugging

#### 5.2.1 Command-Line C Application Compilation and Execution

This example uses the watchdog test program. The source code is copied to `/home/forlinx/work` by default.

1. Use the `cd` command to enter the test source code directory.

   ```bash
   forlinx@ubuntu:~$ cd /home/forlinx/work/OK3588-linux-source/app/forlinx/forlinx_cmd/fltest_watchdog
   ```

2. Set the toolchain environment variables and cross-compile the application.

   ```bash
   forlinx@ubuntu:~/work/OK3588-linux-source/app/forlinx/forlinx_cmd/fltest_watchdog$ source /home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/environment-setup
   forlinx@ubuntu:~/work/OK3588-linux-source/app/forlinx/forlinx_cmd/fltest_watchdog$ aarch64-linux-gcc watchdog.c -o fltest_watchdog
   ```

3. Use the `file` command to view information about the generated file.

   ```bash
   forlinx@ubuntu:~/work/OK3588-linux-source/app/forlinx/forlinx_cmd/fltest_watchdog$ /usr/bin/file fltest_watchdog
   fltest_watchdog: ELF 64-bit LSB pie executable, ARM aarch64, version 1 (SYSV), dynamically linked, interpreter /lib/ld-linux-aarch64.so.1, for GNU/Linux 3.7.0, not stripped
   ```

   The output confirms that the executable targets the 64-bit ARM architecture.

4. Copy the generated `fltest_watchdog` to the board via a USB flash drive or FTP, for example to the `/root` path. The following uses a USB flash drive as an example: copy it to the development board and run the test.

   ```bash
   root@OK3588-buildroot:~# cp /run/media/sda1/fltest_watchdog /root/
   root@OK3588-buildroot:~# ./fltest_watchdog
   Watchdog Ticking Away!
   ```

#### 5.2.2 Command-Line C Application Debugging

GDB implements remote debugging in an embedded system through **gdbserver** (target board) + **gdb** (host). You can set breakpoints, step through execution, view variables and the call stack, directly read and write hardware registers and memory addresses, and analyze multithreaded states and crash sites — locating bugs and debugging drivers without modifying code.

1. Write and compile the demo application on Ubuntu.

   ```plain
   forlinx@ubuntu:~$ cat demo.c
   #include <stdio.h>

   int add(int a, int b) {
       int result = a + b;
       return result;
   }

   int main() {
       int x = 5;
       int y = 10;
       int sum;

       printf("x = %d, y = %d\n", x, y);

       sum = add(x, y);

       printf("sum = %d\n", sum);

       return 0;
   }
   ```

   Configure the cross-compiler path and run the following command to generate the `demo` executable.

   > **Note: The `-g` parameter must be added during compilation to retain debugging information.**

   ```bash
   forlinx@ubuntu:~$ source /home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/environment-setup
   forlinx@ubuntu:~$ aarch64-linux-gcc -g demo.c -o demo
   forlinx@ubuntu:~$ ls demo
   demo
   ```

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351253743_7385bb77_7ef1_4784_8ce7_46c9d0182085.png)

2. Configure the network environment.

   > **Note: Make sure the Ubuntu host and the development board are on the same network and can communicate with each other.**

   Host:

   Set the host IP according to section 3.1.4 of this compilation manual.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351253843_f7d48f1c_7bfc_418d_9dfb_1d7d485d39f3.png)

   Development board IP setting:

   ```plain
   root@OK3588-UP5-buildroot:~# ifconfig eth0 172.20.0.133
   ```

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351253932_55a7b8c7_acde_4b24_acc9_db1322f0ab7e.png)

3. Start remote debugging.

   Development board:

   Copy `demo` to the development board and run gdbserver from the corresponding directory.

   ```plain
   root@OK3588-UP5-buildroot:~# gdbserver 172.20.0.195:1234 demo
   ```

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351254040_99a89df5_3254_4176_ac57_48f74f537f9a.png)

   Host side:

   Use GDB from the cross-compilation toolchain on the host.

   ```bash
   forlinx@ubuntu:~$ aarch64-linux-gdb demo
   GNU gdb (GDB) 13.2
   Copyright (C) 2023 Free Software Foundation, Inc.
   License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>
   This is free software: you are free to change and redistribute it.
   There is NO WARRANTY, to the extent permitted by law.
   Type "show copying" and "show warranty" for details.
   This GDB was configured as "--host=x86_64-pc-linux-gnu --target=aarch64-buildroot-linux-gnu".
   Type "show configuration" for configuration details.
   For bug reporting instructions, please see:
   <https://www.gnu.org/software/gdb/bugs/>.
   Find the GDB manual and other documentation resources online at:
       <http://www.gnu.org/software/gdb/documentation/>.

   For help, type "help".
   Type "apropos word" to search for commands related to "word"...
   Reading symbols from demo...
   (gdb)
   ```

   Connect to the development board.

   ```plain
   (gdb) target remote 172.20.0.133:5021
   ```

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351254148_0b162d97_1188_41c8_a0d7_16bf3800ff68.png)

   Once connected, you can begin debugging.

   Shortcut commands:

   | Command | Function |
   | --- | --- |
   | **file** | Select the debugging file |
   | **list (l)** | List the source code |
   | **break (b)** | Set a breakpoint |
   | **info breakpoints (info b)** | List breakpoints |
   | **continue (c)** | Resume program execution until a breakpoint is hit or the program ends |
   | **print (p)** | Print a variable or its address |
   | **quit (q)** | Exit GDB mode |

   Select the debugging file.

   ```plain
   (gdb) file demo
   ```

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351254246_9ee2fd01_6acb_461c_ac9c_d6c3d82fb3e4.png)

   View the file contents.

   ```plain
   (gdb) l
   ```

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351254369_77755bfd_443e_4514_80d2_680216ed0b2d.png)

   Insert breakpoints and view them.

   ```plain
   (gdb) b main
   Breakpoint 1 at 0x55555557d4: file demo.c, line 9.
   (gdb) b 13
   Breakpoint 2 at 0x55555557e4: file demo.c, line 13.
   (gdb) b 17
   Breakpoint 3 at 0x5555555808: file demo.c, line 17.
   (gdb) info b
   Num     Type           Disp Enb Address            What
   1       breakpoint     keep y   0x00000055555557d4 in main at demo.c:9
   2       breakpoint     keep y   0x00000055555557e4 in main at demo.c:13
   3       breakpoint     keep y   0x0000005555555808 in main at demo.c:17
   ```

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351254460_f3255b8e_6c5a_48b6_8287_d03b37f48ae2.png)

   Enter `c` to run to each breakpoint and print, until execution finishes.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351254550_70594947_f4e5_440b_8b02_78934321b19a.png)

   Output on the development board:

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351254632_f051546e_630f_4f40_8a0f_bf729ea351d0.png)

### 5.3 Qt Creator Environment Configuration

Configure the Qt Creator build environment before compiling Qt applications.

#### 5.3.1 Cross-Compiler Configuration

1. Enter the Qt Creator installation path and open Qt Creator.

   ```bash
   forlinx@ubuntu:~/qtcreator-4.7.0/bin$ ./qtcreator
   ```

2. Click **Tools** --> **Options** in the Qt Creator menu bar, as shown below.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351254718_18f006f8_b4cd_4d0c_8663_ea52cb8c7dd0.png)

3. Click **Kits**, then **Compilers**, then **Add** --> **GCC** --> **C**, as shown below.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351254795_076ad689_2fbc_4568_a8f4_d67e9f87cc00.png)

4. Enter `GCC` in the Name field and the following path in the Compiler path field, then click **Apply**.

   🛤️ Path: `/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/aarch64-linux-gcc`

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351254882_3415ba55_e98d_4a2e_ab9e_76116db4d35f.png)

5. Click **Kits**, then **Compilers**, then **Add** --> **GCC** --> **C++**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351254961_38f284c4_0359_4769_a5a5_a821c367eb9a.png)

6. Enter `G++` in the Name field and the following path in the Compiler path field, then click **Apply**.

   🛤️ Path: `/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/aarch64-linux-g++`

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351255040_0a5a04ee_d5a2_4a84_a45a_fee8568dcd26.png)

#### 5.3.2 Qt Version Configuration

1. Click **Kits**, then **Qt Versions**, then **Add**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351255132_c88f3cec_f4a5_43b1_9dc8_3d27568def77.png)

2. In the dialog that appears, select `/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/qmake` and click **Open**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351255212_befb06ea_5519_42d2_82f4_26e9aadc00f4.png)

3. In the Qt Versions configuration box, enter `QMAKE` as the Version name, then click **Apply**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351255291_3ead088b_5c74_4ed3_ae29_eb1204975bdb.png)

#### 5.3.3 Kit Configuration

A kit defines the build environment for a project. Combine the previously configured cross-compilers and Qt version into a kit for the development board.

1. Click **Kits**, then **Add**. The configuration section appears.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351255380_46c93665_75fd_401d_a5ef_9df3f3fa457f.png)

2. Change the Name as desired; select **GCC** and **G++** as the Compilers; select **QMAKE** as the Qt Version; then click **Apply** and **OK**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351255591_44aed872_c2d7_472a_9381_3b95b5f5ed20.png)

### 5.4 Qt Project Compilation, Execution, and Debugging

#### 5.4.1 Command-Line Qt Application Compilation and Execution

1. Switch to the Qt source code path.

   ```plain
   forlinx@ubuntu:~$ cd /home/forlinx/work/OK3588-linux-source/app/forlinx/flapp/src/watchdog
   ```

2. Configure the environment variables.

   ```plain
   forlinx@ubuntu:~/work/OK3588-linux-source/app/forlinx/flapp/src/watchdog$ source /home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/environment-setup
   ```

3. Configure the project.

   ```plain
   forlinx@ubuntu:~/work/OK3588-linux-source/app/forlinx/flapp/src/watchdog$ qmake
   ```

4. Build the project.

   ```plain
   forlinx@ubuntu:~/work/OK3588-linux-source/app/forlinx/flapp/src/watchdog$ make
   ```

5. Locate the generated executable.

   ```plain
   forlinx@ubuntu:~$ cd /home/forlinx/work/OK3588-linux-source/app/forlinx/flapp_out/release/bin
   ```

6. Copy the generated executable to the board via a USB flash drive or FTP, then run the test on the board.

   ```plain
   forlinx@ubuntu:~/work/OK3588-linux-source/app/forlinx/flapp_out/release/bin$ ls
   fltest_qt_watchdog
   ```

#### 5.4.2 Qt Application Compilation and Execution with Qt Creator

1. Launch Qt Creator using the installation path in your development environment.

   ```bash
   forlinx@ubuntu:~$ cd qtcreator-4.7.0/bin/
   forlinx@ubuntu~/qtcreator-4.7.0/bin$ ./qtcreator &
   ```

2. Click **File** --> **Open File or Project** in Qt Creator.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351255855_b0dea606_a1c0_414b_9799_f53f844aea6d.png)

3. In the dialog that appears, select the `watchdog.pro` project and click **Open**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351255978_87bd6594_178a_4851_bc54_5b8fb1dac323.png)

4. Configure the project kit, select **35XXLinux**, and click **Configure Project**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351256062_3993f616_a597_4ab3_8b2d_0cc3cc41f0ce.png)

   The project interface is shown below.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351256149_936fc70d_67f6_4686_8d3b_626cf05b97cc.png)

5. Click **Build** --> **Clean All** to clean the project.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351256233_42d4ec59_c22d_4706_b0d7_6433381778d1.png)

6. Click **Projects**, then **Build**, and deselect **Shadow build**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351256316_1dcbefde_8c3a_4ef0_8098_ac9582929a7c.png)

7. Then click the **hammer icon** to build.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351256402_de51a881_2ef1_4d89_aa49_5c9002d8da5d.png)

   After the build completes, the executable `fltest_qt_watchdog` is generated in `/home/forlinx/work/OK3588-linux-source/app/forlinx/flapp_out/`.

   ```bash
   forlinx@ubuntu:~/work/OK3588-linux-source/app/forlinx/flapp_out/debug/bin $ ls
   total 64
   -rwxrwxr-x 1 forlinx forlinx 63120 Nov  4 19:15 fltest_qt_watchdog
   ```

8. Copy the generated executable to the board via a USB flash drive or FTP, then run the test on the board.

#### 5.4.3 Remote Qt Application Debugging

> **Note: You need to configure the Ubuntu virtual machine in bridged mode to ensure that the Ubuntu virtual machine and the development board are on the same network and can communicate with each other.**

1. Set the development board SSH password.

   ```plain
   root@OK3588-UP5-buildroot:~# passwd root
   Changing password for root
   New password:                   #enter the password root
   Bad password: too short
   Retype password:                #confirm the password root
   passwd: password for root changed by root
   ```

   Leave the password field empty if no password is configured. Some platforms do not permit SSH login with an empty password; Forlinx recommends setting a password before proceeding.

2. Install the debugging software on the Ubuntu virtual machine.

   ```bash
   forlinx@ubuntu:~$ sudo apt-get install gdb-multiarch
   ```

3. Add the GDB debugger.

   Click **Tools** --> **Options** in the Qt Creator menu bar, as shown below.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351254718_18f006f8_b4cd_4d0c_8663_ea52cb8c7dd0.png)

   Click **Kits** --> **Debuggers** --> **Add**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351256482_13aab587_680f_47a6_86b3_f5ed1f8dea26.png)

   Set Name to `GDB` and Path to `/usr/bin/gdb-multiarch`, then click **Apply**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351256677_f7923894_bd71_4d48_84d8_311718d9721f.png)

4. Configure devices.

   Tools --> Options --> Devices --> Devices --> Add.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351256831_940ac547_2b37_4082_951f_3b3684558da5.png)

   Select **Generic Linux Device** and click **Start Wizard**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351256919_1735e2c2_7bc1_48ec_893b_0b49cf0d9507.png)

   Enter `Generic Linux Device`, the development board IP address, the development board SSH account and password, and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351257000_55f99c68_5b4e_4f57_8c9a_f7f54261da51.png)

   Click **Finish**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351257079_0f2c8065_bc96_469a_a202_e2dfb2e133e2.png)

   The figure below shows that the Ubuntu virtual machine and the development board are connected normally. Click **Close**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1787563244991_eea8280f_3323_493c_9a56_5c24915c195c.png)

   Click **Apply**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351257251_85ec8b76_1f94_4b60_98af_5e8722a10aea.png)

5. Configure the kit.

   Open the project file and select the Kit configured earlier.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351257343_5284a610_4ada_452c_9c2f_c98d402a711a.png)

6. Open the project.

   Click **File** and select **Open File or Project**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351257438_b620a19a_3e27_4bc0_97e3_b24e31d68e29.png)

   Select the `watchdog.pro` project and click **Open**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351255978_87bd6594_178a_4851_bc54_5b8fb1dac323.png)

   Select the **35XXLinux** kit to configure the project.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351256062_3993f616_a597_4ab3_8b2d_0cc3cc41f0ce.png)

   > **Note: To remotely compile and debug this demo, you need to modify the current source code.**

   Modify the `watchdog.pro` file by adding the following:

   ```plain
   target.path = /var/run
   QMAKE_CXXFLAGS += -g
   QMAKE_CXXFLAGS_DEBUG += -O0
   ```

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351257565_0e0eed6c_8d99_4da1_801a_6acc73f9c9f1.png)

   Comment out the following in `buildout.pri`:

   ```plain
   #appdata.files = $$PWD/../resource/*
   ```

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351257686_b15aff44_ab19_4f9d_b3ec_f216fee16f89.png)

   Save the files.

7. Configure the project.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351257821_3196451e_9837_4fe0_a814_5c3e3291160f.png)

8. Build and run the application.

   Click the **hammer icon** to build the project, and click the **triangle icon** to run the program on the development board.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351257912_de8ed447_bd8a_47e9_be7a_ba5302ef8069.png)

   The development board will run and display the corresponding Qt demo.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351258001_1f74bb5d_e8aa_47e6_9be2_0e37b1d7b21d.png)

   ```plain
   root@OK3588-UP5-buildroot:~# cd /var/run
   root@OK3588-UP5-buildroot:/var/run# ls
   fltest_qt_watchdog                    #the virtual machine copies the executable to this path via SSH
   ```

9. Close the application.

   Click the X to close the application.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351258116_a67e5103_f560_454e_bf9a_09aebe1a535c.png)

   Click **Force Quit**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351258208_f9cd0e32_5934_44b9_85f5_a74f5571adad.png)

10. Debug the application remotely.

    Set a breakpoint at the line number on the left side of the code.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351258324_63e0e643_11ec_4b9a_9e9c_2b821d619112.png)

    Click the triangle-with-bug icon to debug the code.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351258476_b44cddec_ab72_400c_9902_7b327dde92e9.png)

    Click the icon below to debug at breakpoints.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351258575_07e79731_82cc_4e80_a66a_de8c0d0f827c.png)

    Click the button below to stop debugging.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-linux6.1-user-compilation-manual-en/1786351258671_514b893f_081a_478c_b467_d8bdc2f2f87e.png)
