# OK3588 5.10.66 Ubuntu 20.04 No Inference Result for Some NPU Models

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

This article primarily provides a solution to the issue where some NPU models yield no results during inference on the OK3588 5.10.66 Ubuntu 20.04 platform.

+ Preliminary assessment method

Use the one-step update method to update the boot.img of Ubuntu 22.04 to the development board of the Ubuntu 20.04 image, and try inference again. If there is an inference result, it is a problem with the rknpu and rga3 driver versions.

+ Currently validated model: yolov5_seg
+ Download of related materials

```shell
git clone https://github.com/rockchip-linux/rknn-toolkit2.git
git clone https://github.com/airockchip/rknn_model_zoo.git
```

## Update Driver Modification Section
Replacement Parts

Replace the relevant drivers in the Linux 5.10.160 kernel in the Ubuntu 22.04 SDK with those in the Ubuntu 20.04 SDK source code.

kernel/drivers/video/rockchip/rga3/  
kernel/drivers/rknpu/

Modify Section

kernel/include/soc/rockchip/rockchip_system_monitor.h

```c
enum monitor_dev_type {
    MONITOR_TPYE_CPU = 0,   /* CPU */
    MONITOR_TPYE_DEV,   /* GPU, NPU, DMC, and so on */
  
    MONITOR_TYPE_CPU = 0,   /* CPU */
    MONITOR_TYPE_DEV,   /* GPU, NPU, DMC, and so on */
};
```

## Modify the completion verification method
Refer to the relevant manual in the previously downloaded rknn-toolkit2 documentation to set up the environment, download and convert the model, and compile the demo program.

rknn-toolkit2/doc/01_Rockchip_RKNPU_Quick_Start_RKNN_SDK_V1.6.0_CN.pdf

+ Select different requirements files based on your Python version. For example, for Python 3.8, select the following:

rknn-toolkit2/rknn-toolkit2/packages/requirements_cp38-1.6.0.txt

The environment installation command can be supplemented with -i to specify a domestic source to speed up the process and improve stability. If the installation is unsuccessful, the --no-deps parameter can be added to skip dependencies.

```c
pip3 install -r rknn-toolkit2/rknn-toolkit2/packages/requirements_cp38-1.6.0.txt -i https://pypi.tuna.tsinghua.edu.cn/simple --no-deps
```

+ When compiling the demo, if the demo program compiled by the cross-tool compilation chain of the development environment fails to run on the development board, and reports missing glibc libraries, etc., you can directly clone the rknn_model_zoo repository on the development board, and then compile it directly on the development board.

The demo storage path after compilation is as follows. Execute the following command in this path to use the model for inference.

rknn_model_zoo/install/rk3588_linux_aarch64/rknn_yolov5_seg_demo

```shell
export LD_LIBRARY_PATH=./lib
chmod +x rknn_yolov5_seg_demo
./rknn_yolov5_seg_demo model/yolov5_seg.rknn model/bus.jpg
```
