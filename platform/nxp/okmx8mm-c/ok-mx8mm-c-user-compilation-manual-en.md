# Linux 6.1.36_User's Compilation Manual_V1.1

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without prior written permission from the company. Violators will be held legally responsible.

Forlinx respects the copyrights of graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable operating system and application licensing fees must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This manual applies to the OK-MX8MM-C running Linux 6.1.36. Other platforms may use it as a reference, but platform-specific adaptations are required.

## Revision History

|  **Date**  | **Manual version** | **SoM version** | **Carrier board version** | Revision History |
| :--------: | :----------------: | :-------------: | :-----------------------: | ---------------- |
| 03/01/2025 |        V1.0        |      V1.0       |           V3.1            | Initial release  |

## Overview

This manual describes how to set up the development environment and build software for Forlinx Embedded development boards. Cross-compile applications on an Ubuntu host before running them on the development board.

Forlinx recommends using its preconfigured development environment to avoid setup issues and reduce development time, particularly for new users.

Linux can be installed as a standalone operating system, in a dual-boot configuration, or in a virtual machine (VM). This manual covers Ubuntu installation in a VM only. A Windows host with at least 16 GB of RAM is recommended, with 10 GB or more allocated to the VM. Ensure sufficient memory remains available for Windows.

This manual contains five chapters:

- Chapter 1—Installation of the virtual machine software — a brief introduction to downloading and installing VMware.
- Chapter 2—Loading the Ubuntu system provided by Forlinx.
- Chapter 3—Setting up and configuring the Ubuntu system, installing the necessary tools, and common development-environment issues.
- Chapter 4—Compilation of the kernel and Linux-related source code.
- Chapter 5—MCUXpresso SDK development.

The following conventions are used throughout this manual:

| **Format** | **Meaning** |
| :---- | :---- |
| **Note** | Information that requires attention or special notice; read it carefully |
| 📚 | Notes related to the test chapters |
| 🛤️ | Indicates a path |
| <font style="color:blue;">Blue text</font> | A command to be entered manually at the command line |
| Black text | Serial output after a command is entered |
| **Bold black text** | Key information in the serial output |
| // | An explanation of an entered command or of output information |
| user@hostname | For example, `forlinx@ubuntu`: The Ubuntu account information of the development environment. <br />Users can use this to identify the environment in which an operation is performed |

For example, after packaging the filesystem, run `ls` to list the generated files:

```plain
forlinx@ubuntu:~$ ls /mnt/hgfs/share/                                //List files in the shared directory
OK-MX8MM-linux-sdk.tar.bz2.00
```

- `forlinx@ubuntu`: the user name is `forlinx` and the host name is `ubuntu`, indicating that the operation is performed in the Ubuntu development environment.
- `//`: an explanation of the operation command; do not type it.
- `ls`: shown in blue, indicating a command that must be entered manually.
- `OK-MX8MM-linux-sdk.tar.bz2.00`: shown in black as the output after the command is entered; bold indicates key information — here, the packaged SDK.

## 1. VMware Workstation Installation

This chapter uses VMware Workstation 17.5.2 to demonstrate virtual machine installation and configuration.

### 1.1 VMware Download and Licensing

Visit the [VMware website](https://www.vmware.com/cn.html) to download Workstation Pro and obtain a product key. The original licensing procedure requires a purchased license or a trial version.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mpq-c/OK_MX8MPQ-C_Linux6_1_36_User_Compilation_Manual/1745908647042_b60e46a1_289e_46e1_9c8d_d4138dc0a9ec.png" width="600" height="327" alt="Image">

After downloading the installer, double-click it to launch the installation wizard.

Alternatively, use `VMware-workstation-full-17.5.2-23775571.exe` in `Software Materials\\03-Tools`.

### 1.2 VMware Installation

1. Double-click the installer to launch the installation wizard.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908647129_31efe30d_c142_4267_bca2_0676a8221910.png)

2. Click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908647205_2435cc9a_3500_46d9_bec8_805e42852382.png)

3. Select **I accept the terms in the license agreement** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908647306_d2db4dbe_cc36_46d1_8289_5e2075a3560b.png)

4. Select the installation directory and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908647377_37b9fd9a_7a3e_4800_9c3a_c764907d867a.png)

5. Select the options shown below and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908647442_89d74b7b_b867_4b4f_9531_85e80149c571.png)

6. Select the shortcut options and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908647507_ee998c68_f04b_44ef_8c3f_6f9520680834.png)

7. Click **Install**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908647590_2cbc793c_e0bc_4881_8583_3bfd31fb5f23.png)

8. Wait for the installation to complete.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908649110_27d0fbbd_e8b8_4059_8c4f_2973eecc3b98.png" width="800" height="502" alt="Image">

9. Click **Finish** to start the trial. For long-term use, obtain a license from the official website and enter the product key.

## 2. Preconfigured Ubuntu Development Environment

**Note:**

- **New users should use the preconfigured Forlinx VM, which includes the cross-compiler and Qt environment. After completing this chapter, proceed to Chapter 4;**
- **The default username and password are both `forlinx`;**
- **Obtain download permission from sales to access the software and hardware documentation, source code, and development environment via the provided file-sharing link.**

### 2.1 Preconfigured Virtual Machine Import

VMware supports importing an existing VM or creating a new one. This section describes the import procedure.

Download the Forlinx development environment archive and verify its MD5 checksum against the supplied checksum file using an MD5 utility. If the checksums differ, download the archive again.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908649184_11c577be_bb04_4bb9_8ced_451882b9484a.png" width="800" height="575" alt="Image">

Right-click `OK-MX8MM-C-VM17.5.2-ubuntu20.04.part01.rar` and extract it to the desired directory. The extracted folder is named `OK-MX8MM-C-VM17.5.2-ubuntu20.04`.

The VM configuration file is `forlinx.vmx` in the extracted folder.

1. Launch VMware Workstation.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908649254_dc996e40_3873_44e9_a8a2_3c4bbaa5b4cf.png" width="800" height="180" alt="Image">

2. Open the extracted `OK-MX8MM-C-VM17.5.2-ubuntu20.04` directory and double-click the VM configuration file.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908649467_d893a4e8_530c_46c5_af3e_240510624164.png" width="800" height="584" alt="Image">

3. Click **Power On This Virtual Machine** to start Ubuntu.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908649618_bb26c8f1_7490_4626_a08a_d28ccd113f3f.png)

4. After boot, use the `forlinx` account.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908651020_84722bb6_07c4_4a04_a3ca_e539121e7584.png" width="800" height="289" alt="Image">

---

## 3. New Ubuntu Development Environment Setup

**Note:** 

- **New users should use the preconfigured VM. Skip this chapter if a development environment is already available;**

- **This chapter covers Ubuntu setup and Qt Creator installation. Skip the Qt Creator installation if Qt is not required.**

