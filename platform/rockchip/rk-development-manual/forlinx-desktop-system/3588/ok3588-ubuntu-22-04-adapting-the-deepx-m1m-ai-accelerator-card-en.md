# OK3588 Ubuntu 22.04 Adapting the DeepX M1M AI Accelerator Card

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2026/09/28 | V1.0 | Initial release |

## 1. Accelerator Card Specifications
| Compute | 25 TOPS |
| :---: | :---: |
| Interface | PCIe Gen3 x 4 |
| Memory | 2 GB LPDDR4 |
| Power | 3 W |
| Operating Temperature | 0~70°C (commercial grade) |
| | -40~85°C (industrial grade) |
| AI Frameworks | Ultralytics, PyTorch, TensorFlow, ONNX, Keras |
| System Support | x86 and ARM-based architectures |
| OS Support | Ubuntu 24.04 / 22.04 / 20.04 LTS |


**Note: The development board must have at least 4 GB of RAM**

DeepX official website: [https://deepx.ai/products/dx-m1m/](https://deepx.ai/products/dx-m1m/)


### DXNN SDK Architecture
The DXNN SDK is a complete software development platform covering the full workflow from AI model compilation and optimization to edge deployment and inference. It consists of two core parts: the AI model compilation environment on the left and the AI model runtime environment on the right. The compilation environment converts trained AI models into the proprietary `.dxnn` format for the DEEPX NPU; the runtime environment executes `.dxnn` models on the actual NPU hardware and integrates them into applications.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-ubuntu-22-04-adapting-the-deepx-m1m-ai-accelerator-card-en/d26_img001.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-ubuntu-22-04-adapting-the-deepx-m1m-ai-accelerator-card-en/d26_img002.png)

As shown above, adapting the DeepX accelerator card requires setting up two environments: an AI compilation environment running on the PC and an AI runtime environment running on the SoM. The tools used in these two environments are briefly introduced below:

1) PC Side

DX-COM: the core compiler that converts general ONNX models into the `.dxnn` format recognized by the accelerator card. Unlike other conversion tools, DX-COM requires two input files: the ONNX model file and the model JSON file.

DX-TRON: a GUI visualization tool for analyzing the structure of `.dxnn` models.

DX-ModelZoo: a pre-trained model repository providing ONNX models, JSON files, and pre-compiled `.dxnn` files for rapid deployment.

2) Board Side

`dx_dma.ko` and `dxrt_driver.ko`: kernel driver modules built from the PC-side source code and loaded on the board to enable PCIe communication and NPU resource scheduling.

DX-RT: the accelerator card firmware running on the DeepX NPU, responsible for model loading and I/O buffer management, controlled via C++ or Python APIs.

DX-APP: reference code examples for vision tasks (image classification, object detection, face recognition) to help developers deploy AI applications quickly.


### Setting Up the PC Environment
#### Installing DX-COM
**1) Installing Dependencies**

Before installing DX-COM, install the following system libraries to support the core tools and graphical operations.

```plain
forlinx@ubuntu:~$ sudo apt-get update
forlinx@ubuntu:~$ sudo apt-get install -y --no-install-recommends libgl1-mesa-glx libglib2.0-0 make
```

`libgl1-mesa-glx` provides OpenGL runtime support for graphics processing; `libglib2.0-0` is a core utility library (related to GNOME/GTK).

**2) Installing DX-COM**

```plain
forlinx@ubuntu:~$ git clone https://github.com/DEEPX-AI/dx-compiler.git
forlinx@ubuntu:~$ ./dx-compiler/install.sh --target=dx_com
```

**3) Verification and Usage**

After installation, activate the virtual environment (`venv-dx-compiler-local`) to verify the installation.

```plain
# Activate the virtual environment
forlinx@ubuntu:~$ source ./dx-compiler/venv-dx-compiler-local/bin/activate
# Verify the installed versions (CLI and Python module)
(venv-dx-compiler-local) forlinx@ubuntu:~$ dxcom --version
DX-COM (DEEPX Compiler) 2.4.0
Copyright (C) 2022-2025 DEEPX Inc.
Target Hardware: M1
(venv-dx-compiler-local) forlinx@ubuntu:~$ python3 -c "import dx_com; print(dx_com.__version__)"
2.4.0-rc.5
# Access the help documentation
(venv-dx-compiler-local) forlinx@ubuntu:~$ dxcom -h
```


