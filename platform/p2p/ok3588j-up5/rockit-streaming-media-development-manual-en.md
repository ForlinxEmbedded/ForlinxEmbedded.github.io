# Rockit Media Development Manual

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/04/2026 | V1.0 | Initial release |

## Overview

Rockit is Rockchip’s multimedia application development platform based on the Rockchip Media Process Interface (RK MPI). It abstracts chip-specific hardware processing and provides interfaces for video capture, H.264/H.265/JPEG encoding and decoding, display, image preprocessing (cropping, scaling, and rotation), AI processing, audio capture and output, and audio encoding and decoding.

**System Architecture:**

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799920370_34217639_5b93_404e_886c_532db8c3feb1.png)

- **Application layer:** User applications built on RK MPI and other driver interfaces.
- **RK MPI layer:** Abstracts the hardware and exposes common media processing APIs.
- **Operating system adaptation layer:** Exposes driver interfaces for Rockchip hardware modules.
- **Operating system layer:** Linux or Android.
- **Hardware layer:** Rockchip hardware peripherals.

This manual presents Rockit video development examples on the OK3588-UP5 platform. The default file system includes the Rockit libraries. The following table summarizes the examples and test results.

| Case Name | Case Description | Module Used | Test Result |
| --- | --- | --- | --- |
| mpi_camera_display | Captures image data from the camera, processes it through VPSS, and finally displays it on the screen. | ov13855 | 4224 × 3136 at 30 fps |
| mpi_multi_camera_display | Uses TP2815 to capture image data from four cameras, stitches it, and displays it on the screen. | FIT-MIPI-4ACAM | 1920 × 1080 at 25 fps |
| mpi_decode_display | Decodes a local video and displays it on the screen, supporting H264 or H265 decoding. | / | 1920 × 1080 at 30 fps |
| mpi_encode_display | Displays data captured by the camera while encoding it as H264 or H265 and saving it to a local file. | / | 1024 × 600 at 30 fps |
| mpi_encode_rtsp_push | Encodes data captured by the camera and then pushes an RTSP stream. | ov13855 | 1024 × 600 at 30 fps |
| mpi_rtsp_pull_decode | Obtains video stream data from a network camera, decodes it, and displays it on the screen. | Mingchuangda network camera | 2560 × 1440 at 30 fps |
| mpi_osd_rtsp_push | Overlays a timestamp on VI input video while performing local display and RTSP push streaming | ov13855 | 1024 × 600 at 30 fps |

## Preparation

Install the OK3588-UP5 cross-compilation toolchain on the virtual machine. Toolchain archive: **User Materials/2-Images and Source Code/1-Source Code/Cross Compilation Toolchain/aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz**.

Copy the archive to `/home/forlinx/` on the development host and extract it:

```bash
forlinx@ubuntu:~$ tar -zvxf aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz
```

## 1. Camera Capture and Display (`mpi_camera_display`)

### 1.1 Program Overview

mpi_camera_display is a real-time camera preview program based on Rockit MPI. It builds a VI, VPSS, and VO hardware pipeline and outputs camera-captured images to the display screen after real-time scaling.

### 1.2 Program Workflow

![Flowchart: camera preview pipeline from sensor capture to display](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799920461_3610eef8_c5d0_445e_a1ac_88b847d26c2f.jpg)

This program implements a complete hardware preview pipeline from camera capture to screen display. After the main thread initializes the MPI system, it creates the VI camera capture channel, VPSS image processing channel, and VO display channel in sequence. The three modules are bound with RK_MPI_SYS_Bind to form a hardware pipeline. After VI starts receiving the stream, video frames automatically flow through VPSS (the actual hardware is RGA) for processing and are displayed on the screen.

### 1.3 Program Test

Copy the executable from the program’s `bin` directory to a directory on the development board. This test uses an OV13855 camera. Before testing, connect the display to the appropriate interface and enable it in the U-Boot display selection menu. **For display selection, see the screen switching section of the user manual (02_Quick Boot Startup).** In that directory, run the following command to list the available options.

```bash
root@OK3588-UP5-buildroot:~# ./mpi_camera_display --help
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799920637_ca1fff0d_37a5_4555_a700_f6e0c660ebb3.png)

**Parameter Descriptions:**

- `-d`: VI device number.

```plain
The VI device number corresponds one-to-one with the camera-module-index value of the sensor connection property in the dts configuration. In this SDK, the rockchip,camera-module-index property in the ov13855 camera device tree node is set to 0.
```

- `-I`: VI channel number: 0 = mainpath (default), 1 = selfpath.

| Device Node | Name | Maximum Output | Supported Output Formats |
| --- | --- | --- | --- |
| /dev/video44 | rkisp_mainpath | 4672*3504, supports up to 8x scaling | NV12/NV16/UYVY |
| /dev/video45 | rkisp_selfpath | 1920x1080, supports up to 8x scaling | NV12/NV16/UYVY |
| /dev/video46 | rkisp_fbcpath | fbc output, sensor maximum resolution | AFBC |

These resolution limits apply to a single ISP. The RK3588 can combine the output of two ISPs, allowing rkisp_mainpath to support resolutions up to 8064 × 6048.

**Note: Device node assignments may vary. Use `media-ctl` to identify the corresponding nodes.**

- `-l`: VO layer number, default: 0.

OK3588-UP5 layer assignment is as follows:

| VP Node | Layer Used | Layer Number |
| --- | --- | --- |
| VP0 | ROCKCHIP_VOP2_CLUSTER0 | 0 |
|  | ROCKCHIP_VOP2_ESMART0 | 4 |
| VP1 | ROCKCHIP_VOP2_CLUSTER1 | 1 |
|  | ROCKCHIP_VOP2_ESMART1 | 5 |
| VP2 | ROCKCHIP_VOP2_CLUSTER2 | 2 |
|  | ROCKCHIP_VOP2_ESMART2 | 6 |
| VP3 | ROCKCHIP_VOP2_CLUSTER3 | 3 |
|  | ROCKCHIP_VOP2_ESMART3 | 7 |

- `-o`: VO device number, default: 0.

Run the following command to identify the device number:

```bash
root@OK3588-UP5-buildroot:~# grep -A2 "Video Port" /sys/kernel/debug/dri/0/summary
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799920715_825bd458_f63f_468c_adaf_c6ba4d224dc2.png)

