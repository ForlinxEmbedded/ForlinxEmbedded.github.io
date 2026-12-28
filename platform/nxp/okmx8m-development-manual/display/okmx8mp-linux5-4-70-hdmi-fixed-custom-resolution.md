# OKMX8MP Linux 5.4.70 Fixing a Special HDMI Resolution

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

This document describes how to add a special HDMI resolution in the driver on the OKMX8MP Linux 5.4.70 system when no display is shown after connecting an HDMI monitor and `modetest` reports no current resolution.

## 1.1 Source Code Modification

### 1.1.1 Touch Adjustment

```plain
forlinx@ubuntu:/$ vi OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/etc/udev/rules.d/touchscreen.rules
```

Modify the file content as follows:

```plain
[…]
SUBSYSTEM=="input",KERNEL=="event[0-9]*",ATTRS{modalias}=="ads7846", SYMLINK+="input/touchscreen0"
SUBSYSTEM=="input",ACTION=="change|add",ATTRS{name}=="edt-ft5306", ENV{WL_OUTPUT}="DSI-1"
SUBSYSTEM=="input", ACTION=="change|add", ATTRS{name}=="Goodix Capacitive TouchScreen", ENV{WL_OUTPUT}="LVDS-1"
[…]
```

Change it to:

```plain
[…]
SUBSYSTEM=="input",KERNEL=="event[0-9]*",ATTRS{modalias}=="ads7846", SYMLINK+="input/touchscreen0"
SUBSYSTEM=="input",ACTION=="change|add",ATTRS{name}=="edt-ft5306", ENV{WL_OUTPUT}="DSI-1"
SUBSYSTEM=="input", ACTION=="change|add", ATTRS{name}=="Goodix Capacitive TouchScreen", ENV{WL_OUTPUT}="HDMI-A-1"
[…]
```

### 1.1.2 HDMI Source Code

1. HDMI as the primary display

```plain
forlinx@ubuntu:/$ vi OK8MP-linux-sdk/OK8MP-linux-kernel/arch/arm64/boot/dts/freescale/OK8MP-C.dts
```

Add the following to the file:

```plain
[…]

led2 {
            linux,default-trigger = "timer";
            led-pattern = <100 500>;
            gpios = <&gpio5 9 GPIO_ACTIVE_LOW>;
            default-state = "on";
        };
    };

display-subsystem {
        compatible = "fsl,imx-display-subsystem";
        ports = <&lcdif3_disp>,
            <&lcdif2_disp>,
            <&lcdif1_disp>;
    };
```

2. Disable EDID

```plain
forlinx@ubuntu:/$ vi OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/gpu/drm/drm_edid.c
```

Add the following to the file:

```plain
edid = drm_do_get_edid(connector, drm_do_probe_ddc_edid, adapter);
    edid = NULL;
     if (edid)
         drm_get_displayid(connector, edid);
     return edid;
```

3. Adjust the output range

```plain
forlinx@ubuntu:/$ vi OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/gpu/drm/drm_probe_helper.c
```

Modify the following content:

```plain
count = drm_add_override_edid_modes(connector);

     if (count == 0 && connector->status == connector_status_connected)
    count = drm_add_modes_noedid(connector, 1024, 768);
    count += drm_helper_probe_add_cmdline_mode(connector);
     if (count == 0)
         goto prune;
```

Change it to:

```plain
count = drm_add_override_edid_modes(connector);

     if (count == 0 && connector->status == connector_status_connected)
    count = drm_add_modes_noedid(connector, 4096, 2160);
    count += drm_helper_probe_add_cmdline_mode(connector);
     if (count == 0)
         goto prune;
```

4. Add a special resolution

```plain
forlinx@ubuntu:/$ vi OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/gpu/drm/drm_edid.c
```

Modify the content to:

```plain
[…]
static const struct drm_display_mode drm_dmt_modes[] = {
#if 0
/* 0x01 - 640x350@85Hz */
     { DRM_MODE("640x350", DRM_MODE_TYPE_DRIVER, 31500, 640, 672,
            736, 832, 0, 350, 382, 385, 445, 0,
[…]
/*0x58  -4096x2160@ 59.94Hz RB */
{ DRM_MODE("4096x2160", DRM_MODE_TYPE_DRIVER, 556188, 4096, 4104,
            4136, 4176, 0, 2160, 2208, 2216, 2222, 0,
            DRM_MODE_FLAG_PHSYNC | DRM_MODE_FLAG_NVSYNC) },
#ifend
    /* 0x59 - 1920x1080@60Hz */
    { DRM_MODE("1920x1080", DRM_MODE_TYPE_DRIVER, 148500, 1920, 2008,
           2052, 2200, 0, 1080, 1084, 1089, 1125, 0,
           DRM_MODE_FLAG_NHSYNC | DRM_MODE_FLAG_NVSYNC) },
};
```

## 2.2 Resolution Calculation

**Note: Take 1920x1080@60 Hz as an example.**

### 2.2.1 Panel Parameter Mapping

```plain
#define DRM_MODE(nm, t, c, hd, hss, hse, ht, hsk, vd, vss, vse, vt, vs, f) \
    .name = nm, .status = 0, .type = (t), .clock = (c), \
    .hdisplay = (hd), .hsync_start = (hss), .hsync_end = (hse), \
    .htotal = (ht), .hskew = (hsk), .vdisplay = (vd), \
    .vsync_start = (vss), .vsync_end = (vse), .vtotal = (vt), \
    .vscan = (vs), .flags = (f)

{ DRM_MODE("1920x1080", DRM_MODE_TYPE_DRIVER, 148500, 1920, 2008,
           2052, 2200, 0, 1080, 1084, 1089, 1125, 0,
           DRM_MODE_FLAG_NHSYNC | DRM_MODE_FLAG_NVSYNC) },
```

### 2.2.2 Clock Selection

> **Note: The clock of the added display mode is checked by the code. Currently only a few fixed frequencies are allowed: check the code; only the resolutions already defined there, such as 22250000 and 23750000, can be used. The reason is that the pixel clock uses the HDMI PHY clock.**

Driver path: `OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/phy/freescale/phy-fsl-samsung-hdmi.c`

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mp-linux5-4-70-hdmi-fixed-custom-resolution/1719453671769_de2d55bf_a641_41d3_b987_8294e41a53f9.png)
