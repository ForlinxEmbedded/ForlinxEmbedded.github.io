# OK3576-C&C21 Linux 6.1.118 User's Compilation Manual_V1.0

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

This manual helps users of Forlinx embedded development boards quickly understand the compilation process and become familiar with Forlinx compilation methods. Applications must be cross-compiled on a Linux host before they can run on the development board. By following the procedures in this manual, users can complete the compilation of their own software code.
This manual starts with setting up the development environment. Unforeseeable issues may arise during environment setup; beginners are advised to directly use the prebuilt development environment provided by Forlinx to get started quickly and save time.
There are generally three ways to install a Linux system: dual-boot on a physical machine, single-system on a physical machine, and a virtual machine. Each has its advantages and disadvantages; this document only describes how to set up Ubuntu in a virtual machine. Hardware requirement: at least 6 GB of memory is recommended so that while part of the memory is allocated to the virtual machine (at least 2 GB is recommended for the VM), Windows can still run smoothly.
This manual is divided into four chapters:
+ Chapter 1 describes the installation of VMware, using VMware® Workstation 17 Pro v17.0.0. VMware must be installed before using the Ubuntu development environment.
+ Chapter 2 describes how to load the Ubuntu development environment provided by Forlinx, which is 64-bit Ubuntu 22.04.
+ Chapter 3 describes how to set up a new Ubuntu development environment. It uses 64-bit Ubuntu 22.04 as an example to describe creating Ubuntu. Due to different computer configurations, unexpected issues may occur during setup; beginners are advised to directly use our prebuilt environment.
+ Chapter 4 describes how to compile the source code for the development board.
A description of some symbols and formats used in this manual:
| **Format** | **Meaning** |
| ⁉️ | Note or information that requires special attention; be sure to read carefully |
| 📚 | Relevant notes on the test chapters |
| 🛤️ | Indicates the relevant path |
| Blue font on gray background | Refers to commands entered at the command line (manual input required) |
| Black font on gray background | Serial port output after entering a command |
| **Bold black on gray background** | Key information in the serial port output |
| // | Interpretation of input instructions or output information |
| Username@Hostname | `root@OK3576-buildroot:~#`: development board serial and network login account; `forlinx@ubuntu`: Ubuntu development environment account. Users can determine the environment for an operation from this information. |
Example: Packaging the file system and using `ls` to view the generated file:
+ `forlinx@ubuntu`: username is forlinx and hostname is ubuntu, indicating that the operation is performed in the Ubuntu development environment.
+ `//`: Interpretation of the command; do not enter it.
+ `ls`: Blue font on a gray background indicates a command that must be entered manually.
+ **OK3576-linux-source.tar.bz2**: Black font on a gray background is the output after entering the command, and bold font indicates key information; here it is the packaged file system.

## Application Scope

This manual mainly applies to the Linux 6.1.118 operating system on the Forlinx OK3576-C&C21 platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## 1. VMware Virtual Machine Software Installation

This chapter describes the installation of the VMware virtual machine, using VMware Workstation 17 Pro v17.0.0 as an example to show the operating system installation and configuration process.

