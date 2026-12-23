# OK3588 5.10.66 Buildroot Adapting the TP2855 Module

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2024/11/01 | V1.0 | Initial release |

## Overview

This document provides the adaptation solution for the TP2855 module on the OK3588 5.10.66 Buildroot platform.

[OK3588_linux5.10.66-tp2855.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2024/patch/45471242/1730374518673-533963fe-f5ec-43d5-8069-37d6e3c271fb.patch)

## 1. Solution Overview
This solution is based on the following User Data versions. For details, see the corresponding patch files.

+ OK3588-C_Linux5.10.66+Qt5.15.2_User Data_R4 (updated: 20240222)

1. If you are using this version of the User Data and the SDK has not been modified before, you can apply the patch directly in the SDK `kernel` directory with the command below, then rebuild the image according to the User Compilation Manual and flash it to the development board.

```text
patch -p1 < OK3588_linux5.10.66-tp2855.patch
```

2. If you are using a different version of the User Data, or the device tree or defconfig files in the SDK have been modified, open the patch file and manually apply the changes to the source code, then rebuild the image according to the User Compilation Manual and flash it to the development board.

3. On the OK3588 carrier board, cam1, cam2, and cam3 use 4-lane MIPI. This patch modifies the device trees for cam1, cam2, and cam3. If your custom carrier board changes the MIPI interfaces, or if you use only one cam port for the TP2855, modify the device tree manually according to the patch.

### Precautions
+ The TP2855 requires a 27 MHz clock. In the patch, a pin on the carrier board is routed by flying wire as the clock source. This pin conflicts with a pin used by `hdmirx_ctrler`, so that node is disabled in the device tree.

```text
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -1400,7 +1400,7 @@

 /* Should work with at least 128MB cma reserved above. */
 &hdmirx_ctrler {
-	status = "okay";
+	status = "disabled";
     pinctrl-names = "default";
     pinctrl-0 = <&hdmim2_rx_cec &hdmim2_rx_hpdin &hdmim2_rx_scl &hdmim2_rx_sda &hdmirx_det_gpio>;
```

The earlier design did not support an external crystal; a later solution uses an active crystal. If the TP2855 design uses an active crystal, modify the clock section of the cam interface device tree as shown below and change the disabled `hdmirx_ctrler` node back to `okay`.

```text
//      clocks = <&cru CLK_MIPI_CAMARAOUT_M1>;
//      clock-names = "xvclk";
//      pinctrl-names = "default";
//      pinctrl-0 = <&mipim0_camera1_clk>;

        clocks = <&ext_cam_clk>;
        clock-names = "xvclk";
        clock-frequency = <27000000>;
```

### Camera Troubleshooting Commands
1. Check whether the driver is loaded using the following command:

```text
dmesg | grep "chip_id"
```

If the output is as shown below, the TP2855 chip has been recognized and the driver is loaded properly. If the chip is not detected, check the following:

1. The 3.3V power supply on the module is not connected or is insufficient.

2. The MIPI FPC cable is connected incorrectly; check whether a straight or reversed FPC cable is required.

3. If no output is printed after running the command, the image built with the patch may not have been flashed correctly.

```text
root@ok3588:/# dmesg | grep "chip_id"
[    6.613872] tp2855 3-0044: chip_id : 0x 0
```

2. Command to query device nodes

```text
v4l2-ctl --list-devices --all
```

+ Check the corresponding `rkcif` link; different cam ports may register different `video` nodes.

The printed output should contain a section similar to the following; the TP2855 uses a `rkcif-mipi-lvds*` link.

```text
rkcif (platform:rkcif-mipi-lvds):
        /dev/video0
        /dev/video1
        /dev/video2
        /dev/video3
        /dev/video4
        /dev/video5
        /dev/video6
        /dev/video7
```

3. Display all video formats and detailed parameters supported by the specified device (`/dev/video0`); the TP2855 provides four channels, so you can query `video0` to `video3`.

```text
v4l2-ctl --list-formats-ext -d /dev/video0
```

4. Camera preview commands

1. Full-screen preview

