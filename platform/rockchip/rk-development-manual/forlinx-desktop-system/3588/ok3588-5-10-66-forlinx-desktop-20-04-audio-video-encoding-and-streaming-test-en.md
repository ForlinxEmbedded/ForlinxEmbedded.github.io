# OK3588 5.10.66 Forlinx Desktop 20.04 Audio/Video Encoding and Streaming Test

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/12/2024 | V1.0 | Initial release |


## Overview

This manual is based on the OK3588 Desktop 20.04 R5 release and describes how to set up a simple RTSP push/pull streaming server and run a basic push/pull streaming test.

## Requirements

With the growing demand for push/pull streaming test solutions, this document provides a reference for testing the push and pull streaming workflow.

## 1. Downloading the Software Packages

Terminal: OK3588 development board

```text
apt-get update
apt-get install gstreamer-rtsp

# Download the standalone program from the release page
https://github.com/bluenviron/mediamtx/releases/download/v1.10.0/mediamtx_v1.10.0_linux_arm64v8.tar.gz
```text
## 2. Setting Up the MediaMTX Service

### 2.1 Run MediaMTX in the Background

```text
tar -xvf mediamtx_v1.10.0_linux_arm64v8.tar.gz -C ./

root@ok3588:~# ./mediamtx &
[1] 2866
root@ok3588:~# 2024/12/05 14:58:47 INF MediaMTX v1.10.0
2024/12/05 14:58:47 INF configuration loaded from /root/mediamtx.yml
2024/12/05 14:58:47 INF [RTSP] listener opened on :8554 (TCP), :8000 (UDP/RTP), :8001 (UDP/RTCP)
2024/12/05 14:58:47 INF [RTMP] listener opened on :1935
2024/12/05 14:58:47 INF [HLS] listener opened on :8888
2024/12/05 14:58:47 INF [WebRTC] listener opened on :8889 (HTTP), :8189 (ICE/UDP)
2024/12/05 14:58:47 INF [SRT] listener opened on :8890 (UDP)
```text
MediaMTX is now listening on port 8554. When pushing over TCP, make sure port 8554 on the server is not already in use.

### 2.2 Set Environment Variables

```text
chmod 755 /etc/profile.d/*
sync
reboot
```text
After reboot, the new environment variables are available.

## 3. Test Procedure

### 3.1 Push Streaming Test

```text
export NO_PROXY=-

gst-launch-1.0 videotestsrc ! video/x-raw,width=1920,height=1080,framerate=30/1 ! mpph264enc ! h264parse ! rtspclientsink location=rtsp://127.0.0.1:8554/mystream protocols=tcp latency=30 rtx-time=0 timeout=0

Pipeline is PREROLLED ...
Progress: (open) Opening Stream
Progress: (connect) Connecting to rtsp://127.0.0.1:8554/mystream
2024/12/17 14:50:09 INF [RTSP] [conn 127.0.0.1:37554] opened
Progress: (open) Retrieving server options
Progress: (open) Opened Stream
Setting pipeline to PLAYING ...
New clock: GstSystemClock
Progress: (request) Sending RECORD request
rga_api version 1.8.1_[4]
Progress: (record) Sending server stream info
2024/12/17 14:50:09 INF [RTSP] [session 64302a78] created by 127.0.0.1:37554
Progress: (request) SETUP stream 0
Progress: (request) Sending RECORD request
```text
### 3.2 Pull Streaming Test

```text
gst-launch-1.0 rtspsrc location=rtsp://172.20.2.116:8554/mystream drop-on-latency=true use-pipeline-clock=true do-retransmission=false latency=0 ! rtph264depay ! h264parse ! mppvideodec ! autovideosink sync=true
```text
### 3.3 Push/Pull Streaming Test with a Camera

```text
# Push stream
gst-launch-1.0 v4l2src device=/dev/video16 io-mode=2 ! videoconvert ! video/x-raw, format=NV12, width=1920, height=1080 ! mpph264enc ! h264parse ! rtspclientsink location=rtsp://127.0.0.1:8554/mystream protocols=tcp latency=30 rtx-time=0 timeout=0

# Pull stream
gst-launch-1.0 rtspsrc location=rtsp://172.20.2.116:8554/mystream drop-on-latency=true use-pipeline-clock=true do-retransmission=false latency=0 ! rtph264depay ! h264parse ! mppvideodec ! autovideosink sync=true
```text