### 1.1 Downloading and Purchasing VMware
[Visit the official VMware website https://www.vmware.com/cn.html](https://www.vmware.com/cn.html) to download Workstation Pro and obtain a product key. VMware is paid software and must be purchased separately, or you may choose to use a trial version.

![Image](https://cdn.nlark.com/yuque/0/2024/jpeg/45535139/1718949366000-e93d3524-0f65-4365-8c35-fd502cdeb864.jpeg)

After the download completes, double-click the installer to start the installation.

### 1.2 Installing VMware
Double-click the installer to open the installation wizard and click "Next".

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231459678-13b22ec8-0985-4c2a-861e-17938319c812.png)

Select "I accept the terms in the license agreement" and click "Next".

![Image](https://cdn.nlark.com/yuque/0/2024/png/49874024/1731053236157-1918637e-6248-43c7-b9a5-da1bf102a3d1.png)

Change the installation location to the partition where you install software on your computer, and click "Next".

![Image](https://cdn.nlark.com/yuque/0/2024/png/49874024/1731053236236-cc76f4d3-e20c-43f3-8c1b-c220b4612d89.png)

Clear the checkbox and click "Next".

![Image](https://cdn.nlark.com/yuque/0/2024/png/49874024/1731053236318-03575207-5d88-460c-960c-a0a9aa376413.png)

Select to add shortcuts and click "Next".

![Image](https://cdn.nlark.com/yuque/0/2024/png/49874024/1731053236415-14a81961-27b3-45e0-b913-0e6a57d7f0a7.png)

Click "Install".

![Image](https://cdn.nlark.com/yuque/0/2024/png/49874024/1731053236499-00595516-2ab4-4710-8e66-e106ba2373f8.png)

Wait for the installation to complete.

![Image](https://cdn.nlark.com/yuque/0/2024/png/49874024/1731053236612-a2ed395b-f9d8-4e02-bdb8-c328421677b1.png)

Click "Finish" to start the trial. For long-term use, please purchase a license from the official website and enter the license key.

![Image](https://cdn.nlark.com/yuque/0/2024/png/49874024/1731053236706-bd43dd1e-44de-401c-9e61-6b8d181f0f55.png)


## 2. Loading the Existing Ubuntu Development Environment

⁉️ **Note:**

+ **Beginners are advised to directly use the virtual machine environment built by Forlinx. After reading this chapter, you can skip directly to the compilation chapter.**
+ **The default regular user of the provided development environment is `forlinx`, password `forlinx`.**
+ **Download site:** [http://bbs.witech.com.cn/forum-135-1.html](http://bbs.witech.com.cn/forum-135-1.html). **Users can obtain software and hardware documentation, source code, and the development environment through the network disk link provided by our company. Download permission must be obtained through sales before downloading.**

There are two ways to use a virtual machine in VMware: loading an existing environment, or creating a new one. First, we introduce how to load an existing environment.

First, download the development environment provided by Forlinx. The development environment package includes an MD5 checksum file. After downloading, verify the MD5 checksum of the archive (you may use an online MD5 tool or a local MD5 utility). Compare the checksum with the one in the checksum file: if they match, the download is intact; if not, the file may be corrupted and must be downloaded again.

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231461224-8a536180-1bd8-4bfc-aee5-bd97b8b57019.png)

Select all archive files, right-click, and extract them to the current folder or a folder of your choice. After extraction, you will obtain the 35XX development environment.

In the `OK35XX-linux6.1-VM17-ubuntu22.04` development environment folder, `35XX.vmx` is the file to open for the virtual machine.

Open the installed virtual machine software.

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231461320-a0dc5d09-0b8b-423e-8764-49daa6dbee0c.png)

Select the directory containing the extracted `OK35XX-linux6.1-VM17-ubuntu22.04` virtual machine files and double-click the startup file.

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231461400-750ca063-9333-491e-9d76-04d06b2a0c20.png)

After loading, click "Power on this virtual machine" to run it and enter the system interface.

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231461484-4f303ab5-f181-4eb3-a24d-c90fdba1ce00.png)

The provided development environment automatically logs in at boot with the account `forlinx` and password `forlinx`.

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231461575-19d0e9db-e8a5-4aff-91e3-9bd89dcf4559.png)


## 3. New Ubuntu Development Environment Setup

⁉️ **Note: Beginners are not advised to build the system from scratch; we recommend using the existing virtual machine environment. If you do not need to build an environment, you may skip this chapter. This chapter mainly explains how to set up the Ubuntu system.**

### 3.1 Setting Up the Ubuntu System
#### 3.1.1 Creating the Ubuntu Virtual Machine
Open VMware and click "Create a New Virtual Machine". The following screen appears:

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231463193-6c5cdb26-c79e-42bc-8787-075451b8179f.png)

Select "Custom" and click "Next".

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231463287-82f8d94a-994d-4736-b31c-37fe7e0f0a70.png)

Select the compatibility corresponding to your VMware version (check under Help -> About VMware Workstation) and click "Next".

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231463367-0c0c5245-78c8-438d-809b-8454dcb29122.png)

Select "I will install the operating system later" and click "Next".

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231463447-c870df28-712e-48d2-8ba6-996f23b6168f.png)

