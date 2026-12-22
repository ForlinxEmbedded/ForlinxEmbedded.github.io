# OK3588 5.10.160 Ubuntu Adapting the OV13855 Camera

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/05/2026 | V1.0 | Initial release |

## Overview

This document primarily serves to introduce the adaptation of the OV13855 module to the OK3588 5.10.160 forlinx desktop22.04 -R3 user data. <font style="color:#DF2A3F;"> Note: This solution is based on OK3588 5.10.160 forlinx desktop22.04 -R3, and is adapted based on the OK3588 development board </font>**<font style="color:#DF2A3F;">cam2 interface</font>**<font style="color:#DF2A3F;">.</font> <font style="color:#DF2A3F;"> This method is only for verifying functionality and does not guarantee the quality of the output image.</font>

Steps
## I. Kernel Configuration
### Device Tree Configuration
Use the device tree below to replace the original cam2 ov13850 device tree description in kernel/arch/arm64/boot/dts/rockchip/OK3588-C-Camera.dtsi.

```shell
//************************************************
//***  CAM2 OV13855 Configuration description  ***
//************************************************

&mipi_dcphy1 {
        status = "okay";
};

&i2c4 {
    status = "okay";
    clock-frequency = <400000>;

    vm149c_1: vm149c@0c {
        compatible = "silicon touch,vm149c";
        status = "disabled";
        reg = <0x0c>;
        rockchip,camera-module-index = <1>;
        rockchip,camera-module-facing = "back";
        };

    cam2_ov13850: cam2_ov13850@10 {
        compatible = "ovti,ov13850";
        status = "disabled";
        reg = <0x10>;

        clocks = <&ext_cam_clk>;
        clock-names = "xvclk";

        pwdn-gpios = <&extio EXTIO_GPIO_P03 GPIO_ACTIVE_HIGH>;
        reset-gpios = <&extio EXTIO_GPIO_P02 GPIO_ACTIVE_HIGH>;
        rockchip,camera-module-index = <1>;
        rockchip,camera-module-facing = "front";
        rockchip,camera-module-name = "forlinx";
        rockchip,camera-module-lens-name = "default"; 
        lens-focus = <&vm149c_1>;

        port {
            cam2_ov13850_out: endpoint {
                remote-endpoint = <&mipi_in_1_ucam2>;
                data-lanes = <1 2 3 4>;
            };
        };
    };

    cam2_dw9763: cam2-dw9763@c {
        compatible = "dongwoon,dw9763";
        status = "okay";
        reg = <0x0c>;
        rockchip,vcm-max-current = <120>;
        rockchip,vcm-start-current = <20>;
        rockchip,vcm-rated-current = <90>;
        rockchip,vcm-step-mode = <3>;
        rockchip,vcm-t-src = <0x20>;
        rockchip,vcm-t-div = <1>;
        rockchip,camera-module-index = <1>;
        rockchip,camera-module-facing = "front";
    };

    cam2_ov13855: cam2-ov13855@36 {
        compatible = "ovti,ov13855";
        status = "okay";
        reg = <0x36>;

        clocks = <&ext_cam_clk>;
        clock-names = "xvclk";

        pwdn-gpios = <&extio EXTIO_GPIO_P03 GPIO_ACTIVE_HIGH>;
        reset-gpios = <&extio EXTIO_GPIO_P02 GPIO_ACTIVE_HIGH>;

        rockchip,camera-module-index = <1>;
        rockchip,camera-module-facing = "front";
        rockchip,camera-module-name = "CMK-OT2016-FV1";
        rockchip,camera-module-lens-name = "default";
        lens-focus = <&cam2_dw9763>;
        port {
            cam2_ov13855_out: endpoint {
            remote-endpoint = <&mipi_in_1_ucam2>;
            data-lanes = <1 2 3 4>;
            };
        };
    };
};

&csi2_dcphy1 {
    status = "okay";
    ports {
        #address-cells = <1>;
        #size-cells = <0>;
        port@0 {
            reg = <0>;
            #address-cells = <1>;
            #size-cells = <0>;
            mipi_in_1_ucam2: endpoint@1 {
                reg = <1>;
                remote-endpoint = <&cam2_ov13855_out>;
                data-lanes = <1 2 3 4>;
            };
        };
        port@1 {
            reg = <1>;
            #address-cells = <1>;
            #size-cells = <0>;
            csidcphy1_out: endpoint@0 {
                reg = <0>;
                remote-endpoint = <&mipi1_csi2_input>;
            };
        };
    };
};

&mipi1_csi2 {
    status = "okay";
    ports {
        #address-cells = <1>;
        #size-cells = <0>;
        port@0 {
            reg = <0>;
            #address-cells = <1>;
            #size-cells = <0>;
            mipi1_csi2_input: endpoint@1 {
                reg = <1>;
                remote-endpoint = <&csidcphy1_out>;
            };
        };
        port@1 {
            reg = <1>;
            #address-cells = <1>;
            #size-cells = <0>;
            mipi1_csi2_output: endpoint@0 {
                reg = <0>;
                remote-endpoint = <&cif_mipi_lvds1>;
            };
        };
    };
};

&rkcif_mipi_lvds1 {
    status = "okay";
    port {
        cif_mipi_lvds1: endpoint {
            remote-endpoint = <&mipi1_csi2_output>;
        };
    };
};

&rkcif_mipi_lvds1_sditf {
    status = "okay";
    port {
        mipi_lvds1_sditf: endpoint {
            remote-endpoint = <&isp0_vir1>;
        };
    };
};

&rkisp0_vir1 {
    status = "okay";
    port {
        #address-cells = <1>;
        #size-cells = <0>;
        isp0_vir1: endpoint@0 {
            reg = <0>;
            remote-endpoint = <&mipi_lvds1_sditf>;
        };
    };
};

```


