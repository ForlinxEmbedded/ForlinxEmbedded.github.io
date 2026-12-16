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

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351236198-c2c485fc-7660-4c2b-8652-4b0df234ef77.png)

Search for **VMware Workstation** and select VMware Workstation Pro in the results.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351236345-41174115-357d-4f59-9da9-4849cbebe864.png)

Download the required version of VMware Workstation Pro.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351236437-ee4b136b-dcae-480d-9170-c75fc927503b.png)

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351236539-a121e471-c41d-4981-884d-b49a67f1fe6f.png)

Click **Yes**, fill in your personal information, and then click **Yes**.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351236772-1fd92e6f-480e-4eee-b292-0fbf6c68b36d.png)

### 1.2 VMware Workstation Installation

1. Double-click the downloaded installer and click **Next** in the installation wizard.

   ![Image](2.png)

2. Select **I accept the terms in the license agreement** and click **Next**.

   ![Image](3.png)

3. Select the installation directory and click **Next**.

   ![Image](4.png)

4. Select the product update and customer experience improvement program options, and click **Next**.

   ![Image](5.png)

5. Select the option to create shortcuts and click **Next**.

   ![Image](6.png)

6. Click **Install**.

   ![Image](7.png)

7. Wait for the installation to complete.

   ![Image](8.png)

8. When the installation is complete, click **Finish**; alternatively, click **License** and enter your license key.

   ![Image](9.png)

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

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351239248-fd56aead-7af4-47fe-afe1-d476b1415c92.png)

1. Hold down the **Shift** key, right-click an empty area of the folder, and select **Open PowerShell window here** to open the window shown below.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351239391-0e6f2158-5242-4c39-8c0f-de16e79da320.png)

2. Enter the command `certutil -hashfile <filename> md5` to verify each archive in turn, and compare the result with the MD5 values in the `checksums.md5` file. If a checksum does not match, download the source again from the network drive.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351239487-bb7c6065-4e5a-4502-ae59-341ed07978e4.png)

3. After verifying the checksums, select all archives and extract them to the current directory.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351239573-8b060822-fa0d-48ba-8ba2-faf31b9b7336.png)

### 2.2 Development Environment Startup

1. Open VMware Workstation and click **Open a Virtual Machine**.

   ![Image](11.png)

2. Browse to the extracted `OK35XX-linux6.1-VM17-ubuntu22.04` directory, select **OK35XX.vmx**, and click **Open**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351239739-7c148c4d-32dd-49c2-9495-9f983576f73e.png)

3. After loading, click **Power on this virtual machine**.

   ![Image](12.png)

4. Click **I copied it**.

   ![Image](1719278549304_2128d94e_45fa_4091_83c8_678157602b7b.png)

5. Log in with the default username `forlinx` and password `forlinx`.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351240002-7e44a76c-fc17-4a1c-9f68-a86c7a9fdd17.png)

   The system display is shown below.

   ![Image](1779074935696_ad89ca8a_9c1c_4538_8541_0b0c4bc19fbe.png)

## 3. New Ubuntu Development Environment Setup

> **Note: Forlinx recommends the preconfigured virtual machine for new users. Skip this chapter if you do not need to create a new development environment.**

### 3.1 Ubuntu System Setup

#### 3.1.1 Ubuntu Virtual Machine Creation

1. Open VMware Workstation and click **Create a New Virtual Machine**. Select **Custom (advanced)** and click **Next**.

   ![Image](1719278531825_28237039_37c8_4a5f_8597_f64b71e7e312.png)

2. Select the hardware compatibility **Workstation 17.x** and click **Next**.

   ![Image](1719278532008_920d71ea_3371_425c_9b27_a15b1789fdf9.png)

3. Select **Install the operating system later** and click **Next**.

   ![Image](1730771137989_9e9d0e8c_e015_469c_8a26_8317cb9b1097.png)

4. Select **Linux** as the operating system and **Ubuntu 64-bit** as the version, then click **Next**.

   ![Image](16.png)

5. Specify the virtual machine name and installation path, then click **Next**.

   ![Image](17.png)

6. Set the number of processors to **4** and the number of cores per processor to **1**, then click **Next**.

   ![Image](18.png)

