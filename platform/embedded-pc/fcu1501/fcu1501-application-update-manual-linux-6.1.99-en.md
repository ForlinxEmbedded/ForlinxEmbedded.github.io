# Linux 6.1.99_Application Update User's Manual_V1.0

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

This manual is copyrighted by Baoding Forlinx Embedded Technology Co., Ltd. No organization or individual may copy, distribute, or reproduce any part of this manual in any form without prior written permission from Forlinx. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.
The drivers and utilities used for the components are subject to the copyrights and license terms of their respective manufacturers. The relevant parties or their representatives should calculate and declare operating system and application license fees separately.

## 1. Setting Up the Linux Development Environment

### 1.1 Version Information

| Component | Version |
| --- | --- |
| Host operating system | Ubuntu 22.04 (64-bit) |
| Cross-compilation toolchain | `arm-none-linux-gnueabihf-gcc` 10.3.1 |

### 1.2 Setting Up the Virtual Machine

This section uses VMware Workstation 15 Pro (version 15.1.0) to demonstrate how to install and configure the virtual machine environment.

#### 1.2.1 Downloading and Purchasing VMware Software

Visit the [VMware website](https://www.vmware.com/cn.html) to download Workstation Pro. For the version described in this manual, purchase a license to obtain a product key or use the available trial version.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1720169299281_de348f8a_1c6b_48b0_8f4c_925f8e300cd0.png)

#### 1.2.2 Installing VMware Software

1. Double-click the installer to open the installation wizard.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1720169299518_51ef1955_87b5_4d9c_ab23_6722043e1d57.png)

2. Click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1720169299827_654af716_3d46_4609_97ff_054e119673bb.png)

3. Select **I accept the terms in the license agreement** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1720169300116_b1714f26_bb47_4caf_9cc4_1eee167c5d18.png)

4. Select the desired installation location, then click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1720169300391_9f8d9ab4_de5b_47d0_ad38_1174177cefb9.png)

5. Select the checkbox and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1720169300593_5bb0cd62_818b_4c31_90a9_c9dfffd00ea9.png)

6. Select **Add shortcuts** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1720169300791_4ae43a4d_510b_4f3e_b97a_b2bc70ee5a04.png)

7. Click **Install**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1720169301003_be55046d_f49a_43ec_ba8a_b5374c82dfb6.png)

8. Wait for the installation to complete.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1720169301226_f10b8e88_6191_4ecf_ba68_8d4b33278162.png)

9. Click **Finish** to complete the installation. You can then use the trial version. For continued use of the version described here, purchase a license from VMware and enter the license key.

#### 1.2.3 Loading an Existing Ubuntu Development Environment

> **Note:** Forlinx recommends that first-time users use the preconfigured virtual machine described in this section.

Default login credentials:

| Username | Password |
| --- | --- |
| `forlinx` | `forlinx` |

VMware allows you to open an existing virtual machine or create a new one. This section describes how to open an existing virtual machine.

1. Download the development environment provided by Forlinx. Use an MD5 checksum utility (online or locally installed) to calculate the checksum of the downloaded archive and compare it with the supplied MD5 checksum file. If the checksums match, proceed with extraction. If they do not match, download the archive again because it may be corrupted.

2. Select all archive parts and extract them together.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716465362_c001397d_0f62_450d_abae_0b47cbfaa682.png)

3. The extracted `3568 standard environment` folder contains the `.vmx` configuration file used to open the virtual machine.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716465450_07eff17f_b94d_4f3c_8900_a8b7a2e62e1c.png)

4. In VMware Workstation, open the extracted `3568.vmx` file.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1720168594803_02ccb0b5_49ce_405e_a982_05e8e19f6759.png)

5. After loading the virtual machine, click **Start this virtual machine** to start Ubuntu.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1730770392113_46f60b0b_8a73_4880_bb2c_316b0b3f8e49.png)

6. Log in using the default credentials listed above, then click **Sign in**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716465811_4c1ab07f_2e98_4610_9cdb_ddd63cab470a.png)

7. After you sign in, the Ubuntu desktop appears as shown below.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716465895_ad81b3f0_9e5b_406d_93c1_8b6afc2ab700.png)

## 2. Compiling Linux Applications

### 2.1 Configuring the Application Compilation Environment

The test programs supplied with the software package are built using Buildroot by default. This section describes how to compile them directly using the cross-compilation toolchain.

1. Configure the cross-compilation toolchain.

   Toolchain archive location:

   `Software Documentation \ 2-Image and Compile Chains \ Cross Compile Tools \ host.tar.bz`

   ```text
   forlinx@ubuntu:~$ mkdir -p /home/forlinx/work/toolchain
   forlinx@ubuntu:~$ tar xf  host.tar.bz -C /home/forlinx/work/toolchain
   forlinx@ubuntu:~$ cd /home/forlinx/work/toolchain/host
   ```

2. Run `relocate-sdk.sh`.

   ```text
   forlinx@ubuntu:~/work/toolchain/host$ ./relocate-sdk.sh
   ```

