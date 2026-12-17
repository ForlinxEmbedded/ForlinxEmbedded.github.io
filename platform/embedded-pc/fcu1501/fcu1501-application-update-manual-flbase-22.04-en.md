# FlBase 22.04_Application Update Manual_V1.0

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

This manual is copyrighted by Baoding Forlinx Embedded Technology Co., Ltd. No organization or individual may copy, distribute, or reproduce any part of this manual in any form without prior written permission from Forlinx. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.
The drivers and utilities used for the components are subject to the copyrights and license terms of their respective manufacturers. The relevant parties or their representatives should calculate and declare operating system and application license fees separately.

## 1. Setting Up the Ubuntu Development Environment

### 1.1 Version Information

| Component | Version |
| --- | --- |
| Host operating system | Ubuntu 22.04 (64-bit) |

### 1.2 Setting Up the Virtual Machine

This section uses VMware Workstation 15 Pro (version 15.1.0) to demonstrate how to install and configure the virtual machine environment.

#### 1.2.1 Downloading and Purchasing VMware Software

Visit the [VMware website](https://www.vmware.com/cn.html) to download Workstation Pro. For the version described in this manual, purchase a license to obtain a product key or use the available trial version.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1720169299281_de348f8a_1c6b_48b0_8f4c_925f8e300cd0.png)

#### 1.2.2 Installing VMware Software

1. Double-click the installer to open the installation wizard.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1720169299518_51ef1955_87b5_4d9c_ab23_6722043e1d57.png)

2. Click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1720169299827_654af716_3d46_4609_97ff_054e119673bb.png)

3. Select **I accept the terms in the license agreement** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1720169300116_b1714f26_bb47_4caf_9cc4_1eee167c5d18.png)

4. Select the desired installation location, then click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1720169300391_9f8d9ab4_de5b_47d0_ad38_1174177cefb9.png)

5. Select the checkbox and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1720169300593_5bb0cd62_818b_4c31_90a9_c9dfffd00ea9.png)

6. Select **Add shortcuts** and click **Next**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1720169300791_4ae43a4d_510b_4f3e_b97a_b2bc70ee5a04.png)

7. Click **Install**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1720169301003_be55046d_f49a_43ec_ba8a_b5374c82dfb6.png)

8. Wait for the installation to complete.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1720169301226_f10b8e88_6191_4ecf_ba68_8d4b33278162.png)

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

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715202804_5b58bce4_e959_45e9_8926_9ed6c7ae4f75.png)

3. The extracted `3568 standard environment` folder contains the `.vmx` configuration file used to open the virtual machine.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715202912_bee62e55_61a1_4e08_86bc_574d2141abcc.png)

4. In VMware Workstation, open the extracted `3568.vmx` file.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715203007_59a2a95d_56f9_44c5_bb83_7136a17a9bb3.png)

5. After loading the virtual machine, click **Turn on this virtual machine** to start Ubuntu.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715203090_c2b85e05_9e9e_4ee5_8f99_8975e35bb11c.png)

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715203197_9b1c6ece_2edb_4578_a9d6_6c89505bc19a.png)

6. Log in using the default credentials listed above, then click **Sign in**.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715203286_ceeb7c6c_caa1_46f7_8d86_1fc78071d792.png)

7. After you sign in, the Ubuntu desktop appears as shown below.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715203436_29eb2858_7f0a_4bc1_9305_29630e263692.png)

## 2. Compiling Applications for FCU1501

FCU1501 uses an Ubuntu-based filesystem and supports native application compilation on the device. However, because its processing resources are limited, you can use `chroot` on a PC to compile more complex applications.

This section demonstrates how to compile a Hello World test application in the Ubuntu virtual machine using the FCU1501 filesystem and the processing resources of the host PC.

### 2.1 Development Environments

Both the host virtual machine and the FCU1501 Forlinx Base system use Ubuntu-based environments. To distinguish them, this manual uses **Ubuntu** to refer to the host development environment (the virtual machine) and **Forlinx Base** to refer to the FCU1501 filesystem (`rootfs.img`).

Shell prompts and corresponding environments:

| Shell prompt | Environment |
| --- | --- |
| `forlinx@ubuntu:` | Standard user in the Ubuntu virtual machine |
| `root@ubuntu:` | Root user inside the Forlinx Base filesystem after running `chroot` in the virtual machine |
| `root@FCU1501:` | Root user on the FCU1501 target device |

### 2.2 Compiling and Testing an Application

**Step 1. Set up the application development environment**

Install QEMU user-mode emulation tools in the Ubuntu environment:

```text
forlinx@ubuntu:~$ sudo apt install qemu-user-static -y
```