### 3.1 Ubuntu System Setup

The procedures in this manual use Ubuntu 20.04. Download the 64-bit image from the [Ubuntu releases website](http://releases.ubuntu.com/20.04/).

This example uses `ubuntu-20.04.6-desktop-amd64.iso`. Select the version appropriate for your requirements.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872414606_9bc8e8f0_3cfa_40e5_85c8_377b2f3cdc4c.png" width="800" height="289" alt="Image">

#### 3.1.1 Ubuntu Virtual Machine Creation

1. Open VMware and click **Create a New Virtual Machine**. Select **Custom (advanced)** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908651128_c3f53071_c03f_429f_943d_6b24e9985348.png)

2. Select the hardware compatibility version that matches your VMware version (see **Help > About VMware Workstation**), then click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/14.png)

3. Select **Installer disc image file (iso)** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/20.png)

4. Enter the full name, user name, and password, then click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/17_1756706002298_4.png)

5. Enter the virtual machine name and configure the installation location, then click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/21.png)

6. Configure the number of cores and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/45908651847_bac65ed7_e499_4b64_b6fb_17d8c3288b91_1756706301870_8.png)

7. Allocate at least 8 GB of RAM and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908651747_9f3369df_c24d_4dd0_9d50_3f535809b217.png)

8. Select the default NAT network configuration and click **Next**. Retain the default settings until the disk capacity configuration.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908651847_bac65ed7_e499_4b64_b6fb_17d8c3288b91.png)

9. Use the recommended I/O controller and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908651995_7fe4e5e1_9ed9_496b_801f_53d42f500f9d.png)

10. Use the recommended disk type and click **Next**.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/34.png)

11. Select the default option to create a new virtual disk, then click **Next**.

    <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908652129_3d0b79ab_82de_413c_b24f_dd28484ed470.png" width="800" height="568" alt="Image">

12. Allocate a disk size of 150 GB, split the virtual disk into multiple files, and click **Next**.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908652201_41ce57e0_d350_4277_9340_84b88220d157.png)

13. Keep the defaults and click **Next**.

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908652272_fc37611c_f753_4f29_b64c_c80ac4e7d1b4.png)

14. Click **Finish**.

    <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908652338_baeac982_16bf_477a_bda3_c46162c58d27.png" width="800" height="440" alt="Image">

The VM is now created.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908652447_df74001b_ff34_4f41_8069_6f882e3f020f.png" width="800" height="95" alt="Image">

Click **Power On This Virtual Machine** to begin Ubuntu installation. Wait for the installation to complete.

Ubuntu installation is now complete.

#### 3.1.2 Basic Ubuntu Configuration

##### 3.1.2.1 VMware Tools Installation

VMware Tools is installed automatically when the VM is created. If installation fails, follow the procedure below to enable copy-and-paste and drag-and-drop between Windows and Ubuntu.

1. Open **Virtual Machine > Install VMware Tools** in VMware.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908652526_0f8ce776_944a_4d09_831e_7858208a9267.png)

2. In Ubuntu, open the VMware Tools CD that appears on the desktop.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872416388_749226ba_ba11_45a8_9a67_e9df2889433b.png)

3. Copy `VMwareTools-10.3.10-12406962.tar.gz` to `/home/<user>`. The archive name may vary by VMware version.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872416466_f76f7d1b_93ea_4bec_8428_bd0509baea89.png" width="800" height="440" alt="Image">

4. Press **Ctrl+Alt+T** to open a terminal and enter the following command:

   ```plain
   forlinx@ubuntu:~$ sudo tar xvf VMwareTools-10.3.10-12406962.tar.gz
   ```

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872416541_76d72c13_4ba1_4e53_be6a_02a8a7437e1d.png" width="800" height="95" alt="Image">

   Extraction creates the `vmware-tools-distrib` directory.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872416612_3dc4c356_ede2_4106_aa17_2ca2ccabb9eb.png)

5. Return to the terminal and run `cd vmware-tools-distrib`.

6. Run `sudo ./vmware-install.pl`, press Enter, and enter the password. Enter `yes` when prompted and press Enter to accept the remaining defaults.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872416682_2ad21bd5_5b59_4f5e_bc53_ee8781149ce6.png)

After installation, copy-and-paste between Windows and Ubuntu is available.

##### 3.1.2.2 Virtual Machine Full-Screen Display

If the VM does not fill the screen, select **View > Autofit > Autofit Guest**.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908652592_bc432f9d_3f5a_4970_9a48_63f13b17a711.png)

The following figure shows the Ubuntu system settings interface.

##### 3.1.2.3 Virtual Machine Sleep Settings

By default, the screen blanks after 5 minutes. To disable screen blanking, select **Settings > Power > Blank Screen > Never**.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872416847_2c778a42_25ad_4f0d_8ebc_7dc22ed31bc3.png)

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872416915_d1a67e52_3d9e_44c2_a25d_5c10b833cd5f.png" width="800" height="669" alt="Image">

#### 3.1.3 Virtual Machine Network Settings

##### 3.1.3.1 NAT Connection Mode

NAT is the default VM network mode and shares the host IP address for external access. No changes are required to install dependencies or compile code.

With the VMware network adapter in NAT mode, Ubuntu can obtain an IP address dynamically. The virtual NAT device provides Internet access through the host network adapter.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908652657_32689299_dfe4_45bf_aff4_87ad250d5b21.png)

##### 3.1.3.2 Bridged Connection Mode

In bridged mode, the host and VM network adapters communicate through a virtual bridge. Configure the Ubuntu IP address on the same subnet as the host and use the same DNS settings for external network access. Use bridged mode for TFTP, SFTP, and other server services.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908652731_d4212ee3_83e6_4ad0_bb1c_e00d90053a3a.png" width="800" height="599" alt="Image">

### 3.2 Tool Package Installation

Ensure Internet connectivity, then run the following commands to install the packages required for OK-MX8MM-C compilation:

```plain
forlinx@ubuntu:~$ sudo apt-get update
forlinx@ubuntu:~$ sudo apt-get install openssh-server vim git fakeroot make automake \
autoconf libtool libssl-dev bc dosfstools mtools parted iproute2 kmod \
libyaml-dev device-tree-compiler python flex bison build-essential \
u-boot-tools libncurses-dev lib32stdc++6 lib32z1 libc6:i386 libxcb-xinerama0 net-tools  
forlinx@ubuntu:~$ sudo apt-get install libxcb-xinerama0 
forlinx@ubuntu:~$ sudo apt install zstd
```

The cross-compilation toolchain is installed automatically in `/opt/fsl-imx-xwayland/` during the first SDK build.

### 3.3 Qt Creator Installation

🛤️ Path: `Software Materials\3-Tools\qt-creator-opensource-linux-x86_64-11.0.3.run`