3. Source `environment-setup` to configure the environment variables.

   ```text
   forlinx@ubuntu:~/work/toolchain/host$ source ./environment-setup
   ```

The cross-compilation environment variables are now set in the current terminal. Run `env` to inspect them.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716466010_de544dbc_f0ac_4538_9e54_35bf6b1a5680.png)

> **Important:** Do not build the full source tree in a terminal where these cross-compilation environment variables have been set. Open a new terminal for the full build to avoid errors.

### 2.2 Compiling and Running a Command-Line Application

This example uses the watchdog test program from the following archive:

`2-Image and Compilation Chain\Test Program\forlinx_app_demo.tar.bz2`

Copy the archive to the virtual machine and extract it to the working directory. Continue using the terminal configured in Section 2.1.

1. Navigate to the extracted `forlinx_app_demo` directory.

   ```text
   forlinx@ubuntu:~$ cd /home/forlinx/work/forlinx_app_demo
   ```

2. In the `wd_demo` subdirectory, run `make` to cross-compile the watchdog application.

   ```text
   forlinx@ubuntu: ~/work/forlinx_app_demo/wd_demo $ make
   make: 'watchdog' is up to date.
   ```

3. Run `file` to inspect the generated executable.

   ```text
   forlinx@ubuntu:~/work/forlinx_app_demo/wd_demo$ file watchdog
   watchdog: ELF 32-bit LSB pie executable, ARM, EABI5 version 1 (SYSV), dynamically linked, interpreter /lib/ld-linux-armhf.so.3, for GNU/Linux 3.2.0, not stripped
   ```

The output confirms that the executable targets 32-bit ARM.

> **Note:** The demo includes a precompiled `watchdog` executable, so `make` reports that it is up to date. If you modify the source code or want to verify the build process, clean the build and recompile:

```text
forlinx@ubuntu:~/work/forlinx_app_demo/wd_demo$ make clean && make
```

> **Important:** Run `make` in the terminal where `environment-setup` was sourced. Otherwise, the cross-compiler may not be found, or the executable may be built for the wrong architecture.

#### 2.2.1 Compiling a Single Source File

After sourcing `environment-setup`, use the `$CC` environment variable to invoke the cross-compiler directly, just as you would use `gcc`:

   ```text
   forlinx@ubuntu:~/work$ $CC hello.c -o hello
   forlinx@ubuntu:~/work$ file hello
   hello: ELF 32-bit LSB pie executable, ARM, EABI5 version 1 (SYSV), dynamically linked...
   ```

This method is useful for quickly testing small programs without creating a Makefile. For projects such as `wd_demo` that contain multiple source files and require repeated builds, use `make`.

#### 2.2.2 Running the Application on the Target Device

Transfer the compiled `watchdog` executable to the target device using a USB flash drive or another method. You can choose a destination such as `/forlinx`. The following example copies the executable to the root directory (`/`) using a USB flash drive and runs the test.

   ```text
   [root@FCU1501:/]# cp /run/media/sda1/watchdog  /
   [root@FCU1501:/]# watchdog
   Copyright 2025 Forlinx Embedded Technology Co., Ltd.
   watchdog ver: ver01.001, repo: demo, commit: 796cd09a

   open_watchdog success
   Watchdog enabled.
   keep alive
   ```

For details, refer to *FCU1501 Application Routine Guide*.

## 3. Updating the Filesystem

Software package locations:

- `Software Documentation \ 2-Image and Compile Chains \ EMMC \`

- `Software Documentation \ 2-Image and Compile Chain \ NAND \`

Obtain the image for your device model or use an `update.img` file generated from a full build. This example uses the eMMC model. Complete the following steps in order:

1. Unpack the image.
2. Mount the root filesystem.
3. Add or modify applications.
4. Unmount the root filesystem.
5. Repackage the image.

Create a working directory:

```text
forlinx@ubuntu:~$ mkdir -p /home/forlinx/work	# Create the working directory
```

### 3.1 Unpacking the Image

Use the supplied tools to extract the individual flash image components. You can then mount the root filesystem locally and update its applications. Pre-extracted image components are available in the following directories:

- `Software Documentation\2-Image and Compiler Chain\EMMC\Unpacking Image\`
- `Software Documentation\2-Image and Compiler Chain\NAND\Unpacking Image\`

Image unpacking tool location:

- `Software Documentation\3-Tools\System Update Tools\Image_pack_tools.rar`

Extract `Image_pack_tools.rar` as shown below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716466132_25b34460_46ae_488c_9b87_d73e0739519e.png)

Copy these files to the working directory in the virtual machine.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716466214_f54f4cce_2f78_48d5_a9fb_c406c5705e9e.png)

Copy the `update.img` image to this directory or another location.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716466312_cb81b0e5_c3b5_494b_bbec_220800eb58f4.png)

Run the following command:

```bash
./myunpack.sh ./update.img
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716466472_26da74f1_f2f9_4662_8e8b_8c0bbd11bb75.png)

The message `Unpack completed successfully. Files are in: Image` confirms that the image was unpacked successfully.

