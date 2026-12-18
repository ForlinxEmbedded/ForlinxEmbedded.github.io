# OK3588 5.10.160 Forlinx Desktop 22.04 YOLOv5 Test Demo

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |

## Overview

This guide describes the YOLOv5 test demo for OK3588 5.10.160 Forlinx Desktop 22.04.

Note: This model was validated on OK3588 with Ubuntu 22.04 and Python 3.10.12.

1. Copy `rknn-multi-threaded-nosigmoid.zip` (see the attachment `3588-ubuntu22.04-yolov5-demo.zip`) to any directory on the development board and extract it.

   ![Extracting the YOLOv5 demo package on the development board](https://cdn.nlark.com/yuque/0/2024/png/45781369/1734746572849-dfcdf378-b7f3-4b2c-8132-da24d8131715.png)

2. Install vsftpd.

   (1) Run:

   ```bash
   sudo apt-get update
   ```

   (2) Then run:

   ```bash
   sudo apt-get install vsftpd
   ```

   Open the configuration file:

   ```bash
   sudo vi /etc/vsftpd.conf
   ```

   Search for `write_enable=YES` and remove the leading `#`. You can then connect to the development board over FTP.

   ![Enabling FTP write access in vsftpd.conf](https://cdn.nlark.com/yuque/0/2024/png/45781369/1734746691756-98a18862-ccd5-4d11-b787-edd0554be635.png)

3. Install the OpenCV libraries.

   ```bash
   sudo apt-get install python3-opencv
   ```

4. Since `pip` is needed later to install additional packages, install it first.

   ```bash
   sudo apt-get install python3-pip
   ```

5. Copy `rknn_toolkit_lite2-1.5.0-cp310-cp310-linux_aarch64.whl` to any directory on the development board (see the attachment at the end of this guide).

   ![RKNN Toolkit Lite2 wheel file on the development board](https://cdn.nlark.com/yuque/0/2024/png/45781369/1734746785003-c24920c6-ef57-4a65-8bd8-45d0aba35fe5.png)

   Switch to the `forlinx` user and run:

   ```bash
   sudo pip3 install rknn_toolkit_lite2-1.5.0-cp310-cp310-linux_aarch64.whl
   ```

   Wait for the inference toolkit installation to finish. Installing with `pip` as a normal user is recommended; otherwise permission errors may occur.

6. Replace `librknnrt.so` under `/usr/lib` (see the attachment at the end of this guide).

   ```bash
   cp librknnrt.so /usr/lib/
   ```

7. Check whether `librknnrt.so` was replaced successfully. If the version is 1.6.0, the replacement succeeded.

   ```bash
   strings /usr/lib/librknnrt.so | grep -i "librknnrt version"
   ```

8. Go to the `rknn-multi-threaded-nosigmoid` directory and run:

   ```bash
   sudo vi main.py
   ```

   ![Editing main.py for the video source](https://cdn.nlark.com/yuque/0/2024/png/45781369/1734746971447-06a0f367-67b3-4d7b-8337-6c80298d56ee.png)

   In `cap = cv2.VideoCapture('XXXXXXXXXX')`, `XXXXXXXXXX` can be either the path to the video to be inferred or the camera node.

9. In the `rknn-multi-threaded-nosigmoid` directory, run:

   ```bash
   python3 main.py
   ```

   Inference then starts. You can increase the frame rate by changing the number of threads.

   ![YOLOv5 inference result on the development board](https://cdn.nlark.com/yuque/0/2024/png/45781369/1734747036810-8539cdb3-5297-49a9-a5c7-128d83aa10ba.png)

   In `TPEs=X`, changing the value of `X` changes the number of threads and increases the frame rate.

   - `X=1`: approximately 13 fps
   - `X=2`: approximately 28 fps
   - `X=3`: approximately 37 fps
   - `X=4`: approximately 38 fps
   - `X=5`: approximately 39 fps
   - `X=6`: approximately 44 fps

## Attachments

[3588-ubuntu22.04-yolov5-demo.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2024/zip/45781369/1734767166521-a722d452-70de-4dd1-b4e0-7434e0ab705b.zip)
