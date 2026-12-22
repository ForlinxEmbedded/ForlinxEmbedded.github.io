# OK3588 5.10.66 Buildroot Boot Animation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |

## Overview

Implementing a boot animation in the Linux file system of OK3588

OK3588_linux5.10.66_Startup Animation

The tool used here is psplash, a lightweight splash screen program typically used in embedded Linux systems. Its main function is to display a graphical splash screen during system startup to provide user feedback, usually in the form of a brand logo or progress bar.

Trait

1. Lightweight: psplash is designed to be as small as possible to fit on embedded devices with limited resources.
2. Graphical interface: It can display static images or simple animations, providing users with a better visual experience at startup.
3. Progress bar support: A progress bar can be displayed during the startup process to indicate the status of system loading.
4. Flexible configuration: Users can customize the startup image, progress bar color, display time, etc., through the configuration file.

As for the progress bar support mentioned, it has not been verified on the 3588. The main verifications were for displaying images and displaying animated logos.

An animated logo is essentially a rapid succession of many consecutive images, so that what the human eye sees is a continuous series of animations.

The operating instructions are provided below.

# I. Image Creation
Place the adapter from the folder in the virtual machine to perform the conversion operation.

Create a folder to store the project to be done:

```plain
forlinx@ubuntu20:~$ mkdir -p psplash_logo/mp4_logo/
```

Place the video in the mp4_logo folder yourself below.

Start downloading ffmpeg, which will be used later to process MP4 videos:

```plain
forlinx@ubuntu20:~/psplash_logo/mp4_logo$ sudo apt-get update
forlinx@ubuntu20:~/psplash_logo/mp4_logo$ sudo apt-get install ffmpeg
```

Create another folder named "part0" to store the images that will be generated in a moment:

```plain
forlinx@ubuntu20:~/psplash_logo/mp4_logo$ mkdir part0
```

Enter the following command to perform the conversion:

```plain
forlinx@ubuntu20:~/psplash_logo/mp4_logo$ ffmpeg -i logo.mp4 -f image2 -r 7 part0/%04d.png
```

Below is a look at the image content in the poart0 folder:

```plain
forlinx@ubuntu20:~/psplash_logo/mp4_logo$ ls part0/
0001.png  0004.png  0007.png  0010.png  0013.png  0016.png  0019.png  0022.png  0025.png  0028.png  0031.png  0034.png  0037.png  0040.png  0043.png  0046.png  0049.png  0052.png
0002.png  0005.png  0008.png  0011.png  0014.png  0017.png  0020.png  0023.png  0026.png  0029.png  0032.png  0035.png  0038.png  0041.png  0044.png  0047.png  0050.png  0053.png
0003.png  0006.png  0009.png  0012.png  0015.png  0018.png  0021.png  0024.png  0027.png  0030.png  0033.png  0036.png  0039.png  0042.png  0045.png  0048.png  0051.png  0054.png
```

# 2. Convert the image to a .h file
Before converting the .h file, you also need to check whether the image is at screen resolution. When using psplash, the image resolution should match the screen resolution.

See order

```plain
forlinx@ubuntu20:~/psplash_logo/mp4_logo/part0$ file 0001.png 
0001.png: PNG image data, 640 x 360, 8-bit/color RGB, non-interlaced
```

You can see that the current resolution is 640x360. Let's change it now.

Create a logo_h folder, and create three folders inside it: h, logo_1024x800, and master.

```plain
forlinx@ubuntu20:~/psplash_logo$ mkdir logo_h
forlinx@ubuntu20:~/psplash_logo/logo_h$ mkdir h logo_1280x800 master
```

After that, copy the newly generated PNG file to the master folder for later use. You can copy it yourself, so I won't demonstrate it here.

Start resolution conversion after copying is complete:

Create the fix_1280x800.sh script in the master folder:

```plain
forlinx@ubuntu20:~/psplash_logo/logo_h/master$ vi fix_1280x800.sh 
File contents
#!/bin/bash

for img in *.png; do
        convert "$img" -resize 1280x800! "../logo_1280x800/$img"
done
```

Grant execute permission:

```plain
forlinx@ubuntu20:~/psplash_logo/logo_h/master$ chmod +x fix_1280x800.sh
```

After execution, the modified file will be created in logo_1280x800.

```plain
forlinx@ubuntu20:~/psplash_logo/logo_h/logo_1280x800$ file 0001.png 
0001.png: PNG image data, 1280 x 800, 8-bit/color RGB, non-interlaced
```

Create make-image-header.sh in the h folder and grant execute permission:

```plain
forlinx@ubuntu20:~/psplash_logo/psplash/logo_test/fix_1024_800$ vi make-image-header.sh 
File contents
#!/bin/sh

# Specify the image directory and name prefix
img_dir="$1"
name_prefix="$2"

# Check if the directory exists
if [ ! -d "$img_dir" ]; then
echo "Directory $img_dir does not exist"
  exit 1
fi

i=0
# Iterate through all PNG files in the directory
for img in "$img_dir"/*.png; do
# Check if the PNG file was found
  if [ ! -e "$img" ]; then
echo "No PNG file found"
    break
  fi

  imageh=`basename "$img" .png`-img.h
#  name="${name_prefix}_${imageh}"
        name="${name_prefix}_$(printf "%01d" "$i")_IMG"
# Generate C header file
  gdk-pixbuf-csource --macros "$img" > "$imageh.tmp"
  sed -e "s/MY_PIXBUF/${name}/g" -e "s/guint8/uint8/g" "$imageh.tmp" > "$imageh" && rm "$imageh.tmp"

  i=$(expr $i + 1)
echo "$imageh generated"
done

#./make-image-header.sh resized_images POKY         Reference command
```

Execution Script

```plain
forlinx@ubuntu20:~/psplash_logo/psplash/logo_test/fix_1024_800$ ./make-image-header.sh resized_images POKY
Generated 0001-img.h
0002-img.h generated
Generated 0003-img.h
Generated 0004-img.h
Generated 0005-img.h
Generated 0006-img.h
Generated 0007-img.h
Generated 0008-img.h
Generated 0009-img.h
Generated 0010-img.h
Generated 0011-img.h
Generated 0012-img.h
...
...
...
```

# III. Source Code Modifications
Before making modifications, you need to copy the psplash source code to the psplash_logo/ folder. Please copy it yourself.

Afterwards, first modify the cross-compiler section of the Makefile.

```plain
AUTOMAKE = ${SHELL} /home/wonhere/zhangqi/OMAP3530/psplash/missing --run automake-1.11
AWK = gawk
#CC = arm-none-linux-gnueabi-gcc
CC = /home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/aarch64-linux-gcc
CCDEPMODE = depmode=gcc3
CFLAGS = -g -O2
CPP = arm-none-linux-gnueabi-gcc -E
```

Here, the CC variable is changed to the cross-compiler used by your own platform.

Create a logo folder, copy all the *-img.h files just generated into it, and add references to them in the psplash.c file.

```plain
#include "logo/0001-img.h"
#include "logo/0002-img.h"
#include "logo/0003-img.h"
。。。
。。。
。。。
#include "logo/0047-img.h"
#include "logo/0048-img.h"
#include "logo/0049-img.h"
#include "logo/0050-img.h"
#include "logo/0051-img.h"
#include "logo/0052-img.h"
#include "logo/0053-img.h"
#include "logo/0054-img.h"
```

Add the macro definition below to facilitate writing parameters later:

```plain
#define IMG_WIDTH(x)	POKY_##x##_IMG_WIDTH
#define IMG_HEIGHT(x)	POKY_##x##_IMG_HEIGHT
#define IMG_BYTES_PER_PIXEL(x)	POKY_##x##_IMG_BYTES_PER_PIXEL
#define IMG_RLE_PIXEL_DATA(x)	POKY_##x##_IMG_RLE_PIXEL_DATA
```

Add the following to the main function:

```plain
 /* Draw the Myir logo  */
/*   psplash_fb_draw_image (fb, 
                         (fb->width  - POKY_IMG_WIDTH)/2, 
                         ((fb->height * 5) / 6 - POKY_IMG_HEIGHT)/2,
                         POKY_IMG_WIDTH,
                         POKY_IMG_HEIGHT,
                         POKY_IMG_BYTES_PER_PIXEL,
                         POKY_IMG_RLE_PIXEL_DATA);

*/ 
      psplash_fb_draw_image (fb, (fb->width  - IMG_WIDTH(0))/2, (fb->height - IMG_HEIGHT(0))/2,IMG_WIDTH(0),IMG_HEIGHT(0),IMG_BYTES_PER_PIXEL(0),IMG_RLE_PIXEL_DATA(0));
    usleep(50000);
。。。
。。。
。。。
        psplash_fb_draw_image (fb, (fb->width  - IMG_WIDTH(0))/2, (fb->height - IMG_HEIGHT(0))/2,IMG_WIDTH(0),IMG_HEIGHT(0),IMG_BYTES_PER_PIXEL(0),IMG_RLE_PIXEL_DATA(50));
        usleep(50000);
        psplash_fb_draw_image (fb, (fb->width  - IMG_WIDTH(0))/2, (fb->height - IMG_HEIGHT(0))/2,IMG_WIDTH(0),IMG_HEIGHT(0),IMG_BYTES_PER_PIXEL(0),IMG_RLE_PIXEL_DATA(51));
        usleep(50000);
        psplash_fb_draw_image (fb, (fb->width  - IMG_WIDTH(0))/2, (fb->height - IMG_HEIGHT(0))/2,IMG_WIDTH(0),IMG_HEIGHT(0),IMG_BYTES_PER_PIXEL(0),IMG_RLE_PIXEL_DATA(52));
        usleep(50000);
        psplash_fb_draw_image (fb, (fb->width  - IMG_WIDTH(0))/2, (fb->height - IMG_HEIGHT(0))/2,IMG_WIDTH(0),IMG_HEIGHT(0),IMG_BYTES_PER_PIXEL(0),IMG_RLE_PIXEL_DATA(53));
        usleep(50000);
```

This contains IMG_WIDTH width, IMG_WIDTH height, IMG_BYTES_PER_PIXEL pixel format, and IMG_RLE_PIXEL_DATA image data.

The width, height, and pixel format are all the same here, so the same parameters are used. Only the parameters for the IMG_RLE_PIXEL_DATA image data have been modified.

Finally, simply run make. After execution, the psplash and psplash-write files will be generated. These two files need to be copied to the /usr/bin/ folder on the board.

# IV. Linux System Configuration
In the Linux system configuration, the S50weston_paplash script needs to be created in the /etc/init.d/ file.

```plain
root@ok3588:/etc/init.d# cat S50weston_paplash 
/*Script Content*/
#!/bin/sh
### BEGIN INIT INFO
# Provides:             psplash
# Required-Start:
# Required-Stop:
# Default-Start:        S
# Default-Stop:
### END INIT INFO

/etc/init.d/S49weston stop

case "$1" in
    start)
        echo "Starting psplash..."
        export TMPDIR=/mnt/.psplash
        mkdir -p $TMPDIR
        mount tmpfs -t tmpfs $TMPDIR -o,size=2M
        rotation=0
        if [ -e /etc/rotation ]; then
            read rotation < /etc/rotation
        fi
        /usr/bin/psplash --angle $rotation &
        ;;
    stop)
        echo "Stopping psplash..."
        killall psplash
        umount $TMPDIR
        rmdir $TMPDIR
        ;;
    *)
        echo "Usage: \$0 {start|stop}"
        exit 1
        ;;
esac

sleep 5

pkill psplash

/etc/init.d/S49weston start
/etc/init.d/S51matrix-browser start
exit 0
```

You can configure the executable permissions yourself. It should also be noted that "sleep 5" here should be configured according to your actual playback time. It is recommended to place a black background image at the end of the playback to prevent the bottom-layer animated logo image from being seen when the device shuts down.


# 5. Verification Results
Simply restart after configuration is complete.


# VI. Source Code
Source Code: [psplash.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2024/zip/45533488/1730854172115-a0f32d5e-a102-4d70-aac9-197327eff6a5.zip)

Test Video: [logo.mp4](https://forlinx-book.yuque.com/attachments/yuque/0/2024/mp4/45533488/1730854229502-c1771d94-7c50-49c4-b364-404f3f12d760.mp4)