VO device numbering starts at 0 and follows the display order. DSI-1 corresponds to interface P12 and DSI-2 corresponds to interface P11.

- `-t`: VO output interface type (default: 2, MIPI display).

| Display Interface Name | Type ID |
| --- | --- |
| LCD | 0 |
| LVDS | 1 |
| MIPI | 2 |
| EDP | 3 |
| HDMI | 4 |
| DP | 5 |
| MIPI1 | 6 |
| EDP1 | 7 |
| HDMI1 | 8 |
| DP1 | 9 |

For a MIPI display, use ID 2 for P12 or ID 6 for P11.

- `--iw`: camera input width, default: 1920.
- `--ih`: camera input height, default: 1080.
- `--ow`: screen output width, default: 1024.
- `--oh`: screen output height, default: 600.

Run the following command to capture and display video. Press Ctrl+C to stop.

```bash
root@OK3588-UP5-buildroot:~# ./mpi_camera_display --iw 4224 --ih 3136 --ow 1024 --oh 600 -d 0 -I 0 -m 0 -p 0 -l 2 -o 2 -t 2 -f 30
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799920860_eab0a984_d96e_42db_bf6f_b736c71bf16c.png)

### 1.4 Program Compilation

Copy the `forlinx_rockit_demo` directory to the virtual machine. This example uses `/home/forlinx/work`.

Change to the `forlinx_rockit_demo/mpi_camera_display` directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799920936_af28228a_d7aa_4525_88ae_3f71f1b34d49.png)

Open the `Makefile` and update its configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799921008_12dc8751_4d1a_42ed_aa3b_bb6846fd0d0c.png)

Set `TOOLCHAIN_DIR` to the cross-compilation toolchain path.

Save the file and run `make` in the current directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799921208_ee0463c9_fdac_4dd3_ac1b_54e205117885.png)

## 2. Multi-Camera Display (`mpi_multi_camera_display`)

### 2.1 Program Overview

mpi_multi_camera_display captures video from up to four cameras concurrently and displays it in a 2 × 2 split-screen layout using Rockit MPI.

### 2.2 Program Workflow

![Flowchart: multi-camera capture and 2x2 display pipeline](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799921307_87c697d6_aa3e_4fb9_bb0d_bc51efe48093.jpg)

The main thread initializes MPI, creates a VI capture channel and a dedicated VPSS channel for each camera specified on the command line, and binds each VPSS channel to a separate VO channel. Display area coordinates form the 2 × 2 layout, enabling multiple video streams on a single VO layer.

### 2.3 Program Test

Copy the executable from the program’s `bin` directory to a directory on the development board. This test uses the FIT-MIPI-4ACAM four-channel analog-to-MIPI module. Before testing, connect the display to the appropriate interface and enable it in the U-Boot display selection menu. **For display selection, see the screen switching section of the user manual (02_Quick Boot Startup).** In that directory, run the following command to list the available options.

```bash
root@OK3588-UP5-buildroot:~# ./mpi_multi_camera_display --help
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799921409_9dd283c3_ad76_4f5d_aa82_64453a93fe58.png)

**Parameter Descriptions:**

- `-d`: /dev/video device list.

```plain
This parameter corresponds to the four video device nodes output by the FIT-MIPI-4ACAM module. If the module is plugged into P33, the corresponding device nodes are /dev/video0, /dev/video1, /dev/video2, and /dev/video3, namely 0, 1, 2, and 3.
```

- `-m`: Horizontal mirroring: 0 = disabled, 1 = enabled (default: 0).

```plain
This parameter is used to set horizontal mirroring, using the RGA hardware.
```

- `-p`: Vertical flip: 0 = disabled, 1 = enabled (default: 0).

```plain
This parameter is used to set vertical flipping, using the RGA hardware.
```

- `-f`: Display frame rate (default: 30 fps).
- `-l`: VO layer number, default: 0.

OK3588-UP5 layer assignment is as follows:

| VP Node | Layer Used | Layer Number |
| --- | --- | --- |
| VP0 | ROCKCHIP_VOP2_CLUSTER0 | 0 |
|  | ROCKCHIP_VOP2_ESMART0 | 4 |
| VP1 | ROCKCHIP_VOP2_CLUSTER1 | 1 |
|  | ROCKCHIP_VOP2_ESMART1 | 5 |
| VP2 | ROCKCHIP_VOP2_CLUSTER2 | 2 |
|  | ROCKCHIP_VOP2_ESMART2 | 6 |
| VP3 | ROCKCHIP_VOP2_CLUSTER3 | 3 |
|  | ROCKCHIP_VOP2_ESMART3 | 7 |

