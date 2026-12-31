# Android 14.0 User's Compilation Manual_V1.0

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.

Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.

The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives. 

## Overview

This manual helps users of Forlinx embedded development boards quickly understand and perform the software compilation process. Android applications must be cross-compiled on an Ubuntu host before they can run on the development board.

Linux development environments can generally be installed on a physical machine or in a virtual machine. This manual describes only the Ubuntu development environment on VMware Workstation.

> **Hardware recommendation:** Install at least 16 GB of physical RAM. Allocate at least 16 GB to the virtual machine to ensure sufficient memory for Android compilation while retaining enough memory for Windows operations.

The manual consists of five chapters:

- Chapter 1 covers the complete installation steps and basic environment deployment of VMware Workstation;
- Chapter 2 describes the process of loading and verifying the preconfigured Ubuntu development environment;
- Chapter 3 covers the full workflow to create and customize a brand-new Ubuntu development environment
- Chapter 4 describes the detailed operations of Android system and kernel source code compilation;
  Chapter 5 covers the core practices and practical cases of Android application development.

Additionally, the manual includes explanations of some symbols and formats.

| **Format**                                                   | **Meaning**                                                  |
| :----------------------------------------------------------- | ------------------------------------------------------------ |
| **Note**                                                     | Attention or important information that requires careful reading |
| 📚                                                            | Additional information for a test section                    |
| 🛤️                                                            | Related file or directory path                               |
| <font style="color:blue;background-color:#d7d7d7;">Blue text on grey back ground</font> | Command entered manually at the command line                 |
| <font style="color:black;background-color:#d7d7d7;">Black text on grey background</font> | Serial output after command execution                        |
| **<font style="color:black;background-color:#d7d7d7;">Bold black text on gray background</font>** | Key information in serial output                             |
| //                                                           | Explanation of an input command or output message            |
| username@hostname                                            | Console login account on the development board; used to identify the operating environment |

### Command-Line Example

```shell
forlinx@ubuntu:~$ apt-cache madison docker-ce
docker-ce | 18.06.3~ce~3-0~ubuntu | http://mirrors.aliyun.com/docker-ce/linux/ubuntu/trusty/stable amd64 Packages
```

- `forlinx@ubuntu`: The user is `forlinx`, and the host name is `ubuntu`.
- `apt-cache madison docker-ce`: A command to enter in the Ubuntu terminal.
- `#`: A comment or explanation that is not part of the command.
- Text after the command prompt: Terminal output.

## Revision History

| Date | Version | Description |
| --- | --- | --- |
| 16/12/2026 | V1.0 | Initial release |

## 1. VMware Workstation Installation

This chapter describes VMware Workstation installation using the current VMware Workstation Pro release as an example.

### 1.1 VMware Workstation Download

Visit the [VMware official Fusion and Workstation page](https://www.vmware.com/products/desktop-hypervisor/workstation-and-fusion) and select **Download Now**. VMware Workstation Pro is available for personal use; commercial use is subject to VMware's applicable licensing terms.

The download page redirects to the Broadcom Support portal. Sign in with a Broadcom account and select the current VMware Workstation Pro release for Windows.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-001.png)

### 1.2 VMware Workstation Installation

1. Double-click the installer to open the installation wizard.

   ![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-002.png)

2. Click **Next**.

   ![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-003.png)

3. Accept the license agreement and click **Next**.

   ![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-004.png)

4. Select an installation directory on a suitable local disk partition, and then click **Next**.

   ![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-005.png)

5. Configure the requested installation options and click **Next**.

   ![Installation options](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-006.png)

6. Select the shortcut options and click **Next**.

   ![Shortcut options](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-007.png)

7. Click **Install**.

   ![Start VMware Workstation installation](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-008.png)

8. Wait for the installation to complete.

   ![Installation in progress](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-009.png)

9. Click **Finish**. You may begin a trial or enter a valid license key for long-term use.

## 2. Preconfigured Ubuntu Development Environment

**Note:**

- **Beginners are recommended to use the virtual machine environment preconfigured by Forlinx. The cross-compiler and Qt development environment are already installed. After reviewing this section, users can proceed directly to the *Building* section.**
- **The default username and password for the development environment are both `forlinx`.**
- **Documentation and Software Downloads: Users can obtain software packages, hardware documentation, source code, and the development environment through the cloud storage links provided by Forlinx. Download access must be obtained through the Forlinx sales team before users can download these resources independently.**

