# OK3576 6.1.75 Buildroot Adapting the TP2855 Module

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
| 2024/10/09 | V1.0 | Initial release |

## Overview

This document provides the adaptation solution for the TP2855 module on the OK3576 6.1.75 Buildroot platform.

## 1. Solution Overview
[OK3576_linux6.1.75-tp2855-1080p.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2024/patch/45471242/1727697156171-b5fd676b-58b4-4380-b614-c429505f0c56.patch)

This solution is based on the following User Data versions. For details, see the corresponding patch files.

+ OK3576-C_Linux6.1.57_User Data_R1

1. If you are using this version of the User Data and the SDK has not been modified before, you can apply the patch directly in the SDK `kernel` directory with the command below, then rebuild the image according to the User Compilation Manual and flash it to the development board.

```shell
patch -p1 < OK3576_linux6.1.75-tp2855-1080p.patch
```

2. If you are using a different version of the User Data, or the device tree or defconfig files in the SDK have been modified, open the patch file and manually apply the changes to the source code, then rebuild the image according to the User Compilation Manual and flash it to the development board.

3. This solution was debugged using an OK3576-C V1.1 development board and a FIT-MIPI-4ACAM_II V1.0 (TP2855 module), connected with a reversed FPC cable. The 3.3V power and GND required by the module are taken from the carrier board P17 pin header: P17-1 (3.3V) and P17-19 (GND).

The module I2C requires 1.8V pull-ups, and VDD_IO requires a 1.8V supply. To verify with the FIT-MIPI-4ACAM_II V1.0 module, remove MOSFETs Q1 and Q2 and short their original source and drain pads, remove the I2C pull-up resistors R28 and R37, and move the ferrite bead from FB2 to FB5.

The module requires a 27 MHz clock. The patch derives the clock from the CPU `cam_clk2m0_clk2` pin (GPIO4_A1 / 4 RK_PA1). To verify on an OK3576 development board, run a flying wire from carrier board connector pin P2-37 to the X2-3 crystal pad (note that the active crystal X2 must be removed first).


### Hardware Considerations
+ Use 1.8V pull-ups for the I2C lines and a 1.8V supply for VDD_IO.
+ The TP2855 chip requires a 27 MHz clock. You can choose which clock source to use; be sure to update the clock pin configuration in the device tree accordingly.

#### Clock Section
| Chip Name | clk name | gpio name | Supported Frequency |
| --- | --- | --- | --- |
| RK3576 | CAM_CLK0_OUT_M0\M1 | GPIO3_D7\GPIO2_D2 | 24M、25M、26M、27M、37.125M、50M |
| RK3576 | CAM_CLK1_OUT_M0\M1 | GPIO4_A0\GPIO2_D6 | 24M、25M、26M、27M、37.125M、50M |
| RK3576 | CAM_CLK2_OUT_M0\M1 | GPIO4_A1\GPIO2_D7 | 24M、25M、26M、27M、37.125M、50M |


The relevant pins exposed on the OK3576 SoM are listed below. They are not currently used on the carrier board; you can run flying wires or route them out on a custom carrier board connector.

| Connector Pin | CPU Ball | Development Board Pin Function | Device Tree Name | GPIO |
| --- | --- | --- | --- | --- |
| RU45 | 1E7 | CAM_CLK0_OUT_M0 | 3 RK_PD7 | GPIO3_D7 |
| RU41 | 1B12 | CAM_CLK1_OUT_M0 | 4 RK_PA0 | GPIO4_A0 |
| RU37 | 1B7 | CAM_CLK2_OUT_M0 | 4 RK_PA1 | GPIO4_A1 |


The pinctrl definition is as follows:

```shell
        cam_clk0 {
                /omit-if-no-ref/
                cam_clk0m0_clk0: cam_clk0m0-clk0 {
                        rockchip,pins =
                                /* cam_clk0_out_m0 */
                                <3 RK_PD7 3 &pcfg_pull_none>;
                };

                /omit-if-no-ref/
                cam_clk0m1_clk0: cam_clk0m1-clk0 {
                        rockchip,pins =
                                /* cam_clk0_out_m1 */
                                <2 RK_PD2 1 &pcfg_pull_none>;
                };
        };

        cam_clk1 {
                /omit-if-no-ref/
                cam_clk1m0_clk1: cam_clk1m0-clk1 {
                        rockchip,pins =
                                /* cam_clk1_out_m0 */
                                <4 RK_PA0 3 &pcfg_pull_none>;
                };

                /omit-if-no-ref/
                cam_clk1m1_clk1: cam_clk1m1-clk1 {
                        rockchip,pins =
                                /* cam_clk1_out_m1 */
                                <2 RK_PD6 1 &pcfg_pull_none>;
                };
        };

        cam_clk2 {
                /omit-if-no-ref/
                cam_clk2m0_clk2: cam_clk2m0-clk2 {
                        rockchip,pins =
                                /* cam_clk2_out_m0 */
                                <4 RK_PA1 3 &pcfg_pull_none>;
                };

                /omit-if-no-ref/
                cam_clk2m1_clk2: cam_clk2m1-clk2 {
                        rockchip,pins =
                                /* cam_clk2_out_m1 */
                                <2 RK_PD7 1 &pcfg_pull_none>;
                };
        };
```

The clock driver definition is as follows:

```shell
        COMPOSITE(CLK_MIPI_CAMERAOUT_M0, "clk_mipi_cameraout_m0", mux_24m_spll_gpll_cpll_p, 0,
                        RK3576_CLKSEL_CON(38), 8, 2, MFLAGS, 0, 8, DFLAGS,
                        RK3576_CLKGATE_CON(6), 3, GFLAGS),
        COMPOSITE(CLK_MIPI_CAMERAOUT_M1, "clk_mipi_cameraout_m1", mux_24m_spll_gpll_cpll_p, 0,
                        RK3576_CLKSEL_CON(39), 8, 2, MFLAGS, 0, 8, DFLAGS,
                        RK3576_CLKGATE_CON(6), 4, GFLAGS),
        COMPOSITE(CLK_MIPI_CAMERAOUT_M2, "clk_mipi_cameraout_m2", mux_24m_spll_gpll_cpll_p, 0,
                        RK3576_CLKSEL_CON(40), 8, 2, MFLAGS, 0, 8, DFLAGS,
                        RK3576_CLKGATE_CON(6), 5, GFLAGS),
```


### Camera-Related Commands
1. Full-screen preview

```shell
gst-launch-1.0 v4l2src device=/dev/video0 ! video/x-raw, format=NV12, width=1920,height=1080, framerate=30/1 ! waylandsink async=false
```

2. Fixed-position preview

```shell
gst-launch-1.0 v4l2src device=/dev/video0 ! video/x-raw, format=NV12, width=1920,height=1080, framerate=30/1 ! waylandsink async=false "render-rectangle=<0,0,500,300>"
```

+ Parameter description: `"render-rectangle=<origin X, origin Y, window width, window height>"`

3. Capture a still image

> Capture the 4th frame of a 1920x1080 NV12 image, skipping the first three frames, and save it as `cif.yuv` in the current directory.
>

```shell
v4l2-ctl -d /dev/video0 --set-fmt-video=width=1920,height=1080,pixelformat=NV12 --stream-mmap=3 --stream-skip=3 --stream-to=./cif.yuv --stream-count=1 --stream-poll
```

> Capture one 1920x1080 frame, encode it as JPEG using the MPP plugin, and save it as `pic.jpg` in the current directory.
>

```shell
gst-launch-1.0 v4l2src device=/dev/video0 num-buffers=1 ! video/x-raw,format=NV12,width=1920,height=1080 ! mppjpegenc ! filesink location=pic.jpg
```

4. Video recording and playback

Record 100 frames while previewing, encode as H.264 using the MPP plugin, and save as `tp2855_video0_h264.mp4` in the current directory.

```shell
gst-launch-1.0 v4l2src device=/dev/video0 num-buffers=100 ! video/x-raw,format=NV12, width=1920,height=1080 ! tee name=t ! queue ! mpph264enc ! queue ! h264parse ! qtmux ! filesink location=tp2855_video0_h264.mp4 t. ! queue ! waylandsink
```