If the customer wants to test ov13855 on cam1, simply replace the cam1 section in the device tree.

```shell
//************************************************
//***  CAM1 OV13855 Configuration description  ***
//************************************************

&mipi_dcphy0 {
    status = "okay";
};

&rkisp0 {
    status = "okay";
};

&isp0_mmu {
    status = "okay";
};

&i2c3 {
    status = "okay";
    clock-frequency = <400000>;

    vm149c_0: vm149c@0c {
        compatible = "silicon touch,vm149c";
        status = "disabled";
        reg = <0x0c>;
        rockchip,camera-module-index = <0>;
        rockchip,camera-module-facing = "back";
	};

    cam1_ov13850: cam1_ov13850@10 {
        compatible = "ovti,ov13850";
        status = "disabled";
        reg = <0x10>;

        clocks = <&ext_cam_clk>;
        clock-names = "xvclk";

        pwdn-gpios = <&extio EXTIO_GPIO_P01 GPIO_ACTIVE_HIGH>;
        reset-gpios = <&extio EXTIO_GPIO_P00 GPIO_ACTIVE_HIGH>;
        rockchip,camera-module-index = <0>;
        rockchip,camera-module-facing = "back";
        rockchip,camera-module-name = "forlinx";
        rockchip,camera-module-lens-name = "default"; 
	lens-focus = <&vm149c_0>;

        port {
            cam1_ov13850_out: endpoint {
                remote-endpoint = <&mipi_in_0_ucam1>;
                data-lanes = <1 2 3 4>;
            };
        };
    };

    cam1_dw9763: cam1-dw9763@c {
        compatible = "dongwoon,dw9763";
        status = "okay";
        reg = <0x0c>;
        rockchip,vcm-max-current = <120>;
        rockchip,vcm-start-current = <20>;
        rockchip,vcm-rated-current = <90>;
        rockchip,vcm-step-mode = <3>;
        rockchip,vcm-t-src = <0x20>;
        rockchip,vcm-t-div = <1>;
        rockchip,camera-module-index = <0>;
        rockchip,camera-module-facing = "back";
    };

    cam1_ov13855: cam1-ov13855@36 {
        compatible = "ovti,ov13855";
        status = "okay";
        reg = <0x36>;

        clocks = <&ext_cam_clk>;
        clock-names = "xvclk";

        pwdn-gpios = <&extio EXTIO_GPIO_P01 GPIO_ACTIVE_HIGH>;
        reset-gpios = <&extio EXTIO_GPIO_P00 GPIO_ACTIVE_HIGH>;

        rockchip,camera-module-index = <0>;
        rockchip,camera-module-facing = "back";
        rockchip,camera-module-name = "CMK-OT2016-FV1";
        rockchip,camera-module-lens-name = "default";
        lens-focus = <&cam1_dw9763>;
        port {
            cam1_ov13855_out: endpoint {
            remote-endpoint = <&mipi_in_0_ucam1>;
            data-lanes = <1 2 3 4>;
            };
        };
    };
};

&csi2_dcphy0 {
    status = "okay";
    ports {
        #address-cells = <1>;
        #size-cells = <0>;
        port@0 {
            reg = <0>;
            #address-cells = <1>;
            #size-cells = <0>;
            mipi_in_0_ucam1: endpoint@1 {
                reg = <1>;
                remote-endpoint = <&cam1_ov13855_out>;
                data-lanes = <1 2 3 4>;
            };
        };
        port@1 {
            reg = <1>;
            #address-cells = <1>;
            #size-cells = <0>;
            csidcphy0_out: endpoint@0 {
                reg = <0>;
                remote-endpoint = <&mipi0_csi2_input>;
            };
        };
    };
};

&mipi0_csi2 {
    status = "okay";
    ports {
        #address-cells = <1>;
        #size-cells = <0>;
        port@0 {
            reg = <0>;
            #address-cells = <1>;
            #size-cells = <0>;
            mipi0_csi2_input: endpoint@1 {
                reg = <1>;
                remote-endpoint = <&csidcphy0_out>;
            };
        };
        port@1 {
            reg = <1>;
            #address-cells = <1>;
            #size-cells = <0>;
            mipi0_csi2_output: endpoint@0 {
                reg = <0>;
                remote-endpoint = <&cif_mipi_lvds0>;
            };
        };
    };
};

&rkcif_mipi_lvds {
    status = "okay";
    port {
        cif_mipi_lvds0: endpoint {
            remote-endpoint = <&mipi0_csi2_output>;
        };
    };
};

&rkcif_mipi_lvds_sditf {
    status = "okay";
    port {
        mipi_lvds_sditf: endpoint {
            remote-endpoint = <&isp0_vir0>;
        };
    };
};

&rkisp0_vir0 {
    status = "okay";
    port {
        #address-cells = <1>;
        #size-cells = <0>;
        isp0_vir0: endpoint@0 {
            reg = <0>;
            remote-endpoint = <&mipi_lvds_sditf>;
        };
    };
};

```

