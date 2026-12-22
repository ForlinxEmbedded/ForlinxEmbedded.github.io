# OK1126B 6.1.141 Buildroot Controlling GPIO in U-Boot 

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/04/2026 | V1.0 | Initial release |

## Overview

This article mainly introduces the screen adaptation method for OK1126B, which is applicable to OK1126B Linux 6.1.141 R1. Other platforms can refer to it, but there will be differences between different platforms, and customers need to modify it themselves to suit their own use.

## 1. Controlling GPIO in the U-Boot Stage
Identify the GPIO pin to control based on the hardware; here GPIO0_C7 on the 1126B development board is used as an example.

Calculate the GPIO number as follows:

> Taking GPIO0_C7 as an example:
>
> A-D correspond to 1-4: A=1, B=2, C=3, D=4.
>
> GPIOn_xy =n × 32 + (x - 1) × 8 + y
>
> GPIO0_C7=0 × 32 + (3 - 1) × 8 + 7 =23
>

Its control sequence is related to the U-Boot loading sequence.

The degree of U-Boot source openness varies across our platforms; for 1126B, the modified source path is:

u-boot/board/rockchip/ok1126b/ok1126b.c

Add the following content to drive the GPIO output high:

```diff
diff --git a/u-boot/board/rockchip/ok1126b/ok1126b.c b/u-boot/board/rockchip/ok1126b/ok1126b.c
index 8aae6fe96..76a020d06 100644
--- a/u-boot/board/rockchip/ok1126b/ok1126b.c
+++ b/u-boot/board/rockchip/ok1126b/ok1126b.c
@@ -7,6 +7,15 @@
 #include <common.h>
 #include <dwc3-uboot.h>
 #include <usb.h>
+#include <asm/gpio.h>
+
+int rk_board_init(void)
+{
+       gpio_request(23,"enable");
+       gpio_direction_output(23,1);
+       gpio_free(23);
+       return 0;
+}
 
 DECLARE_GLOBAL_DATA_PTR;
```

Save the configuration, then run ./build.sh uboot to rebuild uboot.img and update the image.