7. Set the virtual machine memory to **16384 MB** and click **Next**.

   ![Image](19.png)

8. Select **Use network address translation (NAT)** and click **Next**.

   ![Image](20.png)

9. Select **LSI Logic** and click **Next**.

   ![Image](21.png)

10. Select **SCSI** and click **Next**.

    ![Image](22.png)

11. Select **Create a new virtual disk** and click **Next**.

    ![Image](23.png)

12. Set the maximum disk size to **200 GB**, select **Split virtual disk into multiple files**, and click **Next**.

    ![Image](24.png)

13. Use the default name and click **Next**.

    ![Image](25.png)

14. Click **Finish**.

    ![Image](26.png)

Review the virtual machine configuration in VMware Workstation.

![Image](27.png)

The virtual machine is now ready for Ubuntu installation.

The next section describes Ubuntu installation in the virtual machine.

#### 3.1.2 Ubuntu Installation

##### 3.1.2.1 Ubuntu Image Download

Download the 64-bit Ubuntu 22.04.5 image, `ubuntu-22.04.5-desktop-amd64.iso`, from [https://releases.ubuntu.com/jammy/](https://releases.ubuntu.com/jammy/).

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351243303-8c320e35-6dde-4820-a351-44e78da724d3.png)

##### 3.1.2.2 Ubuntu Image Installation

1. Click **Edit virtual machine settings**.

   ![Image](28.png)

   The virtual machine settings menu appears, as shown below.

2. Click **CD/DVD (SATA)**, select **Use ISO image file**, browse to and select the previously downloaded `ubuntu-22.04.5-desktop-amd64.iso` image, and then click **OK**.

   ![Image](29.png)

3. Ensure network connectivity, then click **Power on this virtual machine** to start Ubuntu installation.

   ![Image](30.png)

5. After the virtual machine starts, wait for the installation screen shown below to appear and click **Install Ubuntu** on the right.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351244157-27338450-3dd2-422e-bbd2-2607e2def408.png)

6. Select the preferred language and click **Continue**. The default language is English and can be changed later.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351244251-843fad95-fd60-457b-b414-46b5b030a91b.png)

7. Select **Normal installation** and click **Continue**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351244351-cdd6abd4-0e53-4bd0-b4cc-6eff81ce63a3.png)

8. Select **Erase disk and install Ubuntu** and click **Install Now**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351244444-9c6549f2-4beb-4e86-bc59-3bccd6047e97.png)

9. Click **Continue**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351244531-fc7ac72a-7dea-4e59-8d28-256353e2c215.png)

10. Enter **Shanghai** and click **Continue**.

    ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1796691705118-a686e8e1-f622-445e-9eaf-1eacccb821e7.png)

11. Set your name, computer name, account, password, and confirm password, then click **Continue**.

    ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351244736-58891a44-f216-497f-8a70-e1d4fd204deb.png)

12. When the installation is complete, the system screen is shown below. Click the `forlinx` account and enter the password `forlinx`.

    ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351244837-c642b486-dd2f-443d-9cff-f6d7e3e70118.png)

You will then enter the system desktop.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351244971-529a5f99-8e1d-4419-911d-9b0f57442d1b.png)

#### 3.1.3 Basic Ubuntu Configuration

After installing Ubuntu 22.04, some configuration is required.

##### 3.1.3.1 open-vm-tools Installation

Install open-vm-tools to enable clipboard sharing and file drag-and-drop between the Windows host and the virtual machine. Right-click the desktop and select **Open in Terminal**.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351245112-d26027e8-0cca-404b-8b67-ccf4e09fdb58.png)

```plain
forlinx@ubuntu:~$ sudo apt-get update                        //update the download source information
forlinx@ubuntu:~$ sudo apt-get install open-vm-tools open-vm-tools-desktop //install open-vm-tools
```

After installing open-vm-tools, restart the virtual machine. Click **View** in the menu bar, then **Resize Guest Display**, then **Autofit Guest** to enable full-screen display.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351245234-3f1f97b0-a0a1-4cd8-92f8-30a0678bf1fc.png)

##### 3.1.3.2 Basic Settings

