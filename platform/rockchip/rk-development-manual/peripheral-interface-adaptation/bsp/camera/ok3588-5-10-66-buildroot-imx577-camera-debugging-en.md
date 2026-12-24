# OK3588 5.10.66 Buildroot IMX577 Camera Debugging

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/01/2025 | V1.0 | Initial release |

## Overview

This document primarily serves to introduce the adaptation and debugging of the imx577 camera on the buildroot system of the Linux 5.10.66 kernel version on the OK3588. The images, patches, and other files referenced in this document are stored in the compressed package of related materials. **<font style="color:#DF2A3F;"> Note: </font>**<font style="color:#DF2A3F;"> This solution is based on OK3588-C_Linux5.10.66+Qt5.15.2_ Information_R5. Specific modifications can be viewed in the relevant patch files; </font>

## Hardware Interface Schematic Diagram
The schematic diagram of the development board provides a clear visual representation of the hardware design of the mipi_csi interface on the OK3588 development board.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok3588-5-10-66-buildroot-imx577-camera-debugging-en/1737700375999_ab066921_e2a4_40ec_a039_1c99b1ef6fec.jpeg)

## Software Kernel Configuration Section
OK3588 Linux 5.10.66 Buildroot System IMX577 Camera Module Related Information

[Related Materials.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2025/rar/45471242/1737703678028-fac4adbc-bf3a-40cc-8db1-d64e0f2672ca.rar)

The whole thing can be added directly through a patch. After modification, you can skip the subsequent driver addition and device tree modification sections and directly compile the kernel image. Place `Reference Materials\patch\OK3588_linux5.10.66_imx577_all.patch` under the `OK3588-linux-source/kernel/` directory of the source code, and execute the following command to apply the patch.

```plain
patch -p1 < OK3588_linux5.10.66_imx577_all.patch
```

### Add Driver
<font style="color:rgb(51, 51, 51);">	Since the kernel source code of Linux 5.10.66 does not contain the imx577 driver itself, a driver needs to be added. Add imx577.c from the driver folder to the </font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">OK3588-linux-fs/kernel/drivers/media/i2c/</font>`<font style="color:rgb(51, 51, 51);"> path of the source code, then modify the corresponding Makefile, Kconfig, and defconfig files to add the driver configuration to the kernel. For specific modifications, please refer to </font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);"> Related Materials\patch\OK3588_li
nux5.10.66_imx577_add_imx577_driver_and_configure.patch</font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">. To modify manually, you can also open the patch file and edit the configuration files according to its contents; the driver is stored in the </font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">related_materials\driver\</font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);"> directory.</font>

### Device Tree Modification
This modification uses the 4-lane configuration of the imx577 camera module. On the OK3588 baseboard, only the hardware connections of the mipi_csi interfaces of cam1, cam2, and cam3 support 4 lanes. This modification uses cam1 as an example. The device tree modifies the configuration of cam1, and the relevant modifications can be found in `<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">Reference Materials\patch\OK3588_linux5.10.66_imx577_modifying_dtsi.patch</font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">.</font>

### Additional Configuration Notes
<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);"> Since the data transmitted by the imx577 needs to be processed by the ISP, the rkisp module needs to be called during the camera data link processing, and finally the processed data is obtained at the rkisp node. Currently, the camera configuration on the OK3588 baseboard on the Linux 5.10.66 buildroot system, by default, is the cam1 and cam2 interface configuration supporting ov13850. For example, the topology of cam1 uses </font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">mipicamera0 --> csi2_dcphy0 --> mipi0_csi2 -->rkcif_mipi_lvds --> rkcif_mipi_lvds_sditf --> rkisp0_vir0</font>`<font style="col
or:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">; by default, cam3, cam4, and cam5 support the ov5645, whose captured data does not require additional ISP processing, so the device tree topology does not pass through rkisp. For example, cam3 uses </font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">mipicamera2 --> csi2_dphy0 --> mipi2_csi2 -->rkcif_mipi_lvds2</font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">. Therefore, to configure the cam3 interface, you also need to add the rkisp node; refer to the cam1 and cam2 device trees as a general guide.</font>

For information on link configuration, please refer to the screenshots from RK's documentation below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok3588-5-10-66-buildroot-imx577-camera-debugging-en/1737700678135_b5bc4624_dc6f_412b_98f5_5d6f356fd004.jpeg)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok3588-5-10-66-buildroot-imx577-camera-debugging-en/1737700689044_cd9c906f_4ac8_44aa_843d_cc34c982e478.jpeg)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok3588-5-10-66-buildroot-imx577-camera-debugging-en/1737700697659_16cd3903_20a0_43ee_b1fd_9e44ff91a35b.jpeg)

## ISP Configuration File Description
In fact, once the driver loading and the topology configuration of the device tree are completed during the kernel stage, image data can be captured at the video node of rkisp. However, at this point, the image data has not been processed by rkisp, and the overall image should have a greenish tint. To get rkisp to work, you also need a configuration file.

The configuration file of rkisp is stored in the `<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">/etc/iqfiles/</font>` path of the file system. It is generally a .json file that records various parameters for ISP correction. To determine whether rkisp is working, you can check whether the rkaiq_3A_server service is running. Of course, you can also directly execute the ps and grep commands to check whether it has started.