Copy `qt-creator-opensource-linux-x86_64-11.0.3.run` to a directory under the current user's home directory, then run:

```plain
forlinx@ubuntu:~$ chmod 777 qt-creator-opensource-linux-x86_64-11.0.3.run
forlinx@ubuntu:~$ ./qt-creator-opensource-linux-x86_64-11.0.3.run
```

1. Click **Next** in the installer.

   **Note:** Disconnect from the network to install Qt Creator without signing in to a Qt account.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872417141_9029eee9_8e31_49b2_b499_6fe5dc49737c.png" width="800" height="582" alt="Image">

2. Click **Next**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872417222_1802e50b_0530_4ed6_9428_bbdbb922dfea.png" width="800" height="582" alt="Image">

3. Click **Browse...**, select the Qt Creator installation directory, and click **Next**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872417298_36ffa1b3_b63f_4219_8d32_5a83ef6aaed0.png" width="800" height="586" alt="Image">

4. Select the components and click **Next**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872417372_eb654acc_f128_482e_8f52_c45e290f8d80.png" width="800" height="583" alt="Image">

5. Accept the license agreement and click **Next**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872417439_ac11559c_1650_4a52_b3b6_49bd80e13801.png" width="800" height="584" alt="Image">

6. Click **Install**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872417518_77da0e30_b7ac_4df4_a121_01e6695d30bc.png" width="800" height="584" alt="Image">

7. Clear **Launch Qt Creator** and click **Finish**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872417600_89079c35_18da_4baf_9da9_943da526f5ac.png" width="800" height="586" alt="Image">

Navigate to the Qt Creator installation directory, `/home/forlinx/qtcreator-11.0.3/bin`, and launch the application:

```plain
forlinx@ubuntu:~$ cd /home/forlinx/qtcreator-11.0.3/bin/
forlinx@ubuntu: ~/qtcreator-11.0.3/bin$ sudo ./qtcreator
[sudo] password for forlinx: forlinx                         //Enter the password of the forlinx user; no characters are displayed
QStandardPaths: XDG_RUNTIME_DIR not set, defaulting to '/tmp/runtime-root'
QStandardPaths: XDG_RUNTIME_DIR not set, defaulting to '/tmp/runtime-root'
```

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872417670_fb1ecd83_8e51_49f2_a7b9_a41014dfea01.png" width="800" height="468" alt="Image">

The Qt Creator interface appears, confirming installation.

### 3.4 Qt Build Environment Configuration

**Note: The cross-compilation toolchain is automatically installed into the `/opt` directory the first time the SDK is compiled. Configure the Qt build environment after the cross-compilation toolchain has been installed.**

Launch Qt Creator as follows:

Navigate to the installation directory `/home/forlinx/qtcreator-11.0.3/bin`:

```plain
forlinx@ubuntu:~$ cd /home/forlinx/qtcreator-11.0.3/bin
forlinx@ubuntu: ~/qtcreator-11.0.3/bin $ sudo ./qtcreator
[sudo] password for forlinx: forlinx                         //Enter the password of the forlinx user; no characters are displayed
QStandardPaths: XDG_RUNTIME_DIR not set, defaulting to '/tmp/runtime-root'
```

1. In Qt Creator, select **Edit > Preferences**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872417748_43a2e360_3df5_4b72_b481_5be7b2a4e6a2.png" width="800" height="468" alt="Image">

2. Select **Kits > Compilers > Add > GCC > C++**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872417840_a91c538d_366a_46e8_a50b_ec50a31f0aef.png" width="800" height="492" alt="Image">

Click **Browse**, select `aarch64-poky-linux-g++` under `/opt/fsl-imx-xwayland/6.1-mickledore/sysroots/x86_64-pokysdk-linux/usr/bin/aarch64-poky-linux/`, and click **Open**. Set **Name** to `G++` and click **Apply**.

3. Add the C compiler using **Add > GCC > C**. Set the compiler path to `/opt/fsl-imx-xwayland/6.1-mickledore/sysroots/x86_64-pokysdk-linux/usr/bin/aarch64-poky-linux/aarch64-poky-linux-gcc`.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872417919_4e5f68ba_1477_42c5_99d4_3812a44f0b2a.png" width="800" height="489" alt="Image">

4. Add the debugger using the same procedure. Set the debugger path to `/opt/fsl-imx-xwayland/6.1-mickledore/sysroots/x86_64-pokysdk-linux/usr/bin/aarch64-poky-linux/aarch64-poky-linux-gdb`.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872417993_94d4b2cf_fda7_43f9_8f84_6c8d1e81e626.png" width="800" height="490" alt="Image">

5. On the **Qt Versions** tab, click **Add**. Select `qmake` under `/opt/fsl-imx-xwayland/6.1-mickledore/sysroots/x86_64-pokysdk-linux/usr/bin/`, click **Open**, and click **Apply**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872418075_9fa8eefe_4dc5_4c2a_a8e6_e92bf3073016.png" width="800" height="492" alt="Image">

6. On the **Kits** tab, click **Add**, name the kit `8mm`, configure the settings shown below, and click **Apply**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872418148_93c89223_2d56_41c5_9df6_e2f33af464d4.png" width="800" height="492" alt="Image">

### 3.5 VMware Troubleshooting

#### Error 1: MKS Connection Failure

Unable to connect to MKS: too many socket connection attempts; giving up.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908652838_e817ff45_b12e_4ff3_afb1_350648931e81.png" width="800" height="512" alt="Image">

Solution: Right-click **My Computer**, select **Manage > Services and Applications > Services**, and enable all VMware services.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908652910_be5fb1fc_33f7_4731_9fe0_feea72f53e03.png)

After the services start, restart the VM. Alternatively, suspend the VM and resume it after the services start.

#### Error 2: Internal Error

Internal error.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872418535_c93e8766_b631_4271_b014_ca5f150902b5.png)

Solution: Follow the procedure for Error 1.

#### Error 3: VMware Authorization Service Installation Failure

Failed to install the service VMware Authorization Service (VMAuthdService).

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908653041_83342dc2_8c56_47bd_8f77_941474d88088.png)

Solution:

Press `Win+R`.

Enter `services.msc`.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908653134_2db7bdb6_84de_4c62_a774_3d80769e210e.png" width="800" height="586" alt="Image">

Locate and start the service. It provides authorization and authentication for starting and accessing VMs.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908653206_30cf0ec1_ad79_44c7_a61c_3f393b04378a.png" width="800" height="583" alt="Image">

The WMI service must also be started first.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908653276_9e3f087f_2623_4ad7_b7b1_e854ff91fab8.png" width="800" height="584" alt="Image">

#### Error 4: hcmon Driver Installation Failure

Failed to install the hcmon driver.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872419127_9c87d1c2_1968_4b30_91b2_34f617d60a0f.png)

Solution: Delete `C:\\Windows\\System32\\drivers\\hcmon.sys`, then reinstall.