Use the Ubuntu settings interface shown below to configure the system.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351245406-b778a8fb-61fa-4dda-a74c-4f360b94b713.png)

#### 3.1.4 Ubuntu Network Configuration

##### 3.1.4.1 NAT Mode

Before using the network, make sure the virtual machine can connect to the Internet. Click **Edit Virtual Machine Settings**.

Change the network adapter's network connection mode to **NAT mode**.

![Image](33.png)

In NAT mode, the virtual machine can obtain its IP address dynamically and access external networks through the host network connection.

Open Settings:

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351245766-d6340c53-122a-4d6a-b593-0dfce48cd561.png)

Configure the network:

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351245870-6d92621b-c27a-4ad2-b89d-f1368a1c7c3f.png)

Set the network to obtain an IP address automatically, set DNS to `8.8.8.8`, and click **Apply**.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351245969-ae58f7a1-d3c1-4b76-a5bf-627de336f582.png)

##### 3.1.4.2 Bridged Mode

For the TFTP and SFTP setups described in this manual, use bridged mode. Configure the Ubuntu and host IP addresses on the same subnet.

Change the network adapter's network connection mode to **Bridged mode**.

![Image](34.png)

Open Settings:

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351245766-d6340c53-122a-4d6a-b593-0dfce48cd561.png)

Configure the network:

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351246508-4d1fc906-b51e-429a-904c-3366984cdc70.png)

Configure a static IP address on the same subnet as the host PC.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351246841-e481d060-7228-49c3-bb39-283e80f3f2d0.png)

**Note: The IP addresses and DNS values in this section are examples only. Adjust them to match your network configuration.**

#### 3.1.5 USB Flash Drive Connection

Open the virtual machine settings, select the USB controller, set compatibility to USB 3.1, and click **OK**. This setting enables USB 3.1 devices to connect to the virtual machine.

![](vm_settings_en.png)

After starting the virtual machine, insert the USB flash drive. Right-click the USB drive icon in VMware Workstation and select **Connect**.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351247015-e28c2dcc-0ac1-4f35-a3a4-e2bb151548a9.png)

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351247151-fabcada4-71b4-4a59-afa1-d73370491cbd.png)

Click the USB drive icon to enter the USB drive directory.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351247245-d5f05072-6f3c-4b5e-9f0c-716a6130638b.png)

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

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351247350-6d92729e-f9ba-4eba-9fe9-0e0b6eca3984.png)

3. If you already have a Qt account, enter your account and password in the Login field. If you do not have a Qt account, enter your email address, password, and confirmation password in the Sign-up section, select the service terms, and click **Next**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351247462-b86a32fc-32be-43d1-8bbc-91b31e4dea3e.png)

4. Click **Next**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351247562-87802ab7-63c2-4d68-9844-30e549769077.png)

5. Select the installation path or retain the default, then click **Next**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351247791-2dd9c550-c431-4b0b-98ef-066e880eedbf.png)

6. Select the complete installation and click **Next**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351247887-272cbdf6-9d26-49ab-994f-11222e79fa8c.png)

7. Accept the license agreement and click **Next**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351247974-e133fa5a-4f73-41e1-b3ef-9c10f79eb9ac.png)

8. Click **Install** to begin the installation.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351248155-1fe62c0e-1780-4e01-91dd-0998725729e0.png)

9. Launch Qt Creator and click **Finish**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351248300-1f85048e-1699-4c76-b79c-cd016f8e6017.png)

Qt Creator opens automatically. To launch it in the background from a terminal, run the following commands using your installation path:

```bash
forlinx@ubuntu:~$ cd /home/forlinx/qtcreator-4.7.0/bin
forlinx@ubuntu:~$ ./qtcreator &
```

The startup screen is shown below.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351248396-5db82c9d-2ccc-47c3-ae46-3e892fb94f6d.png)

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

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351250181-a2a05504-fde4-4bcc-af20-8263264d70bd.png)

After a successful build, the system images are generated in the `rockdev` directory.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351250274-2d9772a2-8c77-4f64-8b94-a20eeab7a3cc.png)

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

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351250346-12678c8b-aeb1-4f51-8ddf-0de8c3180c14.png)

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

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351250426-cef443a4-5fe3-4bf7-ba49-489fad192420.png)

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351250506-972df5e4-9b72-44b6-8ca2-8538b16ef54f.png)

Press **/**, enter `USB_SERIAL_CH341`, and press Enter to view the configuration option.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351250609-49691f3f-8406-40f4-95ad-9af64a435ebe.png)

Press 1 to open the configuration menu.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351250695-150f6937-b55b-4ba9-821a-11ec1ef650d3.png)

The CH341 option is initially disabled. Select it using the space bar. `<*>` builds the driver into the kernel, while `<M>` builds it as a loadable kernel module. Built-in drivers cannot be unloaded after boot; modules can be loaded dynamically at startup and unloaded manually.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351250778-589dc8da-f57b-42c2-a5f9-28d834b04ea1.png)

Select `< Save >`, press Enter, select OK, and exit.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351250855-9eb25f90-5dba-4488-a8fb-9a1be23746cf.png)

##### Method 2: Default Configuration File Modification

Add the CH341 configuration `USB_SERIAL_CH341` to the development board kernel configuration.

```plain
forlinx@ubuntu:~/work/OK3588-linux-source$ vi kernel/arch/arm64/configs/OK3588-UP5-linux_defconfig
```

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351250963-9b9d5e75-286e-4cc0-85ed-ef2ff0fbf62e.png)

Add the `USB_SERIAL_CH341` configuration directly to the configuration file.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351251071-80573abf-dae9-47c8-bafa-46415ee7c45e.png)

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

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351251166-d5341e2f-78ca-4ab6-833f-a7ced27121e7.png)

The following page appears after running the command.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351251281-782947ed-a078-47ce-bd8d-3b6fad4a2d5d.png)

Press **/**, enter `BR2_PACKAGE_GDB`, and press Enter to view the GDB configuration option.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351251359-b8630df0-cff7-40d5-9be8-f0d976750a71.png)

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351251518-a06be968-11ad-4545-a580-e79946fe6999.png)

Press 1 to open the configuration menu.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351251596-92d3879a-9b6d-4c41-9ef1-c17364b04e22.png)

Select gdb using the space bar. The `[*]` indicator confirms that the option is enabled.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351251679-7cbf8ccc-1793-466e-88a4-35a6660d4a1b.png)

When gdb is enabled (`[*]`), gdbserver is automatically selected (`-*-`). Select `< Save>`, press Enter, select OK, and exit.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351251770-6bffa6f5-d9d9-41e6-8174-4c5ff9748f72.png)

##### Method 2: Default Configuration File Modification

Add the GDB configuration `BR2_PACKAGE_GDB` to the development board Buildroot configuration.

```plain
forlinx@ubuntu:~/work/OK3588-linux-source$ vi buildroot/configs/rockchip_ok3588-up5_defconfig
```

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351251873-fb67367d-085b-4372-96eb-7f41829215c0.png)

Open the configuration file and add the GDB configuration. Once the GDB configuration is added, the GDBSERVER feature is automatically included.

![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351251957-3dcfdfba-657d-4ca3-9ac6-334ed84fb749.png)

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

### 5.2 C Application Compilation, Execution, and Debugging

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

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351253743-7385bb77-7ef1-4784-8ce7-46c9d0182085.png)

2. Configure the network environment.

   > **Note: Make sure the Ubuntu host and the development board are on the same network and can communicate with each other.**

   Host:

   Set the host IP according to section 3.1.4 of this compilation manual.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351253843-f7d48f1c-7bfc-418d-9dfb-1d7d485d39f3.png)

   Development board IP setting:

   ```plain
   root@OK3588-UP5-buildroot:~# ifconfig eth0 172.20.0.133
   ```

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351253932-55a7b8c7-acde-4b24-acc9-db1322f0ab7e.png)