- `-o`: VO device number, default: 0.

Run the following command to identify the device number:

```bash
root@OK3588-UP5-buildroot:~# grep -A2 "Video Port" /sys/kernel/debug/dri/0/summary
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799920715_825bd458_f63f_468c_adaf_c6ba4d224dc2.png)

VO device numbering starts at 0 and follows the display order. DSI-1 corresponds to interface P12 and DSI-2 corresponds to interface P11.

- `-t`: VO output interface type (default: 2, MIPI display).

| Display Interface Name | Type ID |
| --- | --- |
| LCD | 0 |
| LVDS | 1 |
| MIPI | 2 |
| EDP | 3 |
| HDMI | 4 |
| DP | 5 |
| MIPI1 | 6 |
| EDP1 | 7 |
| HDMI1 | 8 |
| DP1 | 9 |

For a MIPI display, use ID 2 for P12 or ID 6 for P11.

- `--iw`: camera input width, default: 1920.
- `--ih`: camera input height, default: 1080.
- `--ow`: screen output width, default: 1024.
- `--oh`: screen output height, default: 600.

Add the following to arch/arm64/boot/dts/rockchip/OK3588-UP5-Camera.dtsi:

1. Add a TP2815 node at the end of &i2c6:

```plain
&i2c6 {

    /** Add TP2815**/
        tp2815: tp2815@44 {
        compatible = "techpoint,tp2815";
        status = "okay";
        reg = <0x44>;
        clocks = <&ext_cam_clk>;
        clock-names = "xvclk";
        xvclk_freq = <24000000>;
    power-domains = <&power RK3588_PD_VI>;
        power-gpios = <&extio EXTIO_GPIO_P05 GPIO_ACTIVE_HIGH>;
        reset-gpios = <&extio EXTIO_GPIO_P06 GPIO_ACTIVE_LOW>;
    avdd-supply = <&vcc1_2v8>;
    dovdd-supply = <&vcc1v8_cam>;
    dvdd-supply = <&vcc1v2_c1>;
        rockchip,camera-module-index = <0>;
        rockchip,camera-module-facing = "back";
        rockchip,camera-module-name = "default";
        rockchip,camera-module-lens-name = "default";

        port {
            tp2815_out0: endpoint {
                remote-endpoint = <&mipi_dphy0_in_tp2815>;
                data-lanes = <1 2 3 4>;
            };
        };
    };
};

```

2. Add an endpoint under port@0 of &csi2_dcphy0:

```plain
&csi2_dcphy0 {
    status = "okay";
    ports {
        #address-cells = <1>;
        #size-cells = <0>;
        port@0 {
            reg = <0>;
            #address-cells = <1>;
            #size-cells = <0>;
            mipi_in_0_ucam1_ov13855: endpoint@1 {
                reg = <1>;
                remote-endpoint = <&cam1_ov13855_out>;
                data-lanes = <1 2 3 4>;
            };

        mipi_in_0_ucam1_ov13850: endpoint@2 {
        reg = <2>;
        remote-endpoint = <&cam1_ov13850_out>;
        data-lanes = <1 2 3 4>;

        };

        // Add the endpoint pointing to TP2815
            mipi_dphy0_in_tp2815: endpoint@3 {
                reg = <3>;
                remote-endpoint = <&tp2815_out0>;
                data-lanes = <1 2 3 4>;
            };
        };

    };
};
```

Add the following line to the arch/arm64/configs/OK3588-UP5-linux_defconfig file:

```plain
CONFIG_VIDEO_TECHPOINT=y
```

Run the following command to capture and display video. Press Ctrl+C to stop.

```bash
root@OK3588-UP5-buildroot:~# ./mpi_multi_camera_display -d 0,1,2,3 --iw 1920 --ih 1080 --ow 1024 --oh 600 -m 0 -p 0 -l 2 -o 2 -t 2 -f 25
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799921560_a7c69426_67e9_4635_b4f0_e760337de363.png)

### 2.4 Program Compilation

Copy the `forlinx_rockit_demo` directory to the virtual machine. This example uses `/home/forlinx/work`.

Change to the `forlinx_rockit_demo/mpi_multi_camera_display` directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799921716_34ae2134_9533_456c_8691_adeb0138857f.png)

Open the `Makefile` and update its configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799921815_099b2641_f2ab_4494_b21d_17c073098bf6.png)

Set `TOOLCHAIN_DIR` to the cross-compilation toolchain path.

Save the file and run `make` in the current directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799922305_8493836e_683b_44d5_9907_d23031f7e2e4.png)

## 3. Video Decoding and Display (`mpi_decode_display`)

### 3.1 Program Overview

mpi_decode_display uses Rockit MPI to decode local H.264/H.265 raw video streams in hardware and display the decoded frames.

### 3.2 Program Workflow

![Flowchart: local-file decode and display pipeline](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799923416_afabd97c_6ada_4001_89e5_2d5f1ca90e46.jpg)

The main thread initializes MPI and creates VDEC, VPSS, and VO channels. RK_MPI_SYS_Bind connects the modules into a hardware pipeline. A worker thread reads NAL units from the file and submits them through RK_MPI_VDEC_SendStream. Decoded frames pass through VPSS and are displayed by VO.

### 3.3 Program Test