#### Error 5: Intel VT-x Disabled

Intel VT-x is disabled.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908653340_295a02c4_37d5_4beb_ad8b_9ab7192834b3.png" width="800" height="584" alt="Image">

Solution:

1. Enter the BIOS setup during startup (F2 or F12).
2. Under **Configuration > Intel Virtual Technology**, change **Disabled** to **Enabled**, save the settings, exit, and restart the computer.
3. Reopen VMware and power on the virtual machine.

If the issue persists, disable the firewall and restart the VM. The procedure may vary by computer.

#### Error 6: Virtual Machine Ownership Conflict

This virtual machine appears to be in use... Take Ownership (T).

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908653407_d105a010_6c8e_4483_a3b7_6119ad6c15f9.png" width="800" height="586" alt="Image">

Solution:

1. Power off the virtual machine.
2. Open the VM storage directory and delete the `*.lck` lock files.
3. Open Windows Task Manager and terminate the VMware processes.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908653476_de9616d4_a8b7_442d_a9e0_56031c7c2e97.png" width="800" height="468" alt="Image">

4. Restart the virtual machine.

#### Error 7: File Lock Failure

Failed to lock file.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908653546_00bc34fb_4d0a_4c70_ab7d_2772bad587e3.png" width="800" height="582" alt="Image">

Solution:

1. Go to the virtual machine's storage directory.
2. Delete `.vmem.lck`, `.vmdk.lck`, and `*.vmx.lck`.
3. Restart the VM.

#### Error 8: Insufficient Host Memory

The virtual machine could not be started because there was not enough memory available on the host.

Solution: Increase the memory allocated to the VM and restart it.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908653611_afe15eb1_569c_43ac_afb9_50be0e93c0ba.png" width="800" height="582" alt="Image">

---

## 4. Linux Compilation

**Note: Please do not skip this section.**

The procedures in this chapter use the development environment validated by Forlinx. Experienced embedded Linux developers may configure their own environment and consult Linux resources for troubleshooting. New users should use the supplied environment. The default username and password are both `forlinx`.

### 4.1 Build Preparation

#### 4.1.1 Version Information

- Virtual machine software: VMware 17.5.2
- Recommended development environment OS: Ubuntu 20.04 64-bit
- Bootloader version: u-boot-2023.04
- Kernel version: linux-6.1.36
- Development board Qt version: qt6.5.0

#### 4.1.2 Source Code Transfer and Extraction

🛤️ Kernel source path: `Software Materials\3-Images and Source\1-Source\OK-MX8MM-linux-sdk.tar.bz2.*`

The Forlinx `OK-MX8MM-linux-sdk.tar.bz2.*` archive includes the Linux kernel, filesystem, test application source code, cross-compilation toolchain, and related tools.

```plain
forlinx@ubuntu:~$ mkdir /home/forlinx/work							//Create the working path
```

Copy the source package to the `/home/forlinx/work` directory in the virtual machine.

Transfer the source archive to the VM using drag-and-drop or a shared folder. This example uses a shared folder.

With VMware Tools installed, a Windows host directory can be mounted in Ubuntu for file sharing.

In VMware, select **Virtual Machine > Settings**.

On the **Options** tab, enable **Shared Folders**, select the Windows host directory, and click **OK**.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908653673_1ef201b5_9d67_483a_a4e8_4e30b4ed1427.png" width="800" height="468" alt="Image">

Copy `OK-MX8MM-linux-sdk.tar.bz2.*` to the shared folder on the Windows host. This example uses the folder name `share`.

The shared folder is mounted at `/mnt/hgfs/share` in Ubuntu. List its contents:

```plain
forlinx@ubuntu:~$ ls /mnt/hgfs/share/                                //List files in the shared directory
OK-MX8MM-linux-sdk.tar.bz2.00 OK-MX8MM-linux-sdk.tar.bz2.01 OK-MX8MM-linux-sdk.tar.bz2.02 OK-MX8MM-linux-sdk.tar.bz2.03
```

Copy the source archive to `/home/forlinx/work` and verify its MD5 checksum:

```plain
forlinx@ubuntu:~$ cp /mnt/hgfs/share/OK-MX8MM-linux-sdk.tar.bz2.* /home/forlinx/work/       
forlinx@ubuntu:~$ cd /home/forlinx/work
forlinx@ubuntu:~/work$ md5sum OK-MX8MM-linux-sdk.tar.bz2.*
```

If the checksums match the supplied values, extract the source code:

```plain
forlinx@ubuntu:~/work$ sudo cat OK-MX8MM-linux-sdk.tar.bz2.* > OK-MX8MM-linux-sdk.tar.bz2
forlinx@ubuntu:~/work$ sudo tar vxf OK-MX8MM-linux-sdk.tar.bz2
```

The extracted source directory is shown below:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872421191_13ca2bb3_c047_44cb_b3bf_d3e127ef4928.png" width="800" height="237" alt="Image">

#### 4.1.3 Common Source File Paths

The following software configuration paths are relative to the `OK-MX8MM-linux-sdk` directory:

| File type | Path |
| :---: | --- |
| Kernel | OK-MX8-linux-kernel |
| Kernel configuration file | OK-MX8-linux-kernel/arch/arm64/configs/OKMX8MM_defconfig |
| Device tree file | OK-MX8-linux-kernel/arch/arm64/boot/dts/freescale/OK8MM-C.dts |
| Device tree file | OK-MX8-linux-kernel/arch/arm64/boot/dts/freescale/imx8mm.dtsi |
| Filesystem source file | imx-image-full-imx8mmevk-20240923024455.rootfs.tar.zst (filesystem built by Yocto) |
| Filesystem source file | overlay_8mm (content added and modified on top of the Yocto filesystem) |
| Bootloader | OK-MX8-linux-bootloader (contains ATF only) |

The test application paths are also relative to `OK-MX8MM-linux-sdk`:

- `appsrc_8mm/forlinx-cmd` — command-line test program source directory
- `appsrc_8mm/forlinx-qt` — Qt test program source directory

