# NPU Development Manual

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
| 28/04/2026 | V1.0 | V1.1 | V1.2 and later | Initial release |

## Overview

This manual describes NPU-based model conversion, deployment, and inference on the OK3588-UP5 development board.

## Intended Readers

This manual is intended for software developers.

## Preparation

### Development Environment

Host development environment: VMware 17.0.0, Ubuntu 22.04.3 LTS

U-Boot version: U-Boot 2017.09-g643df32e

Kernel version: Linux 6.1.141

Board operating system: Linux 6.1.141 + buildroot

### Rockchip Reference Links

[https://github.com/airockchip/rknn-toolkit2](https://github.com/airockchip/rknn-toolkit2)

[https://github.com/airockchip/rknn-llm](https://github.com/airockchip/rknn-llm)

[https://github.com/airockchip/rknn_model_zoo](https://github.com/airockchip/rknn_model_zoo)

### Reference Material Path

User Materials\5-Examples and Patches\npu_demos

## 1. NPU Development Overview

A neural processing unit (NPU) is a hardware accelerator optimized for neural network computation. It improves AI inference efficiency and can reduce power consumption compared with CPU or GPU execution.

The OK3588-C integrates a low-power, high-performance NPU for hardware-accelerated neural network inference in edge AI applications such as intelligent security, industrial vision, and robotics. Its principal features are:

- 6 TOPS NPU performance.

- Three-core architecture.

- Support for INT4, INT8, INT16, FP16, BF16, and TF32.

Rockchip provides the RKNN and RKLLM toolchains for model conversion, inference, and performance evaluation on a host computer. RKLLM targets large language models. The RKNN Model Zoo provides reference algorithms, including model export and inference examples using Python and C APIs.

### 1.1 RKNN Toolchain

#### 1.1.1 Overview of the RKNN Software Stack

The RKNN software stack helps users quickly deploy AI models to the OK3588. The overall framework is as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/npu-development-case-manual-en/1796799912195_12db05e5_3a9f_47b2_87ff_f585f04563c9.png)

Figure 1-1 RKNN software stack

To deploy a model on the OK3588 NPU, first convert the trained model to RKNN format on a host computer using RKNN-Toolkit2. Then deploy it on the development board using the RKNN C or Python API.

#### 1.1.2 RKNN-Toolkit2 Features

RKNN-Toolkit2 provides a Python interface for model conversion and quantization on a host computer. Its main functions include:
1. Model conversion: supports converting PyTorch, ONNX, TensorFlow, TensorFlow Lite, Caffe, DarkNet, and other models into RKNN models.
2. Quantization: supports quantizing floating-point models into fixed-point models and supports mixed quantization.
For details on RKNN-Toolkit2, see User Materials\5-Examples and Patches\npu_demos\rknn-toolkit2\doc\02_Rockchip_RKNPU_User_Guide_RKNN_SDK_V2.3.2_CN.pdf.

#### 1.1.3 RKNN Runtime Features

RKNN Runtime loads RKNN models and executes inference on the NPU through the NPU driver. Inference consists of input preprocessing, NPU execution, and output post-processing.
5-Examples and Patches\npu_demos\rknn-toolkit2\doc\02_Rockchip_RKNPU_User_Guide_RKNN_SDK_V2.3.2_CN.pdf.

### 1.2 RKLLM Toolchain

#### 1.2.1 Overview of the RKLLM Software Stack

The RKLLM software stack supports large language model deployment on the OK3588. Its architecture is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/npu-development-case-manual-en/1796799913111_8f971582_0c1b_4240_836c_b1c00bdbf836.png)

Figure 1-2 RKLLM software stack

#### 1.2.2 RKLLM-Toolkit Features

RKLLM-Toolkit2 provides a Python interface for large language model conversion and quantization on a host computer. Its main functions include:
1. Model conversion: supports converting Hugging Face and GGUF format large language models (LLMs) within 2B into RKLLM models. The converted RKLLM models can be loaded and used on the OK3588 NPU platform.
2. Quantization: supports quantizing floating-point models into fixed-point models. Currently supported quantization types include w4a16; w4a16 group quantization (supported group counts are 32, 64, 128); w8a8.
For details on RKLLM-Toolkit2, see User Materials\5-Examples and Patches\npu_demos\rknn-llm\doc\ Rockchip_RKLLM_SDK_CN_1.2.2.pdf.

#### 1.2.3 RKLLM Runtime Features

RKLLM Runtime loads models converted by RKLLM-Toolkit and calls the NPU driver on the development board to accelerate inference. Developers can configure inference parameters and text generation strategies and receive generated output through callback functions.
For details on RKLLM Runtime, see User Materials\5-Examples and Patches\npu_demos\rknn-llm\doc\ Rockchip_RKLLM_SDK_CN_1.2.2.pdf.

### 1.3 RKNN Model Zoo

RKNN Model Zoo is a Rockchip edge AI deployment resource based on the RKNPU SDK toolchain. It provides reference implementations for model conversion, quantization, and inference using Python and C APIs. Examples cover YOLO detection, segmentation and pose estimation, image classification, OCR, license plate recognition, and speech recognition. Each example provides pretrained weights, conversion scripts, and executable or buildable sample code. The directory structure is shown below:

```bash
rknn_model_zoo
├── 3rdparty                    # third-party libraries
├── asset                       # resource files
├── datasets                    # datasets
├── docs                        # documentation directory
├── examples                    # sample code
├── py_utils                    # Python utility library
├── utils                       # common utility directory
├── build-android.sh            # build script for boards targeting the Android system
├── build-linux.sh              # build script for boards targeting the Linux system
└── ...
```

The examples directory contains common models such as MobileNet and YOLO, with Python and C/C++ implementations. The ResNet example has the following directory structure:

```bash
rknn_model_zoo
├── examples
│ └── resnet
│     ├── cpp                   # C/C++ version of the sample code
│     ├── model                 # model, test images, and other files
│     ├── python                # model conversion script and Python version of the sample code
│     └── README.md
└── ...
```

## 2. Development Environment Setup

### 2.1 RKNN-Toolkit2 Installation

RKNN-Toolkit2 supports two installation methods: pip and Docker. Select either method.

#### 2.1.1 Installation via pip

##### 2.1.1.1 Python Environment Setup

```bash
forlinx@ubuntu:~$ sudo apt-get update
forlinx@ubuntu:~$ sudo apt-get install python3 python3-dev python3-pip
forlinx@ubuntu:~$ sudo apt-get install libxslt1-dev zlib1g zlib1g-dev libglib2.0-0 libsm6 libgl1-mesa-glx libprotobuf-dev gcc
```

##### 2.1.1.2 Miniforge Installation

Download the Miniforge installer:

```bash
forlinx@ubuntu:~$ wget -c https://mirrors.tuna.tsinghua.edu.cn/github-release/conda-forge/miniforge/LatestRelease/Miniforge3-Linux-x86_64.sh
```

Install Miniforge:

```bash
forlinx@ubuntu:~$ chmod 777 Miniforge3-Linux-x86_64.sh
forlinx@ubuntu:~$ bash Miniforge3-Linux-x86_64.sh

Welcome to Miniforge3 26.1.1-3

In order to continue the installation process, please review the license agreement.
Please, press ENTER to continue
>>>                                                     # press ENTER

Do you accept the license terms? [yes|no]
>>> yes                                                 # enter yes

Miniforge3 will now be installed into this location:
/home/forlinx/miniforge3

  - Press ENTER to confirm the location
  - Press CTRL-C to abort the installation
  - Or specify a different location below

[/home/forlinx/miniforge3] >>>                          # press ENTER to install to the /home/forlinx/miniforge3 directory

Proceed with initialization? [yes|no]
[no] >>> yes                                            # enter yes
```

##### 2.1.1.3 RKNN-Toolkit2 Conda Environment Creation

Enter the Conda base environment:

```bash
forlinx@ubuntu:~$ source ~/miniforge3/bin/activate # the directory where Miniforge is installed
```

Create a Conda environment named RKNN-Toolkit2 with Python version 3.8 (recommended version):

```bash
(base) forlinx@ubuntu:~$ conda create -n RKNN-Toolkit2 python=3.8
Proceed ([y]/n)? y                                      # enter y
```

Enter the RKNN-Toolkit2 Conda environment:

```bash
(base) forlinx@ubuntu:~$ conda activate RKNN-Toolkit2
```

##### 2.1.1.4 RKNN-Toolkit2 Installation

After activating the RKNN-Toolkit2 Conda environment, install the toolkit from a pip package index or a local wheel.

1. Install via a pip source

```bash
(RKNN-Toolkit2) forlinx@ubuntu:~$ pip install rknn-toolkit2 -i https://pypi.org/simple

# if RKNN-Toolkit2 is already installed, upgrade it with the following command
pip install rknn-toolkit2 -i https://pypi.org/simple --upgrade
```

2. Install via a local wheel package
Transfer the rknn-toolkit2 folder of the RKNN-Toolkit2 project to the /home/forlinx directory of the virtual machine.

```bash
(RKNN-Toolkit2) forlinx@ubuntu:~$ pip install -r rknn-toolkit2/packages/x86_64/requirements_cp38-2.3.2.txt
# select a different requirements file according to the Python version and processor architecture, where cpxx is the Python version number

# install RKNN-Toolkit2
(RKNN-Toolkit2) forlinx@ubuntu:~$ pip install rknn-toolkit2/packages/x86_64/rknn_toolkit2-2.3.2-cp38-cp38-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
# select a different wheel package file according to the Python version and processor architecture, where x.x.x is the RKNN-Toolkit2 version number and cpxx is the Python version number
```

Run the following command to verify the installation. No error should be reported:

```bash
(RKNN-Toolkit2) forlinx@ubuntu:~$ python3
Python 3.8.20 | packaged by conda-forge | (default, Sep 30 2024, 17:52:49)
[GCC 13.3.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from rknn.api import RKNN      # no error after entering from rknn.api import RKNN
>>>
```

#### 2.1.2 Installation via Docker

##### 2.1.2.1 Docker Installation

Install the Docker tool according to the official Docker installation manual:
[https://docs.docker.com/install/linux/docker-ce/ubuntu/](https://docs.docker.com/install/linux/docker-ce/ubuntu/)
Add the forlinx user to the docker user group:

```bash
# create the docker user group
forlinx@ubuntu:~$ sudo groupadd docker

# add the forlinx user to the docker user group
forlinx@ubuntu:~$sudo usermod -aG docker$USER

# update and activate the docker user group
forlinx@ubuntu:~$ newgrp docker

# verify that docker commands can be run without sudo
forlinx@ubuntu:~$ docker run hello-world
```

Expected output:

```bash
Unable to find image 'hello-world:latest' locally
latest: Pulling from library/hello-world
17eec7bbc9d7: Pull complete
ea52d2000f90: Download complete
Digest: sha256:ef54e839ef541993b4e87f25e752f7cf4238fa55f017957c2eb44077083d7a6a
Status: Downloaded newer image for hello-world:latest

Hello from Docker!
This message shows that your installation appears to be working correctly.
```

##### 2.1.2.2 Image Preparation

Build a Docker image using the Dockerfile.
Transfer the rknn-toolkit2 folder of the RKNN-Toolkit2 project to the /home/forlinx directory of the virtual machine. The rknn-toolkit2/docker/docker_file folder contains the Dockerfile for building the RKNN-Toolkit2 development environment.

```bash
forlinx@ubuntu:~$ cd rknn-toolkit2/docker/docker_file/ubuntu_20_04_cp38
forlinx@ubuntu:~/rknn-toolkit2/docker/docker_file/ubuntu_20_04_cp38$ docker build -f Dockerfile_ubuntu_20_04_for_cp38 -t rknn-toolkit2:2.3.2-cp38 .
```

##### 2.1.2.3 Image Information

After building or loading the image, inspect it:

```bash
forlinx@ubuntu:~ docker images
```

##### 2.1.2.4 Image Execution

Run the following command to start a container from the Docker image and open its Bash shell:

```bash
forlinx@ubuntu:~docker run -t -i --privileged -v /dev/bus/usb:/dev/bus/usb rknn-toolkit2:2.3.2-cp38 /bin/bash
```

To map the examples folder's code into the Docker environment, add the "-v :" parameter.

```bash
forlinx@ubuntu:~$ docker run -t -i --privileged -v /dev/bus/usb:/dev/bus/usb  -v /home/forlinx/rknn-toolkit2/examples:/examples rknn-toolkit2:2.3.2-cp38 /bin/bash
```

##### 2.1.2.5 Example Execution

```bash
root@6413d8f3c79d:/# cd examples/onnx/yolov5
root@6413d8f3c79d:/examples/onnx/yolov5# python test.py
```

After the script runs successfully, the result is as follows:

```bash
class        score    xmin, ymin, xmax, ymax

person       0.884   [ 208,  244,  286,  506]
person       0.868   [ 478,  236,  559,  528]
person       0.825   [ 110,  238,  230,  533]
person       0.334   [  79,  353,  122,  517]
bus         0.705   [  92,  128,  554,  467]
```

### 2.2 RKLLM-Toolkit Installation

#### 2.2.1 Installation via pip

##### 2.2.1.1 Python Environment Setup

```bash
forlinx@ubuntu:~$ sudo apt-get update
forlinx@ubuntu:~$ sudo apt-get install python3 python3-dev python3-pip
forlinx@ubuntu:~$ sudo apt-get install libxslt1-dev zlib1g zlib1g-dev libglib2.0-0 libsm6 libgl1-mesa-glx libprotobuf-dev gcc
```

##### 2.2.1.2 Miniforge Installation

Download the Miniforge installer:

```bash
forlinx@ubuntu:~$ wget -c https://mirrors.tuna.tsinghua.edu.cn/github-release/conda-forge/miniforge/LatestRelease/Miniforge3-Linux-x86_64.sh
```

Install Miniforge:

```bash
forlinx@ubuntu:~$ chmod 777 Miniforge3-Linux-x86_64.sh
forlinx@ubuntu:~$ bash Miniforge3-Linux-x86_64.sh
```

##### 2.2.1.3 RKLLM-Toolkit Conda Environment Creation

Enter the Conda base environment:

```bash
forlinx@ubuntu:~$ source ~/miniforge3/bin/activate # the directory where Miniforge is installed
```

Create a Conda environment named RKLLM-Toolkit with Python 3.8, as specified in the source documentation:

```bash
(base) forlinx@ubuntu:~$ conda create -n RKLLM-Toolkit python=3.8

Proceed ([y]/n)? y    # enter y
```

Enter the RKLLM-Toolkit Conda environment:

```bash
(base) forlinx@ubuntu:~ conda activate RKLLM-Toolkit
```

##### 2.2.1.4 RKLLM-Toolkit Installation

Transfer the rknn-llm folder of the RKLLM-Toolkit project to the /home/forlinx directory of the virtual machine. In the RKLLM-Toolkit Conda environment, install the provided toolchain wheel using pip. The installer automatically downloads the required dependencies. Download the project files from: [https://github.com/airockchip/rknn-llm/archive/refs/tags/release-v1.2.2.zip](https://github.com/airockchip/rknn-llm/archive/refs/tags/release-v1.2.2.zip).

```bash
(RKLLM-Toolkit) forlinx@ubuntu:~$ pip install rknn-llm/rkllm-toolkit/packages/rkllm_toolkit-1.2.2-cp38-cp38-linux_x86_64.whl
```

### 2.3 Board-Side NPU Environment Setup

Command:

```bash
cat /sys/kernel/debug/rknpu/version
```

Example output:

```bash
RKNPU driver: v0.9.8
```

## 3. Model Deployment Examples

### 3.1 YOLOv5 Model Deployment Example

#### 3.1.1 Model Conversion

Transfer the rknn_model_zoo folder of the RKNN Model Zoo project to the /home/forlinx directory of the virtual machine. Download the project files from: [https://github.com/airockchip/rknn_model_zoo](https://github.com/airockchip/rknn_model_zoo).

##### 3.1.1.1 RKNN-Toolkit2 Conda Environment Activation

```bash
forlinx@ubuntu:~$ source ~/miniforge3/bin/activate                     # the directory where Miniforge is installed
(base) forlinx@ubuntu:~$ conda activate RKNN-Toolkit2
```

##### 3.1.1.2 Model Download

```bash
(RKNN-Toolkit2) forlinx@ubuntu:~$ cd rknn_model_zoo/examples/yolov5/model
(RKNN-Toolkit2) forlinx@ubuntu:~/rknn_model_zoo/examples/yolov5/model$ chmod +x download_model.sh
(RKNN-Toolkit2) forlinx@ubuntu:~/rknn_model_zoo/examples/yolov5/model$ ./download_model.sh
```

##### 3.1.1.3 Model Conversion

```bash
(RKNN-Toolkit2) forlinx@ubuntu:~$ cd rknn_model_zoo/examples/yolov5/python
(RKNN-Toolkit2) forlinx@ubuntu:~/rknn_model_zoo/examples/yolov5/python$ python convert.py ../model/yolov5s_relu.onnx rk3588 i8 ../model/yolov5s_relu.rknn
```

The converted model is saved at rknn_model_zoo/examples/yolov5/model/ yolov5s_relu.rknn.

#### 3.1.2 Model Deployment

##### 3.1.2.1 Cross-Compiler Installation

1. Install CMake

```bash
forlinx@ubuntu:~$ sudo apt update           # update the package list
forlinx@ubuntu:~$ sudo apt install cmake    # install cmake
```

2. Install the compiler

GCC archive: User Materials\5-Examples and Patches\npu_demos\gcc-linaro-6.3.1-2017.05-x86_64_aarch64-linux-gnu.tar.xz
Copy the GCC software package to the /home/forlinx directory of the virtual machine and extract it.

```bash
forlinx@ubuntu:~$ tar -xf gcc-linaro-6.3.1-2017.05-x86_64_aarch64-linux-gnu.tar.xz
```

The GCC compiler path is /home/forlinx/gcc-linaro-6.3.1-2017.05-x86_64_aarch64-linux-gnu/bin/aarch64-linux-gnu.

3. Specify the gcc cross compiler path in the build-linux.sh script under the rknn_model_zoo project

```bash
# add to the beginning of the build-linux.sh script
GCC_COMPILER=/home/forlinx/gcc-linaro-6.3.1-2017.05-x86_64_aarch64-linux-gnu/bin/aarch64-linux-gnu
```

##### 3.1.2.2 Build

```bash
forlinx@ubuntu:~$ cd rknn_model_zoo
forlinx@ubuntu:~/rknn_model_zoo$ chmod +x build-linux.sh
forlinx@ubuntu:~/rknn_model_zoo$ ./build-linux.sh -t rk3588 -a aarch64 -d yolov5
```

##### 3.1.2.3 Board-Side Execution

Push the rknn_yolov5_demo folder under the rknn_model_zoo/install/rk3588_linux_aarch64 directory to the /home/forlinx/ directory on the board.

```bash
root@OK3588-UP5-buildroot:~$ cd rknn_yolov5_demo
root@OK3588-UP5-buildroot:/home/forlinx/rknn_yolov5_demo# chmod +x rknn_yolov5_demo
root@OK3588-UP5-buildroot:/home/forlinx/rknn_yolov5_demo# export LD_LIBRARY_PATH=./lib
root@OK3588-UP5-buildroot:/home/forlinx/rknn_yolov5_demo# ./rknn_yolov5_demo model/yolov5s_relu.rknn model/bus.jpg
```

The output image out.png is generated in the current directory, as shown below:
![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/npu-development-case-manual-en/1796799913505_707dfe87_594c_4944_b1c9_0d7e13ef082e.png)

### 3.2 DeepSeek Model Deployment Example

#### 3.2.1 Model Conversion

##### 3.2.1.1 RKLLM-Toolkit Conda Environment Activation

```bash
forlinx@ubuntu:~$ source ~/miniforge3/bin/activate          # the directory where Miniforge is installed
(base) forlinx@ubuntu:~$ conda activate RKLLM-Toolkit
```

##### 3.2.1.2 Model Download

Model path: User Materials\5-Examples and Patches\npu_demos\DeepSeek-R1-Distill-Qwen-1.5B

Or download the DeepSeek-R1-Distill-Qwen-1.5B model from [https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B/tree/main](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B/tree/main).
![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/npu-development-case-manual-en/1796799913677_67c8e7f3_29c6_41a4_b828_43d6367ac19a.png)

Rename the downloaded folder to DeepSeek-R1-Distill-Qwen-1.5B and transfer it to the /home/forlinx/rknn-llm/examples path of the virtual machine.

##### 3.2.1.3 Model Conversion

Change to the directory containing `export_rkllm.py`:

```bash
(RKLLM-Toolkit) forlinx@ubuntu:~$ cd /home/forlinx/rknn-llm/examples/rkllm_api_demo/export
```

Modify the model path in the export_rkllm.py script to the actual path where DeepSeek-R1-Distill-Qwen-1.5B is located, and modify the target platform and the number of NPU cores.

```python
from rkllm.api import RKLLM
import os
os.environ['CUDA_VISIBLE_DEVICES']='0'

'''
https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B

Download the DeepSeek R1 model from the above url.
'''

modelpath = '/home/forlinx/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B'     # modify to the actual path
llm = RKLLM()

# Load model
# Use 'export CUDA_VISIBLE_DEVICES=0' to specify GPU device
# device options ['cpu', 'cuda']
# dtype  options ['float32', 'float16', 'bfloat16']
# Using 'bfloat16' or 'float16' can significantly reduce memory consumption but at the cost of lower precision
# compared to 'float32'. Choose the appropriate dtype based on your hardware and model requirements.
ret = llm.load_huggingface(model=modelpath, model_lora = None, device='cuda', dtype="float32", custom_config=None, load_weight=True)
# ret = llm.load_gguf(model = modelpath)
if ret != 0:
    print('Load model failed!')
    exit(ret)

# Build model
dataset = "./data_quant.json"
# Json file format, please note to add prompt in the input,like this:
# [{"input":"Human: Hello!\nAssistant: ", "target": "Hello! I am the AI assistant KK!"},...]
# Different quantization methods are optimized for different algorithms:
# w8a8/w8a8_gx   is recommended to use the normal algorithm.
# w4a16/w4a16_gx is recommended to use the grq algorithm.
qparams = None # Use extra_qparams
target_platform = "RK3588"                                          # modify the platform
optimization_level = 1
quantized_dtype = "W8A8"
quantized_algorithm = "normal"
num_npu_core = 3                                                    # modify the number of NPU cores

ret = llm.build(do_quantization=True, optimization_level=optimization_level, quantized_dtype=quantized_dtype,
                quantized_algorithm=quantized_algorithm, target_platform=target_platform, num_npu_core=num_npu_core, extra_qparams=qparams, dataset=dataset, hybrid_rate=0, max_context=4096)
if ret != 0:
    print('Build model failed!')
    exit(ret)

# Export rkllm model
ret = llm.export_rkllm(f"./{os.path.basename(modelpath)}_{quantized_dtype}_{target_platform}.rkllm")
if ret != 0:
    print('Export model failed!')
    exit(ret)
```

Convert the model:

```bash
# the model conversion takes a long time, please wait patiently
(RKLLM-Toolkit) forlinx@ubuntu:~/rknn-llm/examples/rkllm_api_demo/export$ python3 generate_data_quant.py -m /home/forlinx/rknn-llm/examples/DeepSeek-R1-Distill-Qwen-1.5B
```

Export the model:

```bash
(RKLLM-Toolkit) forlinx@ubuntu:~$ python export_rkllm.py
```

#### 3.2.2 Model Deployment

##### 3.2.2.1 Cross-Compiler Installation

```bash
forlinx@ubuntu:~$ mkdir -p ~/opts/
forlinx@ubuntu:~$ cd ~/opts/
forlinx@ubuntu:~/opts$ wget https://developer.arm.com/-/media/Files/downloads/gnu-a/10.2-2020.11/binrel/gcc-arm-10.2-2020.11-x86_64-aarch64-none-linux-gnu.tar.xz
forlinx@ubuntu:~/opts$ tar -xvf gcc-arm-10.2-2020.11-x86_64-aarch64-none-linux-gnu.tar.xz
```

Verify the installation:

```bash
# check the C compiler version
forlinx@ubuntu:~/opts$ ~/opts/gcc-arm-10.2-2020.11-x86_64-aarch64-none-linux-gnu/bin/aarch64-none-linux-gnu-gcc --version
```

##### 3.2.2.2 Build

```bash
forlinx@ubuntu:~/opts$ cd ~/rknn-llm/examples/rkllm_api_demo/deploy
```

```bash
forlinx@ubuntu:~/rknn-llm/examples/rkllm_api_demo/deploy$ vi ./build-linux.sh
#!/bin/bash
# Debug / Release / RelWithDebInfo
set -e
if [[ -z ${BUILD_TYPE} ]];then
    BUILD_TYPE=Release
fi

# modify to the actual installation path of the cross compiler
GCC_COMPILER_PATH=~/opts/gcc-arm-10.2-2020.11-x86_64-aarch64-none-linux-gnu/bin/aarch64-none-linux-gnu

C_COMPILER=${GCC_COMPILER_PATH}-gcc
CXX_COMPILER=${GCC_COMPILER_PATH}-g++
STRIP_COMPILER=${GCC_COMPILER_PATH}-strip

TARGET_ARCH=aarch64
TARGET_PLATFORM=linux
if [[ -n ${TARGET_ARCH} ]];then
TARGET_PLATFORM=${TARGET_PLATFORM}_${TARGET_ARCH}
fi

ROOT_PWD=$( cd "$( dirname $0 )" && cd -P "$( dirname "$SOURCE" )" && pwd )
BUILD_DIR=${ROOT_PWD}/build/build_${TARGET_PLATFORM}_${BUILD_TYPE}

if [[ ! -d "${BUILD_DIR}" ]]; then
  mkdir -p ${BUILD_DIR}
fi

cd ${BUILD_DIR}
cmake ../.. \
    -DCMAKE_SYSTEM_PROCESSOR=${TARGET_ARCH} \
    -DCMAKE_SYSTEM_NAME=Linux \
    -DCMAKE_C_COMPILER=${C_COMPILER} \
    -DCMAKE_CXX_COMPILER=${CXX_COMPILER} \
    -DCMAKE_BUILD_TYPE=${BUILD_TYPE} \
    -DCMAKE_POSITION_INDEPENDENT_CODE=ON

make -j4
make install

```

```bash
forlinx@ubuntu:~/rknn-llm/examples/rkllm_api_demo/deploy$ chmod +x build-linux.sh
forlinx@ubuntu:~/rknn-llm/examples/rkllm_api_demo/deploy$ ./build-linux.sh
```

##### 3.2.2.3 Board-Side Execution

Push the demo_Linux_aarch64 folder under the rknn-llm/examples/rkllm_api_demo/deploy/install directory and the model file DeepSeek-R1-Distill-Qwen-1.5B_W8A8_RK3588.rkllm under the rknn-llm/examples/rkllm_api_demo/export directory to the /home/forlinx/ directory on the board.

```bash
root@OK3588-UP5-buildroot:/home/forlinx/demo_Linux_aarch64# chmod +x llm_demo
root@OK3588-UP5-buildroot:~/demo_Linux_aarch64# export LD_LIBRARY_PATH=./lib
root@OK3588-UP5-buildroot:~/demo_Linux_aarch64# ./llm_demo ../DeepSeek-R1-Distill-Qwen-1.5B_W8A8_RK3588.rkllm 1024 2048
./llm_demo: error while loading shared libraries: libgomp.so.1: cannot open shared object file: No such file or directory
```

If the `libgomp.so.1` shared library is missing, follow these steps:

Extract User Materials\5-Examples and Patches\npu_demos\libgomp1_10.2.1-6_arm64.deb on the computer.

Alternatively, download it from [https://ftp.debian.org/debian/pool/main/g/gcc-10/libgomp1_10.2.1-6_arm64.deb](https://ftp.debian.org/debian/pool/main/g/gcc-10/libgomp1_10.2.1-6_arm64.deb).

Copy the extracted data.tar file to the /root directory of the development board.

```bash
root@OK3588-UP5-buildroot:~# tar -xvf data.tar -C /
./
./usr/
./usr/lib/
./usr/lib/aarch64-linux-gnu/
./usr/lib/aarch64-linux-gnu/libgomp.so.1.0.0
./usr/share/
./usr/share/doc/
./usr/lib/aarch64-linux-gnu/libgomp.so.1
./usr/share/doc/libgomp1
```

Example output:

```bash
root@OK3588-UP5-buildroot:~/demo_Linux_aarch64# export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/usr/lib/aarch64-linux-gnu/:./lib
root@OK3588-UP5-buildroot:~/demo_Linux_aarch64# ./llm_demo ../DeepSeek-R1-Distill-Qwen-1.5B_W8A8_RK3588.rkllm 1024 2048
rkllm init start
I rkllm: rkllm-runtime version: 1.2.2, rknpu driver version: 0.9.8, platform: RK3588
I rkllm: loading rkllm model from ../DeepSeek-R1-Distill-Qwen-1.5B_W8A8_RK3588.rkllm
I rkllm: rkllm-toolkit version: 1.2.2, max_context_limit: 4096, npu_core_num: 3, target_platform: RK3588, model_dtype: W8A8
I rkllm: Enabled cpus: [4, 5, 6, 7]
I rkllm: Enabled cpus num: 4
rkllm init success

**********************enter the number of the question below to get an answer, or enter your own question********************

[0] There is a cage with a number of chickens and rabbits. Counting them, there are 14 heads and 38 legs in total. How many chickens and how many rabbits are there?
[1] There are 28 children standing in a row. Counting from the left, the 10th one is Xue Dou. Counting from the right, what position is he in?

*************************************************************************


user: Introduce Forlinx Embedded company
robot: Well, now I need to introduce Forlinx Embedded company. First, I need to understand what Forlinx is, then their business scope, and finally their core competitiveness and market position.

Forlinx is a company focused on embedded technology, with expertise mainly in chips, circuit boards, and solutions. They provide various types of embedded devices, such as mobile phones, tablets, and servers. These devices are commonly used in the Internet of Things (IoT) and edge computing fields because they can transfer data from the cloud to terminal devices while processing real-time information.

Next is their business scope. Forlinx's market coverage is very broad, including China, the United States, Europe, and Southeast Asia. They have strong capabilities in chip design, which may involve microcontrollers, embedded processors, and other technologies. They also provide circuit board design and manufacturing services to help customers develop efficient and durable devices.

Then comes the core competitiveness part. Forlinx has certain advantages in chip design, especially in meeting the needs of high-precision and high-performance computing. Their products support multiple operating systems such as iOS, Android, and Windows, which allows them to cover applications on different platforms. In addition, they provide customized solutions that can be optimized according to customer needs to ensure device performance and durability.

In terms of market position, Forlinx is at a mid-to-high level in the embedded field. They have significant influence in IoT and edge computing, and may maintain their advantage through patents and technological leadership. Their customers include large enterprises such as Huawei, Samsung, and Apple, as well as startups.

Finally, I need to summarize the introduction of Forlinx, emphasizing its technical strength, product coverage, and market position, and explaining why it is so important in the embedded field.
</think>
Forlinx Embedded is a company focused on the research, development, and manufacturing of embedded technology. Its main business covers chip design, circuit board manufacturing, and solutions. The details are as follows:

1. **Company background**:
   - Forlinx was founded in 2006 and is headquartered in Baoding, Hebei Province.
   - As one of the world's leading embedded technology companies, Forlinx has significant advantages in chip design, circuit board manufacturing, and device development.

2. **Business scope**:
   - **Chips and processors**: provides a variety of microcontrollers, embedded processors, and high-performance computing solutions.
   - **Circuit board design**: covers full-lifecycle circuit board design services from single-chip microcomputers to large servers.
   - **Device manufacturing**: produces various embedded devices such as mobile phones, tablets, and IoT devices.

3. **Core competitiveness**:
   - **Chip technology**: has significant technical advantages in high-precision and high-performance computing, supporting multiple operating systems (iOS, Android, Windows).
   - **Customized services**: provides customized solutions to meet the optimization needs of different customers.
   - **Market position**: holds a mid-to-high position globally, especially in IoT and edge computing.

4. **Market influence**:
   - Through patents and technological leadership, Forlinx has become a technology benchmark in the embedded field. Its products are widely used by large enterprises such as Huawei, Samsung, and Apple, as well as startups.

5. **Future outlook**:
   - Forlinx plans to continue expanding its business, especially in AI and edge computing, promoting the further development of embedded technology.

In short, as a world-leading embedded technology company, Forlinx occupies an important position in IoT and edge computing with its strong technical strength and broad market coverage.

```

## 4. RKNN-Toolkit2 Supported Operators

For the RKNN-Toolkit2 supported operators for ONNX, PyTorch, Caffe, TensorFlow, and Darknet, see User Materials\5-Examples and Patches\npu_demos\rknn-toolkit2\doc\RKNNToolKit2_OP_Support-2.3.2.md.

## 5. Common Commands

Check the NPU driver version:

```bash
root@OK3588-UP5-buildroot:~/rknn_yolov5_demo# cat /sys/kernel/debug/rknpu/version
RKNPU driver: v0.9.8
```

Check NPU utilization:

```bash
root@OK3588-UP5-buildroot:~/rknn_yolov5_demo# cat /sys/kernel/debug/rknpu/load
NPU load:  Core0:  0%, Core1:  0%, Core2:  0%,
```
