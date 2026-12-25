# Video Streaming Test Manual

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This manual applies to Linux 6.1.141 on the Forlinx OK3588-UP5 platform. Adapt the examples as necessary for other platforms.

## Revision History

| Date | Manual Version | SoM Version | Carrier Board Version | Revision History |
| :---: | :---: | :---: | :---: | --- |
| 23/04/2026 | V1.0 | V1.1 | V1.2 and later | Initial release |

## Overview

This manual describes RTSP video streaming tests on the OK3588-UP5 development board, including camera capture, stream transmission, reception, decoding, and display.

## Intended Readers

This manual is intended for software developers.

## Preparation

### Development Environment

Host development environment: VMware 17.0.0, Ubuntu 22.04.3 LTS

U-Boot version: U-Boot 2017.09-g643df32e

Kernel version: Linux 6.1.141

Board operating system: Linux 6.1.141 + buildroot

### Source Path

Archive path: `User Materials\5-Examples and Patches\rtsp_demos\mediamtx_v1.10.0_linux_arm64v8.tar.gz`

## 1. OV13855 Camera Streaming from Board to Virtual Machine

### 1.1 Test Overview

The development board captures camera video in real time and sends it via RTSP to the Ubuntu client for decoding and playback. The OK3588 is the video source; Ubuntu is the receiver.

Copy mediamtx_v1.10.0_linux_arm64v8.tar.gz to a directory on the development board and connect the OV13855 camera to connector P33 on the carrier board (device node /dev/video44). Ensure that the development board and virtual machine are on the same network segment.

**Note: Enable `BR2_PACKAGE_GST1_RTSP_SERVER=y` in Buildroot, rebuild the file system, and reflash it. Otherwise, the rtspclientsink plugin will not be available on the development board.**

Steps:

1. In `OK3588-linux-source/buildroot/configs/rockchip/multimedia/gst`, open `video.config` with `vi`.

Append `BR2_PACKAGE_GST1_RTSP_SERVER=y` to the file.

2. Delete the prebuilt rootfs.ext4 image under the OK3588-linux-source/prebuilts/forlinx/rk3576/buildroot path
3. Rebuild using `./build.sh`.

### 1.2 Development Board Commands

1. Use the file User Materials/5-Examples and Patches/rtsp_demos/mediamtx_v1.10.0_linux_arm64v8.tar.gz, or download mediamtx_v1.10.0_linux_arm64v8.tar.gz

```plain
wget https://github.com/bluenviron/mediamtx/releases/download/v1.10.0/mediamtx_v1.10.0_linux_arm64v8.tar.gz
```

2. Extract mediamtx_v1.10.0_linux_arm64v8.tar.gz

```bash
root@OK3588-UP5-buildroot:~# tar -xvf mediamtx_v1.10.0_linux_arm64v8.tar.gz -C ./
mediamtx
mediamtx.yml
LICENSE
root@OK3588-UP5-buildroot:~# ls
LICENSE  mediamtx  mediamtx.yml  mediamtx_v1.10.0_linux_arm64v8.tar.gz
```

3. Run the mediamtx service in the background

```bash
root@OK3588-UP5-buildroot:~# ./mediamtx &
[1] 1318
root@OK3588-UP5-buildroot:~# 2026/04/27 09:43:05 INF MediaMTX v1.10.0
2026/04/27 09:43:05 INF configuration loaded from /root/mediamtx.yml
2026/04/27 09:43:05 INF [RTSP] listener opened on :8554 (TCP), :8000 (UDP/RTP), :8001 (UDP/RTCP)
2026/04/27 09:43:05 INF [RTMP] listener opened on :1935
2026/04/27 09:43:05 INF [HLS] listener opened on :8888
2026/04/27 09:43:05 INF [WebRTC] listener opened on :8889 (HTTP), :8189 (ICE/UDP)
2026/04/27 09:43:05 INF [SRT] listener opened on :8890 (UDP)
```

MediaMTX now listens on port 8554. For TCP streaming, ensure that this port is available on the server.

4. Identify the camera device node.

```bash
root@OK3588-UP5-buildroot:~# v4l2-ctl --list-devices
rk_hdmirx (fdee0000.hdmirx-controller):
        /dev/video53

rkisp-statistics (platform: rkisp):
        /dev/video51
        /dev/video52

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
        /dev/media0

rkcif-mipi-lvds2 (platform:rkcif-mipi-lvds2):
        /dev/media1

rkcif-mipi-lvds3 (platform:rkcif-mipi-lvds3):
        /dev/media2

rkcif-mipi-lvds4 (platform:rkcif-mipi-lvds4):
        /dev/media3

rkisp_mainpath (platform:rkisp0-vir0):
        /dev/video44                                    # camera node
        /dev/video45
        /dev/video46
        /dev/video47
        /dev/video48
        /dev/video49
        /dev/video50
        /dev/media4
```

5. Transmit the video stream from the development board.

```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 v4l2src device=/dev/video44 ! videoconvert ! video/x-raw, format=NV12, width=1920, height=1080 ! mpph264enc ! h264parse ! rtspclientsink location=rtsp://<development board IP>:8554/mystream protocols=tcp latency=30 rtx-time=0 timeout=0
```

### 1.3 Virtual Machine Commands

1. Receive the video stream on the virtual machine.

```bash
forlinx@ubuntu:~$ gst-launch-1.0 rtspsrc location=rtsp://<development board IP>:8554/mystream protocols=tcp latency=30 ! rtph264depay ! h264parse ! avdec_h264 ! videoconvert ! autovideosink
```

If the system reports that h264parse and avdec_h264 are missing, run the following commands to install them:

```bash
forlinx@ubuntu:~$ sudo apt-get install gstreamer1.0-plugins-bad
forlinx@ubuntu:~$ sudo apt-get install gstreamer1.0-libav
```

## 2. Network Camera Streaming via Board to Virtual Machine

### 2.1 Test Overview

The development board acts as a relay: it receives an H.265 stream from an RTSP network camera, repackages the stream into RTP packets, and forwards them to the Ubuntu host over UDP. Ubuntu receives and decodes the packets and displays the video in real time.

**Hardware Setup:**

Connect the Mingchuangda network camera to ETH0 of the development board. Connect the virtual machine to ETH1 for testing.

**IP Address Configuration:**

Mingchuangda network camera IP address: 192.168.1.117 (account: admin; password: none)

Development board ETH0 IP address: 192.168.1.100

Development board ETH1 IP address: 172.20.0.177

Virtual machine IP address: 172.20.0.176

### 2.2 Development Board Stream Transmission

```bash
root@OK3588-UP5-buildroot:~# gst-launch-1.0 rtspsrc location=rtsp://admin:@192.168.1.117:554 latency=0 ! "application/x-rtp,payload=98" ! rtph265depay ! h265parse ! rtph265pay config-interval=1 pt=98 ! queue ! udpsink host=172.20.0.176 port=8554 sync=false
```

### 2.3 Virtual Machine Stream Reception

```bash
forlinx@ubuntu:~$ gst-launch-1.0 udpsrc uri=udp://172.20.0.176:8554 ! application/x-rtp, media=video, clock-rate=90000,encoding-name=H265, payload=98 ! rtph265depay ! h265parse ! avdec_h265 ! videoconvert ! videoscale ! autovideosink sync=false
```
