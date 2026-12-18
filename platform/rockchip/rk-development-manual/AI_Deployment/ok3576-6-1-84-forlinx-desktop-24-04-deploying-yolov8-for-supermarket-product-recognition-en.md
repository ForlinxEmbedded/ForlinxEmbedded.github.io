# OK3576 6.1.84 Forlinx Desktop 24.04 Deploying YOLOv8 for Supermarket Product Recognition

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/11/2026 | V1.0 | Initial release |

## Overview

Supermarket product recognition is essentially an object detection task based on a YOLO model. A camera captures images, the AI model performs inference and outputs product categories and coordinates, and OpenCV then overlays the results on the original image for display. This guide describes how to deploy and test a YOLO model on the OK3576.

## 1. Deployment Environment

Development board: OK3576-C  
System: Forlinx Desktop 24.04 R2  
Other equipment: USB camera  
Materials: Object recognition demo

## 2. Model Training and Porting

The key to object recognition is training a high-accuracy model. Model accuracy mainly depends on the quality of the dataset and the quality of its annotations, which together determine the upper limit of recognition performance. The objects that can be recognized are also determined by the dataset. To recognize books, collect book images and annotate their positions. To recognize mobile phones, collect phone images and annotate the phone positions in the images. If an image contains multiple target objects, such as a book and a mobile phone at the same time, all of them must be annotated. In theory, there is no upper limit to the number of recognizable categories. As long as the dataset is rich enough, the model can recognize as many categories as are annotated. The categories recognized by the supermarket recognition model in this guide are shown below.

![Product categories recognized by the supermarket recognition model](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3576-6-1-84-forlinx-desktop-24-04-deploying-yolov8-for-supermarket-product-recognition-en/1794984335398_15fcebc8_5bbf_436b_b982_a0e9a544a731.png)

The main porting steps are environment setup, dataset collection, dataset annotation, model training, and model conversion.

For details on the steps above, refer to the link below. They are not repeated in this guide.

[OK3568 5.10.160 Forlinx Desktop 22.04 Deploying a License Plate Recognition Model](https://forlinx-book.yuque.com/rh74yu/rkword/ng0qiu59e6gc13l4)

## 3. Model Usage and Validation

Following the steps in section 2 produces a model in `.rknn` format. This model file cannot run by itself. It must use the API functions provided by Rockchip for image preprocessing, model loading, model inference, and post-processing.

The demo provided in this guide already implements these tasks. Place the model file in the corresponding directory and modify the model path in the code to use it directly. The demo structure is shown below.

```text
├── README.md
├── func
│   ├── __pycache__
│   │   └── func_yolov8_optimize.cpython-312.pyc
│   └── func_yolov8_optimize.py
├── librknnrt.so
├── main_camera_fps_v8.py
├── rknnModel
│   └── yolov8n.rknn
├── rknn_toolkit_lite2-2.3.2-cp312-cp312-manylinux_2_17_aarch64.manylinux2014_aarch64.whl
├── rknnpool
├── __pycache__
│   └── rknnpool_1d.cpython-312.pyc
└── rknnpool_1d.py
```

| Item | Description |
| --- | --- |
| `func` | Code for image preprocessing, model inference, and post-processing |
| `rknnModel` | Directory for the `.rknn` model file |
| `rknnpool` | Thread pool and NPU initialization code |
| `librknnrt.so` | C++ runtime library |
| `main_camera_fps_v8` | Main program |
| `README` | Readme file |
| `rknn_toolkit_lite2-2.3.2-cp312-cp312-manylinux_2_17_aarch64.manylinux2014_aarch64.whl` | Python library installation file |

The demo is written in Python. The development board must be configured with a Python environment, an OpenCV environment, and the Python library provided by Rockchip.

OK3576 Desktop 24.04 includes a Python environment.

```text
root@ok3576-desktop:~# python3
Python 3.12.3 (main, Aug 14 2025, 17:47:21) [GCC 13.3.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

Modify the camera node and model path in the demo main program.

![Camera node and model path settings in main_camera_fps_v8.py](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3576-6-1-84-forlinx-desktop-24-04-deploying-yolov8-for-supermarket-product-recognition-en/1794988191785_583b7508_60c9_4d70_936f_559ff3872240.png)

Copy the attached demo to the development board and run the following commands in order.

```bash
sudo apt update
sudo apt install python3-pip
# Run after entering the demo directory
cp ./librknnrt.so /lib
pip install --break-system-packages ./rknn_toolkit_lite2-2.3.2-cp312-cp312-manylinux_2_17_aarch64.manylinux2014_aarch64.whl
sudo apt install -y python3-opencv
# rknn_toolkit_lite2 2.3.2 is built against NumPy 1.x, so the NumPy version must be downgraded
pip install --break-system-packages "numpy==1.26.4"
# An EGL initialization failure in the OpenCV Qt5 GUI causes a segmentation fault.
# Set QT_XCB_GL_INTEGRATION before running the program.
QT_QPA_PLATFORM=xcb QT_XCB_GL_INTEGRATION=none python3 main_camera_fps_v8.py
```

Running result:

![Supermarket product recognition demo running result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3576-6-1-84-forlinx-desktop-24-04-deploying-yolov8-for-supermarket-product-recognition-en/1794988700647_5172b2c3_e738_446e_8e2d_4ffa56e7f35c.png)

The average frame rate is approximately 25 fps.

![Average frame rate of the demo](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3576-6-1-84-forlinx-desktop-24-04-deploying-yolov8-for-supermarket-product-recognition-en/1794988744588_41441498_bd1c_4601_9488_25044a1bb60f.png)

This demonstration uses the OK3576. Other Rockchip platforms can also be used. Because a model file is bound to a specific platform, the model must be converted again. Change the `-t` parameter to the target platform, regenerate the RKNN model, and replace the file in the demo to use it on another platform.

## 4. Attachments

[object_identification_RK3576.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/67652719/1794988933648-abcba769-9707-4b58-8172-36b72fd43b2f.zip)
