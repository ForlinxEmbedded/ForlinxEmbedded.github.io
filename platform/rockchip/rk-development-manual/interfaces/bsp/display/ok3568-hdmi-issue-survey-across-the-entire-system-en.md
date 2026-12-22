# OK3568 HDMI Issue Survey Across the Entire System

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

This article provides a comprehensive overview of the HDMI functionality across all system versions of the OK3568 series (OK3568-C / OK3568-UP4). It covers screen selection methods, troubleshooting procedures for no display issues, fixed resolution settings, solutions for hot-plugging problems, HDMI audio, and commonly used debugging commands. When users encounter HDMI-related issues, they can refer to the corresponding sections of this document for troubleshooting. Intended Use This document applies to all system versions of the Forlinx OK3568 series platforms. The 2601 platform can be used as a reference, and other platforms can also be referred to. However, there may be differences between different platforms and versions, and customers need to modify them on their own to suit their specific use.

# 1. HDMI screen selection by U-Boot at runtime
You must understand the mechanisms in this section before troubleshooting HDMI issues.

The RK3568 has a built-in 1-channel HDMI TX (HDMI 2.0, register base address fe0a0000, up to 4096x2304@60Hz). In the kernel device tree OK3568-C-common.dtsi in the source code, the &hdmi, &hdmi_in_vp0/vp1, and &route_hdmi nodes are all disabled by default:

```shell
&hdmi {
	status = "disabled";
	rockchip,phy-table =
		<92812500  0x8009 0x0000 0x0270>,
		<165000000 0x800b 0x0000 0x026d>,
		<185625000 0x800b 0x0000 0x01ed>,
		<297000000 0x800b 0x0000 0x01ad>,
		<594000000 0x8029 0x0000 0x0088>,
		<000000000 0x0000 0x0000 0x0000>;
};
```

HDMI is not statically enabled in the device tree, but U-Boot dynamically modifies the kernel device tree at each boot, implemented in u-boot/board/rockchip/ok3568/menu.c:

1. Read the U-Boot environment variables video_hdmi / video_mipi_edp / video_lvds_rgb;

2. If the /forlinx_control node in the device tree is okay, the node attributes will forcibly overwrite the environment variables and write them back for saving;

3. Based on the final results, change the status of nodes such as /hdmi@fe0a0000, /display-subsystem/route/route-hdmi, etc., to okay.


This leads to three conclusions:

1. It is incorrect to determine whether HDMI is enabled solely based on the kernel DTS. The actual status is determined by U-Boot.

2. If the U-Boot has been replaced or the boot process does not execute Forlinx's display selection logic, HDMI will not be enabled by default;

3. There are three ways to switch the display output; see Chapter 2.

# 2. Screen Selection
The OK3568-C supports five mainstream display interfaces by default: MIPI, EDP, RGB, LVDS, and HDMI. Users can switch between screens during the U-Boot stage.

## 2.1 Method 1: Select Screen from the U-Boot Menu
At startup, press Ctrl+C to enter the U-Boot command line:

```shell
Hit key to stop autoboot('CTRL+C'):  0
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
---------------------------------------------
```

Enter 2 to access the display type selection interface:

```shell
---------------------------------------------
hdmi==>hdmi mipi_edp==>mipi lvds_rgb=>lvds
Select  display
---------------------------------------------
1:hdmi display
2:mipi_edp
3:lvds_rgb
```

Simply enter the corresponding number to make a selection. The selected result is written to the environment variable and stored in the eMMC, ensuring it is not lost in the event of a power outage. The factory image defaults to simultaneous display on three screens: LVDS/MIPI/HDMI.

## 2.2 Method 2: Device Tree Node Enforcement
After modifying the forlinx_control node under the root node of OK3568-C-common.dtsi and recompiling and flashing the kernel, U-Boot will use the node attributes as the standard, which is suitable for batch firmware to solidify the default display configuration:

```shell
forlinx_control {
	status = "okay";
	video-hdmi = "hdmi";	/* hdmi / off */
	video-mipi-edp = "off";	/* mipi / edp / off */
	video-lvds-rgb = "off";	/* lvds / rgb / off */
};
```

## 2.3 Method 3: U-Boot Environment Variables
Operate directly in the U-Boot command line:

```shell
setenv video_hdmi hdmi
setenv video_mipi_edp off
setenv video_lvds_rgb off
saveenv
```

Note: When video_lvds_rgb is set to rgb, U-Boot will simultaneously disable nodes such as Ethernet and some serial ports that are multiplexed with the RGB pins. When using RGB output, please evaluate the trade-offs for peripherals.

# 3. HDMI No Display Troubleshooting Process
Troubleshoot in the following order:

1. Confirm that the U-Boot selection screen includes HDMI (Chapter 2, Method 1), and confirm that it has been saved.

2. Check whether the EDID was read successfully:

You can view driver-related content:

```shell
dmesg | grep edid
```

Common causes of failure: The HDMI cable's material/impedance does not meet the standards, or the display does not have an EDID chip. Note that the ability to turn on the display on a PC does not mean that it can be turned on on the board side. The difference between the SoC's native HDMI driving capability and the PC's graphics card needs to be considered. If the cable and display are not the issue and it still fails, or if a fixed output is required, refer to Chapter 4 for the fixed resolution solution.

3. Check the kernel display channel status (connector status, mode, bus_format, timing):

```shell
cat /sys/kernel/debug/dri/0/summary
```

4. Force refresh of the HDMI channel:

```shell
ls /sys/class/drm/                                  # Enumerate display devices
cat /sys/class/drm/card0-HDMI-A-1/modes             # View supported resolutions
echo on > /sys/class/drm/card0-HDMI-A-1/status      # Force HDMI signal output on
```

5. If there is still no display, capture the full dmesg and summary.

# 4. Fixed HDMI resolution (does not read EDID)
[OK3568 4.19.206 Buildroot Setting a Fixed HDMI Resolution](https://forlinx-book.yuque.com/rh74yu/rkword/gv7ion3ukip11bwg)

# 5. HDMI Hot-Plug Issue
Regarding the hot-swapping issue, the Android 11 system can be referred to.

[OK3568 4.19.193 Android11 Fixing the HDMI Hot-Plug Issue](https://forlinx-book.yuque.com/rh74yu/rkword/kvm11vo682l1mds1)

# 6. HDMI Audio Related
HDMI audio device numbers vary across systems. First, confirm with aplay -l:

```shell
| System | HDMI Audio Device |
| --- | --- |
| Buildroot / Linux5.10 / Linux6.1 | hw:1,0 |
| Android 11 | Audio Priority: Headphones > HDMI > Onboard Speaker |
```

Playback Test:

```shell
gst-play-1.0 /userdata/media/test.mp3 --audiosink="alsasink device=hw:1,0"
```

# 7. Common Debugging Commands
```shell
dmesg | grep -iE "hdmi|edid"                     # Driver loading/HPD/EDID log
cat /sys/kernel/debug/dri/0/summary              # Display path summary
ls /sys/class/drm/                               # Enumerate connectors
cat /sys/class/drm/card0-HDMI-A-1/modes          # Supported resolutions
echo on > /sys/class/drm/card0-HDMI-A-1/status   # Force output
modetest -M rockchip                             # View connector/plane ID
```