Copy the executable from the program’s `bin` directory and the video files under video to a directory on the development board. Before testing, connect the display to the appropriate interface and enable it in the U-Boot display selection menu. **For display selection, see the screen switching section of the user manual (02_Quick Boot Startup).** In that directory, run the following command to list the available options.

```bash
root@OK3588-UP5-buildroot:~# ./mpi_decode_display --help
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799923666_a568d00b_4e94_461a_8439_d17db6a2c244.png)

**Parameter Descriptions:**

- `-w`: screen output width, default: 1024.
- `-h`: screen output height, default: 600.
- `-m`: Horizontal mirroring: 0 = disabled, 1 = enabled (default: 0).

```plain
This parameter is used to set horizontal mirroring, using the RGA hardware.
```

- `-p`: Vertical flip: 0 = disabled, 1 = enabled (default: 0).

```plain
This parameter is used to set vertical flipping, using the RGA hardware.
```

- `-f`: Display frame rate (default: 30 fps).
- `-l`: VO layer number, default: 0.

OK3588-UP5 layer assignment is as follows:

| VP Node | Layer Used | Layer Number |
| --- | --- | --- |
| VP0 | ROCKCHIP_VOP2_CLUSTER0 | 0 |
|  | ROCKCHIP_VOP2_ESMART0 | 4 |
| VP1 | ROCKCHIP_VOP2_CLUSTER1 | 1 |
|  | ROCKCHIP_VOP2_ESMART1 | 5 |
| VP2 | ROCKCHIP_VOP2_CLUSTER2 | 2 |
|  | ROCKCHIP_VOP2_ESMART2 | 6 |
| VP3 | ROCKCHIP_VOP2_CLUSTER3 | 3 |
|  | ROCKCHIP_VOP2_ESMART3 | 7 |

- `-o`: VO device number, default: 0.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799920715_825bd458_f63f_468c_adaf_c6ba4d224dc2.png)

VO device numbering starts at 0 and follows the display order. DSI-1 corresponds to interface P12 and DSI-2 corresponds to interface P11.

- `-t`: VO output interface type (default: 2, MIPI display).

| Display Interface Name | Type ID |
| --- | --- |
| LCD | 0 |
| LVDS | 1 |
| MIPI | 2 |
| EDP | 3 |
| HDMI | 4 |
| DP | 5 |
| MIPI1 | 6 |
| EDP1 | 7 |
| HDMI1 | 8 |
| DP1 | 9 |

For a MIPI display, use ID 2 for P12 or ID 6 for P11.

- `-v`: Video codec: H.264 or H.265 (default: H.264).
- `--if`: input video file.

Run the following command to play the video. Press Ctrl+C to stop.

Play an H.264 video:

```bash
root@OK3588-UP5-buildroot:~# ./mpi_decode_display --ifile ../video/output.h264 -v H264 -w 1024 -h 600 -m 0 -p 0 -l 2 -o 2 -t 2 -f 30
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799923837_abec2478_d26f_4063_873e_f00d0a9cf067.png)

Play an H.265 video:

```bash
root@OK3588-UP5-buildroot:~# ./mpi_decode_display --ifile ../video/output.h265 -v H265 -w 1024 -h 600 -m 0 -p 0 -l 2 -o 2 -t 2 -f 30
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799923958_20e55864_6b33_479e_b1d2_d1836e071b41.png)

### 3.4 Program Compilation

Copy the `forlinx_rockit_demo` directory to the virtual machine. This example uses `/home/forlinx/work`.

Change to the `forlinx_rockit_demo/mpi_decode_display` directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799924109_abe77276_d868_4e63_ad72_ecccd8b91bc0.png)

The video folder contains test videos. output.h264 is H.264 video data with a resolution of 1920 × 1080 and a frame rate of 30 fps. output.h265 is H.265 video data with a resolution of 1920 × 1080 and a frame rate of 30 fps.

Open the `Makefile` and update its configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799924192_fbf4e0d4_c6b4_4ddc_8803_e17b167c3786.png)

Set `TOOLCHAIN_DIR` to the cross-compilation toolchain path.

Save the file and run `make` in the current directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799924335_ac5495c1_a5ea_41a3_8abe_50626fff1d1b.png)

## 4. Video Encoding and Display (`mpi_encode_display`)

### 4.1 Program Overview

mpi_encode_display provides real-time camera preview and simultaneous hardware H.264/H.265 encoding to a local file using Rockit MPI.

### 4.2 Program Workflow

![Flowchart: video capture with display and file-saving branches](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799924687_a6b1e2c9_0450_4268_bbfe_b366863eafb1.jpg)

After initializing MPI, the main thread creates VI and VPSS channels. The VPSS output is split into two hardware paths: VPSS is bound to VO through RK_MPI_SYS_Bind for preview and to VENC for encoding. A worker thread writes encoded data to a local file.

### 4.3 Program Test

Copy the executable from the program’s `bin` directory to a directory on the development board. This test uses an OV13855 camera. Before testing, connect the display to the appropriate interface and enable it in the U-Boot display selection menu. **For display selection, see the screen switching section of the user manual (02_Quick Boot Startup).** In that directory, run the following command to list the available options.

```bash
root@OK3588-UP5-buildroot:~# ./mpi_encode_display --help
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799924823_dbdcfd44_6614_4ca7_9a53_c5c8e4251cdd.png)

- `-d`: VI device number.

```plain
The VI device number corresponds one-to-one with the camera-module-index value of the sensor connection property in the dts configuration. In this SDK, the rockchip,camera-module-index property in the ov13855 camera device tree node is set to 0.
```

