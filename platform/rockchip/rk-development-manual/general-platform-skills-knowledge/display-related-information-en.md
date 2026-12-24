# Display-Related Information

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/02/2025 | V1.0 | Initial release |


## Overview

This document introduces commands for querying and modifying display interface settings.

## 1. General Display Status and Adjustment

Dump the resolution and status of all current displays:

```text
cat /sys/kernel/debug/dri/0/summary
```text
Adjust hue, saturation, contrast, and brightness:

```text
modetest -M rockchip -a -w 150:hue:50
modetest -M rockchip -a -w 150:saturation:50
modetest -M rockchip -a -w 150:contrast:50
modetest -M rockchip -a -w 150:brightness:50
```text
Hue can also be changed directly in the driver: `kernel/drivers/gpu/drm/rockchip/rockchip_drm_drv.c`.

## 2. HDMI

```text
# Check HDMI connection status
cat /sys/class/drm/card0-HDMI-A-1/status
# Force HDMI output
echo on > /sys/class/drm/card0-HDMI-A-1/status
# List supported HDMI resolutions
cat /sys/class/drm/card0-HDMI-A-1/modes
# Show HDMI status information
cat /sys/kernel/debug/dw-hdmi/status

# Specify the HDMI output color format, e.g. RK3588 HDMI outputting NV24
# 411 is the connector ID (obtain it with modetest -c); 0 is the color format ID.
# Refer to the enum list below:
static const struct drm_prop_enum_list drm_hdmi_output_enum_list[] = {
    { RK_IF_FORMAT_RGB, "rgb" },
    { RK_IF_FORMAT_YCBCR444, "ycbcr444" },
    { RK_IF_FORMAT_YCBCR422, "ycbcr422" },
    { RK_IF_FORMAT_YCBCR420, "ycbcr420" },
    { RK_IF_FORMAT_YCBCR_HQ, "ycbcr_high_subsampling" },
    { RK_IF_FORMAT_YCBCR_LQ, "ycbcr_low_subsampling" },
    { RK_IF_FORMAT_MAX, "invalid_output" },
};
# To output ycbcr444, the color format ID is 1
modetest -w 411:color_format:1

# Specify the HDMI output color depth, e.g. 10-bit on RK3588
modetest -w 411:color_depth:10

# Get the current format of the corresponding HDMI_RX
v4l2-ctl -d /dev/video59 --get-fmt-video
```text