There are two ways to use a virtual machine in VMware: loading an existing virtual machine environment or creating a new one. This section first describes how to load an existing virtual machine environment.

First, download the development environment provided by Forlinx. An MD5 checksum file is included in the downloaded package. After downloading the package, verify its MD5 checksum before proceeding.

An online MD5 verification tool or a dedicated MD5 checksum utility can be used for this purpose. Choose either method according to your preference.

Compare the calculated checksum with the value provided in the MD5 checksum file:

- If the two values match, the downloaded file is intact.
- If the values do not match, the downloaded file may be corrupted. Download the package again and repeat the verification.

![img](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/image.png)

Select all the compressed files, then right-click to extract them to the current folder or a directory of your choice:

![img](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/image_1.png)

After extraction, you will obtain the development environment "OK3576-VM15.1.0-Ubuntu22.04," in which "OK3576-VM15.1.0-Ubuntu22.04.vmx" is the virtual machine file.

![Extracted development environment](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-012.png)

Open the installed virtual machine, select the `OK3576-VM15.1.0-Ubuntu22.04.vmx` file (generated during the extraction process), and double-click it to launch the virtual machine.

![Load the virtual machine](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-013.png)

Once loading is complete, click to start the virtual machine to launch it and access the system interface.
The development environment includes a "forlinx" user and a "root" user:
● Username: forlinx, Password: forlinx
● Username: root, Password: root

## 3. Ubuntu Development Environment Creation

**Note: Beginners are not recommended to build the environment manually. Use the preconfigured VMware environment when possible. Skip this chapter if no custom Ubuntu installation is required.**

### 3.1 Ubuntu Virtual Machine Creation

1. Open VMware Workstation.
2. Select **File** > **New Virtual Machine**.

   ![Create a new virtual machine](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-014.png)

3. Select **Custom** and click **Next**.

   ![Select custom configuration](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-015.png)

4. Select the VMware compatibility level. You can find the VMware version under **Help** > **About VMware Workstation**. Click **Next**.

   ![Select VMware compatibility](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-016.png)

5. Select **I will install the operating system later** and click **Next**.

   ![Install the operating system later](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-017.png)

6. Keep the default guest operating system option and click **Next**.

   ![Select the guest operating system](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-018.png)

7. Enter the virtual machine name and select the installation location. Click **Next**.

   ![Name the virtual machine](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-019.png)

8. Configure the processor count according to available physical resources.

   ![Configure processors](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-020.png)

9. Configure memory. A minimum of 20 GB is recommended for Android compilation.

   ![Configure memory](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-021.png)

10. Select the network type. NAT is the default network mode. Click **Next**.

    ![Configure networking](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-022.png)

11. Keep the default I/O controller type and click **Next**.

    ![Select the I/O controller](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-023.png)

12. Keep the default disk type and click **Next**.

    ![Select the disk type](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-024.png)

13. Select **Create a new virtual disk**.

    ![Create a new virtual disk](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-025.png)

14. Set the virtual disk size to 500 GB, select a disk storage format, and click **Next**.

    ![Configure disk capacity](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-026.png)

15. Keep the default virtual disk file name and location.

    ![Specify the virtual disk file](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-027.png)

16. Click **Finish**.

    ![Complete virtual machine creation](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-028.png)

The virtual machine is now created.

### 3.2 Ubuntu Installation

This manual uses Ubuntu 22.04.4 for all development procedures.