**Step 2. Mount the Forlinx Base system image**

Copy the Forlinx Base system image (`rootfs.img`) to the virtual machine and run the following commands in Ubuntu.

> **Note:** Before modifying the image, you can record your changes or create a backup of the Forlinx Base system image.

```text
forlinx@ubuntu:~/work/fcu1501-demo$ mkdir rootfs
forlinx@ubuntu:~/work/fcu1501-demo$ sudo mount rootfs.img rootfs
forlinx@ubuntu:~/work/fcu1501-demo$ cd rootfs/
```

**Step 3. Change the root directory**

Use `chroot` to enter the mounted Forlinx Base filesystem:

```text
forlinx@ubuntu:~/work/fcu1501-demo $ sudo chroot ./rootfs
root@ubuntu:/# ls
bin   dev  home  lost+found  mnt  proc  run   srv  tmp  var
boot  etc  lib   media       opt  root  sbin  sys  usr  web
```

**Step 4. Create and compile the application**

Create `hello_world.c`, compile it, and run the executable:

```text
root@ubuntu:/# vi hello_world.c
root@ubuntu:/# cat hello_world.c
#include <stdio.h>
int main(){
    printf("hello world!\n");
    return 0;
}
root@ubuntu:/# gcc hello_world.c -o hello_world
root@ubuntu:/# ./hello_world
hello world!
```

> **Note:**
> - Press **Ctrl+D** to exit `chroot`.
> - This procedure uses the host PC’s processing resources to improve compilation efficiency. After compilation, use the `file` command to verify that `hello_world` targets the ARM hard-float (`armhf`) architecture required by the FCU1501 Forlinx Base system.

**Step 5. Test the executable on the target device**

Transfer the compiled `hello_world` executable to FCU1501 using a USB flash drive or another transfer method. Run the following commands on the target device to verify that the application works correctly:

```text
root@FCU1501:~# cp /run/media/sda1/hello_world /
root@FCU1501:/# ./hello_world
hello world!
```

For details, refer to *Guide to Application Examples under Linux*.

## 3. Updating the Filesystem

**Software package path:** `Software file\2-linux\image\eMMC\`

Obtain the image for your device model or use an `update.img` file generated by a full build of the source code. The update procedure consists of five steps:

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

Use the supplied tools to extract the individual image components. You can then mount the root filesystem locally and modify its applications. The software package also includes pre-extracted image components:

`Software Data \ 2-linux \ Image \ EMMC \ Unpack Image-Image`

**Unpacking tool path:**

`Software Data \2-linux\tools\Image_pack_tools.rar`

1. Extract `Image_pack_tools.rar` as shown below.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715203636_4b06fea2_4ce2_4307_a145_54fc01de8b76.png)

2. Copy the extracted files to the working directory in the virtual machine.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715203731_c1091448_535f_4659_886c_6b204dddcafd.png)

3. Copy `update.img` to this directory or another location.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715203815_01602ca2_40d8_4ad4_8d6d_c62382c25920.png)

4. Run the following command:

   ```bash
   ./myunpack.sh ./update.img
   ```

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715203897_8f148613_6d36_42a2_8046_2d170ac0e23b.png)

   The message `Unpack completed successfully. Files are in: Image` confirms that unpacking succeeded.

   > **Note:** Pass the path to the image file as the argument to `./myunpack.sh`.

   The unpacking process creates an `Image` directory containing the extracted image components.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715204040_1b9f8d08_d0b6_45e4_971d_95aba64258f8.png)

### 3.2 Mounting the Root Filesystem

Create a `rootfs` mount point in the working directory.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715204118_5546eca6_79b8_464a_9840_f761a854c51d.png)

Mount the root filesystem using `sudo`. If you are using the virtual machine provided by Forlinx, enter `forlinx` when prompted for the password.

```text
forlinx@ubuntu:~/work/fcu1501-demo/Image_pack_tools$ sudo mount ./Image/rootfs.img ./rootfs/
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715204283_01a10c6a_f5bf_4778_90d0_7238bddecbbb.png)

After mounting, the volume appears on the desktop. You can also inspect its contents using `ls`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715204382_a4237ce8_496e_4a88_98b4_3421a097c323.png)

Open `rootfs` to inspect the root filesystem and update or replace applications as needed.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715204465_0f9a4d7d_d630_41ea_8893_b6dfe759eb20.png)

### 3.3 Adding an Application

After compiling and testing the application on the target device as described in Section 2, copy it to the desired location in the mounted root filesystem.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715204582_3b386875_8ddd_4511_97c1_7907557071b6.png)

### 3.4 Unmounting the Root Filesystem