> **Note:** Pass the path to the image file as the argument to `./myunpack.sh`.

The unpacking process creates an `Image` directory containing the extracted image components.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716466605_ab34da22_bc68_4468_ac62_5a27369e80ae.png)

### 3.2 Mounting the Root Filesystem

Create a `rootfs` mount point in the working directory.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716466700_e1945103_ed1b_40ff_b7ce_2d1b11d94cd8.png)

Mount the filesystem using `sudo`, as shown below. If you are using the Forlinx virtual machine, the default password is `forlinx`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716466781_d1463609_6773_474c_8583_cf99b82d786c.png)

After mounting, the volume appears on the desktop. You can also list its contents using `ls`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716466855_24784692_543a_4578_b2b1_5c6b315d611d.png)

Open `rootfs` to inspect the root filesystem and update or replace applications as needed.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716466949_8651f15f_d8d2_4b5c_8f49_30cce4195878.png)

### 3.3 Example of Adding an Application

This example demonstrates how to write an application, cross-compile it, and add the resulting executable to the filesystem image for verification.

Create a sample application named `hello.c`, as shown below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716467027_ad4c97e7_8a0e_4506_aadb_2c9adedb2401.png)

Configure the cross-compilation environment in the current terminal as described in Section 2.1.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716467116_d2109672_526f_4d6c_ae5f_4c5241d327a7.png)

Compile the application using the following command. By default, the compiler generates an executable named `a.out`.

```bash
$CC hello.c
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716467210_3b11efd7_d533_4af2_985b_dd152c9e4df3.png)

Copy `a.out` to the mounted filesystem. In this example, the executable is placed in the root directory of the target filesystem. You can select another destination as needed.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716467409_5896d6b4_4609_4aeb_93b8_9060ee5f719b.png)

### 3.4 Unmounting the Root Filesystem

Unmount the root filesystem after making the required application changes.

Run the following command:

```bash
sudo umount ./rootfs
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716467519_89495076_a67a_4cc0_8eda_2b8875d69dc5.png)

### 3.5 Repackaging the Image

After updating the applications, use the packaging tool to combine the extracted image components into a new flashable image.

Run the following command. The `-o` option specifies the output image filename.

```bash
./mymkupdate.sh -o ./undate-v2.img
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716467617_678d6b51_ca65_4312_90b1_81d74621ab7d.png)

The message `Successfully generated: ./undate-v2.img` confirms that the image was created successfully.

The new image is ready to be flashed. For flashing instructions, refer to the system flashing section of the user manual.

After flashing, restart the system. Verify that `a.out` is present in the root directory and run it to confirm that it produces the expected output.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716467744_5d0ef376_90dd_402f_9d91_29f3084b9ae2.png)

This completes the verification of the application update.

## 4. Configuring Qt Creator

### 4.1 Configuring Cross-Compilers

Qt is a cross-platform graphical application development framework that supports multiple operating systems. Configure the Qt Creator build environment before compiling applications.

> **Note:** The cross-compiler path used by Qt Creator is generated during a full source build. For convenience, Forlinx provides a `host.tar.bz` archive in `Software Documentation\2-Image and Compiler Chain\Cross-Compiling Tools\`. Check the `HostPrefix` value in `/host/bin/qt.conf` within the archive. In the Forlinx development environment, create the corresponding absolute path and extract the host archive to that location before proceeding.
1. In Qt Creator, select **Tools > Options > Kits > Compilers**, then select **Add > GCC > C**.
2. Enter `GCC` in the **Name** field.
3. Under **Compiler Path**, click **Browse** and select the appropriate cross-compiler. Select `arm-buildroot-linux-gnueabihf-gc` for C and `arm-buildroot-linux-gnueabihf-g++` for C++.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716468023_e03ccef9_a70e_43a2_b5e7_b5269cb06d8e.png)

4. Add the C++ compiler in the same way by selecting **Add > GCC > C++**, as shown below.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716468161_aae38e2b_4f61_4e28_9eac_685fd0d595b4.png)

### 4.2 Configuring Qt Versions

1. In Qt Creator, select **Tools > Options > Qt Versions**.
2. Click **Add** and select `host/bin/qmake` in the file dialog.
3. Click **Open** to add the Qt version.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716468301_dc871610_1e79_4ba2_88d6_3606781267c9.png)

4. Back in the Qt version settings, edit the **Version name** if needed.
5. Click **Apply**, then **OK**.

### 4.3 Configuring Kits

A kit defines the tools and Qt version used to build a project. Combine the cross-compilers and Qt version configured in the previous sections to create a kit for the target device.

1. In Qt Creator, select **Tools > Options > Kits**, then click **Add**.
2. Enter a name in the **Name** field.
3. Select the configured GCC cross-compiler under **Compiler**.
4. Under **Qt version**, select the Qt version configured in Section 4.2.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-linux-6.1.99-en/1787716468467_0ffe1462_0b44_4008_87bd_30c642b31f72.png)

5. Click **Apply**, then **OK**.