Keep the default settings and click "Next".

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231463552-cf33041c-3511-47cb-ad01-fff23a2d5fef.png)

Set the virtual machine name and installation location, then click "Next".

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231463635-1bab570b-bbde-4a00-bb7a-2400e3109303.png)

Set the number of processors according to your actual computer configuration.

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231463766-68f61907-e25c-47e1-afbb-c58c2253f8fc.png)

Similarly, set the memory size based on your actual configuration; 16 GB is recommended.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278533112-8f49bb5a-64b5-47df-8798-044888bfa83b.png)

Set the network type (NAT is the default) and click "Next". Keep the default values for subsequent steps until the disk capacity step.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278533381-8dc68236-561d-4840-abb7-3512def5cecf.png)

For the I/O controller type, keep the default LSI.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278533635-d54cda44-50e2-4643-b3d3-54dc41a1bfa6.png)

Here too, keep the default SCSI.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278533807-86b2d601-916f-4f7d-b7c0-4a672e97d659.png)

Select "Create a new virtual disk":

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278534036-c400a9dc-bdac-4dde-bd52-d4e721fb4ccd.png)

Set the disk size to 200 GB, choose how the disk should be stored, and click "Next" to finish.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278534210-b2fc7391-1c76-4148-80c8-855cd9174698.png)

Specify the disk file; the default is fine.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278534358-9585162d-5c54-42eb-be37-f9361aebf91d.png)

Click "Finish" with the default settings.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278534538-0cb90337-6bc8-4fc5-8009-267ab1d2617c.png)

The virtual machine has now been created.

In the next subsection, we introduce how to install Ubuntu in the virtual machine; installation on a physical machine is similar. Here we describe installing Ubuntu in a virtual machine.

#### 3.1.2 System Installation
The Ubuntu version we install is 22.04. First, obtain the 64-bit Ubuntu 22.04 image from the official Ubuntu website at [https://old-releases.ubuntu.com/releases/22.04.4/](https://old-releases.ubuntu.com/releases/22.04.4/): download `ubuntu-22.04.4-desktop-amd64.iso`.

Right-click the newly created 64-bit Ubuntu virtual machine and select "Settings" from the context menu:

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278534926-94943ef2-c4d9-4ddd-91e9-50c5088dfacc.png)

The "Virtual Machine Settings" dialog appears as shown below:

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231463928-6e346e31-1b18-457d-bfb9-ecb0e7c8c455.png)

Click "CD/DVD (SATA)", select "Use ISO image file", browse to the Ubuntu image downloaded earlier, and click "OK".

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231464104-70ff4438-4429-42ae-9773-4a7d059643d2.png)

After configuring the image, ensure the network is available, then power on the virtual machine to install Ubuntu.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278535587-6fcfdee5-51f1-4e1c-9906-d39fc0048711.png)

After powering on the virtual machine, wait for the installation screen shown below:

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231464655-66352376-ed7b-4bc7-ab89-bba68321bdb9.png)

Select a language on the left as shown, then click "Install Ubuntu". The language selection screen appears. Ubuntu defaults to English; you may also choose Chinese. The selected language can be changed later. After selecting, click "Continue".

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278536000-eb047135-c38a-4252-8c28-ab4160903086.png)

Next, keep the default selection and click "Continue". The installation process may be slow, then click "Continue":

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278536210-5beb2cde-35d4-44aa-b6b6-4e9c8e760b06.png)

By default, click "Install Now"; the dialog shown below appears, click "Continue".

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278536401-c42c25c7-6384-4061-a7e2-76c6349c64be.png)

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278536688-120370eb-2370-46c6-805f-a2041fe0149c.png)

Next, select the time zone (click the Shanghai time zone or enter `Shanghai`; select according to your actual location) and click "Continue". Finally, set the username and password and click "Continue" to start automatic installation:

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231464908-d17154f1-34d1-422f-bfe4-55c99a470f63.png)

During installation, as shown below, you may click "Skip" if the network is poor; this does not affect the installation.

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231465036-f8378cbd-669a-42e2-a0d8-8f69da7c87df.png)

When installation completes, the screen below appears. Click "Restart Now" (or "Restart Guest"):

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231465125-963777e9-a1e1-4e74-807b-7b6fe5efb1e1.png)

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278538153-32d91128-59b7-4c50-9745-84b3186f5a51.png)

After restarting and logging in, the system interface is shown below:

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231465246-4f61d40e-0c86-469f-ad64-67bad041a4a1.png)

#### 3.1.3 Basic Ubuntu Configuration
After installing Ubuntu 22.04, some configuration is required.

+ **Installing VMware Tools:**

```bash
sudo apt update
sudo apt install open-vm-tools open-vm-tools-desktop
```

+ **Basic Settings:**

Most system settings can be configured in the location shown below. Many Ubuntu configuration requirements can be completed here.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278539972-31f94d63-6f34-4904-846e-cd72975c7e99.png)

#### 3.1.4 Ubuntu Network Settings
+ **NAT Mode**

Before using the network, make sure the virtual machine can access the Internet. Open the virtual machine settings and change the network adapter mode from Bridged to "NAT":

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278540173-d56c3ec8-1d83-49da-99f7-6bbd9a9b6830.png)

In the virtual machine, when the VMware virtual NIC is set to NAT mode, Ubuntu can use dynamic IP addressing. In this mode, the virtual NAT device is connected to the host NIC. This is the most common way for the virtual machine to access the external network.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278540394-95e15661-d1d0-427e-93ed-e365eb39c296.png)

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278540571-3d28eb06-aea3-4fda-8397-e821b2b7fca1.png)

Set the network to dynamic IP.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278540815-009829ab-476a-45b8-b02e-d7f42bfbe34f.png)

+ **Bridged Mode:**

When using servers such as TFTP or SFTP, set the virtual machine network connection to Bridged mode. When the VMware virtual NIC is set to Bridged mode, the host NIC and the virtual NIC communicate through a virtual bridge, so the Ubuntu IP address must be in the same subnet as the host IP address.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278541083-4d9634db-a591-45be-ad82-f0c7b1e12e3e.png)

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278541277-05740351-022e-45fc-96c7-06caac0e068d.png)

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278541434-9c36b6f6-6539-4295-8eec-4df165beb02c.png)

```plain
 Set a static IP; the Ubuntu IP and the host IP must be in the same subnet.
```

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278541630-bf5fd69d-adc1-407d-915f-2503b2055225.png)

⁉️ **Note: The IP addresses and DNS settings involved in the network configuration section are examples only; please configure them according to your actual environment.**

#### 3.1.5 Mounting a USB Flash Drive
Open the virtual machine settings, select the USB controller, set compatibility to USB 3.0, and click "OK". As shown below, most computers now support USB 3.0 interfaces; without this setting, a USB 3.0 device cannot connect to the virtual machine.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278541851-33d6ec29-11c4-499b-867c-528314eef0ca.png)

After the virtual machine starts, insert the USB flash drive. An icon similar to a "USB drive" appears in the lower-right corner of the virtual machine; right-click and select "Connect". A new directory then appears in the file system, indicating that the USB drive is mounted successfully.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278542123-ad4e8176-1557-40a0-b545-a4aa290b16d2.png)

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278542337-c0fe4886-515f-4fe1-9446-22882a83577e.png)

