# OK3588 5.10.209 Buildroot IMX586 Camera Debugging

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/02/2025 | V1.0 | Initial release |

## Overview

This document primarily serves to introduce the adaptation and debugging of the imx586 camera on the OK3588's Linux 5.10.209 kernel version buildroot system. **<font style="color:#DF2A3F;"> Note: </font>**<font style="color:#DF2A3F;"> This plan is based on OK3588-C_Linux5.10.209+Qt5.15.10_ Information_R1. Specific modifications can be found in the documents within the relevant information. </font> The 8000x6000 resolution of the <font style="color:#DF2A3F;">imx586 camera requires the use of RK's dual ISP fusion function; this function requires a sufficiently new SDK version for support. Among the SDK versions currently available from Forlinx, it can only work properly on the SDK that includes the Linux 5.10.209 kernel version. </font>

## Software Kernel Configuration Section
OK3588 Linux 5.10.209 Buildroot System IMX586 Camera Module Related Information

[Related Materials.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2025/rar/45471242/1740546498876-4bfa2069-49f2-4b2c-bd69-0d3a01bfceb9.rar)

Drivers can be added via patches, and device tree modifications can be made by directly replacing the file with the same name in the kernel source code with a .dtsi file.

Since the two rkisps are combined into one rkisp_unite node, only one camera that can call rkisp is allowed. Only the imx586 camera with the cam1 interface is configured in the device tree. If you need to use other cameras with mipi_csi interfaces, please note that rkisp cannot be called anymore, and the maximum is the link node of rkcif.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok3588-5-10-209-buildroot-imx586-camera-debugging-en/1740537975716_ef694c04_38aa_4618_b4c5_f5a0029975ee.png)

### Add Driver
Make modifications with reference to `<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">Reference Materials\OK3588_linux5.10.209_imx586.patch</font>`. Add the driver configuration for imx586 in defconfig, then modify the imx586.c driver file and comment out some of the resolution configurations.

### Device Tree Modification
Because the device tree only retains the configuration of the imx586 camera for cam1, only the device tree `<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">Reference Materials\OK3588-C-Camera.dtsi</font>`<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);"> is extracted separately; </font> saves a backup of the device tree in the source code, and then replaces the device tree under the source code SDK directory with the device tree in the relevant materials `<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">kernel/arch/arm64/boot/dts/rockchip/OK3588-C-Camera.dtsi</font>`<font style="color:rgb(51, 51,
 51);background-color:rgb(243, 244, 244);">OK3588-C-Camera.dtsi</font>` to complete the replacement. If an ov5645 camera is needed on another mipi_csi interface, configure it by referring to the device tree in the original source code.

## ISP Configuration File Description
The data from the imx586 camera needs to be processed by rkisp, so an rkisp configuration file is required. Currently, if this json file is not present, the images captured by the rkisp node will appear green.

The configuration file of rkisp is stored in the `<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">/etc/iqfiles/</font>` path of the file system. The general suffix is .json. Place the `<font style="color:rgb(51, 51, 51);background-color:rgb(243, 244, 244);">Reference Materials\imx586_forlinx_default.json</font>` file in this path of the file system, then sync to save and reboot to restart. You will see that the 3A service is running normally. If you can see this service, it means that rkisp is working according to the configuration file.

```plain
root@ok3588-buildroot:/# ps -ef | grep 3A
root       948     1  0 11:14 ?        00:00:00 /bin/sh -c /usr/bin/rkaiq_3A_server 2>&1 | logger -t rkaiq_3A
root       950   948  0 11:14 ?        00:00:00 /usr/bin/rkaiq_3A_server
root       951   948  0 11:14 ?        00:00:00 logger -t rkaiq_3A
root      1397  1150  0 11:43 ttyFIQ0  00:00:00 grep --color=auto 3A
```

The JSON files in the relevant materials only provide initial assurance that rkisp can function properly to process data. If further optimization or similar adjustments are needed, you can refer to the RK-related documents in the docs folder under the source code SDK path.

If you need to include the JSON file during compilation, the file system image storage path is `OK3588-linux-source/prebuilts/forlinx/buildroot/rootfs.ext4`. Mount the file system in the development environment, then place the JSON file in etc/iqfiles/. After unmounting, execute the compilation and packaging command. The subsequently generated update.img will contain the JSON file.

  Verify 
Use the v4l2 tool to view the camera device node, and use the rkisp_mainpath node /dev/video11 when capturing images.

