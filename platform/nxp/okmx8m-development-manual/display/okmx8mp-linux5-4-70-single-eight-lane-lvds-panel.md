# OKMX8MP Linux 5.4.70 Porting a Single 8-Lane LVDS Panel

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

This document describes how to port a single 8-lane LVDS panel on the OKMX8MP Linux 5.4.70 system.

**Notes:**

+ **This method applies only to LVDS panel scenarios; MIPI and HDMI display output must be disabled.**
+ **It applies only to a single 8-lane LVDS panel, not dual 8-lane panels.**

## 1.1 Modifying the Kernel Driver

Open `OK8MP-linux-kernel/drivers/gpu/drm/imx/imx8mp-ldb.c` and comment out lines P200-203:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk$ vi OK8MP-linux-kernel/drivers/gpu/drm/imx/imx8mp-ldb.c
[…]
    /*
     * Due to limited video PLL frequency points on i.MX8mp,
     * we do mode fixup here in case any mode is unsupported.
    */
/*	if (ldb->dual)
        mode->clock = mode->clock > 100000 ? 148500 : 74250;
    else
        mode->clock = 74250;
*/
    return 0;
}

static enum drm_mode_status
imx8mp_ldb_encoder_mode_valid(struct drm_encoder *encoder,
[…]
```

## 1.2 Modifying the Device Tree Panel Parameters

**Note: Different panels have different parameters; refer to the parameters provided by the panel manufacturer.**

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk$ vi OK8MP-linux-kernel/arch/arm64/boot/dts/freescale/OK8MP-C.dts
[…]
/{
    lvds0_panel {
        compatible = "forlinx,panel", "panel-lvds";
        backlight = <&lvds_backlight>;
        pinctrl-0 = <&pinctrl_lvds_panel_en>;
        enable-gpio = <&gpio1 13 GPIO_ACTIVE_HIGH>;
        panel-type = "lvds";

        width-mm = <218>;
        height-mm = <138>;
        data-mapping = "vesa-24";
        bmp-logo = "logo-1280x800.bmp";

        panel-timing {
            hback-porch     = <16>;
            hfront-porch    = <144>;
            hactive                 = <1024>;
            hsync-len               = <10>;
            vback-porch     = <1>;
            vfront-porch    = <2>;
            vactive         = <600>;
            vsync-len       = <20>;
            clock-frequency = <48000000>;
        };
[…]
&ldb {
    status = "okay";

    lvds-channel@0 {
        fsl,data-mapping = "spwg";
        fsl,data-width = <24>;
        status = "okay";
        port@1 {
            reg = <1>;

            lvds_out: endpoint {
                remote-endpoint = <&panel_lvds_in>;
            };
        };
    };
};
```

## 1.3 Replacing the Kernel Device Tree

1. Build

Refer to section **4.3.2 Compiling the Kernel Separately** in *User Materials/Manual/OKMX8MPQ-C_Compilation Manual.pdf*.

After the build completes, the `Image` and `OK8MP-C.dtb` files are generated.

2. Replace the kernel and device tree separately

Refer to section **5.3 Updating Images Separately** in *User Materials/Manual/OKMX8MPQ-C_Compilation Manual.pdf* to update the kernel and device tree on the development board.

```plain

```