|  |  | Source path |
| :---: | :---: | --- |
| qt-demo | 4G | appsrc_8mm/forlinx-qt/fltest_qt_4g |
|  | Audio recording | appsrc_8mm/forlinx-qt/fltest_qt_audiorecorder |
|  | Backlight | appsrc_8mm/forlinx-qt/fltest_qt_backlight |
|  | SQL | appsrc_8mm/forlinx-qt/fltest_qt_books |
|  | Camera test | appsrc_8mm/forlinx-qt/fltest_qt_camera |
|  | Browser | appsrc_8mm/forlinx-qt/fltest_qt_simplebrowser |
|  | Audio playback | appsrc_8mm/forlinx-qt/fltest_qt_musicplayer |
|  | Network configuration | appsrc_8mm/forlinx-qt/fltest_qt_network |
|  | ping | appsrc_8mm/forlinx-qt/fltest_qt_ping_test |
|  | OpenGL | appsrc_8mm/forlinx-qt/fltest_qt_qopenglwidget |
|  | RTC | appsrc_8mm/forlinx-qt/fltest_qt_rtc |
|  | Serial port test | appsrc_8mm/forlinx-qt/fltest_qt_terminal |
|  | Video playback | appsrc_8mm/forlinx-qt/fltest_qt_qmlvideo |
|  | Watchdog | appsrc_8mm/forlinx-qt/fltest_qt_watchdog |
|  | Wi-Fi | appsrc_8mm/forlinx-qt/fltest_qt_wifi |
|  | Desktop | appsrc_8mm/forlinx-qt/matrix-browser |
| cmd-demo | UART | appsrc_8mm/forlinx-cmd/uarttest |
|  | Watchdog | appsrc_8mm/forlinx-cmd/watchdog |
|  | EC20 | 4G appsrc_8mm/forlinx-cmd/quectel-CM/fltest_quectel.sh |
|  | Wi-Fi | overlay_8mm/usr/bin/fltest_wifi.sh |
|  | Key test | appsrc_8mm/forlinx-cmd/keytest |
|  | SPI | appsrc_8mm/forlinx-cmd/spitest |

### 4.2 Source Code Compilation

**Note:** The first execution of `build.sh` installs the cross-compilation toolchain in `/opt/fsl-imx-xwayland/`. Installation takes several minutes.

#### 4.2.1 Full Build

A full build compiles the kernel, libraries, and applications and packages the filesystem.

Run the build script to generate the system images. The output files are stored in `OK-MX8MM-linux-sdk/images`:

```plain
forlinx@ubuntu:~$ cd /home/forlinx/work/OK-MX8MM-linux-sdk			    //Enter the source path
forlinx@ubuntu:~/work/OK-MX8MM-linux-sdk$ sudo ./build.sh all			//Run the full build command
```

#### 4.2.2 Kernel-Only Build

A kernel-only build compiles the kernel source and drivers. Use it when only the kernel has been modified.

After selecting the configuration described above, run:

```plain
forlinx@ubuntu:~$ cd /home/forlinx/work/OK-MX8MM-linux-sdk
forlinx@ubuntu:~/work/OK-MX8MM-linux-sdk$ sudo ./build.sh kernel			//Run the kernel build command
```

The build generates `OK-MX8MM-linux-sdk/images/Image`.

To update only the kernel on the running board, transfer `Image` to `/home/root` on the OK-MX8MM-C and replace the existing file in `/run/media/mmcblk2p1`:

```plain
root@okmx8mm:~# cp Image /run/media/mmcblk2p1/
```

Reboot the board.

#### 4.2.3 Device Tree Update

Compile the device tree:

```plain
forlinx@ubuntu:~/work/OK-MX8MM-linux-sdk$ sudo ./build.sh kernel
```

The build generates `OK-MX8MM-linux-sdk/images/OK8MM-C.dtb`. To update only the device tree, transfer the file to `/home/root` on the board and replace `OK8MM-C.dtb` in `/run/media/mmcblk2p1`:

```plain
root@okmx8mm:~# cp OK8MM-C.dtb /run/media/mmcblk2p1/
```

Reboot the board.

#### 4.2.4 Test Application Build

If only a test application has changed, build the test applications separately to reduce build time.

```plain
forlinx@ubuntu:~$ cd /home/forlinx/work/OK-MX8MM-linux-sdk
forlinx@ubuntu:~/work/OK-MX8MM-linux-sdk$ sudo ./build.sh apps
```

#### 4.2.5 U-Boot Build

**Note: The U-Boot source code is closed source in the supplied SDK; only the ATF source is provided.**

Run the following command to build U-Boot separately:

```plain
forlinx@ubuntu:~/work/OK-MX8MM-linux-sdk$ sudo ./build.sh uboot
```

The build generates `OK-MX8MM-linux-sdk/images/flash.bin`. To update only U-Boot, copy the file to the home directory on the board and run:

```plain
root@okmx8mm:~# echo 0 > /sys/block/mmcblk2boot0/force_ro
root@okmx8mm:~# dd if=flash.bin of=/dev/mmcblk2boot0 conv=notrunc seek=33 bs=1K
root@okmx8mm:~# echo 1 > /sys/block/mmcblk2boot0/force_ro
```

Reboot the board.

#### 4.2.6 SDK Cleanup

This operation removes intermediate build files without affecting source files, including modified files.

```plain
forlinx@ubuntu:~$ cd /home/forlinx/work/OK-MX8MM-linux-sdk
forlinx@ubuntu:~/work/OK-MX8MM-linux-sdk$ sudo ./build.sh clean				//Run the clean command
```

### 4.3 Qt Configuration and Usage

The supplied Ubuntu environment includes the Qt 6.5.0 development dependencies and Qt Creator 11.0.3. Alternatively, configure the environment using the procedures in Chapter 3.

#### 4.3.1 OK-MX8MM-linux-sdk Installation

Refer to Section 4.2 for SDK installation and the full build procedure.

#### 4.3.2 Qt Creator Environment Configuration

Refer to Sections 3.3 and 3.4 for installation and configuration.

#### 4.3.3 Qt Creator Development Example

Open Qt Creator.

```plain
forlinx@ubuntu:~$ cd /home/forlinx/qtcreator-11.0.3/bin/
forlinx@ubuntu:~/qtcreator-11.0.3/bin$ sudo ./qtcreator
```

1. In Qt Creator, select **File > New Project > Application (Qt) > Qt Widgets Application**, then click **Choose** in the lower-right corner.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872421278_4c741d1d_dc4a_4b91_9645_c0b99632dcfb.png" width="800" height="470" alt="Image">

2. Name the project `helloworld`, select `/home/forlinx` as the project location, and click **Next**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872421343_2342e380_15c0_45db_ad73_1c70bb06e66c.png" width="800" height="470" alt="Image">

3. Select `qmake` and click **Next**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872421420_bebecffd_2ef3_4680_9c0f_197a2be2ace4.png" width="800" height="469" alt="Image">

4. Configure the class name and base class as required. This example uses the defaults. Click **Next**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872421487_6c14df2c_fc85_4c32_9204_c4ac10524175.png" width="800" height="470" alt="Image">

5. Select a translation language if multilingual support is required. This example uses the default. Click **Next**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872421587_4bfc8905_d0a0_42e7_b432_c17c5bcb2bfd.png" width="800" height="471" alt="Image">

6. Select the previously configured `8mm` kit and click **Next**.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872421662_bc355b98_a193_4fcd_945b_4ce0a5bab1d5.png" width="800" height="470" alt="Image">

