# OK3588 5.10.160 Forlinx Desktop 22.04 Yolov5 test demo

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2025/09/22 | V1.0 | Initial release |

## Overview

**OK3588 5.10.160 Forlinx Desktop 22.04 YOLOv5 Test Demo**

**Note: This model was verified on OK3588 Ubuntu 22.04 with Python 3.10.12**

1. First copy `rknn-multi-threaded-nosigmoid.zip` (see the annex `3588-ubuntu22.04 YOLOv5 demo.zip`) to any directory on the development board and extract it.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-yolov5-test-demo-v2-en-root-en/d19_img001.png)

2. Install `vsftpd`.

(1) Run

```plain
sudo apt-get update
```

(2) Then run

```plain
sudo apt-get install vsftpd
```

At this point, use

```plain
sudo vi /etc/vsftpd.conf
```

and search for `write_enable=YES`, then remove the `#` in front of it; now you can connect to the board via FTP.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-yolov5-test-demo-v2-en-root-en/d19_img002.png)

3. Install OpenCV-related libraries.

```plain
sudo apt-get install python3-opencv
```

4. Since `pip` is needed later to install some packages, install `pip` first.

```plain
sudo apt-get install python3-pip
```

5. Copy `rknn_toolkit_lite2-1.5.0-cp310-cp310-linux_aarch64.whl` to any directory on the board (see the annex at the end of this document)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-yolov5-test-demo-v2-en-root-en/d19_img003.png)

Switch to the `forlinx` user and run

```plain
sudo pip3 install rknn_toolkit_lite2-1.5.0-cp310-cp310-linux_aarch64.whl
```

Install the inference toolkit on the board and wait for it to finish; it is recommended to install with a regular user to avoid permission errors.

6. Replace `/usr/lib/librknnrt.so` with the provided `librknnrt.so` (see the annex at the end of this document)

```plain
cp librknnrt.so /usr/lib/
```

7. Check whether `librknnrt.so` was replaced successfully using the following command; version 1.6.0 indicates success.

```plain
strings /usr/lib/librknnrt.so | grep -i "librknnrt version"
```

8. Enter the `rknn-multi-threaded-nosigmoid` directory and run

```plain
sudo vi main.py
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-yolov5-test-demo-v2-en-root-en/d19_img004.png)

`cap = cv2.VideoCapture("XXXXXXXXXX")`; `XXXXXXXXXX` can be the path to a video for inference or a camera node.

9. In the `rknn-multi-threaded-nosigmoid` directory, run

```plain
python3 main.py
```

Inference now starts; increasing the number of threads improves the frame rate.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-yolov5-test-demo-v2-en-root-en/d19_img005.png)

`TPEs=X`: change the value of `X` to change the thread count and improve the frame rate.

Measured with `X=1`: about 13 FPS

Measured with `X=2`: about 28 FPS

Measured with `X=3`: about 37 FPS

Measured with `X=4`: about 38 FPS

Measured with `X=5`: about 39 FPS

Measured with `X=6`: about 44 FPS


## Annex:
[3588-ubuntu22.04 YOLOv5 demo.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2024/zip/45781369/1734767166521-a722d452-70de-4dd1-b4e0-7434e0ab705b.zip)