Download the Ubuntu 22.04.4 desktop AMD64 image from the [Tsinghua University Open Source Mirror](https://mirrors.tuna.tsinghua.edu.cn/ubuntu-releases/):

- [ubuntu-22.04.4-desktop-amd64.iso](https://mirrors.tuna.tsinghua.edu.cn/ubuntu-releases/22.04/ubuntu-22.04.4-desktop-amd64.iso)

1. Right-click the Ubuntu 64-bit virtual machine and select **Settings**.

   ![Open virtual machine settings](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-029.png)

2. Open the **Virtual Machine Settings** dialog.

   ![Virtual Machine Settings](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-030.png)

3. Select **CD/DVD (SATA)**, select **Use ISO image file**, browse to the downloaded Ubuntu ISO, and click **OK**.

   ![Mount the Ubuntu ISO](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-031.png)

4. Ensure that network access is available and power on the virtual machine.

   ![Start the Ubuntu installer](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-032.png)

5. Wait for the Ubuntu installer to start.

   ![Ubuntu installer welcome page](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-033.png)

6. Select the installation language and click **Install Ubuntu**.

   ![Select the installation language](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-034.png)

7. Use the default keyboard layout and click **Continue**.

   ![Configure the keyboard layout](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-035.png)

8. Continue through the remaining installation prompts.

   ![Installation options](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-036.png)

   ![Installation confirmation](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-037.png)

9. Enter the username and password, click **Continue**, and wait for the installation to finish.

### 3.3 Ubuntu Configuration

#### 3.3.1 Swap Space Configuration

Some platforms require more memory during compilation. If memory allocated to the virtual machine is 8 GB or less, compilation may fail. In this case, configure a swap file to use disk space as virtual memory.

> **Warning:** Disk access is significantly slower than memory access. A swap file may reduce compilation performance; physical memory should be used whenever possible.

To resize the `/swapfile` to 32 GB:

```shell
forlinx@ubuntu:~$ sudo swapoff /swapfile
forlinx@ubuntu:~$ sudo dd if=/dev/zero of=/swapfile bs=1G count=32
forlinx@ubuntu:~$ sudo mkswap /swapfile
forlinx@ubuntu:~$ sudo swapon /swapfile
```

#### 3.3.2 Network Configuration

![Network configuration](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-038.png)

**NAT Mode**

In NAT mode, the virtual machine shares the host computer's IP address. This mode does not normally require configuration when installing dependencies or compiling source code.

Configure the Ubuntu network connection as dynamic IP when VMware networking is set to NAT. The virtual NAT device communicates with the host network adapter. NAT is the most common network mode for providing Internet access to a virtual machine.

**Bridged Mode**

In bridged mode, the host network adapter and virtual machine network adapter communicate through a virtual bridge.

Set the virtual machine IP address to the same network segment as the host. Configure the DNS server to match the host network adapter settings when Internet access is required. Bridged networking is required when using TFTP, SFTP, or other network services that connect to the development board or virtual machine.

## 4. Android and Kernel Compilation

### 4.1 Compilation Environment

The preconfigured Forlinx virtual machine already includes the required compilation environment. Skip this section if the virtual machine is being used.

```shell
forlinx@ubuntu:~$ sudo apt-get update
forlinx@ubuntu:~$ sudo apt-get install software-properties-common
forlinx@ubuntu:~$ sudo add-apt-repository ppa:openjdk-r/ppa
forlinx@ubuntu:~$ sudo apt-get update
forlinx@ubuntu:~$ sudo apt-get install uuid uuid-dev zlib1g-dev liblz-dev liblzo2-2 liblzo2-dev lzop \
    git curl u-boot-tools mtd-utils android-sdk-libsparse-utils openjdk-8-jdk \
    device-tree-compiler gdisk m4 make bc fakeroot unzip zip gawk busybox libncurses5 \
    libstdc++6 lib32stdc++6 bison flex python2 libssl-dev cpio lz4 rsync
forlinx@ubuntu:~$ sudo ln -s /usr/bin/python2 /usr/bin/python
```

### 4.2 Source Code Preparation

Copy the source package from `2-Mirror and Source\1-Source` to `/home/forlinx/work/` on the virtual machine, and extract it.

```shell
forlinx@ubuntu:~/work$ cat OK3576-android-source.* | tar -jxv
```

### 4.3 Kernel Build

Kernel configuration files:

- `rockchip_defconfig`
- `android-14.config`
- `OK3576-UP5-android.config`
- `rk3576.config`

Device tree source:

- `OK3576-UP5-android.dts`

Run the following commands:

```shell
forlinx@ubuntu:~/work/OK3576-android-source$ source build/envsetup.sh
forlinx@ubuntu:~/work/OK3576-android-source$ lunch ok3576_up5-userdebug
forlinx@ubuntu:~/work/OK3576-android-source$ ./build.sh -Ku
```

### 4.4 Android Build

The Android configuration files are located in:

```text
device/rockchip/rk3576/ok3576_up5/
```

Run the following commands:

```shell
forlinx@ubuntu:~/work/OK3576-android-source$ source build/envsetup.sh
forlinx@ubuntu:~/work/OK3576-android-source$ lunch ok3576_up5-userdebug
forlinx@ubuntu:~/work/OK3576-android-source$ ./build.sh -Au
```

### 4.5 Full Android and Kernel Build

```shell
forlinx@ubuntu:~/work/OK3576-android-source$ source build/envsetup.sh
forlinx@ubuntu:~/work/OK3576-android-source$ lunch ok3576_up5-userdebug
forlinx@ubuntu:~/work/OK3576-android-source$ ./build.sh -KAup
```

Build output is generated in:

- `rockdev/`
- `IMAGE/OK3576_UP5_USERDEBUG_OK3576-UP5-ANDROID__xxxxxxxxxx/`

The `update.img` file can be used to flash the system.

### 4.6 OTA Update Packages

A full OTA package contains the complete system. An incremental OTA package contains only differences between two system versions. The development board must already run the older system version before applying an incremental package.

#### 4.6.1 Full OTA Package Build

```shell
forlinx@ubuntu:~/work/OK3576-android-source$ source build/envsetup.sh
forlinx@ubuntu:~/work/OK3576-android-source$ lunch ok3576_up5-userdebug
forlinx@ubuntu:~/work/OK3576-android-source$ ./build.sh -KAuop
```

Build output is generated in:

- `rockdev/`
- `IMAGE/OK3576_UP5_USERDEBUG_OK3576-UP5-ANDROID__xxxxxxxxxx/`

Rename `ok3576_up5-ota-eng.root.zip` to `update.zip`. The renamed file can be used for a full OTA update.

#### 4.6.2 Incremental OTA Package Build

1. Generate and release the V1.0 system image.

   ```shell
   forlinx@ubuntu:~/work/OK3576-android-source$ source build/envsetup.sh
   forlinx@ubuntu:~/work/OK3576-android-source$ lunch ok3576_up5-userdebug
   forlinx@ubuntu:~/work/OK3576-android-source$ ./build.sh -KAuop
   ```

   Flash V1.0 onto the development board using OTG, TF card flashing, or another supported flashing method.

   Rename the generated target-files package:

   ```text
   IMAGE/OK3576_UP5_USERDEBUG_OK3576-UP5-ANDROID__xxxxxxxxxx/IMAGES/ok3576_up5-target_files-eng.root.zip
   ```

   Save it as `files-v1.0.zip`.

2. Modify the kernel or Android source code and prepare V2.0.

3. Repeat step 1 to generate the V2.0 target-files package and rename it to `files-v2.0.zip`.

4. Generate the incremental OTA package:

   ```shell
   forlinx@ubuntu:~/work/OK3576-android-source$ out/host/linux-x86/bin/ota_from_target_files -v -i files-v1.0.zip --block -p ./out/host/linux-x86 files-v2.0.zip ./v1.0-v2.0.zip
   ```

   The resulting `v1.0-v2.0.zip` package upgrades the system from V1.0 to V2.0.

5. Rename `v1.0-v2.0.zip` to `update.zip` and use it only on a board running V1.0.

## 5. Android Application Development

This chapter describes Android SDK and Android Studio setup, project creation, and real-device debugging on the OK3576 development board.

### 5.1 Android Studio Installation

Run `3-Tools\android-studio-2024.1.1.12-windows.exe`.

1. Click **Next**.

   ![Android Studio setup - welcome](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-039.png)

2. Click **Next**.

   ![Android Studio setup](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-040.png)

3. Click **Install**.

   ![Begin Android Studio installation](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-041.png)

4. Click **Next**.

   ![Installation complete](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-042.png)

5. Click **Finish**.

   ![Finish Android Studio setup](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-043.png)

### 5.2 Android SDK Configuration

1. Start Android Studio and click **Next** in the setup wizard.

   ![SDK setup](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-044.png)

2. Continue through the setup pages.

   ![SDK configuration](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-045.png)

   ![SDK components](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-046.png)

3. Select **Accept**, and then click **Finish**.

   ![Accept SDK licenses](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-047.png)

4. Wait for the SDK download to complete, and then click **Finish**.

   ![SDK installation complete](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-048.png)

### 5.3 Android Project Creation

1. Click **New Project**.

   ![Create a new project](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-049.png)

2. Select **Empty Views Activity**.

   ![Select the Empty Views Activity template](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-050.png)

3. Configure the project name and location, and then click **Finish**.

   ![Configure project details](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-051.png)

The first project creation may automatically download SDK components and Gradle dependencies. Installation progress appears in the status bar.

![SDK download progress](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-052.png)

![Project setup progress](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-053.png)

If a JDK error occurs, click **Setup SDK** and select the first SDK/JDK option.

![Resolve JDK configuration](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-054.png)

### 5.4 Development Board Application Execution

1. Connect the development board to the Windows host by USB.
2. Verify that the ADB connection is available.
3. Click **Run** in the Android Studio toolbar.

Android Studio builds the project and installs it on the connected development board.

![Run the application](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-055.png)

### 5.5 APK Platform Certificate Signing

If the Windows host does not include OpenSSL, download and install OpenSSL from [Win32/Win64 OpenSSL](http://slproweb.com/products/Win32OpenSSL.html), and then add it to the `PATH` environment variable.

Android applications can run as the following SELinux subjects:

| Subject | Description |
| --- | --- |
| `untrusted_app` | No platform certificate or system permissions |
| `platform_app` | Platform certificate, without system permissions |
| `system_app` | Platform certificate and system permissions |

#### 5.5.1 Signing Keystore Creation

Copy the following files from the Android source tree into the Windows working directory:

- `build/target/product/security/platform.x509.pem`
- `build/target/product/security/platform.pk8`

Open a command prompt and run:

```bat
openssl pkcs8 -in platform.pk8 -inform DER -outform PEM -out shared.priv.pem -nocrypt
openssl pkcs12 -export -in platform.x509.pem -inkey shared.priv.pem -out shared.pk12 -name androiddebugkey
```

When prompted for a password, enter:

```text
android
```

Create the Android debug keystore:

```bat
keytool -importkeystore -deststorepass android -destkeypass android -destkeystore debug.keystore -srckeystore shared.pk12 -srcstoretype PKCS12 -srcstorepass android -alias androiddebugkey
```

The key alias and passwords may be changed if required. Store `debug.keystore` in a commonly used directory.

#### 5.5.2 Android Studio Signing Configuration

1. Open the Android Studio project.
2. Add the shared system UID to `AndroidManifest.xml`:

   ```xml
   <?xml version="1.0" encoding="utf-8"?>
   <manifest xmlns:android="http://schemas.android.com/apk/res/android"
       xmlns:tools="http://schemas.android.com/tools"
       android:sharedUserId="android.uid.system">
   ```

3. Select **File** > **Project Structure**.

   ![Open Project Structure](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-056.png)

4. Click **OK**.

5. Select **Build** > **Edit Build Types**.

   ![Edit build types](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-057.png)

6. Configure the signing settings:

   - Set the debug signing configuration to `$signingConfigs.debug`.
   - Set the release signing configuration to `$signingConfigs.release`.
   - Click **OK**.

   ![Configure signing configurations](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-058.png)

Rebuild and run the application. The process should appear as a `system_app` process when inspected with the `ps` command.

![Verify the system application](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-android14-user-compilation-manual-en/figure-059.png)

### 5.6 Android System APK Preinstallation

1. Create the application directory in the Android source tree:

   ```shell
   forlinx@ubuntu:~/work/OK3576-android-source/android$ mkdir packages/apps/helloworld
   ```

2. Copy the APK to the directory. The following example uses `helloworld.apk`:

   ```shell
   forlinx@ubuntu:~/work/OK3576-android-source/android$ cp helloworld.apk packages/apps/helloworld
   ```

   Prebuilt APKs do not require manual signing in this procedure because the build system applies the platform certificate.

3. Create `packages/apps/helloworld/Android.mk` with the following content:

   ```make
   LOCAL_PATH := $(call my-dir)
   include $(CLEAR_VARS)
   LOCAL_MODULE := helloworld
   LOCAL_SRC_FILES := helloworld.apk
   LOCAL_MODULE_CLASS := APPS
   LOCAL_MODULE_SUFFIX := .apk
   LOCAL_BUILT_MODULE_STEM := package.apk
   LOCAL_CERTIFICATE := platform
   LOCAL_DEX_PREOPT := false
   LOCAL_PRIVILEGED_MODULE := true
   include $(BUILD_PREBUILT)
   ```

4. Add the module to `device/rockchip/rk3576/ok3576_up5/ok3576_up5.mk`:

   ```make
   PRODUCT_PACKAGES += \
       helloworld
   ```

5. Rebuild the Android system image.

### 5.7 Application Root Access

Only a `system_app` can receive root privileges through this configuration.

1. Enable **Developer options**.
2. Enable **Root access**.
3. Refer to the *OK3576-UP5 Android 14 User's Manual* for the complete device setup procedure.

The sample source code is available in:

```text
vendor/forlinx/RootChecker/
```
