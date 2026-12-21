# OK3568 Buildroot HDMI Issue Investigation Across the System

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/02/2025 | V1.0 | Initial release |

## 1. Overview
This document provides a unified reference for HDMI functionality across all system versions of the OK3568 series (OK3568-C and OK3568-UP4). It covers display selection, troubleshooting for no display, fixed resolutions, hot-plug fixes, HDMI audio, and commonly used debugging commands.

## 2. Scope
This document applies to all system versions of the Forlinx OK3568 series. The 2601 platform and other platforms can use it as a reference, but differences between platforms and versions require corresponding changes.

## 3. HDMI Display Selection at U-Boot Runtime
This section must be understood before troubleshooting HDMI problems.

The RK3568 has one HDMI TX interface (HDMI 2.0, register base address `fe0a0000`, maximum `4096x2304@60Hz`). In the kernel device tree `OK3568-C-common.dtsi`, the `&hdmi`, `&hdmi_in_vp0/vp1`, and `&route_hdmi` nodes are disabled by default:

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

HDMI is not enabled statically in the device tree. Instead, U-Boot dynamically modifies the kernel device tree at each boot in `u-boot/board/rockchip/ok3568/menu.c`:

1. Read the U-Boot environment variables `video_hdmi`, `video_mipi_edp`, and `video_lvds_rgb`.
2. If the `/forlinx_control` node in the device tree is `okay`, override the environment variables with the node properties and save the values back.
3. Based on the final result, change the status of nodes such as `/hdmi@fe0a0000` and `/display-subsystem/route/route-hdmi` to `okay`.

Key conclusions:

1. Checking only the kernel DTS to determine whether HDMI is enabled is incorrect; the actual state is determined by U-Boot.
2. If U-Boot is replaced or the boot flow does not run the Forlinx display-selection logic, HDMI will not work by default.
3. There are three ways to switch the display output, as described in the next section.

## 4. Display Selection
The OK3568-C supports five mainstream display interfaces by default: MIPI, EDP, RGB, LVDS, and HDMI. The display can be selected during the U-Boot stage.

### 4.1 Method 1: U-Boot Menu
Press Ctrl+C at startup to enter the U-Boot command line:

```shell
Hit key to stop autoboot('CTRL+C'):  0
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
---------------------------------------------
```

Enter `2` to open the display type selection menu:

```shell
---------------------------------------------
hdmi==>hdmi mipi_edp==>mipi lvds_rgb=>lvds
Select  display
---------------------------------------------
1:hdmi display
2:mipi_edp
3:lvds_rgb
```

Enter the corresponding number. The selection is written to an environment variable stored in eMMC and is retained after power-off. The factory image enables LVDS, MIPI, and HDMI three-screen display by default.

### 4.2 Method 2: Device Tree Node
Modify the `forlinx_control` node under the root node in `OK3568-C-common.dtsi`, then rebuild and flash the kernel. U-Boot will use the node properties as authoritative. This method is suitable for fixing the default display configuration in mass-produced firmware.

```shell
forlinx_control {
	status = "okay";
	video-hdmi = "hdmi";	/* hdmi / off */
	video-mipi-edp = "off";	/* mipi / edp / off */
	video-lvds-rgb = "off";	/* lvds / rgb / off */
};
```

### 4.3 Method 3: U-Boot Environment Variables
Operate directly in the U-Boot command line:

```shell
setenv video_hdmi hdmi
setenv video_mipi_edp off
setenv video_lvds_rgb off
saveenv
```

> When `video_lvds_rgb` is set to `rgb`, U-Boot also disables the Ethernet controller and some serial ports that share pins with RGB. Evaluate the peripheral trade-offs before using RGB output.

## 5. Troubleshooting: No HDMI Display
Follow these steps in order:

1. Confirm that the U-Boot display selection includes HDMI (Method 1 above) and that the setting has been saved.
2. Check whether EDID was read successfully:

   ```shell
   dmesg | grep edid
   ```

   Common causes of failure include an HDMI cable that does not meet quality or impedance requirements, or a display without an EDID chip. Note that working on a PC does not guarantee that the board will work; consider the differences between the SoC's native HDMI driver and a PC graphics card. If the problem persists with a known-good cable and display, or if a fixed output is required, proceed to the fixed-resolution solution below.

3. Check the kernel display pipeline status (connector status, mode, bus format, and timings):

   ```shell
   cat /sys/kernel/debug/dri/0/summary
   ```

4. Force a refresh of the HDMI pipeline:

   ```shell
   ls /sys/class/drm/                                  # enumerate display devices
   cat /sys/class/drm/card0-HDMI-A-1/modes             # list supported resolutions
   echo on > /sys/class/drm/card0-HDMI-A-1/status      # force HDMI output on
   ```

5. If there is still no display, capture the complete `dmesg` output and the `summary` output.

## 6. Fixed HDMI Resolution (Without Reading EDID)
See [OK3568 4.19.206 Buildroot Setting a Fixed HDMI Resolution](https://forlinx-book.yuque.com/rh74yu/rkword/gv7ion3ukip11bwg).

## 7. HDMI Hot-Plug Issues
For Android 11, see [OK3568 4.19.193 Android11 Fixing HDMI Hot-Plug Issues](https://forlinx-book.yuque.com/rh74yu/rkword/kvm11vo682l1mds1).

## 8. HDMI Audio
HDMI audio device numbers differ between systems. Check them first with `aplay -l`:

```shell
| System | HDMI Audio Device |
| --- | --- |
| Buildroot / Linux 5.10 / Linux 6.1 | hw:1,0 |
| Android 11 | priority: headset > HDMI > onboard speaker |
```

Playback test:

```shell
gst-play-1.0 /userdata/media/test.mp3 --audiosink="alsasink device=hw:1,0"
```

## 9. Common Debugging Commands

```shell
dmesg | grep -iE "hdmi|edid"                     # driver loading / HPD / EDID logs
cat /sys/kernel/debug/dri/0/summary              # display pipeline summary
ls /sys/class/drm/                               # enumerate connectors
cat /sys/class/drm/card0-HDMI-A-1/modes          # supported resolutions
echo on > /sys/class/drm/card0-HDMI-A-1/status   # force output
modetest -M rockchip                             # list connector/plane IDs
```