7. Click **Finish** to create the project.

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872421785_663ec054_1462_4721_b3de_db1b8395c5d2.png" width="800" height="471" alt="Image">

   The project window appears:

   <img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872421871_ac14da8a_ae70_4c72_bd4e_38d5739de770.png" width="800" height="472" alt="Image">

8. Click the hammer icon in the lower-left corner to cross-compile the application. The build creates `build-helloworld-8mm-Debug` alongside the `helloworld` project directory. Copy the `helloworld` executable from the build directory to the development board for testing.

#### 4.3.4 Qt Creator Troubleshooting

Launch Qt Creator from the command line or a shortcut. The following interface appears:

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872421940_d7c356dd_b980_46bc_b6bb_e05a8c1db7de.png" width="800" height="472" alt="Image">

The locator and output panes at the bottom of Qt Creator support code development, execution, and debugging. The seven output panes are Issues (build issues), Search Results (project file searches), Application Output (execution and debugging), Compile Output (compiler and linker commands and output), QML/JS Console (QML commands), Summary Information (project summary), and Test Results.

The Design and Projects buttons and the build/debug controls become available after a project is opened or created.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1745908653742_2f3b4f2b_1ba7_4c1f_bc3d_28d6a200922d.png" width="800" height="319" alt="Image">

##### Build Output Not Displayed
The default output pane is **1 Issues**. If no build information appears after clicking the hammer icon, select **4 Compile Output**.

##### Disabled Run and Debug Controls

If the run/debug controls are disabled, verify the C and C++ compiler and Qt version settings in the kit. Incorrect paths or a missing cross-compilation toolchain may cause this issue. Correct the compiler path.

<img src="https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872422106_d9853f54_ae6f_49c1_b2a2_dc02669762ca.png" width="800" height="491" alt="Image">

Verify the cross-compiler path shown above. Refer to Section 3.4 for configuration instructions.

---

## 5. MCUXpresso SDK Development

The OK-MX8MM-C includes a Cortex-M4 core that supports MCUXpresso SDK development.

The MCUXpresso SDK includes peripheral drivers, RPMsg multicore communication, and FreeRTOS support.

The following toolchain is supported for Cortex-M4 SDK development:

Linux: Makefile-based builds with GNU Arm Embedded Toolchain 10.3-2021.10.

### 5.1 Application Build with Arm GCC

This section uses the `hello_world` example to demonstrate MCUXpresso SDK compilation with GCC on Linux.

Set up the Linux build environment as follows:

1. Install CMake:

   ```plain
   forlinx@ubuntu:~$ sudo apt-get install cmake
   [sudo] password for forlinx: 
   Reading package lists... Done
   Building dependency tree       
   Reading state information... Done
   The following additional packages will be installed:
     cmake-data libcurl4 libjsoncpp1 librhash0
   Suggested packages:
     cmake-doc ninja-build
   The following NEW packages will be installed:
     cmake cmake-data libcurl4 libjsoncpp1 librhash0
   0 upgraded, 5 newly installed, 0 to remove and 72 not upgraded.
   […]
   Setting up cmake-data (3.16.3-1ubuntu1.20.04.1) ...
   Setting up libjsoncpp1:amd64 (1.7.4-3.1ubuntu2) ...
   Setting up cmake (3.16.3-1ubuntu1.20.04.1) ...
   Processing triggers for man-db (2.9.1-1) ...
   Processing triggers for libc-bin (2.31-0ubuntu9.16) ...
   forlinx@ubuntu:~$ cmake --version
   cmake version 3.16.3

   CMake suite maintained and supported by Kitware (kitware.com/cmake).
   ```

   **Note: The CMake version must be later than 3.0.x.**

2. Install the GCC compiler.

   🛤️ Path: `Software Materials\3-Tools\gcc-arm-none-eabi-10.3-2021.10-x86_64-linux.tar.bz2`

   Copy `gcc-arm-none-eabi-10.3-2021.10-x86_64-linux.tar.bz2` to `/tmp` in the VM.

   ```plain
   forlinx@ubuntu:~$ cd /tmp
   forlinx@ubuntu:/tmp$ sudo tar vxf gcc-arm-none-eabi-10.3-2021.10-x86_64-linux.tar.bz2 -C /opt
   ```

3. Set the environment variables:

   ```plain
   forlinx@ubuntu:~$ export ARMGCC_DIR=/opt/gcc-arm-none-eabi-10.3-2021.10
   forlinx@ubuntu:~$ export PATH=/opt/gcc-arm-none-eabi-10.3-2021.10/bin/:$PATH
   ```

   Verify the environment variables:

   ```plain
   forlinx@ubuntu:~$ echo $ARMGCC_DIR
   /opt/gcc-arm-none-eabi-10.3-2021.10
   forlinx@ubuntu:~$ echo $PATH
   /opt/gcc-arm-none-eabi-10.3-2021.10/bin/:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/snap/bin
   ```

4. Build the example application.

   🛤️ Path: `Software Materials\4-Vendor Materials\SDK_2_16_000_EVK-MIMX8MM.tar.gz`

   Copy `SDK_2_16_000_EVK-MIMX8MM.tar.gz` to the `SDK_2.16.0_EVK` directory:

   ```plain
   forlinx@ubuntu:~$ mkdir SDK_2.16.0_EVK
   forlinx@ubuntu:~$ cd SDK_2.16.0_EVK/
   forlinx@ubuntu:~/SDK_2.16.0_EVK$ cp /mnt/hgfs/share/SDK_2_16_000_EVK-MIMX8MM.tar.gz ./
   forlinx@ubuntu:~/SDK_2.16.0_EVK$ 
   forlinx@ubuntu:~/SDK_2.16.0_EVK$ tar vxf SDK_2_16_000_EVK-MIMX8MM.tar.gz 
   CMSIS
   CMSIS/CMSIS.yml
   CMSIS/CMSIS_v2.yml
   CMSIS/CMSIS_v3.yml
   CMSIS/Core
   CMSIS/Core/Include
   […]
   forlinx@ubuntu:~/SDK_2.16.0_EVK$ cd boards/evkmimx8mm/demo_apps/hello_world/armgcc/
   forlinx@ubuntu:~/SDK_2.16.0_EVK/boards/evkmimx8mm/demo_apps/hello_world/armgcc$ ./build_debug.sh 
   -- TOOLCHAIN_DIR: /opt/gcc-arm-none-eabi-10.3-2021.10
   -- BUILD_TYPE: debug
   -- TOOLCHAIN_DIR: /opt/gcc-arm-none-eabi-10.3-2021.10
   -- BUILD_TYPE: debug
   -- The ASM compiler identification is GNU
   -- Found assembler: /opt/gcc-arm-none-eabi-10.3-2021.10/bin/arm-none-eabi-gcc
   -- The C compiler identification is GNU 10.3.1
   -- The CXX compiler identification is GNU 10.3.1
   [ 95%] Building C object CMakeFiles/hello_world.elf.dir/home/forlinx/SDK_2.16.0_EVK/devices/MIMX8MM6/utilities/str/fsl_str.c.obj
   [100%] Linking C executable debug/hello_world.elf
   Memory region         Used Size  Region Size  %age Used
       m_interrupts:         576 B        576 B    100.00%
             m_text:       13792 B     130496 B     10.57%
             m_data:        2224 B       128 KB      1.70%
            m_data2:          0 GB        16 MB      0.00%
   [100%] Built target hello_world.elf
   ```

   The build generates `hello_world.bin` in the `./debug` directory.

   ```plain
   forlinx@ubuntu:~/SDK_2.16.0_EVK/boards/evkmimx8mm/demo_apps/hello_world/armgcc$ ls debug/
   hello_world.bin  hello_world.elf
   ```

   **Note:** Other build variants, such as `build_ddr_debug.sh`, are also supported; their runtime behavior differs.