#### 3.1.6 Installing Basic Libraries in the Virtual Machine
Before development, some additional required libraries must be installed one by one using the following commands. Ensure the network is working and the virtual machine can access the Internet before installation:

```bash
forlinx@ubuntu:~$ sudo apt-get update                        //Update package source information
forlinx@ubuntu:~$ sudo apt-get install build-essential            //Provide the list of software packages required for compilation
forlinx@ubuntu:~$ sudo apt-get install libncurses*               //Used to generate text-based user interfaces
forlinx@ubuntu:~$ sudo apt-get install lzop                     //Compression/decompression tool based on the LZO library
forlinx@ubuntu:~$ sudo apt-get install net-tools                 //Network configuration tool
```

#### 3.1.7 Installing Libraries Required to Compile the OK3576 Linux Source Code
```bash
forlinx@ubuntu:~$ sudo apt-get update                                       //Update apt-get package sources
forlinx@ubuntu:~$ sudo apt-get install openssh-server vim git fakeroot libsqlite3-dev          //Install essential tool packages
forlinx@ubuntu:~$ sudo apt-get update && sudo apt-get install git ssh make gcc libssl-dev \
liblz4-tool expect expect-dev g++ patchelf chrpath gawk texinfo chrpath \
diffstat binfmt-support qemu-user-static live-build bison flex fakeroot \
cmake gcc-multilib g++-multilib unzip device-tree-compiler ncurses-dev \
libgucharmap-2-90-dev bzip2 expat gpgv2 cpp-aarch64-linux-gnu libgmp-dev \
libmpc-dev bc python-is-python3 python2 \
gettext scons
```

These libraries are needed to prepare for compiling the Linux source code when setting up the 3576 Linux build environment from scratch. If you are not setting up the OK3576 Linux development environment, you may skip this step.

### 3.2 Installing the Cross-Compilation Toolchain
🛤️ User Materials \ 2-Images and Source Code \ 1-Source Code \ Cross-Compilation Toolchain \ `aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz`

Copy the archive above to `/home/forlinx/` in the development environment and extract it there:

```bash
forlinx@ubuntu:~$ tar -zvxf aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz
```

Enter the `aarch64-buildroot-linux-gnu_sdk-buildroot` directory and run `relocate-sdk.sh`.

```bash
forlinx@ubuntu:~/aarch64-buildroot-linux-gnu_sdk-buildroot$ ./relocate-sdk.sh
```


### 3.3 Installing Qt Creator
Copy `qt-creator-opensource-linux-x86_64-4.7.0.run` to any directory under the current user's home directory and run the following command:

+ Path: User Materials \ 2-Images and Source Code \ 1-Source Code \ `qt-creator-opensource-linux-x86_64-4.7.0.run`

```bash
forlinx@ubuntu:~$ ./qt-creator-opensource-linux-x86_64-4.7.0.run
```

A graphical installation window appears; follow the prompts to install:

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278542977-d1772186-fa60-442a-8cf2-6e5cffefaae2.png)![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278543199-cbc234c5-2d49-43aa-864e-4daf0abe7a4c.png)

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278543389-eaacabb8-9343-4e45-8626-9a68c043e0a0.png) ![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278543608-c9d367f7-56c3-44b6-829c-04f29286f63d.png)

For online installation, register a Qt account yourself; if you already have a Qt account, log in directly. The Qt password must contain uppercase letters, lowercase letters, and digits. After registration/login succeeds, click "Next".

For offline installation, click "Skip".

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278543830-11d43ecf-8d67-4bd0-a472-fc52383a77b1.png)

Click "Next".

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278544047-02ae511b-f6df-49fc-94ad-50606afa9ac1.png)

You may set the installation path according to your preference; here we keep the default and click "Next".

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278544274-25984f38-7e0d-4029-97ec-25fc13e82651.png)