#### Installing DX-TRON (Optional)
DX-TRON is a visual analysis tool for inspecting model structure and workload allocation. Its installation and usage are as follows.

**1) Installation**

```plain
forlinx@ubuntu:~$ ./dx-compiler/install.sh --target=dx_tron
```

**2) Running**

1. Local execution: enter `dxtron` in the terminal

```plain
forlinx@ubuntu:~$ dxtron
```

2. Web server execution: run the Web server script and specify a port

```plain
forlinx@ubuntu:~$ ./dx-compiler/run_dxtron_web.sh --port=8080
```

Then open [http://localhost:8080](http://localhost:8080) in a browser.


#### Installing DX-ModelZoo
[https://developer.deepx.ai/modelzoo/](https://developer.deepx.ai/modelzoo/)


![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-ubuntu-22-04-adapting-the-deepx-m1m-ai-accelerator-card-en/d26_img003.png)


### Setting Up the Board Environment
This section adapts the DEEPX accelerator card on the OK3588 to prepare the AI model runtime environment.

#### Installing the Driver
**1) Building the Driver**

The driver must be built before installation. The following describes building it in the VMware virtual machine provided with the OK3588.

First copy the source code, then build the kernel source, and finally build the DEEPX driver.

Refer to the corresponding system compilation chapter for the full build workflow

[04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3588/bl87uh4gda2her8c)

Build the DEEPX driver

```plain
forlinx@ubuntu:~$ git clone https://github.com/DEEPX-AI/dx_rt_npu_linux_driver.git
forlinx@ubuntu:~$ cd /home/forlinx/dx_rt_npu_linux_driver/modules
forlinx@ubuntu:~/dx_rt_npu_linux_driver/modules$ ./build.sh -d m1 -m deepx -a arm64 -t /home/forlinx/sourcecode/OK3588-linux-source/prebuilts/gcc/linux-x86/aarch64/gcc-arm-10.3-2021.07-x86_64-aarch64-none-linux-gnu/bin/aarch64-none-linux-gnu- -k /home/forlinx/sourcecode/OK3588-linux-source/kernel
```

The built `dx_dma.ko` is located at `/home/forlinx/dx_rt_npu_linux_driver/pci_deepx/dx_dma.ko`, and `dxrt_driver.ko` is at `/home/forlinx/dx_rt_npu_linux_driver/modules/rt/dxrt_driver.ko`.

**2) Installing the Driver**

Push the `dx_rt_npu_linux_driver-main` folder from the virtual machine to `/userdata/` on the board. It contains the built `dx_dma.ko` and `dxrt_driver.ko`; then run the following commands.

```plain
root@ok3588:~# cd/userdata
root@ok3588:/userdata# cd dx_rt_npu_linux_driver-main/modules/pci_deepx
root@ok3588:/userdata/dx_rt_npu_linux_driver-main/modules/pci_deepx# sudo insmod dx_dma.ko
root@ok3588:/userdata/dx_rt_npu_linux_driver-main/modules/pci_deepx# cd /userdata/dx_rt_npu_linux_driver-main/modules/rt
root@ok3588:/userdata/dx_rt_npu_linux_driver-main/modules/rt# sudo insmod dxrt_driver.ko
```

Then run

```plain
root@ok3588:/userdata/dx_rt_npu_linux_driver-main/modules/rt# cd /userdata/dx_rt_npu_linux_driver-main
root@ok3588:/userdata/dx_rt_npu_linux_driver-main# chmod +x *.sh sanity/*.sh
root@ok3588:/userdata/dx_rt_npu_linux_driver-main# ./sanity_check.sh
```

The following output indicates the driver loaded successfully.

Note: 1. Install the driver after connecting the accelerator card.

2. The driver must be reloaded after every system reboot; it is recommended to configure an auto-start script. Refer to

