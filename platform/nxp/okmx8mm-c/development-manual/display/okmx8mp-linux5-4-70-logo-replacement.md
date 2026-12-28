# OKMX8MP Linux 5.4.70 Logo Replacement

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP / OKMX8MX platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to replace the boot logo on the OKMX8MP Linux 5.4.70 system.

## 1.1 Creating a BMP Image

**Note: Most logo images are in JPG format, whereas the logo on the i.MX8MP uses BMP format. Simply renaming the file extension will cause display issues after replacement, so this section provides a method to convert the logo image to BMP in the development environment.**

> **Note: Both the horizontal and vertical resolution of the logo image must be divisible by 4; otherwise the generated BMP image will have incorrect colors and bit depth.**

1. Install the image conversion tool in the development environment:

```plain
forlinx@ubuntu:~$ sudo apt-get install netpbm
```

2. Create a working directory and enter it:

```plain
forlinx@ubuntu:~$ mkdir uboot-logo
forlinx@ubuntu:~$ cd uboot-logo
forlinx@ubuntu:~/uboot-logo$ vi mkbmp.sh
```

3. Place the JPG image in that directory.
4. Write an image conversion script:

```plain
forlinx@ubuntu:~/uboot-logo$ vi mkbmp.sh
```

Content:

```plain
#!/bin/sh
jpegtopnm $1 | ppmquant 31 | ppmtobmp -bpp 8 > $2
```

Save and exit.

5. Use the script to convert it into a suitable U-Boot image:

```plain
forlinx@ubuntu:~/uboot-logo$ chmod 777 mkbmp.sh
forlinx@ubuntu:~/uboot-logo$ ./mkbmp.sh logo.jpg logo.bmp
jpegtopnm: WRITING PPM FILE
ppmquant: making histogram...
ppmquant: 256 colors found
ppmquant: choosing 31 colors...
ppmquant: mapping image to new colors...
ppmtobmp: analyzing colors...
ppmtobmp: 31 colors found
ppmtobmp: Writing 8 bits per pixel with a color pallette
forlinx@ubuntu:~/uboot-logo$ ls
logo.bmp  logo.jpg  mkbmp.sh
```

`logo.bmp` is the final logo image ready for replacement and can be renamed as needed.

## 1.2 Replacing the Logo

+ **Method 1:** After flashing and booting the board, replace the image in `/run/media/mmcblk2p1`: for a 1024x600 MIPI panel replace `logo-1024x600.bmp`; for a 1280x800 LVDS panel replace `logo-1280x800.bmp`.

+ **Method 2:** To flash the logo together with the image, replace the logo image in the development source folder `OK8MP-linux-sdk/images`, following the same rules as Method 1. After replacement, run a full build in the development environment to generate new `OK8MP-linux-fs.sdcard.a*`, merge them, and flash the resulting `rootfs.sdcard`.

**Issue:** After replacing the logo with a single-step update, the Forlinx logo flashes briefly at startup before entering the desktop.

**Solution:** Replace `/usr/share/weston/logo-1280x800.png` in the root filesystem with your own logo, keeping the same filename.

> **Note:**
>
> + **Method 2 uses BMP format for the boot logo, whereas the root filesystem logo uses PNG format.**
> + **The two logos replaced above correspond to the MIPI panel and the LVDS panel respectively. HDMI does not display a logo during startup, so there is no logo image to replace for HDMI.**