Select complete installation and click "Next".

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278544480-43ea98bb-67e7-4632-a1cf-b917e22a17eb.png)

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278544690-a23e2f5f-b76b-46c9-8ebc-ef0ddc395677.png)

Click "Install" and wait for the installation to complete.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278544902-6e395fac-45b1-428e-b5ed-dd3045ed1597.png)

When installation completes, click "Finish". Qt Creator will open automatically; you can also launch it from the command line by running the following command to open Qt Creator in the background (use your actual installation path):

```bash
forlinx@ubuntu:~$ cd /home/forlinx/qtcreator-4.7.0/bin
forlinx@ubuntu:~$ ./qtcreator &
```

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719278545088-f7954df3-4aa6-40d1-9046-723786b916af.png)

The Qt Creator interface appears. Qt Creator installation is complete.


## 4. Source Code Compilation

This chapter describes how to compile the source code for the development board, including kernel source compilation and application compilation. Note: Currently only the kernel source code is provided; this section only describes compiling the kernel and applications.

### 4.1 Preparations Before Compilation
#### 4.1.1 Environment Description
+ Development environment OS: Ubuntu 22.04 64-bit
+ Cross-compilation toolchain: `aarch64-linux-gnu`
+ Development board Bootloader version: u-boot-2017.09
+ Development board kernel version: linux-6.1.118
+ Development board Qt version: qt5.15.11

#### 4.1.2 Copying the Source Code
🛤️ Program source code: User Materials \ 2-Images and Source Code \ 1-Source Code \ `OK3576-linux-source.tar.bz2.0*`

Buildroot package archive: User Materials \ 2-Images and Source Code \ 1-Source Code \ `dl.tar.bz2`

Create a working directory and place the source code and `dl.tar.bz2` in the `work` directory.

⁉️ **Note:**

**Buildroot downloads the source code of each package during the build. Due to network fluctuations, restrictions, or source server issues, package downloads may fail or be incomplete, causing compilation errors. To improve the success rate and shorten build time, we strongly recommend using the provided pre-downloaded package archive: extract `dl.tar.bz2` into the Buildroot source path.**

**The source extraction path should not be too long, otherwise compilation errors may occur.**

```bash
forlinx@ubuntu:~$ cd /home/forlinx/work								//Switch to the working directory
forlinx@ubuntu:~/work$ cat OK3576-linux-source.tar.bz2.0* > OK3576-linux-source.tar.bz2
forlinx@ubuntu:~/work$ tar -vxf OK3576-linux-source.tar.bz2  //Extract the archive in the current directory
forlinx@ubuntu:~/work$ cd /home/forlinx/work/OK3576-linux-source/buildroot
forlinx@ubuntu:~/work/OK3576-linux-source/buildroot$ tar -vxf ../../dl.tar.bz2	//Extract dl.tar.bz2 under buildroot
```

Run the command and wait for it to complete.

### 4.2 Source Code Compilation
⁉️ **Note:**

+ **After extracting the kernel source for the first time, perform a full build of the source code first.**
+ **After the full build, you can compile individual components as needed.**
+ **Compiling this source requires at least 8 GB of development environment memory; please do not modify the configuration of the VM image we provide.**

#### 4.2.1 Full Build Test
A build script `build.sh` is provided in the source path. To build the entire source tree, switch the terminal to the extracted source directory and locate `build.sh`.


```bash
forlinx@ubuntu:~$ cd /home/forlinx/work/OK3576-linux-source
```

The following operations must be performed in the source directory. Full build procedure:

Run the full build:

⁉️ **Note: Because a prebuilt file system is used by default and kernel modules must be installed into it during the full build, you will be prompted once to enter the user password to mount the image.**

```bash
forlinx@ubuntu:~/work/OK3576-linux-source$ ./build.sh
```

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231467207-0421c8ef-4892-4245-811d-abf41b98cfa7.png)

