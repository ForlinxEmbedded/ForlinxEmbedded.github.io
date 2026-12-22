# OK3568 4.19.206 U-Boot Disabling the Watchdog

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/02/2025 | V1.0 | Initial release |

# Background of the Requirement
+ When customers design their own baseboard, unadapted interface functions can lengthen boot time, preventing the U-Boot watchdog from being fed and causing a system reboot. This creates the need to disable the U-Boot watchdog.

# 2. Modification Method
Here OK3568-Linux4.19.206 is used as an example to disable the U-Boot watchdog.

First locate ok3568.c under OK3568-linux-source/u-boot/board/rockchip/ok3568 and edit it.

```plain
forlinx@ubuntu18:~/3568.4.19/OK3568-linux-source/u-boot/board/rockchip/ok3568$ ls
Kconfig  Makefile  built-in.o  eep.o  eep.su  menu.c  menu.o  menu.su  nxp_a1007  ok3568.c  ok3568.o  ok3568.su
```

Find the rk_board_late_init(void) function and comment out the highlighted line 32: wdt_start(dev,15000,0)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/uboot/ok3568-4-19-206-uboot-disabling-the-watchdog-en/1723603743274_1123aa21_d417_4291_982d_8c949c795a3d.png)

Rebuild U-Boot separately.

```plain
forlinx@ubuntu18:~/3568.4.19/OK3568-linux-source/u-boot/board/rockchip/ok3568$ cd -
/home/forlinx/3568.4.19/OK3568-linux-source
forlinx@ubuntu18:~/3568.4.19/OK3568-linux-source$ ./build.sh u-boot
...
...
...
pack loader okay! Input: /home/forlinx/3568.4.19/OK3568-linux-source/rkbin/RKBOOT/RK3568MINIALL.ini
/home/forlinx/3568.4.19/OK3568-linux-source/u-boot

Image(no-signed, version=0):  uboot.img (FIT with uboot, trust...) is ready
Image(no-signed):  rk356x_spl_loader_v1.15.112.bin (with spl, ddr, usbplug) is ready
pack uboot.img okay! Input: /home/forlinx/3568.4.19/OK3568-linux-source/rkbin/RKTRUST/RK3568TRUST.ini

Platform RK3568 is build OK, with new .config(make OK3568-C_defconfig -j24)
Wed Aug 14 10:38:16 CST 2024
Running build_uboot succeeded.
```

The generated U-Boot is located under the source path u-boot/

```plain
forlinx@ubuntu18:~/3568.4.19/OK3568-linux-source/u-boot$ ls -l uboot.img
-rw-r--r-- 1 forlinx forlinx 4194304 Aug 14 10:38 uboot.img
```

Just flash uboot.img individually using the Rockchip development tool.
