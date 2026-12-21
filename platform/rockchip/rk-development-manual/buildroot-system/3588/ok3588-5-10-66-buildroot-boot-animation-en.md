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

Implementing a boot animation in the OK3588 Linux filesystem.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |

OK3588 Linux 5.10.66 Boot Animation

The tool used here is `psplash`, a lightweight splash-screen program commonly used in embedded Linux systems. Its main role is to display a graphical splash screen during system startup to provide user feedback, usually a brand logo or a progress bar.

Features:

1. Lightweight: `psplash` is designed to be as small as possible to suit resource-constrained embedded devices.
2. Graphical interface: it can display static images or simple animations for a better visual experience at startup.
3. Progress bar support: it can display a progress bar during startup to indicate system loading status.
4. Flexible configuration: users can customize the startup image, progress bar color, display duration, and more through configuration files.

Regarding the progress bar support mentioned above, it was not verified on OK3588; the main verification covered displaying images and a dynamic logo.

A dynamic logo is essentially a sequence of many consecutive images played rapidly, so the human eye perceives a continuous animation.

The following describes the procedure.

```text
forlinx@ubuntu20:~$ mkdir -p psplash_logo/mp4_logo/
```

## 1. Image Creation

Place the adapter files from the folder into the virtual machine for conversion.

Create a folder to hold the project:

```text
forlinx@ubuntu20:~/psplash_logo/mp4_logo$ sudo apt-get update
forlinx@ubuntu20:~/psplash_logo/mp4_logo$ sudo apt-get install ffmpeg
```

Place the video into the `mp4_logo` folder.

Download FFmpeg, which will be used later to process the MP4 video:

```text
forlinx@ubuntu20:~/psplash_logo/mp4_logo$ mkdir part0
```

Create another `part0` folder to store the images that will be generated:

```text
forlinx@ubuntu20:~/psplash_logo/mp4_logo$ ffmpeg -i logo.mp4 -f image2 -r 7 part0/%04d.png
```

Enter the following command to convert:

```text
forlinx@ubuntu20:~/psplash_logo/mp4_logo$ ls part0/
0001.png  0004.png  0007.png  0010.png  0013.png  0016.png  0019.png  0022.png  0025.png  0028.png  0031.png  0034.png  0037.png  0040.png  0043.png  0046.png  0049.png  0052.png
0002.png  0005.png  0008.png  0011.png  0014.png  0017.png  0020.png  0023.png  0026.png  0029.png  0032.png  0035.png  0038.png  0041.png  0044.png  0047.png  0050.png  0053.png
0003.png  0006.png  0009.png  0012.png  0015.png  0018.png  0021.png  0024.png  0027.png  0030.png  0033.png  0036.png  0039.png  0042.png  0045.png  0048.png  0051.png  0054.png
```

You can view the image content in the `part0` folder:

```text
forlinx@ubuntu20:~/psplash_logo/mp4_logo/part0$ file 0001.png 
0001.png: PNG image data, 640 x 360, 8-bit/color RGB, non-interlaced
```

Check the format of an image:

```text
forlinx@ubuntu20:~/psplash_logo$ mkdir logo_h
forlinx@ubuntu20:~/psplash_logo/logo_h$ mkdir h logo_1280x800 master
```

Create the `logo_h` directory:

```text
forlinx@ubuntu20:~/psplash_logo/logo_h/master$ vi fix_1280x800.sh 
/* file content */
#!/bin/bash

for img in *.png; do
        convert "$img" -resize 1280x800! "../logo_1280x800/$img"
done
```

Create the `fix_1280x800.sh` script:

```text
forlinx@ubuntu20:~/psplash_logo/logo_h/master$ chmod +x fix_1280x800.sh
```

Add executable permission to `fix_1280x800.sh`:

```text
forlinx@ubuntu20:~/psplash_logo/logo_h/logo_1280x800$ file 0001.png 
0001.png: PNG image data, 1280 x 800, 8-bit/color RGB, non-interlaced
```

Check the format of the resized image:

```text
forlinx@ubuntu20:~/psplash_logo/psplash/logo_test/fix_1024_800$ vi make-image-header.sh 
/* file content */
#!/bin/sh

# specify the image directory and name prefix
img_dir="$1"
name_prefix="$2"

# check whether the directory exists
if [ ! -d "$img_dir" ]; then
  echo "directory $img_dir does not exist"
  exit 1
fi

i=0
# iterate over all PNG files in the directory
for img in "$img_dir"/*.png; do
  # check whether any PNG file was found
  if [ ! -e "$img" ]; then
    echo "no PNG files found"
    break
  fi

  imageh=`basename "$img" .png`-img.h
#  name="${name_prefix}_${imageh}"
        name="${name_prefix}_$(printf "%01d" "$i")_IMG"
  # generate the C header file
  gdk-pixbuf-csource --macros "$img" > "$imageh.tmp"
  sed -e "s/MY_PIXBUF/${name}/g" -e "s/guint8/uint8/g" "$imageh.tmp" > "$imageh" && rm "$imageh.tmp"

  i=$(expr $i + 1)
  echo "generated $imageh"
done

#./make-image-header.sh resized_images POKY         reference command                
```

Create the `make-image-header.sh` script:

```text
forlinx@ubuntu20:~/psplash_logo/psplash/logo_test/fix_1024_800$ ./make-image-header.sh resized_images POKY
generated 0001-img.h
generated 0002-img.h
generated 0003-img.h
generated 0004-img.h
generated 0005-img.h
generated 0006-img.h
generated 0007-img.h
generated 0008-img.h
generated 0009-img.h
generated 0010-img.h
generated 0011-img.h
generated 0012-img.h
...
...
...
```

Run the script to generate the header files:

```text
AUTOMAKE = ${SHELL} /home/wonhere/zhangqi/OMAP3530/psplash/missing --run automake-1.11
AWK = gawk
#CC = arm-none-linux-gnueabi-gcc
CC = /home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin/aarch64-linux-gcc
CCDEPMODE = depmode=gcc3
CFLAGS = -g -O2
CPP = arm-none-linux-gnueabi-gcc -E
```

Configure the Makefile:

```text
#include "logo/0001-img.h"
#include "logo/0002-img.h"
#include "logo/0003-img.h"
...
...
...
#include "logo/0047-img.h"
#include "logo/0048-img.h"
#include "logo/0049-img.h"
#include "logo/0050-img.h"
#include "logo/0051-img.h"
#include "logo/0052-img.h"
#include "logo/0053-img.h"
#include "logo/0054-img.h"
```

Add the header files to the source file:

```text
#define IMG_WIDTH(x)	POKY_##x##_IMG_WIDTH
#define IMG_HEIGHT(x)	POKY_##x##_IMG_HEIGHT
#define IMG_BYTES_PER_PIXEL(x)	POKY_##x##_IMG_BYTES_PER_PIXEL
#define IMG_RLE_PIXEL_DATA(x)	POKY_##x##_IMG_RLE_PIXEL_DATA
```

Add the macro definitions:

```text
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
...
...
...
        psplash_fb_draw_image (fb, (fb->width  - IMG_WIDTH(0))/2, (fb->height - IMG_HEIGHT(0))/2,IMG_WIDTH(0),IMG_HEIGHT(0),IMG_BYTES_PER_PIXEL(0),IMG_RLE_PIXEL_DATA(50));
        usleep(50000);
        psplash_fb_draw_image (fb, (fb->width  - IMG_WIDTH(0))/2, (fb->height - IMG_HEIGHT(0))/2,IMG_WIDTH(0),IMG_HEIGHT(0),IMG_BYTES_PER_PIXEL(0),IMG_RLE_PIXEL_DATA(51));
        usleep(50000);
        psplash_fb_draw_image (fb, (fb->width  - IMG_WIDTH(0))/2, (fb->height - IMG_HEIGHT(0))/2,IMG_WIDTH(0),IMG_HEIGHT(0),IMG_BYTES_PER_PIXEL(0),IMG_RLE_PIXEL_DATA(52));
        usleep(50000);
        psplash_fb_draw_image (fb, (fb->width  - IMG_WIDTH(0))/2, (fb->height - IMG_HEIGHT(0))/2,IMG_WIDTH(0),IMG_HEIGHT(0),IMG_BYTES_PER_PIXEL(0),IMG_RLE_PIXEL_DATA(53));
        usleep(50000);
```

Add the image drawing code to `psplash.c`:

```text
root@ok3588:/etc/init.d# cat S50weston_paplash 
/* script content */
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

Create the `S50weston_paplash` startup script:
