# OK3568 5.10.160 Forlinx Desktop 22.04 Deploying a License Plate Recognition Model

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2026/07/17 | V1.0 | Initial release |

## Overview

This document verifies the license plate recognition model deployment solution on the OK3568 Desktop 22.04 platform. The solution uses a YOLOv8 + CRNN model: YOLO locates the license plate, and CRNN extracts the plate characters and color information.

## Background
Software environment: OK3568-C & OK3568J-C & OK3568J-C21_Forlinx Desktop 22.04_User Data_R1

Hardware environment: FET3568_C V1.0 SoM, OK3568-C V1.2 baseboard, USB camera, LVDS display

Models used: YOLOv8n-pose + CRNN

This document covers YOLO model training, CRNN model training, RKNN model conversion, and on-board demo deployment and verification

The model training process is provided for reference only

The trained models must be converted to RKNN format using the conversion tools provided by Rockchip

## 1. YOLO Model
### 1.1 Setting Up the Training Environment
Versions used in this document: yolo 8.3.163, python 3.11.8, pytorch 2.5.0

Software used: Anaconda, PyCharm

Create an environment with Anaconda: open Anaconda Prompt

```shell
conda create -n yolo_train python=3.11 // create the Python 3.11 environment
conda activate yolo_train // activate the environment

# Install YOLO
pushd H:\ultralytics-8.3.163 // YOLO path
pip install -e . // install

# Install PyTorch (no GPU)
pip install torch==2.5.0 torchvision=0.20.0 torchaudio==2.5.0 --index-url https://download.pytorch.org/whl/cpu
# With a GPU, first check the GPU and install the driver; non-50-series cards require driver version > 11.8
nvidia-smi
# After installing the driver, install PyTorch
pip install torch==2.5.0 torchvision=0.20.0 torchaudio==2.5.0 --index-url https://download.pytorch.org/whl/cu118
# For 50-series graphics cards, run the following commands
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu128
```


### 1.2 Annotating the YOLO Dataset
Open-source license plate dataset: [CCPD Open-Source License Plate Dataset](https://gitcode.com/gh_mirrors/cc/CCPD?utm_source=csdn_github_accelerator&isLogin=1&from_link=7f613c58c366013b2b708f31cf1b017c)

The CCPD2019 dataset contains about 300,000 images, so only a subset of CCPD2020 new-energy license plates is selected for training and testing: [yolov8_license_plate.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/67652719/1784101692013-f6acfb83-a0c3-44fb-a288-b69b5f0da5c1.zip), which contains an already annotated dataset with 320 training images and 120 validation images

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img001.png)

Create dataset directories: `images` for dataset images and `labels` for annotation files

Create a Python 3.8 environment in the Anaconda Prompt terminal

```shell
conda create -n labelimg python=3.8
conda activate labelimg // activate the environment
pip install labelimg // install LabelImg
labelimg // start LabelImg
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img002.png)

Annotate the dataset. Shortcuts: W: annotate, D: next image, space: save
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img003.png)

### 1.3 Training the YOLO Model
Create the following directories in the YOLO source tree and move the annotated dataset into the source tree.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img004.png)

Add a configuration file under `ultralytics-8.3.163\ultralytics\cfg\datasets\`, or copy and rename an existing configuration file

Alternatively, add this configuration file directly: [license_plate.yaml](https://forlinx-book.yuque.com/attachments/yuque/0/2026/yaml/67652719/1784102536468-411c6317-db2f-43fe-ac84-1ec88149c903.yaml)

Change the `path` entry to the actual path

```shell
path: H:\RK\yolo\ultralytics-8.3.163\datasets\license_plate # dataset root dir
train: train/images # training set path
val: valid/images # validation set path
test:  # optional, can be omitted

# classes
names:
  0: license_plate

```

Place the YOLOv8 pre-trained model `yolov8n.pt` in the root directory and create the training script [mytrain.py](https://forlinx-book.yuque.com/attachments/yuque/0/2026/py/67652719/1784102682206-63f6fa01-090d-4211-8871-1dd14926586c.py) there, together with [yolov8n.pt](https://forlinx-book.yuque.com/attachments/yuque/0/2026/pt/67652719/1784103258719-140a66a2-62cf-4f7b-a450-44ad0b06b161.pt)

```shell
from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO(r"yolov8n.pt")
    model.train(
        data = r"license_plate.yaml",
        epochs = 100,
        imgsz = 640,
        batch = -1,
        cache = 'ram',
        workers = 1,
    )
```

Run the script and wait for training to finish.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img005.png)

The trained model files after training completes

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img006.png)

### 1.4 Validating the YOLO Model
Create the script [mypredict.py](https://forlinx-book.yuque.com/attachments/yuque/0/2026/py/67652719/1784103607659-b31931c8-2169-44ae-b760-a99299cc916e.py) in the root directory

```shell
from ultralytics import YOLO
import cv2

model = YOLO(r"H:\RK\yolo\ultralytics-8.3.163\runs\detect\train\weights\best.pt")
results = model(
    source=0,
    stream=True,
)

for result in results:
    plotted = result.plot()
    cv2.imshow("yolo inference",plotted)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
```

Run the script for model inference

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img007.png)


An alternative YOLO detection script is provided: [yolov8-test.py](https://forlinx-book.yuque.com/attachments/yuque/0/2026/py/67652719/1784105785568-83f53958-bfae-48b1-8d62-0d425ebfff80.py)

Install the `pyside6` library before using this script

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img008.png)

Expected result:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img009.png)

## 2. CRNN Model
CRNN source code: [https://github.com/we0091234/crnn_plate_recognition](https://github.com/we0091234/crnn_plate_recognition)

The source code structure is as follows

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img010.png)

`datasets` stores the text annotation files for the images; `output` is the output folder for the final model

License plate color recognition source code: [https://github.com/we0091234/crnn_plate_recognition/tree/plate_color](https://github.com/we0091234/crnn_plate_recognition/tree/plate_color)

### 2.1 Dataset Annotation
Place the license plate dataset in the source directory and run the following command to annotate the images; change the value after `--image_path` to your own dataset path

```shell
python plateLabel.py --image_path your/train/img/path/ --label_file datasets/train.txt
python plateLabel.py --image_path your/val/img/path/ --label_file datasets/val.txt
```

License plate images use the format `plate_number_index.jpg`, for example `沪KR9888_0001.jpg`

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img011.png)

After annotation, the generated annotation files can be found in the root `datasets` directory

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img012.png)

My dataset is named `plate.jpg`, so I modified `plateLabel.py` as follows to change how plate characters are extracted

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img013.png)

Example annotation file format:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img014.png)

### 2.2 Model Training
After annotation, find and add the corresponding configuration in `lib/config/360CC_config.yaml`

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img015.png)

Run model training

```shell
python train.py --cfg lib/config/360CC_config.yaml
```

Training results can be viewed in the `output` folder

### 2.3 Validating the CRNN Model
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img016.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img017.png)

Export the ONNX model

```shell
python export.py --weights saved_model/best.pth --save_path saved_model/best.onnx  --simplify
```


Without a GPU, modify the following section in `export.py`

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img018.png)

### 2.4 Training the License Plate Color Model
Source code: [https://github.com/we0091234/crnn_plate_recognition/tree/plate_color](https://github.com/we0091234/crnn_plate_recognition/tree/plate_color)

Prepare a license plate dataset with different colors, name the files by color, and use the character extraction model trained in Section 3.2

For the training method and ONNX export, refer to the source code and Section 2.2

## 3. Model Conversion
Note: Perform this step in an Ubuntu environment (virtual machine)

Tool packages are as follows

YOLOv8 source code modified by Rockchip: [ultralytics_yolov8-main.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/67652719/1784258942003-211bce12-af89-4b30-bf02-0b7c77e3ac11.zip) (for `.pt` to `.onnx` conversion)

Rockchip conversion code: [rknn_model_zoo.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/67652719/1784258999428-65ccd20b-62b8-4378-b603-76989440e27f.zip) (for `.onnx` to `.rknn` conversion)

RK toolkit: [https://github.com/airockchip/rknn-toolkit2](https://github.com/airockchip/rknn-toolkit2)

### 3.1 Setting Up the Conversion Environment
```shell
# Install rknn_toolkit2
cd /rknn-toolkit/rknn-toolkit2-2.3.2/rknn-toolkit2/packages/x86_64
# Confirm that the Python environment is Python 3.10
python --version // check the Python version
# You can try different package mirrors for installation
pip install -r requirements_cp310-2.3.2.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
pip install -r requirements_cp310-2.3.2.txt --index-url https://pypi.org/simple
pip install -r requirements_cp310-2.3.2.txt -i https://mirrors.aliyun.com/pypi/simple/

# Install the wheel package
pip install rknn_toolkit2-2.3.2-cp310-cp310-manylinux_2_17_x86_64.manylinux2014_x86_64.whl -i https://pypi.tuna.tsinghua.edu.cn/simple

# Install YOLOv8
cd /ultralytics_yolov8-main
pip install -e . -i https://pypi.tuna.tsinghua.edu.cn/simple // install the YOLOv8 environment
pip install --upgrade pip setuptools wheel // if installation fails with PEP 660, upgrade pip first and retry

# Install PyTorch (CPU) and other libraries
pip install torch==2.2.2 torchvision==0.17.2 torchaudio==2.2.2 --index-url https://download.pytorch.org/whl/cpu
pip install onnxscript==0.5.4
pip install onnx==1.16.1
```

### 3.2 Converting the YOLO Model
Enter the modified YOLO source tree and place the trained model `best.pt` in the source directory

Create the conversion script

```shell
from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO(r"best.pt") # path to the .pt file
    model.export(format="rknn")
```

Run the script

```shell
python pt2onnx.py
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img019.png)

### 3.3 Converting to the RKNN Model
Place the ONNX file of the YOLO model in the following path of `rknn_model_zoo`

```shell
cp /best.onnx /rknn_model_zoo/rknn_model_zoo-main/examples/yolov8/model
```

Run `convert.py` in the following path

```shell
cd /rknn_model_zoo/rknn_model_zoo-main/examples/yolov8/python
python convert.py ../model/best.onnx rk3568 i8 ../model/best.rknn
```

The model location is shown below

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img020.png)


General conversion script for other ONNX models (place it in the same directory as the model to be converted; here it is recommended to place it directly in the `rknn_model_zoo` directory)

```shell
from rknn.api import RKNN
import os

if __name__ == '__main__':
    platform = 'rk3568' # target deployment platform

    '''step 1: create RKNN object'''
    rknn = RKNN()

    '''step 2: load the .onnx model'''
    rknn.config(target_platform='rk3568') # target deployment platform
    print('--> Loading model')
    ret = rknn.load_onnx('best.onnx') # name of your model in the same directory
    if ret != 0:
        print('load model failed')
        exit(ret)
    print('done')

    '''step 3: building model'''
    print('-->Building model')
    ret = rknn.build(do_quantization=False)
    if ret != 0:
        print('build model failed')
        exit()
    print('done')

    '''step 4: export and save the .rknn model'''
    OUT_DIR = 'rknn_models' # folder created in the current directory to store the converted models
    RKNN_MODEL_PATH = './{}/crnn.rknn'.format(OUT_DIR) # name of the converted model
    if not os.path.exists(OUT_DIR):
        os.mkdir(OUT_DIR)
    print('--> Export RKNN model: {}'.format(RKNN_MODEL_PATH))
    ret = rknn.export_rknn(RKNN_MODEL_PATH)
    if ret != 0:
        print('Export rknn model failed.')
        exit(ret)
    print('done')

    '''step 5: release the model'''
    rknn.release()
```

After configuration, run the script to find the converted model file in the generated `rknn_models` directory

```shell
python onnx2rknn.py
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img021.png)

## 4. On-Board Deployment and Verification
Test demo: [RK3568_license_plate_detection.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/67652719/1784189456671-d94b410c-fdbd-418b-811c-3a3e8811195d.zip)

```shell
license_plate_detection_rk3568/
|—— cmakelists.txt                # build script (5 shared libraries + 1 executable)
|—— licenseplatedetect.service    # systemd auto-start unit
|—— readme.md                     # quick reference for deployment and compilation
|—— main                          # legacy executable bundled in the repository
|—— librknnapi/                   # rockchip rknn runtime
|   |—— include/                  # headers such as rknn_api.h
|   |—— arch64/1ibrknnrt.so       # aarch64 runtime library (linked by default by CMake)
|   |—— armhf/1ibrknnrt.so        # armhf runtime library (switch manually if cross-compiling)
|—— weights/
|   |—— licenseonlyint.rknn             # YOLOv8 detection + keypoint model
|   |—— aterecognitioncolortest3,rknn   # CRNN character + color recognition model
|——— src/
    |—— main.cc                   # entry point; three run modes are selected by macros
    |—— SourceHanSansSC-Extralight.otf   # font for rendering Chinese characters
    |—— engine/                   # thin wrapper around RKNNEngine
    |—— process/                  # preprocess / postprocess
    |—— threadpoo1/               # two model classes + detection worker thread pool
    |—— draw/                     # drawing with OpenCV + FreeType
    |—— uti1s/                    # data types, logging, and helper utilities
```

### 4.1 Setting Up the On-Board Runtime Environment
```shell
sudo apt update
sudo apt install cmake
sudo apt install libudev-dev
sudo apt install libharfbuzz-dev
sudo apt insatll libopencv-dev
sudo apt install libopencv-contrib-dev

```

### 4.2 Building the Test Demo
```shell
cd /RK3568_license_plate_detection // enter the source directory
cmake -S . -B build && cmake --build build
cp build/lib* /lib // requires sudo privileges
cp build/main . // place the main file in the same directory as the weights folder

sudo chmod 777 main // grant execute permission to main
./main // run the test
```

### 4.3 Model Deployment Test
Connect the USB camera and LVDS display, then run `./main`

Note: The screen must be unlocked when running the command
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/d13_img022.png)