```text
gst-launch-1.0 v4l2src device=/dev/video0 ! video/x-raw,format=NV12,width=1920,height=1080 ! waylandsink async=false
```

2. Fixed-position preview: set the window size to 500x300 with the origin at (0,0). To preview four video channels simultaneously on one screen, plan the window sizes and coordinates accordingly.

```text
gst-launch-1.0 v4l2src device=/dev/video0 ! video/x-raw, format=NV12, width=1920,height=1080, framerate=30/1 ! waylandsink async=false "render-rectangle=<0,0,500,300>"
```

If no preview image appears after running the command, check the following:

1. The AHD camera outputs no data. Check whether the camera connector is plugged in correctly against the module schematic. Currently, port PTZ1 (`video0`) of the TP2855 chip is labeled P4 on the Forlinx module silkscreen; refer to the schematic for the exact mapping, or try each port one by one if it cannot be confirmed.

2. Check whether the AHD camera power supply is connected.

3. The preview command may be outputting to another display that is not connected. Select the screen according to the User Manual and set single-display mode for the current screen.

4. Poor FPC cable contact or bending may degrade the MIPI signal quality; try replacing the FPC cable and testing again.

+ If the camera image is corrupted after previewing, check whether the AHD camera resolution matches the one reported by the query command.

5. Camera video recording

1. Record 100 frames of H.264-encoded video while previewing. The output file `tp2855_video0_h264.mp4` is generated in the current directory.

```text
gst-launch-1.0 v4l2src device=/dev/video0 num-buffers=100 ! video/x-raw,format=NV12, width=1920,height=1080 ! tee name=t ! queue ! mpph264enc ! queue ! h264parse ! qtmux ! filesink location=tp2855_video0_h264.mp4 t. ! queue ! waylandsink
```

2. Record while previewing and stop with Ctrl+C; encode as H.264 using the MPP plugin and save as `tp2855_video0_h264.mp4` in the current directory.

```text
gst-launch-1.0 v4l2src device=/dev/video0 ! video/x-raw,format=NV12,width=1920,height=1080 ! tee name=t ! queue ! mpph264enc ! queue ! h264parse ! mp4mux fragment-duration=1000 ! filesink location=tp2855_video0_h264.mp4 t. ! queue ! waylandsink
```

3. Decode and play back the H.264 video previously recorded from the AHD camera.

```text
gst-launch-1.0 filesrc location=tp2855_video0_h264.mp4 ! qtdemux ! h264parse ! mppvideodec ! waylandsink
```

To use a different interface on the TP2855 module, change the corresponding `video` node in the commands above.

## 2. Solution for Occasional ECC Errors When Using the Camera
This applies only to the RK3588 DC-PHY 4-lane mode with a TP2815/TP2855 chip, where the following error may occasionally occur during camera operation.