- `-I`: VI channel number: 0 = mainpath (default), 1 = selfpath.

| Device Node | Name | Maximum Output | Supported Output Formats |
| --- | --- | --- | --- |
| /dev/video44 | rkisp_mainpath | 4672*3504, supports up to 8x scaling | NV12/NV16/UYVY |
| /dev/video45 | rkisp_selfpath | 1920x1080, supports up to 8x scaling | NV12/NV16/UYVY |
| /dev/video46 | rkisp_fbcpath | fbc output, sensor maximum resolution | AFBC |

These resolution limits apply to a single ISP. The RK3588 can combine the output of two ISPs, allowing rkisp_mainpath to support resolutions up to 8064 × 6048.

**Note: Device node assignments may vary. Use `media-ctl` to identify the corresponding nodes.**

- `-w`: screen output width, default: 1024.
- `-h`: screen output height, default: 600.
- `-m`: Horizontal mirroring: 0 = disabled, 1 = enabled (default: 0).

```plain
This parameter is used to set horizontal mirroring, using the RGA hardware.
```

- `-p`: Vertical flip: 0 = disabled, 1 = enabled (default: 0).

```plain
This parameter is used to set vertical flipping, using the RGA hardware.
```

- `-l`: VO layer number, default: 0.

OK3588-UP5 layer assignment is as follows:

| VP Node | Layer Used | Layer Number |
| --- | --- | --- |
| VP0 | ROCKCHIP_VOP2_CLUSTER0 | 0 |
|  | ROCKCHIP_VOP2_ESMART0 | 4 |
| VP1 | ROCKCHIP_VOP2_CLUSTER1 | 1 |
|  | ROCKCHIP_VOP2_ESMART1 | 5 |
| VP2 | ROCKCHIP_VOP2_CLUSTER2 | 2 |
|  | ROCKCHIP_VOP2_ESMART2 | 6 |
| VP3 | ROCKCHIP_VOP2_CLUSTER3 | 3 |
|  | ROCKCHIP_VOP2_ESMART3 | 7 |

- `-o`: VO device number, default: 0.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799920715_825bd458_f63f_468c_adaf_c6ba4d224dc2.png)

VO device numbering starts at 0 and follows the display order. DSI-1 corresponds to interface P12 and DSI-2 corresponds to interface P11.

- `-t`: VO output interface type (default: 2, MIPI display).

| Display Interface Name | Type ID |
| --- | --- |
| LCD | 0 |
| LVDS | 1 |
| MIPI | 2 |
| EDP | 3 |
| HDMI | 4 |
| DP | 5 |
| MIPI1 | 6 |
| EDP1 | 7 |
| HDMI1 | 8 |
| DP1 | 9 |

For a MIPI display, use ID 2 for P12 or ID 6 for P11.

- `-v`: Video codec: H.264 or H.265 (default: H.264).
- `--ofile`: Output filename.

Encode and save an H.264 video:

```bash
root@OK3588-UP5-buildroot:~# ./mpi_encode_display  --ofile output.h264 -v H264 -d 0 -I 0 -w 1024 -h 600 -m 0 -p 0 -l 2 -o 2 -t 2
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799924962_f4ff8466_454b_4e21_a357_6b3aa17d27da.png)

Play the generated H.264 file:

```bash
root@OK3588-UP5-buildroot:~# gst-play-1.0 output.h264
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799925063_efd22189_aedb_4842_82f8_3eda75a8ca55.png)

Encode and save an H.265 video:

```bash
root@OK3588-UP5-buildroot:~# ./mpi_encode_display  --ofile output.h265 -v H265 -d 0 -I 0 -w 1024 -h 600 -m 0 -p 0 -l 2 -o 2 -t 2
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799925307_7d0c5ae0_b4cd_4b84_a24e_0c68374916d0.png)

Play the generated H.265 file:

```bash
root@OK3588-UP5-buildroot:~# gst-play-1.0 output.h265
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799925423_b331493a_30fa_4c9d_bbca_c8a97a0b618a.png)

### 4.4 Program Compilation

Copy the `forlinx_rockit_demo` directory to the virtual machine. This example uses `/home/forlinx/work`.

Change to the `forlinx_rockit_demo/mpi_encode_display` directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799925496_8ddae3ca_bca0_4983_898b_3ca3b32434be.png)

Open the `Makefile` and update its configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799925647_4dd008bd_c89c_4a9f_9359_a306b60df92b.png)

Set `TOOLCHAIN_DIR` to the cross-compilation toolchain path.

Save the file and run `make` in the current directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799925728_71aa80ad_beb4_4ded_8bc3_63cc26f09228.png)

## 5. RTSP Encoding and Stream Transmission (`mpi_encode_rtsp_push`)

### 5.1 Program Overview

mpi_encode_rtsp_push previews camera video locally and transmits an encoded RTSP stream through the ZLMediaKit C API. Clients can receive the stream using VLC or GStreamer.

### 5.2 Program Workflow

![Flowchart: video capture with display and RTSP push branches](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799925807_127cf9ee_6a5e_49e8_b8cc_d649e6571299.jpg)

After initializing MPI, the main thread creates VI and VPSS channels. VPSS feeds both VO for local preview and VENC for hardware encoding. A worker thread retrieves encoded H.264 frames from VENC, submits them to the ZLMediaKit media source, and publishes the RTSP stream.

### 5.3 Program Test