3. Start remote debugging.

   Development board:

   Copy `demo` to the development board and run gdbserver from the corresponding directory.

   ```plain
   root@OK3588-UP5-buildroot:~# gdbserver 172.20.0.195:1234 demo
   ```

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351254040-99a89df5-3254-4176-ac57-48f74f537f9a.png)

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

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351254148-0b162d97-1188-41c8-a0d7-16bf3800ff68.png)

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

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351254246-9ee2fd01-6acb-461c-ac9c-d6c3d82fb3e4.png)

   View the file contents.

   ```plain
   (gdb) l
   ```

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351254369-77755bfd-443e-4514-80d2-680216ed0b2d.png)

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

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351254460-f3255b8e-6c5a-48b6-8287-d03b37f48ae2.png)

   Enter `c` to run to each breakpoint and print, until execution finishes.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351254550-70594947-f4e5-440b-8b02-78934321b19a.png)

   Output on the development board:

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351254632-f051546e-630f-4f40-8a0f-bf729ea351d0.png)

### 5.3 Qt Creator Environment Configuration

Configure the Qt Creator build environment before compiling Qt applications.

#### 5.3.1 Cross-Compiler Configuration

1. Enter the Qt Creator installation path and open Qt Creator.

   ```bash
   forlinx@ubuntu:~/qtcreator-4.7.0/bin$ ./qtcreator
   ```

2. Click **Tools** --> **Options** in the Qt Creator menu bar, as shown below.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351254718-18f006f8-b4cd-4d0c-8663-ea52cb8c7dd0.png)

3. Click **Kits**, then **Compilers**, then **Add** --> **GCC** --> **C**, as shown below.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351254795-076ad689-2fbc-4568-a8f4-d67e9f87cc00.png)

4. Enter `GCC` in the Name field and the following path in the Compiler path field, then click **Apply**.

   🛤️ Path: `/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/aarch64-linux-gcc`

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351254882-3415ba55-e98d-4a2e-ab9e-76116db4d35f.png)

5. Click **Kits**, then **Compilers**, then **Add** --> **GCC** --> **C++**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351254961-38f284c4-0359-4769-a5a5-a821c367eb9a.png)

6. Enter `G++` in the Name field and the following path in the Compiler path field, then click **Apply**.

   🛤️ Path: `/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/aarch64-linux-g++`

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351255040-0a5a04ee-d5a2-4a84-a45a-fee8568dcd26.png)

#### 5.3.2 Qt Version Configuration

1. Click **Kits**, then **Qt Versions**, then **Add**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351255132-c88f3cec-f4a5-43b1-9dc8-3d27568def77.png)

2. In the dialog that appears, select `/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/qmake` and click **Open**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351255212-befb06ea-5519-42d2-82f4-26e9aadc00f4.png)

3. In the Qt Versions configuration box, enter `QMAKE` as the Version name, then click **Apply**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351255291-3ead088b-5c74-4ed3-ae29-eb1204975bdb.png)

#### 5.3.3 Kit Configuration

A kit defines the build environment for a project. Combine the previously configured cross-compilers and Qt version into a kit for the development board.

1. Click **Kits**, then **Add**. The configuration section appears.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351255380-46c93665-75fd-401d-a5ef-9df3f3fa457f.png)

2. Change the Name as desired; select **GCC** and **G++** as the Compilers; select **QMAKE** as the Qt Version; then click **Apply** and **OK**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351255591-44aed872-c2d7-472a-9381-3b95b5f5ed20.png)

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

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351255855-b0dea606-a1c0-414b-9799-f53f844aea6d.png)

3. In the dialog that appears, select the `watchdog.pro` project and click **Open**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351255978-87bd6594-178a-4851-bc54-5b8fb1dac323.png)

4. Configure the project kit, select **35XXLinux**, and click **Configure Project**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351256062-3993f616-a597-4ab3-8b2d-0cc3cc41f0ce.png)

   The project interface is shown below.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351256149-936fc70d-67f6-4686-8d3b-626cf05b97cc.png)

5. Click **Build** --> **Clean All** to clean the project.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351256233-42d4ec59-c22d-4706-b0d7-6433381778d1.png)

6. Click **Projects**, then **Build**, and deselect **Shadow build**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351256316-1dcbefde-8c3a-4ef0-8098-ac9582929a7c.png)