```plain
root@ok3588:/# ps -ef | grep 3A
root      1408     1  0 14:48 ?        00:00:00 /bin/sh -c /usr/bin/rkaiq_3A_server 2>&1 | logger -t rkaiq_3A
root      1410  1408  0 14:48 ?        00:00:00 /usr/bin/rkaiq_3A_server
root      1411  1408  0 14:48 ?        00:00:00 logger -t rkaiq_3A
root      1559  1552  0 14:49 ttyFIQ0  00:00:00 grep 3A
```

Of course, there is no JSON file for the imx577 under this path right now, so the 3A service naturally cannot be started.

A </font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">imx577_forlinx_default.json</font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);"> is stored under the path `<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">Reference Materials\JSON Files\</font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">. Note that the naming of this json is important and needs to match the </font>`<font style="color:rgb(51, 51, 51);backgr
ound-color:rgb(243, 244, 244);">rockchip,camera-module-name</font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);"> and </font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">rockchip,camera-module-lens-name</font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);"> node properties. Here these two properties are set to forlinx and default respectively, so the corresponding json file is named </font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">imx577_forlinx_default.json</font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">. Simply copy this json file to the file system of the development board image</font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">/etc/iqfiles/</font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">under /etc/iqfiles/, then run the sync command to save and the reboot command to restart; after reboot, the 3A service will be running.</font>

```plain
    cam1_imx577: cam1_imx577@10 {
        compatible = "sony,imx577";
        status = "okay";
        reg = <0x10>;

        clocks = <&ext_cam_clk>;
        clock-names = "xvclk";

        pwdn-gpios = <&extio EXTIO_GPIO_P01 GPIO_ACTIVE_HIGH>;
        reset-gpios = <&extio EXTIO_GPIO_P00 GPIO_ACTIVE_HIGH>;
        rockchip,camera-module-index = <0>;
        rockchip,camera-module-facing = "back";
        rockchip,camera-module-name = "forlinx";
        rockchip,camera-module-lens-name = "default";

        port {
            cam1_imx577_out: endpoint {
                remote-endpoint = <&mipi_in_0_ucam1>;
                data-lanes = <1 2 3 4>;
            };
        };
    };
```

For the relevant configuration of the camera for 3588, you can refer to the relevant RK documents, which are stored in the source code SDK`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">OK3588-linux-fs\docs\Common\CAMERA\ISP3X\</font>` directory.

In the development board, you can check the rkaiq version in the current image using the following command.

```plain
root@ok3588:/# strings /usr/lib/librkaiq.so | grep -w AIQ
AIQ v3.0x8.8
         AIQ:       %s
E:AIQ IPC UNKNOWN CMD: %d
```

## debug
If the camera module does not start up according to the patch configuration, you can use i2ctool to check whether the device ID of the camera module is recognized on the I2C bus.

```plain
root@ok3588:/# i2cdetect -r -y 3
     0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f
00:                         -- -- -- -- -- -- -- --
10: UU -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
20: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
30: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
40: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
50: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
60: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
70: -- -- -- -- -- -- -- --
```

It should be noted that the device IDs of different camera modules may differ; here, 10 is the ID of the camera module. Since there is a corresponding driver paired with it, it will be displayed as "UU." If there is no paired driver, it will be displayed as 10.

You can also check the kernel log with dmesg to determine the status of the camera module.

```plain
root@ok3588:/# dmesg | grep imx577
[    5.199722] imx577 3-0010: driver version: 00.01.05
[    5.199731] imx577 3-0010:  Get hdr mode failed! no hdr default
[    5.199766] imx577 3-0010: Failed to get power-gpios, maybe no use
[    5.201129] imx577 3-0010: Looking up avdd-supply from device tree
[    5.201140] imx577 3-0010: Looking up avdd-supply property in node /i2c@feab0000/cam1_imx577@10 failed
[    5.202657] imx577 3-0010: supply avdd not found, using dummy regulator
[    5.202733] imx577 3-0010: Looking up dovdd-supply from device tree
[    5.202744] imx577 3-0010: Looking up dovdd-supply property in node /i2c@feab0000/cam1_imx577@10 failed
[    5.202759] imx577 3-0010: supply dovdd not found, using dummy regulator
[    5.202793] imx577 3-0010: Looking up dvdd-supply from device tree
[    5.202803] imx577 3-0010: Looking up dvdd-supply property in node /i2c@feab0000/cam1_imx577@10 failed
[    5.202817] imx577 3-0010: supply dvdd not found, using dummy regulator
[    5.207877] imx577 3-0010: Detected Sony imx0577 sensor
[    5.272651] rockchip-csi2-dphy csi2-dcphy0: dphy0 matches m00_b_imx577 3-0010:bus type 5
```

Check the generation of camera module nodes using the v4l2-ctl command

```plain
v4l2-ctl --list-devices
```

Use the following command to check the location of the rkisp_mainpath node under the video node. Generally, the rkisp link captures data from the rkisp_mainpath node.

```plain
grep -H '' /sys/class/video4linux/video*/name
```

Preview via GStreamer command

```plain
gst-launch-1.0 v4l2src device=/dev/video40 ! video/x-raw, format=NV12, width=1024,height=600, framerate=30/1 ! waylandsink
```