After compilation succeeds, the system image will be generated in the `rockdev` folder, as shown below:

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231467302-2710cfa6-9629-40e5-b21e-e73cc6aa916c.png)

⁉️ **Note: `update.img` is the complete package for OTG or TF card full flashing; the other files are used for step-by-step flashing.**

**A precompiled file system image is included in the source code:**

**`OK3576-linux-source/prebuilts/forlinx/rk3576/buildroot/rootfs.ext4`. Using this image significantly reduces the time required to generate the system image. If you need to modify the contents or configuration of the root file system (rootfs), you must remove this `rootfs.ext4` image file. After removing it, run the build script so that Buildroot rebuilds and generates a new root file system image.**

#### 4.2.2 Individual Compilation
Perform the following operations in the kernel source directory.

```bash
forlinx@ubuntu:~/work/OK3576-linux-source$ ./build.sh kernel
```

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231467428-71cce3e5-849d-4122-bb64-4b23875a8871.png)

After compilation succeeds, the kernel in `update.img` is not updated. Please flash `kernel/boot.img` separately.

#### 4.2.3 Cleaning Build Output Files
Perform the following operations in the source directory.

```bash
forlinx@ubuntu:~/work/OK3576-linux-source$ ./build.sh cleanall
```

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231467589-eca9a86c-1e44-46bb-a181-3e9a59be6a80.png)

This operation removes all intermediate files but does not affect source files, including modified source files.

#### 4.2.4 Kernel Configuration
To configure the kernel, you must first complete a full build.

Run the following in the source directory:

```bash
forlinx@ubuntu:~/work/OK3576-linux-source$ ./build.sh kconfig
```

After adding or modifying configurations, save and exit. You can then compile directly.

### 4.3 Using the Image Files
`update.img` is the complete package for OTG or TF card full flashing; the other files are used for step-by-step flashing. Image files generated by individual compilation are not updated in `update.img` and must be flashed separately (see OTG flashing in the User Manual).

### 4.4 Qt Creator Environment Configuration
Qt is a cross-platform graphical development library supporting many operating systems. Before compiling, the build environment of Qt Creator must be configured.

#### 4.4.1 Cross-Compiler Configuration
⁉️ **Note: The default development environment does not have the cross-compilation toolchain installed. Refer to Section 3.2 to install it (recommended installation path: `/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot`).**

⁉️ **Note:** Enter the `aarch64-buildroot-linux-gnu_sdk-buildroot` directory and run `relocate-sdk.sh`.

```bash
forlinx@ubuntu:~/aarch64-buildroot-linux-gnu_sdk-buildroot$ ./relocate-sdk.sh
```

1. Enter the Qt Creator installation path and open Qt Creator.

```bash
forlinx@ubuntu:~/qtcreator-4.7.0/bin$ ./qtcreator
```

2. In Qt Creator, click Tools -> Options -> Kits -> Compilers, then click Add -> GCC -> C;

3. Enter `GCC` in the Name field;

4. Paste the toolchain path into the Compiler Path field as shown below:

🛤️ Path: `/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/aarch64-linux-gcc`

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231467700-98b41008-244c-467d-a37d-275f93bc669d.png)

1. Add the C++ GCC compiler in the same way: click "Add -> GCC -> C++" on the right, as shown:

🛤️ Path: `/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/aarch64-linux-g++`

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231467814-c692baf1-c98b-468c-9538-b09744fb963f.png)

#### 4.4.2 Qt Versions Configuration
1. In Qt Creator, click Tools -> Options -> Qt Versions,

2. Then click Add and select `/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/qmake` in the dialog;

3. Click Open to add it.

4. You will return to the Qt Version configuration panel, where you can change the Version name if desired.

5. Then click Apply and OK.

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231467908-c22a19d4-914c-4124-8703-3caa917b6e2d.png)