7. Then click the **hammer icon** to build.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351256402-de51a881-2ef1-4d89-aa49-5c9002d8da5d.png)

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

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351254718-18f006f8-b4cd-4d0c-8663-ea52cb8c7dd0.png)

   Click **Kits** --> **Debuggers** --> **Add**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351256482-13aab587-680f-47a6-86b3-f5ed1f8dea26.png)

   Set Name to `GDB` and Path to `/usr/bin/gdb-multiarch`, then click **Apply**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351256677-f7923894-bd71-4d48-84d8-311718d9721f.png)

4. Configure devices.

   Tools --> Options --> Devices --> Devices --> Add.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351256831-940ac547-2b37-4082-951f-3b3684558da5.png)

   Select **Generic Linux Device** and click **Start Wizard**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351256919-1735e2c2-7bc1-48ec-893b-0b49cf0d9507.png)

   Enter `Generic Linux Device`, the development board IP address, the development board SSH account and password, and click **Next**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351257000-55f99c68-5b4e-4f57-8c9a-f7f54261da51.png)

   Click **Finish**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351257079-0f2c8065-bc96-469a-a202-e2dfb2e133e2.png)

   The figure below shows that the Ubuntu virtual machine and the development board are connected normally. Click **Close**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1787563244991-eea8280f-3323-493c-9a56-5c24915c195c.png)

   Click **Apply**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351257251-85ec8b76-1f94-4b60-98af-5e8722a10aea.png)

5. Configure the kit.

   Open the project file and select the Kit configured earlier.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351257343-5284a610-4ada-452c-9c2f-c98d402a711a.png)

6. Open the project.

   Click **File** and select **Open File or Project**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351257438-b620a19a-3e27-4bc0-97e3-b24e31d68e29.png)

   Select the `watchdog.pro` project and click **Open**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351255978-87bd6594-178a-4851-bc54-5b8fb1dac323.png)

   Select the **35XXLinux** kit to configure the project.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351256062-3993f616-a597-4ab3-8b2d-0cc3cc41f0ce.png)

   > **Note: To remotely compile and debug this demo, you need to modify the current source code.**

   Modify the `watchdog.pro` file by adding the following:

   ```plain
   target.path = /var/run
   QMAKE_CXXFLAGS += -g
   QMAKE_CXXFLAGS_DEBUG += -O0
   ```

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351257565-0e0eed6c-8d99-4da1-801a-6acc73f9c9f1.png)

   Comment out the following in `buildout.pri`:

   ```plain
   #appdata.files = $$PWD/../resource/*
   ```

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351257686-b15aff44-ab19-4f9d-b3ec-f216fee16f89.png)

   Save the files.

7. Configure the project.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351257821-3196451e-9837-4fe0-a814-5c3e3291160f.png)

8. Build and run the application.

   Click the **hammer icon** to build the project, and click the **triangle icon** to run the program on the development board.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351257912-de8ed447-bd8a-47e9-be7a-ba5302ef8069.png)

   The development board will run and display the corresponding Qt demo.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351258001-1f74bb5d-e8aa-47e6-9be2-0e37b1d7b21d.png)

   ```plain
   root@OK3588-UP5-buildroot:~# cd /var/run
   root@OK3588-UP5-buildroot:/var/run# ls
   fltest_qt_watchdog                    #the virtual machine copies the executable to this path via SSH
   ```

9. Close the application.

   Click the X to close the application.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351258116-a67e5103-f560-454e-bf9a-09aebe1a535c.png)

   Click **Force Quit**.

   ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351258208-f9cd0e32-5934-44b9-85f5-a74f5571adad.png)

10. Debug the application remotely.

    Set a breakpoint at the line number on the left side of the code.

    ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351258324-63e0e643-11ec-4b9a-9e9c-2b821d619112.png)

    Click the triangle-with-bug icon to debug the code.

    ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351258476-b44cddec-ab72-400c-9902-7b327dde92e9.png)

    Click the icon below to debug at breakpoints.

    ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351258575-07e79731-82cc-4e80-a66a-de8c0d0f827c.png)

    Click the button below to stop debugging.

    ![](https://cdn.nlark.com/yuque/0/2026/png/12459611/1786351258671-514b893f-081a-478c-b467-d8bdc2f2f87e.png)
