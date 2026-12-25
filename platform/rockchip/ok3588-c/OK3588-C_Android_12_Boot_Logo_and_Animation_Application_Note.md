# OK3588-C Boot Logo and Animation - Application Note_V1.0

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.

Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## Application Scope

This document mainly applies to the Android 12.0 operating system on the Forlinx OK3588 platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 04/11/2023 | V1.0 | Initial Version |

## Modifying the Boot Animation

### Creating the Animation Archive

1. Prepare a video whose resolution matches the screen resolution.

2. Copy the video to the development environment and convert it into PNG images.

   (1) If `ffmpeg` is not installed in the development environment, install it first:

```plain
forlinx@ubuntu20:~/work$ sudo apt-get update
forlinx@ubuntu20:~/work$ sudo apt-get install ffmpeg
```

   (2) Create the `part0` directory to store the converted images:

```plain
forlinx@ubuntu20:~/work$ mkdir part0
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3588-c/OK3588-C_Android_12_Boot_Logo_and_Animation_Application_Note/create_part0_directory.png)

   Run the following command to perform the conversion:

```plain
forlinx@ubuntu20:~/work$ ffmpeg -i animation.mp4 -f image2 -r 1 part0%02d.png
```

   `-r` specifies the frame extraction rate: `1` means one frame per second. To extract two frames per second, set `-r` to `2`.

   Once the conversion is complete, the generated PNG images will appear in the `part0` directory:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3588-c/OK3588-C_Android_12_Boot_Logo_and_Animation_Application_Note/png_frames_in_part0.png)

3. Create a `desc.txt` file:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3588-c/OK3588-C_Android_12_Boot_Logo_and_Animation_Application_Note/desc_txt_content.png)

| Attribute | Value 1 | Value 2 | Value 3 | Value 4 |
| --- | --- | --- | --- | --- |
| Image properties | 1920 (image width) | 1080 (image height) | 15 (frames per second) | — |
| Animation properties | P (play) | 0 (infinite loop) | 0 (delay before entering this stage) | part0 (image directory) |

4. Package the files into `bootanimation.zip` (store only, without compression):

```plain
forlinx@ubuntu20:~/work$ zip -r -0 bootanimation.zip part0/ desc.txt
```

### Replacement Methods

#### Method 1: Replace Directly via ADB

(1) Install ADB in the development environment:

```plain
forlinx@ubuntu20:~/work$ sudo apt-get install adb
```

(2) Connect the board's `typeC0` interface to the PC using a USB Type-C cable, and make the device visible to the virtual machine.

Check whether the connection is successful in the development environment:

```plain
forlinx@ubuntu20:~/work$ adb devices
```

If the connection succeeds, the board's device ID is returned, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3588-c/OK3588-C_Android_12_Boot_Logo_and_Animation_Application_Note/adb_devices.png)

Push the packaged `bootanimation.zip` to the board:

```plain
forlinx@ubuntu20:~/work$ adb root
forlinx@ubuntu20:~/work$ adb remount
forlinx@ubuntu20:~/work$ adb push bootanimation.zip /system/media
```

Save the changes synchronously:

```plain
forlinx@ubuntu20:~/work$ adb shell
ok3588_c:/ $ sync
```

#### Method 2: Replace the Boot Animation in the Source Code

Replace `OK3588-android-source/device/rockchip/rk3588/ok3588_c/bootanimation.zip` with the packaged `bootanimation.zip`, then perform a full rebuild and flash the `update.img` image.

### Q&A

**1. Compilation fails after replacing the boot logo image**

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3588-c/OK3588-C_Android_12_Boot_Logo_and_Animation_Application_Note/boot_img_too_large_error.png)

The error indicates that `boot.img` is too large and exceeds the specified size. This is usually caused by an oversized logo image.

Solutions:

- Method 1: Reduce the image resolution to decrease its size.
- Method 2: Increase the value of `BOARD_BOOTIMAGE_PARTITION_SIZE` in `device/rockchip/common/build/rockchip/Partitions.mk`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3588-c/OK3588-C_Android_12_Boot_Logo_and_Animation_Application_Note/board_bootimage_partition_size.png)

## Modifying the Boot Logo

Replace `logo.bmp` and `logo_kernel.bmp` in the `OK3588-android-source/kernel-5.10` directory, then rebuild.

### Creating a BMP Image

The following example uses a 7-inch screen:

1. First create `logo.jpg`. Its size must match the 7-inch screen resolution (`1024*600`); otherwise, the image position and display effect may be poor.

2. Install the image conversion tool in the Ubuntu development environment:

```plain
forlinx@ubuntu20:~/work$ sudo apt-get install netpbm
```

3. Create a working directory:

```plain
forlinx@ubuntu20:~/work$ mkdir uboot-logo
forlinx@ubuntu20:~/work$ cd uboot-logo
```

4. Copy the image into the `uboot-logo` directory and create the conversion script:

```plain
forlinx@ubuntu20:~/work/uboot-logo$ vi mkbmp.sh
#!/bin/sh
jpegtopnm $1 | ppmquant 31 | ppmtobmp -bpp 8 > $2
```

5. Make the script executable:

```plain
forlinx@ubuntu20:~/work/uboot-logo$ chmod +x mkbmp.sh
```

6. Convert the image into a format suitable for U-Boot:

```plain
forlinx@ubuntu20:~/work/uboot-logo$ ./mkbmp.sh logo.jpg logo.bmp
```

The `logo.bmp` image is generated.