Copy the executable from the program’s `bin` directory to a directory on the development board. This test uses an OV13855 camera. Before testing, connect the display to the appropriate interface and enable it in the U-Boot display selection menu. **For display selection, see the screen switching section of the user manual (02_Quick Boot Startup).** In that directory, run the following command to list the available options.

```bash
root@OK3588-UP5-buildroot:~# ./mpi_encode_rtsp_push --help
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799925950_275532d3_86a3_454c_8f8e_601eb283e94a.png)

**Parameter Descriptions:**

- `-d`: VI device number.

```plain
The VI device number corresponds one-to-one with the camera-module-index value of the sensor connection property in the dts configuration. In this SDK, the rockchip,camera-module-index property in the ov13855 camera device tree node is set to 0.
```

- `-I`: VI channel number: 0 = mainpath (default), 1 = selfpath.

| Device Node | Name | Maximum Output | Supported Output Formats |
| --- | --- | --- | --- |
| /dev/video44 | rkisp_mainpath | 4672*3504, supports up to 8x scaling | NV12/NV16/UYVY |
| /dev/video45 | rkisp_selfpath | 1920x1080, supports up to 8x scaling | NV12/NV16/UYVY |
| /dev/video46 | rkisp_fbcpath | fbc output, sensor maximum resolution | AFBC |

These resolution limits apply to a single ISP. The RK3588 can combine the output of two ISPs, allowing rkisp_mainpath to support resolutions up to 8064 × 6048.

**Note: Device node assignments may vary. Use `media-ctl` to identify the corresponding nodes.**

- `-w`: screen output width, default: 1024.
- `-h`: screen output height, default: 600.
- `-m`: Horizontal mirroring: 0 = disabled, 1 = enabled (default: 0).

```bash
This parameter is used to set horizontal mirroring, using the RGA hardware.
```

- `-p`: Vertical flip: 0 = disabled, 1 = enabled (default: 0).

```bash
This parameter is used to set vertical flipping, using the RGA hardware.
```

- `-l`: VO layer number, default: 0.

OK3588-UP5 layer assignment is as follows:

| VP Node | Layer Used | Layer Number |
| --- | --- | --- |
| VP0 | ROCKCHIP_VOP2_CLUSTER0 | 0 |
|  | ROCKCHIP_VOP2_ESMART0 | 4 |
| VP1 | ROCKCHIP_VOP2_CLUSTER1 | 1 |
|  | ROCKCHIP_VOP2_ESMART1 | 5 |
| VP2 | ROCKCHIP_VOP2_CLUSTER2 | 2 |
|  | ROCKCHIP_VOP2_ESMART2 | 6 |
| VP3 | ROCKCHIP_VOP2_CLUSTER3 | 3 |
|  | ROCKCHIP_VOP2_ESMART3 | 7 |

- `-o`: VO device number, default: 0.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799920715_825bd458_f63f_468c_adaf_c6ba4d224dc2.png)

VO device numbering starts at 0 and follows the display order. DSI-1 corresponds to interface P12 and DSI-2 corresponds to interface P11.

- `-t`: VO output interface type (default: 2, MIPI display).

| Display Interface Name | Type ID |
| --- | --- |
| LCD | 0 |
| LVDS | 1 |
| MIPI | 2 |
| EDP | 3 |
| HDMI | 4 |
| DP | 5 |
| MIPI1 | 6 |
| EDP1 | 7 |
| HDMI1 | 8 |
| DP1 | 9 |

For a MIPI display, use ID 2 for P12 or ID 6 for P11.

Run the following command to transmit the stream and display the video locally. Press Ctrl+C to stop.

**Note: The stream URL is `rtsp://<development board IP>/live/test`.**

```bash
root@OK3588-UP5-buildroot:~# ./mpi_encode_rtsp_push -d 0 -I 0 -w 1024 -h 600 -m 0 -p 0 -l 2 -o 2 -t 2
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799926072_18e39107_d89f_4892_9f2a_c9d0aab28a5e.png)

On the virtual machine, run the following command to receive the stream:

```bash
forlinx@ubuntu:~$ gst-launch-1.0 rtspsrc location=rtsp://<development board IP>/live/test protocols=tcp latency=30 ! rtph264depay ! h264parse ! avdec_h264 ! videoconvert ! autovideosink
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799926229_9f9592b1_356f_4ab5_be4c_b6d782690f40.png)

If the system reports that h264parse and avdec_h264 are missing, run the following commands to install them:

```bash
forlinx@ubuntu:~$ sudo apt-get update
forlinx@ubuntu:~$ sudo apt-get install gstreamer1.0-plugins-bad
forlinx@ubuntu:~$ sudo apt-get install gstreamer1.0-libav
```

### 5.4 Program Compilation

Copy the `forlinx_rockit_demo` directory to the virtual machine. This example uses `/home/forlinx/work`.

Change to the `forlinx_rockit_demo/mpi_encode_rtsp_push` directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799926345_9c06a284_2504_4309_8eba_4420d21782e0.png)

Open the `Makefile` and update its configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799926541_4bdc2a39_e15d_48cb_9dec_763f949b4986.png)

Set `TOOLCHAIN_DIR` to the cross-compilation toolchain path.

Save the file and run `make` in the current directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799926639_8adb64a1_9f66_4742_a3a0_d997332fe7b8.png)

## 6. RTSP Reception and Decoding (`mpi_rtsp_pull_decode`)

