# OK62xx-C Display Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK62xx platforms running Linux 6.1.33. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## 1. Replacing the Boot Penguin with a Custom Logo

### 1.1 Initializing the LVDS Panel Earlier

The LVDS panel driver `panel-lvds` is built as a module by default. Module drivers are loaded late during boot, so the LVDS panel is initialized late and the desktop appears on the LVDS screen only after about 20 seconds. To initialize the LVDS panel earlier, build the LVDS driver into the kernel.

Modification method:

Build `panel-lvds.c` directly into the kernel in the `OK62xx-C_defconfig` file.

Location: `OK62xx-linux-sdk/OK62xx-linux-kernel/arch/arm64/configs/OK62xx-C_defconfig`

Change to: `CONFIG_DRM_PANEL_LVDS=y`

Then perform a full build and flash the image. After flashing and booting, the boot penguin appears on the LVDS panel about 10 seconds after startup. The following describes how to replace the boot penguin with your own logo.

### 1.2 Replacing the Boot Penguin Logo

First, locate the boot penguin image as follows:

OK62xx-linux-sdk/OK62xx-linux-kernel/drivers/video/logo

On 62xx, the boot penguin image is named `logo_linux_clut224.ppm`. The following describes how to replace it with your own logo.

Note: the logo resolution must not exceed the LVDS panel resolution, and a black background is recommended. A 1280x800 display is used here as an example.

In this example, a 1280x800 image was created with Windows Paint. PNG format is recommended; if the image is in another format, convert it to PNG before performing the following steps (`mylogo.png`).

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-display-usage/1718323698655_5aa65322_eb2e_462c_aac5_1c3d147227b9.png)

Place the image anywhere in the virtual machine and convert it to the required format using the following command:

```text
forlinx@ubuntu:~$ pngtopnm mylogo.png > my_linux_logo.pnm
forlinx@ubuntu:~$ pnmquant 224 my_linux_logo.pnm > my_linux_logo_224.pnm 
forlinx@ubuntu:~$ pnmtoplainpnm my_linux_logo_224.pnm > my_linux_logo_224.ppm
```

After converting the image to PPM format, copy the resulting PPM file to the directory containing the boot penguin image.

Then convert the PPM image into a `.c` file using the `pnmtologo` tool in that directory (if a permission error occurs, prepend `sudo` to the command).

```text
./pnmtologo -t clut224 -n logo_linux_clut224 -o logo_linux_clut224.c my_linux_logo_224.ppm
```

### 1.3 Centering the Logo

1. Modify the `fb_show_logo_line` function in `drivers/video/fbdev/core/fbmem.c` in the source tree.

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-display-usage/1718323698931_e3d20201_66c8_4367_affb_aedd1ab50aa3.png)

```text
//image.dx=0;
//image.dy=y;
image.width=logo->width;
image.height=logo->height;
image.dx = (info->var.xres / 2) - (image.width / 2);
image.dy = (info->var.yres / 2) - (image.height / 2);
```

Explanation:

The `image.dx` and `image.dy` variables set the upper-left position of the image on the screen. `info->var.xres` and `info->var.yres` represent the horizontal and vertical screen resolutions, respectively.

`image.width` and `image.height` represent the width and height of the logo image. `image.dx` is calculated by subtracting half the image width from half the screen width to center the image horizontally, and `image.dy` is calculated by subtracting half the image height from half the screen height to center it vertically. In short, this code centers the logo both horizontally and vertically on the screen.

2. Modify the `fbcon_prepare_logo()` function in `drivers/video/fbdev/core/fbcon.c` in the source tree.

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-display-usage/1718323699152_7d01cea4_35dc_4967_b9d0_01bee20e8c5e.png)

Add the following line after `logo_height = fb_prepare_logo(info, ops->rotate);`:

```text
logo_height += (info->var.yres / 2) - (logo_height / 2);
```

Now you can build and flash the image. During debugging, you may build only the kernel and replace the `Image` file, or perform a full build before flashing.

**!!!** If the logo is not centered or does not appear, check whether the LCD panel has been disabled; otherwise the LCD panel resolution takes precedence.

**Common Issues and Solutions**

Error: `Image has more than 224 colors`

Use ppmquant(1) to reduce the number of colors

Solution: `ppmquant 224 logo_linux_clut224.ppm > logo_linux_clut224_224.ppm`

Error: `logo_linux_clut224.ppm: Binary PNM is not supported`

Use pnmnoraw(1) to convert it to ASCII PNM

Solution: `pnmnoraw logo_linux_clut224_224.ppm > logo_linux_clut224_ascii.ppm`

## 2. Replacing the Forlinx Logo

After boot, the Forlinx logo is displayed briefly before entering the desktop. To replace it with your own logo, follow the steps below.

The image is stored on the development board at: `/usr/share/weston/2-1280x800.png`

Simply replace this file with your own logo, keeping the file name `2-1280x800.png`. The format must be PNG.

## 3. Screen Rotation

3.1 Run the following command to check the current display node:

```text
root@OK62xx:/# ls /sys/class/drm/
card0  card0-LVDS-1  card1  renderD128	version
```

In the output above, `card0-DPS-1` represents the LCD and `card0-LVDS-1` represents the LVDS panel.

3.2 Open the configuration file `weston.ini`:

```text
root@OK62xx:/# vi /etc/xdg/weston/weston.ini
```

Add the following configuration to `weston.ini`:

Taking a 90-degree LVDS rotation as an example:

```text
[output]
name=LVDS-1                         //specify the device as LVDS
mode=1280x800@60                   //LVDS resolution and refresh rate
transform=rotate-90                     //rotation angle
```

3.3 After saving, run `sync` and reboot the device:

```text
root@OK62xx:/# sync
root@OK62xx:/# reboot
```

The above configuration can also be added to the file system source tree, followed by a full build to generate a flashable image for batch programming.

## 4. Changing the Screen Resolution

Change the screen resolution to 480*272:

Modify `/OK62xx-linux-sdk/OK62xx-linux-kernel/arch/arm64/boot/dts/ti/OK6254-C-rgb800_480.dts` (for 6232 and 6231, modify the corresponding `OK6232-C-rgb800_480.dts` or `OK6231-C-rgb800_480.dts`).

```text
/dts-v1/;
/plugin/;

#include <dt-bindings/pwm/pwm.h>
#include <dt-bindings/gpio/gpio.h>
#include <dt-bindings/interrupt-controller/irq.h>
#include <dt-bindings/interrupt-controller/arm-gic.h>
#include <dt-bindings/pinctrl/k3.h>
#include <dt-bindings/soc/ti,sci_pm_domain.h>
&panel_rgb {
status = "okay";

panel-width-mm = <68>;
panel-height-mm = <121>;

panel-timing {
clock-frequency = <30000000>;
hactive = <800>;
vactive = <480>;
hback-porch = <20>;
hfront-porch = <210>;
vback-porch = <20>;
vfront-porch = <22>;
hsync-len = <26>;
vsync-len = <3>;
hsync-active = <0>;
vsync-active = <0>;
de-active = <1>;
pixelclk-active = <0>;
};
};
```

Change it to:

```text
/dts-v1/;
/plugin/;

#include <dt-bindings/pwm/pwm.h>
#include <dt-bindings/gpio/gpio.h>
#include <dt-bindings/interrupt-controller/irq.h>
#include <dt-bindings/interrupt-controller/arm-gic.h>
#include <dt-bindings/pinctrl/k3.h>
#include <dt-bindings/soc/ti,sci_pm_domain.h>
&panel_rgb {
status = "okay";

panel-width-mm = <68>;
panel-height-mm = <121>;

panel-timing {
clock-frequency = <9000000>;
hactive = <480>;
vactive = <272>;
hfront-porch = <2>;
hback-porch = <2>;
hsync-len = <41>;
vback-porch = <2>;
vfront-porch = <2>;
vsync-len = <10>;
hsync-active = <0>;
vsync-active = <0>;
de-active = <1>;
pixelclk-active = <0>;

};

};
```

Place the compiled `OK6254-C-rgb800_480.dtbo` in the `/boot` directory, save, and reboot the board. In U-Boot, select the display as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-display-usage/1718323708528_42c89583_5162_41a1_86a1_2f7653920996.png)

Then boot the system.
