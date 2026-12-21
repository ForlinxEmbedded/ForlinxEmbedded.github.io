# OK3568 4.19.206 Buildroot Pulling a Webcam Stream and Pushing It to a Virtual Machine

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/08/2024 | V1.0 | Initial release |

## Webcam Stream: Pull then Push to Virtual Machine

1. vi /etc/network/interfaces

2. Execute at the board gst-launch-1.0 rtspsrc location=rtsp://admin:haikang1105@192.168.1.45:554/test ! udpsink host=172.16.0.173 port=8554 sync=false push the video stream to the virtual machine.  

3. The virtual machine executes gst-launch-1.0 udpsrc uri=udp://172.16.0.173:8554 ! application/x-rtp, media=video, clock-rate=90000,encoding-name=H264, payload=96 ! rtph264depay ! h264parse ! avdec_h264 ! videoconvert ! videoscale ! autovideosink sync=false just pull the stream.
