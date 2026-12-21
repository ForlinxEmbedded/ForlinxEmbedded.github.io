# OK3506 6.1.99 Buildroot VNC Remote Display and Local Screen Simultaneous Display

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 04/11/2025 | V1.0 | Initial release |

⚠️ **Note:** The 20250226 release does not support Qt. To use this function, download materials released after 20250226.

## Background

During development, customers need to debug Qt applications with a GUI and require the VNC client and the board's local screen to display the same content simultaneously.

## Install the Driver

Enable the following configuration in the graphical configuration interface:

![Kernel configuration for framebuffer support](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-vnc-remote-display-and-local-screen-simultaneous-display-en/1776925232190_b0cfd15d_4866_4964_a8fc_0cf90391fb1e.png)

After modifying the kernel, flash the image to the board.

## Install the X11VNC Tool

![Buildroot configuration for x11vnc](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-vnc-remote-display-and-local-screen-simultaneous-display-en/1776928469942_cdc83c5c_a521_4209_8c11_f6fd58349d77.png)

## Test Method

1. Force the linuxfb plugin and bind `fb0`:

```text
export QT_QPA_PLATFORM="linuxfb:fb=/dev/fb0"
```

2. Disable double buffering and page flipping, forcing single-layer writes:

```text
export QT_QPA_FB_NO_PAGEFLIP=1 
export QT_QPA_FB_DRM=0
```

3. Start the application in the background (a test tool is used here):

```text
./control_paint &
```

4. Start the VNC service (enables synchronized live display and control). This example uses `x11vnc`:

```text
x11vnc \
-noipv6 \
-rawfb /dev/fb0 \
-nopw \
-nocursor \
-pipeinput UINPUT:abs=1024x600,dragskip=4 \
-clip 1024x600+0+0 \
-forever \
-bg
```

Command options explained:

```text
-noipv6              -- Disable IPv6 support
-nopw                -- No-password mode
-rawfb /dev/fb0      -- Read raw framebuffer memory
-clip 800x1280+0+0   -- Force the image size and offset
UINPUT:touch         -- Disguise VNC mouse clicks as real finger touch signals
direct_abs=/dev/input/event0  -- Absolute coordinate binding
nouinput             -- Disable default virtual device creation
dragskip=4           -- Drag debouncing
-forever             -- Keep the service running
-bg                  -- Run in the background
```

![x11vnc service running](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-vnc-remote-display-and-local-screen-simultaneous-display-en/1776925531788_713c124c_a1e7_4e64_9e47_931f8ab83a00.png)

5. On the PC, use RealVNC Viewer to connect to the board IP on port 5900. Set the board IP in advance.

![RealVNC Viewer showing the same screen](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-vnc-remote-display-and-local-screen-simultaneous-display-en/1776925539016_0a37cc15_fdde_4c50_a818_0dc3d6a85e8d.png)

## Additional Notes

If touch input goes through tslib, run the following command instead:

```text
x11vnc -noipv6 -rawfb /dev/fb0 -pipeinput UINPUT:touch,tslib_cal=${TSLIB_CALIBFILE},direct_abs=${TSLIB_TSDEVICE},nouinput,dragskip=4 -clip 800x1280+0+0 -bg
```