### 5.2 Application Execution with U-Boot

During board startup, access the U-Boot command line to load and run a binary on the Cortex-M4. This example uses `hello_world.bin`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872423625_a8dcc17e_b2e3_4b3f_ac59_cde7e24cf777.png)

1. Establish the serial connection.

   The `hello_world` application uses UART4. Refer to the schematic and connect UART4 TX, RX, and GND to the PC through a USB-to-TTL adapter. Open the corresponding COM port in a serial terminal and use the same settings as the OK-MX8MM-C debug port.

2. Copy `hello_world.bin` to the root directory of a FAT32-formatted USB flash drive. Insert the drive into the board, power on the board, and press Space to access the U-Boot command line.

   ```plain
   u-boot=> usb start
   starting USB...
   Bus usb@32e40000: Port not available.
   Bus usb@32e50000: USB EHCI 1.00
   scanning bus usb@32e50000 for devices... 3 USB Device(s) found
          scanning usb for storage devices... 1 Storage Device(s) found
   u-boot=> fatload usb 0:1 0x80000000 hello_world.bin
   sjm in , i = 0 ,rgnbase = 40000000 ,rgnsize = 80000000 ---
   14468 bytes read in 9 ms (1.5 MiB/s)
   u-boot=> cp.b 0x80000000 0x7e0000 20000
   u-boot=> bootaux 0x7e0000
   ## Starting auxiliary core stack = 0x20020000, pc = 0x1FFE030D...
   ```

   The UART4 serial terminal displays the following output:

   ```plain
   hello world
   ```

For the binary in `ddr_debug`, which runs in DDR4, use the following commands:

```plain
u-boot=> usb start
u-boot=> fatload usb 0:1 0x80000000 ddr/hello_world.bin
u-boot=> dcache flush
u-boot=> bootaux 0x80000000
```

### 5.3 Cortex-M4 Application Autostart from U-Boot

During startup, U-Boot executes `m4_run`, which uses an environment variable containing the Cortex-M4 startup instructions.

During TF card programming, `m4_falsh.bin`, if present, is written to the 5M offset of eMMC. After programming, configure the U-Boot environment variables as follows to start the Cortex-M4 application automatically.

For `ram_debug` or `ram_release` builds, load `m4_flash.bin` from the 5M eMMC offset into RAM and start the application:

```plain
u-boot=> setenv m4_run "mmc dev 2; mmc read 0x7e0000 2800 100; bootaux 0x7e0000"
u-boot=> saveenv
```

For `ddr_debug` or `ddr_release` builds, load `m4_flash.bin` from the 5M eMMC offset into DDR and start the application:

```plain
u-boot=> setenv m4_run "mmc dev 2; mmc read 0x80000000 2800 100; dcache flush; bootaux 0x80000000"
u-boot=> saveenv
```

### 5.4 Heterogeneous Multicore Communication Test

RPMsg (Remote Processor Messaging) enables communication between the Cortex-A53 and Cortex-M4.

RPMsg is a virtio-based messaging bus that enables kernel drivers to communicate with remote processors such as the Cortex-M4. The following figure shows the multicore communication architecture:

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8mm-c/ok-mx8mm-c-user-compilation-manual-en/1735872423699_af85fbc5_5289_4e67_841e_76a5d7838c01.png)

The MCUXpresso SDK includes the `rpmsg_lite_pingpong_rtos` example, which exchanges data between the Cortex-A53 and Cortex-M4 using shared memory. A FreeRTOS task runs on the Cortex-M4.

On the Cortex-A53, this function is implemented as a kernel module. Its source file is `OK8MM-linux-kernel/drivers/rpmsg/imx_rpmsg_pingpong.c`.

Build and run the example as follows:

1. Set the environment variables:

   ```plain
   forlinx@ubuntu:~$ export ARMGCC_DIR=/opt/gcc-arm-none-eabi-10.3-2021.10
   forlinx@ubuntu:~$ export PATH=/opt/gcc-arm-none-eabi-10.3-2021.10/bin/:$PATH
   ```

   Verify the environment variables:

   ```plain
   forlinx@ubuntu:~$ echo $ARMGCC_DIR
   /opt/gcc-arm-none-eabi-10.3-2021.10
   forlinx@ubuntu:~$ echo $PATH
   /opt/gcc-arm-none-eabi-10.3-2021.10/bin/:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/snap/bin
   ```

2. Navigate to the appropriate directory under `SDK_2.16.0_EVK` created in Section 5.1:

   ```plain
   forlinx@ubuntu:~$ cd SDK_2.16.0_EVK/boards/evkmimx8mm/multicore_examples/rpmsg_lite_pingpong_rtos/linux_remote/armgcc/
   ```

3. Build the debug binary:

   ```plain
   forlinx@ubuntu:~/SDK_2.16.0_EVK/boards/evkmimx8mm/multicore_examples/rpmsg_lite_pingpong_rtos/linux_remote/armgcc$ ./build_debug.sh 
   -- TOOLCHAIN_DIR: /opt/gcc-arm-none-eabi-10.3-2021.10
   -- BUILD_TYPE: debug
   -- TOOLCHAIN_DIR: /opt/gcc-arm-none-eabi-10.3-2021.10
   -- BUILD_TYPE: debug
   -- The ASM compiler identification is GNU
   -- Found assembler: /opt/gcc-arm-none-eabi-10.3-2021.10/bin/arm-none-eabi-gcc
   -- The C compiler identification is GNU 10.3.1
   -- The CXX compiler identification is GNU 10.3.1
   /home/forlinx/SDK_2.16.0_EVK/CMSIS/Core/Include/CMSIS_Include_core_cm.cmake component is included.
   […]
   [100%] Linking C executable debug/rpmsg_lite_pingpong_rtos_linux_remote.elf
   Memory region         Used Size  Region Size  %age Used
       m_interrupts:         576 B        576 B    100.00%
             m_text:       38156 B     130496 B     29.24%
             m_data:       43792 B       128 KB     33.41%
            m_data2:          0 GB        16 MB      0.00%
   [100%] Built target rpmsg_lite_pingpong_rtos_linux_remote.elf
   ```