```plain
root@ok3588-buildroot:/# v4l2-ctl --list-devices
rk_hdmirx (fdee0000.hdmirx-controller):
        /dev/video20

rkisp-statistics (platform: rkisp):
        /dev/video18
        /dev/video19

rkcif-mipi-lvds (platform:rkcif):
        /dev/media0

rkcif (platform:rkcif-mipi-lvds):
        /dev/video0
        /dev/video1
        /dev/video2
        /dev/video3
        /dev/video4
        /dev/video5
        /dev/video6
        /dev/video7
        /dev/video8
        /dev/video9
        /dev/video10

rkisp0 (platform:rkisp-unite0):
        /dev/media1

rkisp_mainpath (platform:rkisp0-vir0):
        /dev/video11
        /dev/video12
        /dev/video13
        /dev/video14
        /dev/video15
        /dev/video16
        /dev/video17

```

Screenshot Command

```plain
v4l2-ctl -d /dev/video11 --set-fmt-video=width=8000,height=6000,pixelformat=NV12 --stream-mmap=3 --stream-to=./test.yuv --stream-skip=10 --stream-count=1
```

Preview Command

```plain
gst-launch-1.0 v4l2src device=/dev/video11 ! video/x-raw, format=NV12, width=800,height=600, framerate=10/1 ! waylandsink async=false
```

It could be due to the GStreamer tool or other reasons. The preview is limited and cannot directly preview at 8000x6000 resolution. If 8000x6000 resolution is required, you can capture screenshots using the v4l2 tool and view them on Windows.

## debug
If the camera still does not work after the modification, you can use the following command to check the status of the devices connected to the I2C bus.

```plain
root@ok3588-buildroot:/# i2cdetect -r -y 3
     0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f
00:                         -- -- -- -- -- -- -- --
10: -- -- -- -- -- -- -- -- -- -- UU -- -- -- -- --
20: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
30: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
40: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
50: 50 -- -- -- -- -- -- -- 58 -- -- -- -- -- -- --
60: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
70: -- -- -- -- -- -- -- --
```

```plain
root@ok3588-buildroot:/# dmesg | grep imx
[    3.769827] imx586 3-001a: driver version: 00.01.00
[    3.772187] imx586 3-001a: failed get spd_id, will not to use spd
[    3.772196] imx586 3-001a: Looking up avdd-supply from device tree
[    3.772209] imx586 3-001a: Looking up avdd-supply property in node /i2c@feab0000/cam1_imx586@1a failed
[    3.772238] imx586 3-001a: supply avdd not found, using dummy regulator
[    3.772356] imx586 3-001a: Looking up dovdd-supply from device tree
[    3.772369] imx586 3-001a: Looking up dovdd-supply property in node /i2c@feab0000/cam1_imx586@1a failed
[    3.772389] imx586 3-001a: supply dovdd not found, using dummy regulator
[    3.772424] imx586 3-001a: Looking up dvdd-supply from device tree
[    3.772436] imx586 3-001a: Looking up dvdd-supply property in node /i2c@feab0000/cam1_imx586@1a failed
[    3.772453] imx586 3-001a: supply dvdd not found, using dummy regulator
[    3.784565] imx586 3-001a: detected imx586 0586 sensor
[    3.834668] rockchip-csi2-dphy csi2-dcphy0: dphy0 matches m00_b_imx586 3-001a:bus type 5
```

If the i2c device address of the imx586 is not 1a, the device tree needs to be modified so that the device nodes match, and then the driver can be loaded normally.

```plain
&i2c3 {
    status = "okay";
    clock-frequency = <400000>;

    cam1_imx586: cam1_imx586@1a {
        compatible = "sony,imx586";
        status = "okay";
        reg = <0x1a>;

        clocks = <&ext_cam_clk>;
        clock-names = "xvclk";

        pwdn-gpios = <&extio EXTIO_GPIO_P01 GPIO_ACTIVE_HIGH>;
        reset-gpios = <&extio EXTIO_GPIO_P00 GPIO_ACTIVE_HIGH>;
        rockchip,camera-module-index = <0>;
        rockchip,camera-module-facing = "back";
        rockchip,camera-module-name = "forlinx";
        rockchip,camera-module-lens-name = "default"; 
    	/* NO_HDR:0 HDR_X2:5 HDR_X3:6 */
        rockchip,camera-hdr-mode = <0>;

        port {
            cam1_ov13850_out: endpoint {
                remote-endpoint = <&mipi_in_0_ucam1>;
                data-lanes = <1 2 3 4>;
            };
        };
    };
};
```