[OK3588 5.10.160 Forlinx Desktop 22.04 Auto-Starting GUI Applications](https://forlinx-book.yuque.com/rh74yu/rkword/wg26gu0gccg511yt#HeiRy)


#### Installing DX-RT
**System Requirements**

CPU：amd64（x86_64）、aarch64（arm64）

Memory: 8 GB RAM (16 GB or more recommended)

Storage: at least 4 GB free disk space

OS: Ubuntu 18.04 / 20.04 / 22.04 / 24.04 (x64); Debian 12 / Debian 13 (x64)

**Installing DX-RT**

```plain
root@ok3588:/userdata# git clone https://github.com/DEEPX-AI/dx_rt.git
root@ok3588:/userdata# cd dx_rt
# Install all dependencies
root@ok3588:/userdata/dx_rt# ./install.sh --arch aarch64 --all
root@ok3588:/userdata/dx_rt# apt install python3-venv -y
root@ok3588:/userdata/dx_rt# python3 -m venv dxrt_build_venv
root@ok3588:/userdata/dx_rt# source dxrt_build_venv/bin/activate
(dxrt_build_venv) root@ok3588:/userdata/dx_rt# pip install "scikit-build-core[pyproject]>=0.9.0" "packaging>=23.0" setuptools wheel pybind11
# Build
(dxrt_build_venv) root@ok3588:/userdata/dx_rt# ./build.sh --clean
(dxrt_build_venv) root@ok3588:/userdata/dx_rt# ./build.sh --arch aarch64 --install /usr/local
(dxrt_build_venv) root@ok3588:/userdata/dx_rt# pip install ./python_package --no-build-isolation
```

Then run

```plain
(dxrt_build_venv) root@ok3588:/userdata/dx_rt# dxrt-cli --status
```

The following output indicates DX-RT installed successfully.


#### Installing DX-APP
```plain
root@ok3588:/userdata# git clone https://github.com/DEEPX-AI/dx_app.git
root@ok3588:/userdata# cd dx_app
root@ok3588:/userdata/dx_app# ./install.sh --all
```


### Model Deployment Examples
#### MobileNetV2 Deployment Example
Developers can download ONNX models, JSON configuration files, and pre-compiled `.dxnn` binaries for other models from DX-ModelZoo. The following uses three already downloaded example models for conversion and deployment.

**1) Model Conversion**

```plain
# Activate the virtual environment
forlinx@ubuntu:~$ source ./dx-compiler/venv-dx-compiler-local/bin/activate
(venv-dx-compiler-local) forlinx@ubuntu:~$ cd dx-compiler/dx_com
(venv-dx-compiler-local) forlinx@ubuntu:~/dx-compiler/dx_com$ dxcom -m ./sample_models/onnx/MobileNetV2-1.onnx -c ./sample_models/json/MobileNetV2-1.json -o ./output_models
```

The converted model is saved to `/home/forlinx/dx-compiler/dx_com/output_models/MobileNetV2-1.dxnn`.

**2) Model Deployment**

```plain
root@ok3588:~# cd/userdata/dx_app
# Build the executable
root@ok3588:/userdata/dx_app# ./build.sh --target mobilenetv2_async
```

Create a `models` directory under `/userdata/dx_app/` on the board and push the converted `MobileNetV2-1.dxnn` to `/userdata/dx_app/models/`.

```plain
root@ok3588:/userdata/dx_app# mkdir models
```

**3) Running on the Board**

```plain
root@ok3588:/userdata/dx_app# su – forlinx
forlinx@ok3588:~$ cd /userdata/dx_app
forlinx@ok3588:/userdata/dx_app$ export DISPLAY=:0.0
forlinx@ok3588:/userdata/dx_app$ ./bin/mobilenetv2_async -m ./models/MobileNetV2-1.dxnn -i ./sample/ILSVRC2012/1.jpeg
```

Expected output:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-ubuntu-22-04-adapting-the-deepx-m1m-ai-accelerator-card-en/d26_img004.png)

#### YOLOv5-s Deployment Example
**1) Model Conversion**

```plain
# Activate the virtual environment
forlinx@ubuntu:~$ source ./dx-compiler/venv-dx-compiler-local/bin/activate
(venv-dx-compiler-local) forlinx@ubuntu:~$ cd dx-compiler/dx_com
(venv-dx-compiler-local) forlinx@ubuntu:~/dx-compiler/dx_com$ dxcom -m ./sample_models/onnx/YOLOV5S-1.onnx -c ./sample_models/json/YOLOV5S-1.json -o ./output_models
```

The converted model is saved to `/home/forlinx/dx-compiler/dx_com/output_models/YOLOV5S-1.dxnn`.

**2) Model Deployment**

```plain
root@ok3588:~# cd/userdata/dx_app
# Build the executable
root@ok3588:/userdata/dx_app# ./build.sh --target yolov5s_async
```