### Check whether the kernel contains the following configurations,
If not included, it needs to be added.

Configuration file path: kernel/arch/arm64/configs/OK3588-Linux_defconfig

```markdown
CONFIG_VIDEO_OV13855=y
CONFIG_VIDEO_DW9763=y
CONFIG_VIDEO_TECHPOINT=y
```

Replace the original ov13855 driver with the following driver, located at kernel/drivers/media/i2c/ov13855.c.

[ov13855.c](https://forlinx-book.yuque.com/attachments/yuque/0/2026/c/45535139/1779688486114-0567d467-aa24-49d6-a8b4-408c362f99cf.c)


Recompile the kernel image and flash it to the development board

## II. File System
Place the attached iq file ov13855_CMK-OT2016-FV1_default.json in the /etc/iqfiles directory of the development board.
And check whether the rkaiq process is enabled

[ov13855_CMK-OT2016-FV1_default.json](https://forlinx-book.yuque.com/attachments/yuque/0/2026/json/45535139/1779688740788-3dae1266-f1d5-4857-a81f-1497c59ea9bd.json)

```plain
forlinx@ok3588:~$ ps -ef |grep -i 3a
root         293       1  0 13:38 ?        00:00:00 /bin/sh -c /usr/bin/rkaiq_3A_server 2>&1 | logger -t rkaiq_3A
root         295     293  3 13:38 ?        00:00:44 /usr/bin/rkaiq_3A_server
root         296     293  0 13:38 ?        00:00:00 logger -t rkaiq_3A
forlinx     1866    1689  0 14:00 pts/0    00:00:00 grep --color=auto -i 3a
```

<font style="color:#DF2A3F;"></font>

## III. Camera Test
1. View Device Nodes

```plain
v4l2-ctl --list-devices
```

This paragraph should be included in the printout after executing the command.

```plain
rkisp_mainpath (platform:rkisp0-vir0):
        /dev/video55
        /dev/video56
        /dev/video57
        /dev/video58
        /dev/video59
        /dev/video60
        /dev/video61
        /dev/media5

rkisp_mainpath (platform:rkisp0-vir1):
        /dev/video64
        /dev/video65
        /dev/video66
        /dev/video67
        /dev/video68
        /dev/video69
        /dev/video70
        /dev/media6

```

The cam2 interface uses rkisp0-vir1 as the ISP, so the node after rkisp is /dev/video64.

The following operations use /dev/video64 as an example.

2. Check the formats and resolutions supported by the camera

```shell
forlinx@ok3588:~$ v4l2-ctl --list-formats-ext -d /dev/video64
ioctl: VIDIOC_ENUM_FMT
        Type: Video Capture Multiplanar

        [0]: 'UYVY' (UYVY 4:2:2)
                Size: Stepwise 32x32 - 4224x3136 with step 8/8
        [1]: 'NV16' (Y/CbCr 4:2:2)
                Size: Stepwise 32x32 - 4224x3136 with step 8/8
        [2]: 'NV61' (Y/CrCb 4:2:2)
                Size: Stepwise 32x32 - 4224x3136 with step 8/8
        [3]: 'NV21' (Y/CrCb 4:2:0)
                Size: Stepwise 32x32 - 4224x3136 with step 8/8
        [4]: 'NV12' (Y/CbCr 4:2:0)
                Size: Stepwise 32x32 - 4224x3136 with step 8/8
        [5]: 'NM21' (Y/CrCb 4:2:0 (N-C))
                Size: Stepwise 32x32 - 4224x3136 with step 8/8
        [6]: 'NM12' (Y/CbCr 4:2:0 (N-C))
                Size: Stepwise 32x32 - 4224x3136 with step 8/8

```

3. Camera Preview

```shell
gst-launch-1.0 v4l2src device=/dev/video64 ! video/x-raw,format=NV12,width=4224,height=3136,framerate=30/1 ! autovideoconvert ! autovideosink
```

```shell
root@ok3588:~# sudo su -l forlinx
forlinx@ok3588:~$ export DISPLAY=:0.0
forlinx@ok3588:~$
forlinx@ok3588:~$ gst-launch-1.0 v4l2src device=/dev/video64 ! video/x-raw,format=NV12,width=4224,height=3136,framerate=30/1 ! autovideoconvert ! autovideosink
[   90.225850] dw9763 4-000c: cmd 0x80685600 not supported
Setting pipeline to PAUSED ...
Pipeline is live and does not need PREROLL ...
Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
New clock: GstSystemClock
[   91.140697] rockchip-mipi-csi2 fdd20000.mipi1-csi2: stream on, src_sd: 00000000a6deb948, sd_name:rockchip-csi2-dphy1
[   91.140706] rockchip-mipi-csi2 fdd20000.mipi1-csi2: stream ON
Redistribute latency...
^Chandling interrupt.
Interrupt: Stopping pipeline ...
Execution ended after 0:00:31.465119829
Setting pipeline to NULL ...
[  122.631431] rockchip-mipi-csi2 fdd20000.mipi1-csi2: stream off, src_sd: 00000000a6deb948, sd_name:rockchip-csi2-dphy1
[  122.631458] rockchip-mipi-csi2 fdd20000.mipi1-csi2: stream OFF
Freeing pipeline ...

```