4. Copy `rpmsg_lite_pingpong_rtos_linux_remote.bin` to the root directory of a FAT32-formatted USB flash drive. Insert the drive, power on the board, and press Space to access the U-Boot command line.

5. Run the following U-Boot commands:

   ```plain
   u-boot=> usb start
   starting USB...
   Bus usb@32e40000: Port not available.
   Bus usb@32e50000: USB EHCI 1.00
   scanning bus usb@32e50000 for devices... 3 USB Device(s) found
          scanning usb for storage devices... 1 Storage Device(s) found
   u-boot=> fatload usb 0:1 0x80000000 rpmsg_lite_pingpong_rtos_linux_remote.bin
   38840 bytes read in 10 ms (3.7 MiB/s)
   u-boot=> cp.b 0x80000000 0x7e0000 20000
   u-boot=> bootaux 0x7e0000
   ## Starting auxiliary core stack = 0x20020000, pc = 0x1FFE035D...
   ```

   After the binary starts, the UART4 terminal displays the following output:

   ```plain
   RPMSG Ping-Pong FreeRTOS RTOS API Demo...
   RPMSG Share Base Addr is 0xb8000000
   ```

6. Run `boot` at the Cortex-A53 U-Boot command line to start the kernel. The Cortex-M4 terminal displays the following output:

   ```plain
   Link is up!
   Nameservice announce sent.
   ```

7. Load the kernel module from the Cortex-A53 serial terminal:

   ```plain
   root@okmx8mm:~# modprobe imx_rpmsg_pingpong
   [  163.381097] noww in init 111111
   [  163.384370] noww in rpmsg_pingpong_probe 111111
   [  163.388929] imx_rpmsg_pingpong virtio0.rpmsg-openamp-demo-channel.-1.30: new channel: 0x400 -> 0x1e!
   [  163.408545] get 1 (src: 0x1e)
   [  163.421283] get 3 (src: 0x1e)
   [  163.432525] get 5 (src: 0x1e)
   [  163.443799] get 7 (src: 0x1e)
   [  163.455068] get 9 (src: 0x1e)
   [...]
   [  163.953358] get 97 (src: 0x1e)
   [  163.964662] get 99 (src: 0x1e)
   [  163.975965] get 101 (src: 0x1e)
   [  163.979108] imx_rpmsg_pingpong virtio0.rpmsg-openamp-demo-channel.-1.30: goodbye!
   ```

   After the module loads, the Cortex-A53 exchanges data with the Cortex-M4. The Cortex-M4 terminal displays the following output:

   ```plain
   Waiting for ping...
   Sending pong...
   Waiting for ping...
   Sending pong...
   [……]
   Waiting for ping...
   Sending pong...
   Ping pong done, deinitializing...
   Looping forever...  
   ```

### 5.5 FreeRTOS Application Test

The Cortex-M4 core of the OK-MX8MM-C supports FreeRTOS applications.

This test uses the `freertos_swtimer` example.

1. Set the environment variables:

   ```plain
   forlinx@ubuntu:~$ export ARMGCC_DIR=/opt/gcc-arm-none-eabi-10.3-2021.10
   forlinx@ubuntu:~$ export PATH=/opt/gcc-arm-none-eabi-10.3-2021.10/bin/:$PATH
   ```

   Verify the environment variables:

   ```plain
   forlinx@ubuntu:~$ echo $ARMGCC_DIR
   /opt/gcc-arm-none-eabi-10.3-2021.10
   forlinx@ubuntu:~$ echo $PATH
   /opt/gcc-arm-none-eabi-10.3-2021.10/bin/:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/snap/bin
   ```

2. Navigate to the appropriate directory under `SDK_2.16.0_EVK` created in Section 5.1:

   ```plain
   forlinx@ubuntu:~$ cd SDK_2.16.0_EVK/boards/evkmimx8mm/freertos_examples/freertos_swtimer/armgcc/
   ```

3. Build the debug binary:

   ```plain
   forlinx@ubuntu:~/SDK_2.16.0_EVK/boards/evkmimx8mm/freertos_examples/freertos_swtimer/armgcc$ ./build_debug.sh 
   -- TOOLCHAIN_DIR: /opt/gcc-arm-none-eabi-10.3-2021.10
   -- BUILD_TYPE: debug
   -- TOOLCHAIN_DIR: /opt/gcc-arm-none-eabi-10.3-2021.10
   -- BUILD_TYPE: debug
   -- The ASM compiler identification is GNU
   -- Found assembler: /opt/gcc-arm-none-eabi-10.3-2021.10/bin/arm-none-eabi-gcc
   -- The C compiler identification is GNU 10.3.1
   -- The CXX compiler identification is GNU 10.3.1
   [...]
   [ 96%] Building C object CMakeFiles/freertos_swtimer.elf.dir/home/forlinx/SDK_2.16.0_EVK/devices/MIMX8MM6/utilities/debug_console/fsl_debug_console.c.obj
   [100%] Linking C executable debug/freertos_swtimer.elf
   Memory region         Used Size  Region Size  %age Used
       m_interrupts:         576 B        576 B    100.00%
             m_text:       25844 B     130496 B     19.80%
             m_data:       12912 B       128 KB      9.85%
            m_data2:          0 GB        16 MB      0.00%
   [100%] Built target freertos_swtimer.elf
   forlinx@ubuntu:~/SDK_2.16.0_EVK/boards/evkmimx8mm/freertos_examples/freertos_swtimer/armgcc$ ls debug/
   freertos_swtimer.bin  freertos_swtimer.elf
   ```

4. Copy `freertos_swtimer.bin` to the root directory of a FAT32-formatted USB flash drive. Insert the drive, power on the board, and press Space to access the U-Boot command line.

   Run the following U-Boot commands:

   ```plain
   u-boot=> usb start
   starting USB...
   Bus usb@32e40000: Port not available.
   Bus usb@32e50000: USB EHCI 1.00
   scanning bus usb@32e50000 for devices... 3 USB Device(s) found
          scanning usb for storage devices... 1 Storage Device(s) found
   u-boot=> fatload usb 0:1 0x80000000 freertos_swtimer.bin
   26528 bytes read in 9 ms (2.8 MiB/s)
   u-boot=> cp.b 0x80000000 0x7e0000 20000
   u-boot=> bootaux 0x7e0000
   ## Starting auxiliary core stack = 0x20020000, pc = 0x1FFE030D...
   ```

   The Cortex-M4 terminal displays the following output:

   ```plain
   Tick.
   Tick.
   Tick.
   [...]
   ```

   The periodic `Tick` output confirms that the FreeRTOS timer task is running.