### 6.1 Program Overview

mpi_rtsp_pull_decode receives an RTSP stream from a network camera and displays the hardware-decoded H.264/H.265 video in real time.

### 6.2 Program Workflow

![Flowchart: RTSP stream decode and display pipeline](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799926714_fae3a07e_d2c8_4edc_b18d_2f3cc8cff60e.jpg)

The main thread initializes MPI, creates VDEC, VPSS and VO channels, and binds them. The ZLMediaKit mk_player API connects to the remote RTSP URL. The frame callback allocates MMZ memory, copies each received H.264/H.265 frame, and submits it to RK_MPI_VDEC_SendStream. Decoded frames pass through VPSS to the display.

### 6.3 Program Test

Copy the executable from the program’s `bin` directory to a directory on the development board. This test uses a Mingchuangda network camera. Before testing, connect the display to the appropriate interface and enable it in the U-Boot display selection menu. **For display selection, see the screen switching section of the user manual (02_Quick Boot Startup).** In that directory, run the following command to list the available options.

```bash
root@OK3588-UP5-buildroot:~# ./mpi_rtsp_pull_decode --help
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799926796_fd386aac_3a42_46d1_8955_bcfaf1287fd7.png)

**Parameter Descriptions:**

- `-m`: Horizontal mirroring: 0 = disabled, 1 = enabled (default: 0).

```plain
This parameter is used to set horizontal mirroring, using the RGA hardware.
```

- `-p`: Vertical flip: 0 = disabled, 1 = enabled (default: 0).

```plain
This parameter is used to set vertical flipping, using the RGA hardware.
```

- `-f`: Display frame rate (default: 30 fps).
- `-l`: VO layer number, default: 0.

OK3588-UP5 layer assignment is as follows:

| VP Node | Layer Used | Layer Number |
| --- | --- | --- |
| VP0 | ROCKCHIP_VOP2_CLUSTER0 | 0 |
|  | ROCKCHIP_VOP2_ESMART0 | 4 |
| VP1 | ROCKCHIP_VOP2_CLUSTER1 | 1 |
|  | ROCKCHIP_VOP2_ESMART1 | 5 |
| VP2 | ROCKCHIP_VOP2_CLUSTER2 | 2 |
|  | ROCKCHIP_VOP2_ESMART2 | 6 |
| VP3 | ROCKCHIP_VOP2_CLUSTER3 | 3 |
|  | ROCKCHIP_VOP2_ESMART3 | 7 |

- `-o`: VO device number, default: 0.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799920715_825bd458_f63f_468c_adaf_c6ba4d224dc2.png)

VO device numbering starts at 0 and follows the display order. DSI-1 corresponds to interface P12 and DSI-2 corresponds to interface P11.

- `-t`: VO output interface type (default: 2, MIPI display).

| Display Interface Name | Type ID |
| --- | --- |
| LCD | 0 |
| LVDS | 1 |
| MIPI | 2 |
| EDP | 3 |
| HDMI | 4 |
| DP | 5 |
| MIPI1 | 6 |
| EDP1 | 7 |
| HDMI1 | 8 |
| DP1 | 9 |

For a MIPI display, use ID 2 for P12 or ID 6 for P11.

- `-u`: stream URL.

```plain
This parameter is subject to the specific network camera.
```

- `-v`: Video codec: H.264 or H.265 (default: H.264).
- `--iw`: camera input width, default: 1920.
- `--ih`: camera input height, default: 1080.
- `--ow`: screen output width, default: 1024.
- `--oh`: screen output height, default: 600.

Connect the camera to ETH0 of the development board and set the ETH0 network port to the same network segment as the camera. The camera IP used in this experiment is 192.168.1.117. Set the ETH0 network port IP to 192.168.1.2.

```bash
root@OK3588-UP5-buildroot:~# ifconfig eth0 192.168.1.2
```

Run the following command to receive the stream and display the video. Press Ctrl+C to stop.

```bash
root@OK3588-UP5-buildroot:~# ./mpi_rtsp_pull_decode -u rtsp://admin:@192.168.1.117 --iw 2560 --ih 1440 -ow 1024 -oh 600 -v H265 -m 0 -p 0 -l 2 -o 2 -t 2 -f 30
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799926874_e52eaeb4_e2f6_4a58_8d4a_bdb224312e7d.png)

### 6.4 Program Compilation

Copy the `forlinx_rockit_demo` directory to the virtual machine. This example uses `/home/forlinx/work`.

Change to the `forlinx_rockit_demo/mpi_rtsp_pull_decode` directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799927035_ebbc7ef3_b733_4c57_8be8_0abd73fd4e3b.png)

Open the `Makefile` and update its configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799927191_6365b55e_f0ba_4bc0_8007_a932eb617b7c.png)

Set `TOOLCHAIN_DIR` to the cross-compilation toolchain path.

Save the file and run `make` in the current directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799927262_e095fa13_f1e9_4080_8bd8_a9f7b6bf750e.png)

## 7. OSD Overlay and RTSP Transmission (`mpi_osd_rtsp_push`)

### 7.1 Program Overview

mpi_osd_rtsp_push adds an OSD timestamp to the real-time preview and RTSP stream of mpi_encode_rtsp_push using FreeType.

### 7.2 Program Workflow

![Flowchart: RGN time overlay with display and RTSP push](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799927333_c1ad4ed5_5cae_49b7_adc6_6d7c7ebd0e1e.jpg)