Record while previewing and stop with Ctrl+C; encode as H.264 using the MPP plugin and save as `tp2855_video0_h264.mp4` in the current directory.

```shell
gst-launch-1.0 v4l2src device=/dev/video0 ! video/x-raw,format=NV12,width=1920,height=1080 ! tee name=t ! queue ! mpph264enc ! queue ! h264parse ! mp4mux fragment-duration=1000 ! filesink location=tp2855_video0_h264.mp4 t. ! queue ! waylandsink
```

Decode and play back the H.264 video previously recorded from the AHD camera.

```shell
gst-launch-1.0 filesrc location=tp2855_video0_h264.mp4 ! qtdemux ! queue ! h264parse ! mppvideodec ! waylandsink
```

+ To use a different interface on the TP2855 module, change the corresponding `video` node in the commands above.


### debug
1. Check whether the driver is loaded using the following command:

```shell
dmesg | grep techpoint
```

If the output is as shown below, the TP2855 chip has been recognized and the driver is loaded properly.

```shell
techpoint 3-0044: techpoint check chip id CHIP_TP2855 !
```

```shell
root@ok3576-buildroot:/# dmesg | grep techpoint
[    5.139829] techpoint 3-0044: driver version: 00.01.00
[    5.139901] techpoint 3-0044: Failed to get power-gpios
[    5.139943] techpoint 3-0044: supply dovdd not found, using dummy regulator
[    5.140032] techpoint 3-0044: supply avdd not found, using dummy regulator
[    5.140067] techpoint 3-0044: supply dvdd not found, using dummy regulator
[    5.141392] techpoint 3-0044: could not get default pinstate
[    5.141401] techpoint 3-0044: could not get sleep pinstate
[    5.202939] techpoint 3-0044: chip_id_h:0x28 chip_id_l:0x55
[    5.202956] techpoint 3-0044: techpoint check chip id CHIP_TP2855 !
[    5.235280] techpoint 3-0044: hasn't audio DT nodes
[    5.269154] techpoint 3-0044: Consider updating driver techpoint to match on endpoints
[    5.269174] rockchip-csi2-dphy csi2-dcphy0: dphy0 matches m00_b_techpoint 3-0044:bus type 5
```

If the chip is not detected, check the following:

1. The 3.3V power supply on the module is not connected or is insufficient.

2. The MIPI FPC cable is connected incorrectly; check whether a straight or reversed FPC cable is required.

3. If no output is printed after running the command, the image built with the patch may not have been flashed correctly.

2. Command to query device nodes

```shell
v4l2-ctl --list-devices --all
```

Before running the command above, raise the print level to improve readability.

```shell
echo 1 > /proc/sys/kernel/printk
```

The printed output should contain the following section; the TP2855 uses the `rkcif-mipi-lvds` link and does not go through the ISP.

```shell
rkcif (platform:rkcif-mipi-lvds):
        /dev/video0
        /dev/video1
        /dev/video2
        /dev/video3
```

3. Display all video formats and detailed parameters supported by the specified device (`/dev/video0`); the TP2855 provides four channels, so you can query `video0` to `video3`.

```shell
v4l2-ctl --list-formats-ext -d /dev/video0
```

4. If no preview image appears after running the command, check the following:

1. The AHD camera outputs no data. Check whether the camera connector is plugged in correctly against the module schematic. Currently, port VIN1 (`video0`) of the FIT-MIPI-4ACAM_II V1.0 (TP2855 module) is labeled P4 on the module silkscreen; refer to the schematic and PCB for the exact mapping, or try each port one by one if it cannot be confirmed.

2. Check whether the AHD camera power supply is connected; the FIT-MIPI-4ACAM_II V1.0 (TP2855 module) connects to the camera through a BNC connector, and the AHD camera is powered separately.

3. The preview command may be outputting to another display that is not connected. Select the screen according to the User Manual and set single-display mode for the current screen.

4. Poor FPC cable contact or bending may degrade the MIPI signal quality; try replacing the FPC cable and testing again.

+ If the camera image is corrupted after previewing, check whether the AHD camera resolution matches the one reported by the query command.
