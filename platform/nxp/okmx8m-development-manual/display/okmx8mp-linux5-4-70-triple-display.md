# OKMX8MP Linux 5.4.70 Triple Display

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

This document describes how to demonstrate independent three-screen display on the OKMX8MP Linux 5.4.70 system.

## 1.1 Triple Display

**Note: OKMX8MPQ-C supports MIPI DSI, HDMI, and LVDS display interfaces and can drive three screens with independent content at the same time. HDMI also supports 4K output. By default all three screens are enabled; only the MIPI panel shows the Qt desktop, while LVDS and HDMI show the Forlinx Embedded logo.**

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mp-linux5-4-70-triple-display/1719453687990_76252d2b_076d_44a8_8cea_7a10ad4f5773.jpeg)

This evaluation briefly demonstrates the independent triple-display function; users can build on it according to their actual requirements.

+ **Independent triple-display test:**

To test independent triple display on OKMX8MPQ-C, an HDMI panel is used for 4K camera preview, an LVDS panel for video playback, and the MIPI panel for the Weston desktop.

1. Start the camera preview on the HDMI panel and run it in the background.

    Confirm the Basler device node:

```plain
root@OK8MP:~# v4l2-ctl --list-devices
():
        /dev/v4l-subdev0
        /dev/v4l-subdev3
        /dev/v4l-subdev4

():
        /dev/v4l-subdev1

 (csi0):
        /dev/v4l-subdev2

VIV (platform:viv0):
        /dev/video0

VIV (platform:viv1):
        /dev/video1
```

Check the formats and resolutions supported by the camera:

```plain
root@OK8MP:~# v4l2-ctl --list-formats-ext -d /dev/video1
ioctl: VIDIOC_ENUM_FMT
        Type: Video Capture

        [0]: 'YUYV' (YUYV 4:2:2)
                Size: Discrete 3840x2160
                        Interval: Discrete 0.033s (30.000 fps)
        [1]: 'NV12' (Y/CbCr 4:2:0)
                Size: Discrete 3840x2160
                        Interval: Discrete 0.033s (30.000 fps)
        [2]: 'NV16' (Y/CbCr 4:2:2)
                Size: Discrete 3840x2160
                        Interval: Discrete 0.033s (30.000 fps)
        [3]: 'BA12' (12-bit Bayer GRGR/BGBG)
                Size: Discrete 3840x2160
                        Interval: Discrete 0.033s (30.000 fps)
```

Camera preview:

```plain
root@OK8MP:~# gst-launch-1.0 v4l2src device=/dev/video1 ! waylandsink window-x=2304 window-y=0 window-height=1080 window-width=1920 &
```

**Notes:**

+ **`/dev/video1`: camera node.**
+ **`window-x=2304`: horizontal start of the camera preview. Because the preview is on HDMI, `window-x = 1024 (MIPI width) + 1280 (LVDS width) = 2304`.**
+ **`window-y=0`: vertical start of the camera preview; set to 0.**
+ **`window-height=1080`: preview height.**
+ **`window-width=1920`: preview width; together with `window-height` it determines the preview size on screen. Here the parameters match the HDMI resolution used in the test for full-screen display.**
+ **`&`: run in the background.**
2. Play a video on the LVDS panel:

```plain
root@OK8MP:~# gst-launch-1.0 filesrc location=/media/forlinx/video/1080p_60fps_h264.mp4 typefind=true ! video/quicktime ! aiurdemux ! queue max-size-time=0 ! vpudec ! imxvideoconvert_g2d ! video/x-raw, format=RGB16, width=1024, height=600 ! waylandsink window-x=1024 window-y=0  window-height=800 window-width=1280
```

**Notes:**

+ **`/media/forlinx/video/1080p_60fps_h264.mp4`: video path.**
+ **`window-x=1024`: horizontal start of video playback. Because playback is on LVDS, `window-x = 1024` (MIPI width).**
+ **`window-y=0`: vertical start of video playback; set to 0.**
+ **`window-height=800`: video height.**
+ **`window-width=1280`: video width; together with `window-height` it determines the video display size. Here the parameters match the LVDS resolution used in the test for full-screen display.**

The final result is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mp-linux5-4-70-triple-display/1719453688313_920fe3f8_eeb2_4962_8db1_f7f94828650c.jpeg)

+ **Playing video simultaneously on all three screens:**

The FETMX8MP-C system-on-module currently supports commands to play the same or different videos on all three screens. The following command plays the same video on all three screens:

```plain
root@OK8MP:~# gst-launch-1.0 playbin uri=file:///media/forlinx/video/1080p_60fps_h264.mp4 video-sink="waylandsink window-x=0 window-y=10" & gst-launch-1.0 playbin uri=file:///media/forlinx/video/1080p_60fps_h264.mp4 video-sink="waylandsink window-x=1152 window-y=120" & gst-launch-1.0 playbin uri=file:///media/forlinx/video/1080p_60fps_h264.mp4 video-sink="waylandsink window-x=2754 window-y=250"
```

**Notes:**

+ **`/media/forlinx/video/1080p_60fps_h264.mp4`: video path.**
+ **`window-x`: horizontal start of video playback.**
+ **`window-y`: vertical start of video playback.**
+ **`&`: run in the background.**

The final result is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mp-linux5-4-70-triple-display/1719453688750_aaefc82a_d76d_42c2_acf8_abae365c6175.jpeg)

The figure above shows the same video playing on all three screens at a size of 1024×600, so the video is not full screen on LVDS and HDMI but centered using `window-x` and `window-y`.

For full-screen display, add `window-height` and `window-width` to the command above:

```plain
root@OK8MP:~# gst-launch-1.0 playbin uri=file:///media/forlinx/video/1080p_60fps_h264.mp4 video-sink="waylandsink window-x=0 window-y=0" & gst-launch-1.0 playbin uri=file:///media/forlinx/video/1080p_60fps_h264.mp4 video-sink="waylandsink window-x=1024 window-y=0 window-height=800 window-width=1280" & gst-launch-1.0 playbin uri=file:///media/forlinx/video/1080p_60fps_h264.mp4 video-sink="waylandsink window-x=2304 window-y=0 window-height=1080 window-width=1920"
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mp-linux5-4-70-triple-display/1719453689104_c062dee1_50f7_47a4_b9d8_bbc5e5d7c948.jpeg)