The program attaches an OVERLAY_EX_RGN region to the VPSS channel. A worker thread uses FreeType to render the current system time as white text in an ARGB8888 bitmap and submits it to RGN. VPSS hardware scales the image and overlays the timestamp. The resulting video is sent to VENC for RTSP streaming and VO for local display.

### 7.3 Program Test

Copy the executable from the program’s `bin` directory and the rkipc_en.ttf font file to a directory on the development board. This test uses an OV13855 camera. Before testing, connect the display to the appropriate interface and enable it in the U-Boot display selection menu. **For display selection, see the screen switching section of the user manual (02_Quick Boot Startup).** In that directory, run the following command to list the available options.

```bash
root@OK3588-UP5-buildroot:~# ./mpi_osd_rtsp_push --help
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799927454_96152dc9_f408_4bf0_8991_6eb9e0665126.png)

**Parameter Descriptions:**

- `-d`: VI device number.

```plain
The VI device number corresponds one-to-one with the camera-module-index value of the sensor connection property in the dts configuration. In this SDK, the rockchip,camera-module-index property in the ov13855 camera device tree node is set to 0.
```

- `-I`: VI channel number: 0 = mainpath (default), 1 = selfpath.

| Device Node | Name | Maximum Output | Supported Output Formats |
| --- | --- | --- | --- |
| /dev/video44 | rkisp_mainpath | 4672*3504, supports up to 8x scaling | NV12/NV16/UYVY |
| /dev/video45 | rkisp_selfpath | 1920x1080, supports up to 8x scaling | NV12/NV16/UYVY |
| /dev/video46 | rkisp_fbcpath | fbc output, sensor maximum resolution | AFBC |

These resolution limits apply to a single ISP. The RK3588 can combine the output of two ISPs, allowing rkisp_mainpath to support resolutions up to 8064 × 6048.

**Note: Device node assignments may vary. Use `media-ctl` to identify the corresponding nodes.**

- `-w`: screen output width, default: 1024.
- `-h`: screen output height, default: 600.
- `-m`: Horizontal mirroring: 0 = disabled, 1 = enabled (default: 0).

```plain
This parameter is used to set horizontal mirroring, using the RGA hardware.
```

- `-p`: Vertical flip: 0 = disabled, 1 = enabled (default: 0).

```plain
This parameter is used to set vertical flipping, using the RGA hardware.
```

- `-l`: VO layer number, default: 0.

OK3588-UP5 layer assignment is as follows:

| VP Node | Layer Used | Layer Number |
| --- | --- | --- |
| VP0 | ROCKCHIP_VOP2_CLUSTER0 | 0 |
|  | ROCKCHIP_VOP2_ESMART0 | 4 |
| VP1 | ROCKCHIP_VOP2_CLUSTER1 | 1 |
|  | ROCKCHIP_VOP2_ESMART1 | 5 |
| VP2 | ROCKCHIP_VOP2_CLUSTER2 | 2 |
|  | ROCKCHIP_VOP2_ESMART2 | 6 |
| VP3 | ROCKCHIP_VOP2_CLUSTER3 | 3 |
|  | ROCKCHIP_VOP2_ESMART3 | 7 |

- `-o`: VO device number, default: 0.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799920715_825bd458_f63f_468c_adaf_c6ba4d224dc2.png)

VO device numbering starts at 0 and follows the display order. DSI-1 corresponds to interface P12 and DSI-2 corresponds to interface P11.

- `-t`: VO output interface type (default: 2, MIPI display).

| Display Interface Name | Type ID |
| --- | --- |
| LCD | 0 |
| LVDS | 1 |
| MIPI | 2 |
| EDP | 3 |
| HDMI | 4 |
| DP | 5 |
| MIPI1 | 6 |
| EDP1 | 7 |
| HDMI1 | 8 |
| DP1 | 9 |

For a MIPI display, use ID 2 for P12 or ID 6 for P11.

Run the following command to transmit the stream and display the video locally. Press Ctrl+C to stop.

**Note: The stream URL is `rtsp://<development board IP>/live/test`.**

```bash
root@OK3588-UP5-buildroot:~# ./mpi_osd_rtsp_push -d 0 -I 0 -w 1024 -h 600 -m 0 -p 0 -l 2 -o 2 -t 2
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799927605_c0be2ce6_f377_4f83_84a5_b53c17fc087f.png)

On the virtual machine, run the following command to receive the stream:

```bash
forlinx@ubuntu:~$ gst-launch-1.0 rtspsrc location=rtsp://<development board IP>/live/test protocols=tcp latency=30 ! rtph264depay ! h264parse ! avdec_h264 ! videoconvert ! autovideosink
```

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799927748_a26affb4_5ff1_42e3_880d_90ff8dc39d6f.png)

### 7.4 Program Compilation

Copy the `forlinx_rockit_demo` directory to the virtual machine. This example uses `/home/forlinx/work`.

Change to the `forlinx_rockit_demo/mpi_osd_rtsp_push` directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799927881_2afd6df7_b609_4728_88b8_bb79e2fad246.png)

The rkipc_en.ttf file is a font file.

Open the `Makefile` and update its configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799927962_0492b9d8_b09c_4297_93be_df75c28f3046.png)

Set `TOOLCHAIN_DIR` to the cross-compilation toolchain path.

Save the file and run `make` in the current directory.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/rockit-streaming-media-development-manual-en/1796799928051_f6826930_2635_409b_8e0c_97170d548095.png)