#### 4.4.3 Kits Configuration
Kits is a build suite used to build and select the development and compilation environment; it is useful for projects with multiple Qt libraries. Add the cross-compiler and Qt Version configured earlier to Kits to create a build environment suitable for the development board.

1. In Qt Creator, click Tools -> Options -> Kits, then click Add to display the configuration section.

2. Change the Name as desired.

3. Select `GCC` for Compiler.

4. For Qt version, select the name entered when creating the Qt version.

5. Then click Apply and OK.

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231468023-8bbd176c-b4aa-4770-8c0d-3583a33e0129.png)

### 4.5 Compiling and Running Applications
#### 4.5.1 Compiling and Running a Command-Line Application
This subsection uses the watchdog test program; by default the source code is copied to `/home/forlinx/work`.

1. Use `cd` to enter the test source directory.

```bash
forlinx@ubuntu:~$ cd /home/forlinx/work/OK3576-linux-source/app/forlinx/forlinx_cmd/fltest_watchdog
```

2. Add the cross-compiler path and use `make` to cross-compile.

```bash
forlinx@ubuntu:~/work/OK3576-linux-source/app/forlinx/forlinx_cmd/fltest_watchdog$ export PATH=/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/:$PATH
forlinx@ubuntu:~/work/OK3576-linux-source/app/forlinx/forlinx_cmd/fltest_watchdog$ aarch64-linux-gcc watchdog.c -o fltest_watchdog
```

3. Use the `file` command to view information about the generated file.

```bash
forlinx@ubuntu:~/work/OK3576-linux-source/app/forlinx/forlinx_cmd/fltest_watchdog$ /usr/bin/file fltest_watchdog
fltest_watchdog: ELF 64-bit LSB pie executable, ARM aarch64, version 1 (SYSV), dynamically linked, interpreter /lib/ld-linux-aarch64.so.1, for GNU/Linux 3.7.0, not stripped
```

The result shows that the generated file is a 64-bit ARM executable.

4. Copy the generated `fltest_watchdog` to the board via a USB flash drive or FTP (for example, to `/forlinx`). The following uses a TF card as an example; copy it to the development board and run the test.

```bash
root@OK3576-buildroot:~# cp /run/media/sda1/fltest_watchdog /root/
root@OK3576-buildroot:~# ./fltest_watchdog
Watchdog Ticking Away!
```

#### 4.5.2 Compiling and Running a Qt Application
Open Qt Creator in the development environment (use your actual path), click File -> Open File or Project, and in the dialog select `/home/forlinx/work/OK3576-linux-source/app/forlinx/flapp/src/watchdog/watchdog.pro`.

```bash
forlinx@ubuntu:~$ cd qtcreator-4.7.0/bin/
forlinx@ubuntu~/qtcreator-4.7.0/bin$ ./qtcreator &
```

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231468136-90756a1e-fc45-4fd6-8b2a-9bff003df876.png)

The interface after opening the project is shown below (if the page does not change automatically, select as shown in the screenshot).

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231468232-e0ac1fc7-a10c-42ac-94d2-0f291fe877d3.png)

After clicking "Configure Project", it will adapt to the build environment configured in the "Qt Creator Environment Configuration" section of this manual.

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231468320-fd700967-98f6-4d68-9cfe-2630df62bfbf.png)

Click Build -> Clean All to clear the build (if intermediate files are not cleared, you may delete them manually).

Click Projects and uncheck "Shadow build".

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231468490-adcd9dfc-3adc-431e-a3c1-98c2d4f97c6e.png)

Then click Build -> Build All to compile.

When the build progress bar in the lower right finishes, compilation is complete. The newly generated binary `fltest_qt_watchdog` will appear in `/home/forlinx/work/OK3576-linux-source/app/forlinx/flapp_out/`, as shown below:

![Image](https://cdn.nlark.com/yuque/0/2026/png/50461850/1778231468688-ec3e1445-58f0-4fc7-acbd-a1b7f4ee841b.png)