Create a `models` directory under `/userdata/dx_app/` on the board and push the converted `YOLOV5S-1.dxnn` to `/userdata/dx_app/models/`.

**3) Running on the Board**

```plain
forlinx@ok3588:/userdata/dx_app$ export DISPLAY=:0.0
forlinx@ok3588:/userdata/dx_app$ ./bin/yolov5s_async -m ./models/YOLOV5S-1.dxnn -i ./sample/img/sample_kitchen.jpg
```

Expected output:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-ubuntu-22-04-adapting-the-deepx-m1m-ai-accelerator-card-en/d26_img005.png)

#### YOLOv5-s-face Deployment Example
**1) Model Conversion**

```plain
# Activate the virtual environment
forlinx@ubuntu:~$ source ./dx-compiler/venv-dx-compiler-local/bin/activate
(venv-dx-compiler-local) forlinx@ubuntu:~$ cd dx-compiler/dx_com
(venv-dx-compiler-local) forlinx@ubuntu:~/dx-compiler/dx_com$ dxcom -m ./sample_models/onnx/YOLOV5S_Face-1.onnx -c ./sample_models/json/YOLOV5S_Face-1.json -o ./output_models
```

The converted model is saved to `/home/forlinx/dx-compiler/dx_com/output_models/YOLOV5S_Face-1.dxnn`.

**2) Model Deployment**

```plain
root@ok3588:~# cd/userdata/dx_app
# Build the executable
root@ok3588:/userdata/dx_app# ./build.sh --target yolov5s_face_async
```

Create a `models` directory under `/userdata/dx_app/` on the board and push the converted `YOLOV5S_Face-1.dxnn` to `/userdata/dx_app/models/`.

**3) Running on the Board**

```plain
forlinx@ok3588:/userdata/dx_app$ export DISPLAY=:0.0
forlinx@ok3588:/userdata/dx_app$ ./bin/yolov5s_face_async -m ./models/YOLOV5S_Face-1.dxnn -i ./sample/img/sample_face.jpg
```

Expected output:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-ubuntu-22-04-adapting-the-deepx-m1m-ai-accelerator-card-en/d26_img006.png)

### Developing and Deploying a Custom-Trained Model
Taking YOLOv8 as an example, refer to the following training workflow, then convert the trained model.

[OK3568 5.10.160 Forlinx Desktop 22.04 Deploying a License Plate Recognition Model](https://forlinx-book.yuque.com/rh74yu/rkword/ng0qiu59e6gc13l4#Zaqsm)

Converting to the DXNN format required by DeepX needs two files: the model ONNX file and its corresponding JSON file.

#### onnx
Change `rknn` to `onnx` in the model conversion step
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-ubuntu-22-04-adapting-the-deepx-m1m-ai-accelerator-card-en/d26_img007.png)

```plain
from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO(r"best.pt") # path to the .pt file
    model.export(format="onnx")
```

#### json
Download the JSON file directly from DX-ModelZoo: [https://developer.deepx.ai/modelzoo/](https://developer.deepx.ai/modelzoo/)

Find and download the JSON file corresponding to the `yolov8n` model

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-ubuntu-22-04-adapting-the-deepx-m1m-ai-accelerator-card-en/d26_img008.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-ubuntu-22-04-adapting-the-deepx-m1m-ai-accelerator-card-en/d26_img009.png)

Move the ONNX and JSON files to their respective directories. The conversion procedure is the same as in Chapter 5; then port the converted DXNN file to the board.

/home/forlinx/dx-compiler/dx_com/sample_models/onnx/

/home/forlinx/dx-compiler/dx_com/sample_models/json/

#### Building the Executable
Enter the DX-APP directory on the board

```plain
./build.sh --target list        # list the example programs that can be built
./build.sh --target yolov8n_async     # build the yolov8n example program
```

After building succeeds, load the model and run inference

```plain
./bin/yolov8n_async -m /home/forlinx/yolov8n.dxnn -i ./1.jpg
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-ubuntu-22-04-adapting-the-deepx-m1m-ai-accelerator-card-en/d26_img010.png)

Reference document: [OK3588 + DEEPX Development Manual.docx](https://forlinx-book.yuque.com/attachments/yuque/0/2026/docx/60079601/1790577609738-2754eba6-f069-4e22-a160-70621dae79b0.docx)