```shell
Setting pipeline to PAUSED ...
Using mplane plugin for capture
[ 2154.109989] rkcif-mipi-lvds: stream[1] start streaming
Pipeline is live and does not need PREROLL ...
[ 2154.110608] rkcif-mipi-lvds: Allocate dummy buffer, size: 0x003f5000
Pipeline is PREROLLED ...
[ 2154.110635] rockchip-mipi-csi2 mipi0-csi2: stream on, src_sd: 00000000fbdbc563, sd_name:rockchip-csi2-dphy0
Setting pipeline to PLAYING ...
[ 2154.110648] rockchip-mipi-csi2 mipi0-csi2: stream ON
New clock: GstSystemClock
[ 2154.110682] rockchip-csi2-dphy0: dphy0, data_rate_mbps 594
[ 2154.110974] rockchip-csi2-dphy csi2-dcphy0: csi2_dphy_s_stream stream on:1, dphy0, ret 0
[ 2154.111744] techpoint 3-0044: detect channel 0 is not supported, default 1080P_25
[ 2154.112345] techpoint 3-0044: set channel 0 1080P_25
[ 2154.136540] techpoint 3-0044: detect channel 1 1080P_25
[ 2154.137052] techpoint 3-0044: set channel 1 1080P_25
[ 2154.160613] techpoint 3-0044: detect channel 2 is not supported, default 1080P_25
[ 2154.161166] techpoint 3-0044: set channel 2 1080P_25
[ 2154.186057] techpoint 3-0044: detect channel 3 is not supported, default 1080P_25
[ 2154.186618] techpoint 3-0044: set channel 3 1080P_25
[ 2154.215487] (0xfdd10000)MIPI_CSI2 ERR1:0xd00 (f_seq,vc: 0 2 3)
[ 2154.216979] (0xfdd10000)MIPI_CSI2 ERR1:0x10000cc0 (fs/fe mis,vc: 2 3) (f_seq,vc: 2 3) (ecc2)
[ 2154.216992] (0xfdd10000)MIPI_CSI2 ERR1:0x440 (fs/fe mis,vc: 2) (f_seq,vc: 2)
[ 2154.216994] (0xfdd10000)MIPI_CSI2 ERR2:0x4400 (ecc,vc: 2) (err id,vc: 2)
[ 2154.216997] (0xfdd10000)MIPI_CSI2 ERR1:0x10000000 (ecc2)
[ 2154.217008] (0xfdd10000)MIPI_CSI2 ERR2:0x4400 (ecc,vc: 2) (err id,vc: 2)
[ 2154.217063] (0xfdd10000)MIPI_CSI2 ERR1:0x10000440 (fs/fe mis,vc: 2) (f_seq,vc: 2) (ecc2)
[ 2154.217073] (0xfdd10000)MIPI_CSI2 ERR1:0x10000000 (ecc2)
[ 2154.217074] (0xfdd10000)MIPI_CSI2 ERR2:0x4400 (ecc,vc: 2) (err id,vc: 2)
[ 2154.217139] (0xfdd10000)MIPI_CSI2 ERR2:0x4400 (ecc,vc: 2) (err id,vc: 2)
[ 2154.217142] (0xfdd10000)MIPI_CSI2 ERR1:0x10000440 (fs/fe mis,vc: 2) (f_seq,vc: 2) (ecc2)
[ 2154.217151] (0xfdd10000)MIPI_CSI2 ERR2:0x4400 (ecc,vc: 2) (err id,vc: 2)
[ 2154.217207] (0xfdd10000)MIPI_CSI2 ERR1:0x10000440 (fs/fe mis,vc: 2) (f_seq,vc: 2) (ecc2)
[ 2154.217215] (0xfdd10000)MIPI_CSI2 ERR2:0x4400 (ecc,vc: 2) (err id,vc: 2)
```

For this case, the official Rockchip document `SDK\docs\cn\RK3588\Hardware\Rockchip_RK3588_Hardware_Design_Guide_V1.4_CN.pdf` gives the following note for the RK3588 MIPI_D/CPHY RX interface.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/ahd-to-mipi-csi/ok3588-5-10-66-buildroot-adapting-the-tp2855-module-en/d04_img001.png)

Note the explanation in red in the figure above: **In 4-lane mode, camera timing requirements are stricter.**

Based on this, together with the TP2815 datasheet and actual timing measurements, we made the following three main modifications in the TP2815 driver.

1. Adjust the values of the timing registers.

2. Reorder the initialization sequence so that the MIPI clock and data output are enabled at the very end, preventing errors caused by instability during reset.

3. Reduce the slew rate in TP2815 LP mode and adjust the DCPHY LP decision level.

For details, refer to the patch attached below.

[0001-OK3588-techpoint-TP2815-ECC -patch.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/45535139/1786349135738-3a849bf8-a66b-4a28-8f87-c8849c7b353c.patch)

```shell
forlinx@ubuntu:~/3588/6.1.118/OK3588-linux-source/kernel$ patch -p1 < 0001-OK3588-techpoint-TP2815-ECC-patch.patch
```

After the modification, the camera was called approximately 30,000 times in a loop test with no errors.

**Note: This modification applies only to the RK3588 DC-PHY 4-lane mode with the TP2815. If other camera chips show similar issues, adjust the driver according to the corresponding datasheet.**
