# OK3588 Ubuntu 22.04 DEEPX M1M Accelerator Integration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | — | No revision history provided in the source. |

## AI Accelerator Specifications

| Item | Specification |
| --- | --- |
| Computing power | 25 TOPS |
| Interface | PCIe Gen3 x 4 |
| Memory | 2 GB LPDDR4 |
| Power consumption | 3 W |
| Operating temperature | 0 to 70 °C, commercial grade |
| | -40 to 85 °C, industrial grade |
| AI frameworks | Ultralytics, PyTorch, TensorFlow, ONNX, Keras |
| System support | x86 and ARM-based architectures |
| OS support | Ubuntu 24.04, 22.04, and 20.04 LTS |

Note: The development board must have at least 4 GB of RAM.

DeepX website: [https://deepx.ai/products/dx-m1m/](https://deepx.ai/products/dx-m1m/)

## DXNN SDK Architecture

The DXNN SDK is a complete software development platform covering the full workflow from AI model compilation and optimization to edge deployment and inference. It has two core parts: the AI model compilation environment on the left and the AI model runtime environment on the right. The compilation environment converts trained AI models into the proprietary `.dxnn` format for the DEEPX NPU. The runtime environment runs `.dxnn` models on the actual NPU hardware and integrates them into applications.

![DXNN SDK architecture](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-ubuntu-22-04-deepx-m1m-accelerator-integration-en/1790564733091_705d319f_a966_4b88_b24e_161f76cec130.png)

![DXNN SDK workflow](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-ubuntu-22-04-deepx-m1m-accelerator-integration-en/1790564721869_ccdd5d7f_6aa5_46db_b7fd_3e8b71237bf5.png)

As shown in the architecture above, adapting the DEEPX AI accelerator requires two environments: an AI compilation environment running on a PC and an AI runtime environment running on the SoM. The tools used in these two environments are described below.

### PC Side

- **DX-COM**: The core compiler. It converts generic ONNX models into the `.dxnn` format recognized by the accelerator. Unlike other conversion tools, DX-COM requires two files: the ONNX model file and the model JSON file.
- **DX-TRON**: A GUI visualization tool for analyzing `.dxnn` model structure and workload distribution.
- **DX-ModelZoo**: A pretrained model repository providing ONNX models, JSON files, and precompiled `.dxnn` files for rapid model deployment.

### Board Side

- **`dx_dma.ko` and `dxrt_driver.ko`**: Driver modules compiled from the PC-side source code. The compiled modules must be ported to the development board and loaded to enable PCIe communication and NPU resource scheduling.
- **DX-RT**: The accelerator firmware and core software running on the DEEPX NPU. It handles model loading and I/O buffer management and is controlled through C++ or Python APIs.
- **DX-APP**: Reference code examples for vision tasks such as image classification, object detection, and face recognition. These examples help developers deploy AI applications quickly.

## Setting Up the PC Environment

### Installing DX-COM

#### Installing Dependencies

Before installing DX-COM, install the following system libraries to support the core tools and graphics operations.

```bash
forlinx@ubuntu:~$ sudo apt-get update
forlinx@ubuntu:~$ sudo apt-get install -y --no-install-recommends libgl1-mesa-glx libglib2.0-0 make
```

`libgl1-mesa-glx` provides OpenGL runtime support for graphics processing. `libglib2.0-0` is a core utility library related to GNOME and GTK.

#### Installing DX-COM

```bash
forlinx@ubuntu:~$ git clone https://github.com/DEEPX-AI/dx-compiler.git
forlinx@ubuntu:~$ ./dx-compiler/install.sh --target=dx_com
```

#### Verification and Usage

After installation, activate the virtual environment `venv-dx-compiler-local` to verify the installation.

```bash
# Activate the virtual environment
forlinx@ubuntu:~$ source ./dx-compiler/venv-dx-compiler-local/bin/activate
# Verify the installed version, CLI and Python module
(venv-dx-compiler-local) forlinx@ubuntu:~$ dxcom --version
DX-COM (DEEPX Compiler) 2.4.0
Copyright (C) 2022-2025 DEEPX Inc.
Target Hardware: M1
(venv-dx-compiler-local) forlinx@ubuntu:~$ python3 -c "import dx_com; print(dx_com.__version__)"
2.4.0-rc.5
# Access the help documentation
(venv-dx-compiler-local) forlinx@ubuntu:~$ dxcom -h
```

### Installing DX-TRON (Optional)

DX-TRON is a visual analysis tool for checking model structure and workload distribution.

#### Installation

```bash
forlinx@ubuntu:~$ ./dx-compiler/install.sh --target=dx_tron
```

#### Running

1. Local execution: enter `dxtron` in the terminal.

   ```bash
   forlinx@ubuntu:~$ dxtron
   ```

2. Web server execution: run the web server script and specify a port.

   ```bash
   forlinx@ubuntu:~$ ./dx-compiler/run_dxtron_web.sh --port=8080
   ```

Then open [http://localhost:8080](http://localhost:8080) in a browser.

### Installing DX-ModelZoo

[https://developer.deepx.ai/modelzoo/](https://developer.deepx.ai/modelzoo/)

![DX-ModelZoo website](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-ubuntu-22-04-deepx-m1m-accelerator-integration-en/1790574568843_8df7bfd3_ceac_41be_9916_d8b88e82e7d5.png)

## Setting Up the Board Environment

This section describes how to adapt the DEEPX AI accelerator on the OK3588 and prepare the AI model runtime environment.

### Installing the Driver

#### Compiling the Driver

The driver must be compiled before installation. The following procedure describes driver compilation in the VMware virtual machine provided for the OK3588.

First copy the source code, then compile the kernel source code, and finally compile the DEEPX driver.

For the complete build flow, refer to the corresponding system compilation chapter.

[04 Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3588/bl87uh4gda2her8c)

Compile the DEEPX driver:

```bash
forlinx@ubuntu:~$ git clone https://github.com/DEEPX-AI/dx_rt_npu_linux_driver.git
forlinx@ubuntu:~$ cd /home/forlinx/dx_rt_npu_linux_driver/modules
forlinx@ubuntu:~/dx_rt_npu_linux_driver/modules$ ./build.sh -d m1 -m deepx -a arm64 -t /home/forlinx/sourcecode/OK3588-linux-source/prebuilts/gcc/linux-x86/aarch64/gcc-arm-10.3-2021.07-x86_64-aarch64-none-linux-gnu/bin/aarch64-none-linux-gnu- -k /home/forlinx/sourcecode/OK3588-linux-source/kernel
```

The compiled driver `dx_dma.ko` is located at `/home/forlinx/dx_rt_npu_linux_driver/pci_deepx/dx_dma.ko`. The driver `dxrt_driver.ko` is located at `/home/forlinx/dx_rt_npu_linux_driver/modules/rt/dxrt_driver.ko`.

#### Installing the Driver

Push the `dx_rt_npu_linux_driver-main` folder from the virtual machine to `/userdata/` on the development board. This folder contains the compiled driver files `dx_dma.ko` and `dxrt_driver.ko`. Then run the following commands.

```bash
root@ok3588:~# cd /userdata
root@ok3588:/userdata# cd dx_rt_npu_linux_driver-main/modules/pci_deepx
root@ok3588:/userdata/dx_rt_npu_linux_driver-main/modules/pci_deepx# sudo insmod dx_dma.ko
root@ok3588:/userdata/dx_rt_npu_linux_driver-main/modules/pci_deepx# cd /userdata/dx_rt_npu_linux_driver-main/modules/rt
root@ok3588:/userdata/dx_rt_npu_linux_driver-main/modules/rt# sudo insmod dxrt_driver.ko
```

Then run:

```bash
root@ok3588:/userdata/dx_rt_npu_linux_driver-main/modules/rt# cd /userdata/dx_rt_npu_linux_driver-main
root@ok3588:/userdata/dx_rt_npu_linux_driver-main# chmod +x *.sh sanity/*.sh
root@ok3588:/userdata/dx_rt_npu_linux_driver-main# ./sanity_check.sh
```

The following output indicates that the driver was loaded successfully.

Note:

1. Install the driver after connecting the AI accelerator.
2. The driver must be reloaded after every system restart. You can configure a startup script. For reference, see [OK3588 5.10.160 Forlinx Desktop 22.04 Starting an Application with a GUI at Boot](https://forlinx-book.yuque.com/rh74yu/rkword/wg26gu0gccg511yt#HeiRy).

### Installing DX-RT

System requirements:

- CPU: amd64 (x86_64) or aarch64 (arm64).
- Memory: 8 GB RAM, 16 GB or more recommended.
- Storage: at least 4 GB of free disk space.
- Operating system: Ubuntu 18.04, 20.04, 22.04, or 24.04 (x64); Debian 12 or Debian 13 (x64).

Install DX-RT:

```bash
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

Then run:

```bash
(dxrt_build_venv) root@ok3588:/userdata/dx_rt# dxrt-cli --status
```

The following output indicates that DX-RT was installed successfully.

### Installing DX-APP

```bash
root@ok3588:/userdata# git clone https://github.com/DEEPX-AI/dx_app.git
root@ok3588:/userdata# cd dx_app
root@ok3588:/userdata/dx_app# ./install.sh --all
```

## Model Deployment Examples

### MobileNetV2 Deployment Example

Developers can download ONNX models, JSON configuration files, and precompiled `.dxnn` binaries for other models directly from DX-ModelZoo. The following example uses three downloaded sample models to demonstrate model conversion and deployment.

#### Model Conversion

```bash
# Activate the virtual environment
forlinx@ubuntu:~$ source ./dx-compiler/venv-dx-compiler-local/bin/activate
(venv-dx-compiler-local) forlinx@ubuntu:~$ cd dx-compiler/dx_com
(venv-dx-compiler-local) forlinx@ubuntu:~/dx-compiler/dx_com$ dxcom -m ./sample_models/onnx/MobileNetV2-1.onnx -c ./sample_models/json/MobileNetV2-1.json -o ./output_models
```

The converted model is saved at `/home/forlinx/dx-compiler/dx_com/output_models/MobileNetV2-1.dxnn`.

#### Model Deployment

```bash
root@ok3588:~# cd /userdata/dx_app
# Build the executable
root@ok3588:/userdata/dx_app# ./build.sh --target mobilenetv2_async
```

Create a `models` directory under `/userdata/dx_app/` on the development board and push the converted model `MobileNetV2-1.dxnn` to `/userdata/dx_app/models/`.

```bash
root@ok3588:/userdata/dx_app# mkdir models
```

#### Running on the Board

```bash
root@ok3588:/userdata/dx_app# su - forlinx
forlinx@ok3588:~$ cd /userdata/dx_app
forlinx@ok3588:/userdata/dx_app$ export DISPLAY=:0.0
forlinx@ok3588:/userdata/dx_app$ ./bin/mobilenetv2_async -m ./models/MobileNetV2-1.dxnn -i ./sample/ILSVRC2012/1.jpeg
```

Running result:

![MobileNetV2 inference result on the development board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-ubuntu-22-04-deepx-m1m-accelerator-integration-en/1790575046144_a4f727c8_da4e_4d7c_b8d7_c2da3f235f91.png)

### YOLOv5-s Deployment Example

#### Model Conversion

```bash
# Activate the virtual environment
forlinx@ubuntu:~$ source ./dx-compiler/venv-dx-compiler-local/bin/activate
(venv-dx-compiler-local) forlinx@ubuntu:~$ cd dx-compiler/dx_com
(venv-dx-compiler-local) forlinx@ubuntu:~/dx-compiler/dx_com$ dxcom -m ./sample_models/onnx/YOLOV5S-1.onnx -c ./sample_models/json/YOLOV5S-1.json -o ./output_models
```

The converted model is saved at `/home/forlinx/dx-compiler/dx_com/output_models/YOLOV5S-1.dxnn`.

#### Model Deployment

```bash
root@ok3588:~# cd /userdata/dx_app
# Build the executable
root@ok3588:/userdata/dx_app# ./build.sh --target yolov5s_async
```

Create a `models` directory under `/userdata/dx_app/` on the development board and push the converted model `YOLOV5S-1.dxnn` to `/userdata/dx_app/models/`.

#### Running on the Board

```bash
forlinx@ok3588:/userdata/dx_app$ export DISPLAY=:0.0
forlinx@ok3588:/userdata/dx_app$ ./bin/yolov5s_async -m ./models/YOLOV5S-1.dxnn -i ./sample/img/sample_kitchen.jpg
```

Running result:

![YOLOv5-s inference result on the development board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-ubuntu-22-04-deepx-m1m-accelerator-integration-en/1790575088319_34908092_c589_4dea_a203_f1e67660b72e.png)

### YOLOv5-s-face Deployment Example

#### Model Conversion

```bash
# Activate the virtual environment
forlinx@ubuntu:~$ source ./dx-compiler/venv-dx-compiler-local/bin/activate
(venv-dx-compiler-local) forlinx@ubuntu:~$ cd dx-compiler/dx_com
(venv-dx-compiler-local) forlinx@ubuntu:~/dx-compiler/dx_com$ dxcom -m ./sample_models/onnx/YOLOV5S_Face-1.onnx -c ./sample_models/json/YOLOV5S_Face-1.json -o ./output_models
```

The converted model is saved at `/home/forlinx/dx-compiler/dx_com/output_models/YOLOV5S_Face-1.dxnn`.

#### Model Deployment

```bash
root@ok3588:~# cd /userdata/dx_app
# Build the executable
root@ok3588:/userdata/dx_app# ./build.sh --target yolov5s_face_async
```

Create a `models` directory under `/userdata/dx_app/` on the development board and push the converted model `YOLOV5S_Face-1.dxnn` to `/userdata/dx_app/models/`.

#### Running on the Board

```bash
forlinx@ok3588:/userdata/dx_app$ export DISPLAY=:0.0
forlinx@ok3588:/userdata/dx_app$ ./bin/yolov5s_face_async -m ./models/YOLOV5S_Face-1.dxnn -i ./sample/img/sample_face.jpg
```

Running result:

![YOLOv5-s-face inference result on the development board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-ubuntu-22-04-deepx-m1m-accelerator-integration-en/1790575635065_30c651ca_e0de_48c5_9303_20cf5ce2622f.png)

## Developing and Deploying a Custom Model

The following uses YOLOv8 as an example. Refer to the training procedure below and convert the model after training.

[OK3568 5.10.160 Forlinx Desktop 22.04 Deploying a License Plate Recognition Model](https://forlinx-book.yuque.com/rh74yu/rkword/ng0qiu59e6gc13l4#Zaqsm)

Converting to the DXNN format required by DeepX needs two files: the ONNX model file and the corresponding JSON file.

### ONNX File

Change `rknn` to `onnx` in the model conversion script.

![Changing the export format from RKNN to ONNX](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-ubuntu-22-04-deepx-m1m-accelerator-integration-en/1790576142189_77ac8909_e145_4e76_90c4_78736658109a.png)

```python
from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO(r"best.pt") # path to the PT file
    model.export(format="onnx")
```

### JSON File

Download the JSON file directly from DX-ModelZoo: [https://developer.deepx.ai/modelzoo/](https://developer.deepx.ai/modelzoo/).

Find the JSON file for the corresponding YOLOv8n model and download it.

![Finding the YOLOv8n JSON file in DX-ModelZoo](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-ubuntu-22-04-deepx-m1m-accelerator-integration-en/1790576360466_b371d892_ff92_49e2_adde_80b3cc641fd0.png)

![Downloading the YOLOv8n JSON file](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-ubuntu-22-04-deepx-m1m-accelerator-integration-en/1790576373296_426ded29_63d4_4703_b8fa_ea4f43695ce1.png)

Move the ONNX and JSON files to the corresponding directories. The rest of the conversion process is the same as in section 5. Port the converted DXNN file to the development board.

```text
/home/forlinx/dx-compiler/dx_com/sample_models/onnx/
/home/forlinx/dx-compiler/dx_com/sample_models/json/
```

### Building the Executable

Enter the DX-APP directory on the development board.

```bash
./build.sh --target list        # list the buildable example programs
./build.sh --target yolov8n_async     # build the YOLOv8n example program
```

After the build succeeds, load the model and run inference.

```bash
./bin/yolov8n_async -m /home/forlinx/yolov8n.dxnn -i ./1.jpg
```

![YOLOv8n inference result on the development board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-ubuntu-22-04-deepx-m1m-accelerator-integration-en/1790576727760_9fb8cc12_5736_4717_b4a9_f54da3b59670.png)

Reference document: [OK3588+DEEPX Development Manual.docx](https://forlinx-book.yuque.com/attachments/yuque/0/2026/docx/60079601/1790577609738-2754eba6-f069-4e22-a160-70621dae79b0.docx)