Unmount the root filesystem after making the required application changes.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715204682_f2c9f1d9_8e00_4717_aabe_2813ce6557cb.png)

### 3.5 Repackaging the Image

After updating the applications, use the packaging tool to combine the extracted image components into a new flashable image.

Run the following command. The `-o` option specifies the output image filename.

```bash
./mymkupdate.sh -o ./undate-v2.img
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715204821_7e886bc8_6045_4bf3_9dc0_c202198d6fa9.png)

The message `Successfully generated: ./undate-v2.img` confirms that the image was generated successfully.

The new image is ready to flash. For flashing instructions, refer to the system flashing section of the user manual.

After flashing, restart the system and verify that the application runs correctly. In the example below, the `a.out` executable appears in the root directory and produces the expected output.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715204907_7c093763_549b_4403_9396_7f11f1065744.png)

This completes verification of the filesystem update.

## 4. Updating Partitions

By default, the FCU1501 factory configuration allocates 4 GB to the `userdata` partition and all remaining space to the root filesystem. Keep all other partitions (such as `uboot`) at their default settings. Forlinx recommends adjusting only the sizes of the `userdata` and root filesystem partitions as needed.

**Software package path:** `Software Data \ 3-Tools \ System Update Tool \ Parameter Tool _ v1.2`

This section demonstrates how to resize the `userdata` partition from its default size of 4 GB to 1 GB.

### 4.1 Modifying the Partition Table

Obtain the partition table file (`parameter.txt`) by following the procedure in Section 3.1, Unpacking the Image.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715205024_f3e081cc_76e3_43ff_9d09_47ab024123d5.png)

Partition sizes must be calculated correctly. Values in the partition table are expressed in sectors, not bytes. Each sector is 512 bytes. Forlinx recommends using `ParameterTool_v1.2` to modify partition sizes, as shown below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715205118_cced293f_ee97_420c_b673_4631f8d4f454.png)

In the screenshot above, select the partition to modify in Step 2 and specify the desired size in Step 3. For example, to resize the `userdata` partition to 1 GB, enter `1024` in the size field.

### 4.2 Replacing the Partition Table

Replace the original `parameter.txt` file in the `Image` directory with the modified file. Then repackage the image as described in Section 3.5, Repackaging the Image.

### 4.3 Verifying the Partition Update

Flash the generated image to FCU1501. Run the following commands on the target device to check the filesystem size, expand the `userdata` filesystem, and verify the result:

```text
root@FCU1501:~# df -h    # Check disk space
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       2.0G  1.6G  204M  89% /
tmpfs           238M   20K  238M   1% /dev/shm
tmpfs            96M  7.2M   88M   8% /run
tmpfs           5.0M     0  5.0M   0% /run/lock
tmpfs           238M     0  238M   0% /tmp
tmpfs           238M  224K  238M   1% /var/log
/dev/mmcblk0p5  4.4M  4.3M     0 100% /oem
/dev/mmcblk0p6  4.1M  344K  3.5M   9% /userdata    # Disk space is only 4.1M
tmpfs            48M     0   48M   0% /run/user/0
root@FCU1501:~# resize2fs /dev/mmcblk0p6    # Expand the filesystem automatically
resize2fs 1.46.5 (30-Dec-2021)
Filesystem at /dev/mmcblk0p6 is mounted on /userdata; on-line resizing required
old_desc_blocks = 1, new_desc_blocks = 1
The filesystem on /dev/mmcblk0p6 is now 262144 (4k) blocks long.

root@FCU1501:~# df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       2.0G  1.6G  204M  89% /
tmpfs           238M   20K  238M   1% /dev/shm
tmpfs            96M  7.2M   88M   8% /run
tmpfs           5.0M     0  5.0M   0% /run/lock
tmpfs           238M     0  238M   0% /tmp
tmpfs           238M  224K  238M   1% /var/log
/dev/mmcblk0p5  4.4M  4.3M     0 100% /oem
/dev/mmcblk0p6 1022M  344K 1022M   1% /userdata    # Configured size: 1024 MB
tmpfs            48M     0   48M   0% /run/user/0
```

The following screenshots show the disk space before and after the partition adjustment.

**Before the partition adjustment:**

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715205283_348b9f41_c68c_4bc3_bd0b_35a97f0f1323.png)

**After the partition adjustment:**

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501-application-update-manual-flbase-22.04-en/1787715205377_5cce30f7_5672_492a_96d4_4c1814d456b4.png)

The `userdata` partition has now been resized from 4 GB to 1 GB. Because the root filesystem partition automatically occupies all remaining space, reducing the size of `userdata` increases the space available to the root filesystem. Follow the same procedure to adjust the `userdata` partition size as needed.
