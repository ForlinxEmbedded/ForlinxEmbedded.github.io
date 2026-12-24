# OK3568 5.10.160 Forlinx Desktop 22.04 Deploying a License Plate Recognition Model

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/09/2026 | V1.1 | Added the on-board video stream inference method |
| 17/07/2026 | V1.0 | Initial release |

## Overview

This guide validates the license plate recognition deployment scheme on the OK3568 Forlinx Desktop 22.04 platform. The scheme uses a YOLOv8+CRNN model: the YOLO model locates the license plate, and the CRNN model extracts the plate characters and plate color information.

If only the YOLO model is to be deployed, refer to sections 1, 3, and 5.

## Background

Software environment: OK3568-C, OK3568J-C, and OK3568J-C21 with Forlinx Desktop 22.04 User Materials R1.

Hardware environment: FET3568_C V1.0 SoM, OK3568-C V1.2 carrier board, USB camera, and LVDS display.

Model: YOLOv8n-pose + CRNN.

This guide covers YOLO model training, CRNN model training, RKNN model conversion, and on-board demo deployment and validation.

The model training process is provided for reference only.

Trained models must be converted to the RKNN format with the model conversion tool provided by Rockchip.

## 1. YOLO Model

### 1.1 Setting Up the Model Training Environment

The environment used in this guide is YOLO 8.3.163, Python 3.11.8, and PyTorch 2.5.0.

The software used is Anaconda and PyCharm.

Open Anaconda Prompt and use Anaconda to create the environment.

```bash
conda create -n yolo_train python=3.11 # Create a Python 3.11 environment
conda activate yolo_train # Activate the environment

# Install YOLO
pushd H:\ultralytics-8.3.163 # YOLO path
pip install -e . # Install

# Install PyTorch without GPU support
pip install torch==2.5.0 torchvision=0.20.0 torchaudio==2.5.0 --index-url https://download.pytorch.org/whl/cpu
# For a GPU environment, first run nvidia-smi to check and install a graphics driver.
# For non-50-series GPUs, the driver version must be later than 11.8.
nvidia-smi
# After the driver is installed, install PyTorch
pip install torch==2.5.0 torchvision=0.20.0 torchaudio==2.5.0 --index-url https://download.pytorch.org/whl/cu118
# For 50-series GPUs, run the following command instead
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu128
```

### 1.2 YOLO Dataset Annotation

Open-source license plate dataset: [CCPD dataset](https://gitcode.com/gh_mirrors/cc/CCPD?utm_source=csdn_github_accelerator&isLogin=1&from_link=7f613c58c366013b2b708f31cf1b017c).

The CCPD2019 dataset contains approximately 300,000 images. This guide selects only part of the CCPD2020 new energy license plate dataset for training and testing: [yolov8_license_plate.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/67652719/1784101692013-f6acfb83-a0c3-44fb-a288-b69b5f0da5c1.zip). The archive contains an annotated dataset with 320 training images and 120 validation images.

![Annotated license plate dataset](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784102216471_eb0e6706_48b8_473e_8c4e_aadef0c2bcb4.png)

Create the dataset directories. The `images` directory stores dataset images, and the `labels` directory stores image annotation files.

Create a Python 3.8 environment in Anaconda Prompt.

```bash
conda create -n labelimg python=3.8
conda activate labelimg # Activate the environment
pip install labelimg # Install LabelImg
labelimg # Start LabelImg
```

![LabelImg annotation tool](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784101489982_8ddb0138_da30_476c_9257_39def8464943.png)

Annotate the dataset. Shortcuts: `W` to draw a bounding box, `D` for the next image, and `Space` to save.

![Dataset annotation in LabelImg](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784084836935_26582cbb_18fc_4b00_8286_b1014219514b.png)

### 1.3 YOLO Model Training

Create the following directories in the YOLO source tree and move the annotated dataset into the source tree.

![Dataset directories in the YOLO source tree](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784102064139_ee9507b5_e020_42c9_a9c2_6f3b2cbe6e41.png)

Add a configuration file under `ultralytics-8.3.163\ultralytics\cfg\datasets\`. You can copy an existing configuration file and rename it, or directly add [license_plate.yaml](https://forlinx-book.yuque.com/attachments/yuque/0/2026/yaml/67652719/1784102536468-411c6317-db2f-43fe-ac84-1ec88149c903.yaml).

Change the `path` entry to the actual dataset path.

```yaml
path: H:\RK\yolo\ultralytics-8.3.163\datasets\license_plate # dataset root dir
train: train/images # training set path
val: valid/images # validation set path
test:  # optional

# class names
names:
  0: license_plate
```

Place the YOLOv8 pretrained model `yolov8n.pt` in the root directory and create the training script [mytrain.py](https://forlinx-book.yuque.com/attachments/yuque/0/2026/py/67652719/1784102682206-63f6fa01-090d-4211-8871-1dd14926586c.py) there. The pretrained model is [yolov8n.pt](https://forlinx-book.yuque.com/attachments/yuque/0/2026/pt/67652719/1784103258719-140a66a2-62cf-4f7b-a450-44ad0b06b161.pt).

```python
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

![YOLO training progress](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784103511132_88a6041e_2479_42e5_981e_1aeb1d8371ba.png)

The trained model file is generated after training completes.

![Trained YOLO model file](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784103554940_03b52fd1_a7fe_40f0_86d3_e987b57e0103.png)

### 1.4 YOLO Model Validation

Create the script [mypredict.py](https://forlinx-book.yuque.com/attachments/yuque/0/2026/py/67652719/1784103607659-b31931c8-2169-44ae-b760-a99299cc916e.py) in the root directory.

```python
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

Run the script to perform model inference.

![Real-time YOLO inference result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784103863145_bf2c3abb_fcef_48d0_a0ff_2ce86c20ac1c.png)

An alternative YOLO detection script is provided: [yolov8-test.py](https://forlinx-book.yuque.com/attachments/yuque/0/2026/py/67652719/1784105785568-83f53958-bfae-48b1-8d62-0d425ebfff80.py).

Install the `pyside6` library before using this script.

![Installing the pyside6 library](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784105960471_a0f67842_3ec9_4300_b6ed_df073136cb2b.png)

Running result:

![YOLO detection script running result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784105766338_4aee13df_f9d5_4f6d_8967_82ac98d6feda.png)

## 2. CRNN Model

CRNN source code: [https://github.com/we0091234/crnn_plate_recognition](https://github.com/we0091234/crnn_plate_recognition).

The source tree structure is shown below.

![CRNN source tree structure](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784191773270_929e86b7_9ba4_40fd_9160_6bf72145ae73.png)

The `datasets` directory stores the annotation text files for the images, and `output` is the output directory for the final model.

License plate color recognition source code: [https://github.com/we0091234/crnn_plate_recognition/tree/plate_color](https://github.com/we0091234/crnn_plate_recognition/tree/plate_color).

### 2.1 Dataset Annotation

Place the license plate dataset in the source directory and run the following commands to annotate the images. Replace `--image_path` with the path to your own dataset.

```bash
python plateLabel.py --image_path your/train/img/path/ --label_file datasets/train.txt
python plateLabel.py --image_path your/val/img/path/ --label_file datasets/val.txt
```

The license plate images use the naming format `plate_number_index`, for example `ABC1234_0001.jpg`.

![License plate image naming format](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784193870501_715dda0f_d770_40a2_ac0e_6bf745b22f34.png)

After annotation, the generated annotation files can be found in the `datasets` directory under the root directory.

![Generated CRNN annotation files](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784194021933_b39ca886_8e3d_4484_af4f_c713bf90419c.png)

The dataset in this guide uses the `plate.jpg` naming format, so `plateLabel.py` is modified as shown below to change the way license plate characters are extracted.

![Modification to plateLabel.py](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784250377403_46296b2c_2572_4354_88ea_d3b5a29558da.png)

The annotation file format is shown below.

![CRNN annotation file format](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784250458224_73138fe0_fade_4343_8930_d44aad6e237b.png)

### 2.2 Model Training

After annotation, find and add the corresponding configuration in `lib/config/360CC_config.yaml`.

![CRNN configuration in 360CC_config.yaml](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784250684544_3ba8fa3d_5a76_415a_a606_fe8a4a9700aa.png)

Train the model.

```bash
python train.py --cfg lib/config/360CC_config.yaml
```

The training results can be viewed in the `output` directory.

### 2.3 CRNN Model Validation

![CRNN model validation result 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784254093840_d88727d9_6e71_4bf4_a0de_d8d714424c96.png)

![CRNN model validation result 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784254063379_fc1a4512_70a0_48c9_882a_0f53ee98e278.png)

Export the ONNX model.

```bash
python export.py --weights saved_model/best.pth --save_path saved_model/best.onnx  --simplify
```

If no GPU is available, modify the following part of `export.py`.

![Modification to export.py for systems without a GPU](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784259388205_d368bdbd_54b9_4bf8_92a8_b64a5e90ccee.png)

### 2.4 License Plate Color Model Training

Source code: [https://github.com/we0091234/crnn_plate_recognition/tree/plate_color](https://github.com/we0091234/crnn_plate_recognition/tree/plate_color).

Prepare license plate datasets in different colors and name them by color. The character extraction model trained in section 2.1 is also required.

For the training method and ONNX model export, refer to the source code and section 2.2.

## 3. Model Conversion

Model conversion supports RK3588, RK3576, RK3568, RK3562, RV1126B, and the corresponding industrial PC platforms. RK3572 is not supported.

Note: Perform this operation in an Ubuntu virtual machine.

The toolkits are listed below.

- Rockchip-modified YOLOv8 source code: [ultralytics_yolov8-main.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/67652719/1784258942003-211bce12-af89-4b30-bf02-0b7c77e3ac11.zip), used to convert PT models to ONNX.
- Rockchip conversion code: [rknn_model_zoo.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/67652719/1784258999428-65ccd20b-62b8-4378-b603-76989440e27f.zip), used to convert ONNX models to RKNN.
- RKNN toolkit: [https://github.com/airockchip/rknn-toolkit2](https://github.com/airockchip/rknn-toolkit2).

### 3.1 Setting Up the Conversion Environment

```bash
# Install rknn_toolkit2
cd /rknn-toolkit/rknn-toolkit2-2.3.2/rknn-toolkit2/packages/x86_64
# Check that the Python environment is Python 3.10
python --version # Check the Python version
# You can try different package indexes
pip install -r requirements_cp310-2.3.2.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
pip install -r requirements_cp310-2.3.2.txt --index-url https://pypi.org/simple
pip install -r requirements_cp310-2.3.2.txt -i https://mirrors.aliyun.com/pypi/simple/

# Install the wheel package
pip install rknn_toolkit2-2.3.2-cp310-cp310-manylinux_2_17_x86_64.manylinux2014_x86_64.whl -i https://pypi.tuna.tsinghua.edu.cn/simple

# Install YOLOv8
cd /ultralytics_yolov8-main
pip install -e . -i https://pypi.tuna.tsinghua.edu.cn/simple # Install the YOLOv8 environment
pip install --upgrade pip setuptools wheel # If a PEP 660 error occurs, upgrade pip first and then retry

# Install PyTorch for CPU and other libraries
pip install torch==2.2.2 torchvision==0.17.2 torchaudio==2.2.2 --index-url https://download.pytorch.org/whl/cpu
pip install onnxscript==0.5.4
pip install onnx==1.16.1
```

### 3.2 YOLO Model Conversion

Go to the modified YOLO source directory and place the trained YOLO model `best.pt` there.

Create the conversion script.

```python
from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO(r"best.pt") # path to the PT file
    model.export(format="rknn")
```

Run the script.

```bash
python pt2onnx.py
```

![YOLO model conversion result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784274431311_de058656_74bf_4fcb_be5d_961437a61f8e.png)

### 3.3 RKNN Model Conversion

Place the ONNX file of the YOLO model in the following path under `rknn_model_zoo`.

```bash
cp /best.onnx /rknn_model_zoo/rknn_model_zoo-main/examples/yolov8/model
```

Run `convert.py -h` to view the script configuration parameters.

```text
(birdpy3.1) forlinx@OK3576:~/rknn_model_zoo-main/examples/yolov8/python$ python convert.py -h
Usage: python3 convert.py onnx_model_path [platform] [dtype(optional)] [output_rknn_path(optional)]
       platform choose from [rk3562, rk3566, rk3568, rk3576, rk3588, rv1126b, rv1109, rv1126, rk1808]
       dtype choose from [i8, fp] for [rk3562, rk3566, rk3568, rk3576, rk3588, rv1126b]
       dtype choose from [u8, fp] for [rv1109, rv1126, rk1808]
```

Different parameters must be specified when running `convert.py` for different platforms.

```bash
cd /rknn_model_zoo/rknn_model_zoo-main/examples/yolov8/python
python convert.py ../model/best.onnx rk3568 i8 ../model/best.rknn
```

The model location is shown below.

![Converted RKNN model file location](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784277665501_c830ec2f_a9ae_4abe_9999_c39e7eeee4d9.png)

A generic conversion script for other ONNX models is provided below. Place it in the same directory as the model to be converted. Placing it directly in the `rknn_model_zoo` directory is recommended.

```python
from rknn.api import RKNN
import os

if __name__ == '__main__':
    platform = 'rk3568' # target platform

    '''step 1: create RKNN object'''
    rknn = RKNN()

    '''step 2: load the .onnx model'''
    rknn.config(target_platform='rk3568') # target platform
    print('--> Loading model')
    ret = rknn.load_onnx('best.onnx') # model name in the same directory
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
    OUT_DIR = 'rknn_models' # folder created in the current directory to store the converted model
    RKNN_MODEL_PATH = './{}/crnn.rknn'.format(OUT_DIR) # converted model name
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

After configuration, run the script. The converted model file is found in the generated `rknn_models` directory.

```bash
python onnx2rknn.py
```

![Generic ONNX-to-RKNN conversion result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784277703802_ed82bcbd_ee15_4caf_8447_eb611a59b366.png)

### 3.4 YOLO Model Deployment

This section describes how to validate the YOLO model separately.

Return to the `rknn_model_zoo` directory and check the build parameters.

```text
(birdpy3.1) forlinx@OK3576:~/rknn_model_zoo-main$ ./build-linux.sh -h
./build-linux.sh -h
Invalid option: -h index:2
./build-linux.sh -t <target> -a <arch> -d <build_demo_name> [-b <build_type>] [-m] [-r] [-j]

    -t : target (rk356x/rk3588/rk3576/rv1126b/rv1106/rk1808/rv1126)
    -a : arch (aarch64/armhf)
    -d : demo name
    -b : build_type(Debug/Release)
    -m : enable address sanitizer, build_type need set to Debug
    -r : disable rga, use cpu resize image
    -j : disable libjpeg to avoid conflicts between libjpeg and opencv
such as: ./build-linux.sh -t rk3588 -a aarch64 -d mobilenet
Note: 'rk356x' represents rk3562/rk3566/rk3568, 'rv1106' represents rv1103/rv1106, 'rv1126' represents rv1109/rv1126, 'rv1126b' is different from 'rv1126'
Note: 'disable rga option is invalid for rv1103/rv1103b/rv1106
Note: 'if you want to use opencv to read or save jpg files, use the '-j' option to disable libjpeg
```

```text
./build-linux.sh -t rk3568 -a aarch64 -d yolov8
```

The generated demo files are located in the `install` directory.

![Generated YOLOv8 demo files](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1793779256432_7720b9e0_a5a5_4269_845e_1e829ae28808.png)

Copy the entire demo directory to the development board.

```text
cd rknn_yolov8_demo
```

```text
export LD_LIBRARY_PATH=./lib
```

```text
./rknn_yolov8_demo model/3588yolov8.rknn model/bus.jpg
```

The converted image `out.png` is generated.

![YOLOv8 demo inference output](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1793779590850_517852b6_e44b_4158_a040_93ecfebf3e7e.png)

## 4. On-Board Model Deployment Validation

Test demo: [RK3568_license_plate_detection.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/67652719/1784189456671-d94b410c-fdbd-418b-811c-3a3e8811195d.zip).

```text
license_plate_detection_rk3568/
|—— cmakelists.txt                # build script (5 shared libraries + 1 executable)
|—— licenseplatedetect.service    # systemd autostart unit
|—— readme.md                     # deployment and build quick reference
|—— main                          # old executable included in the repository
|—— librknnapi/                   # Rockchip RKNN runtime
|   |—— include/                  # rknn_api.h and other headers
|   |—— arch64/1ibrknnrt.so       # aarch64 runtime library (default CMake link)
|   |—— armhf/1ibrknnrt.so        # armhf runtime library (switch manually for cross-compilation)
|—— weights/
|   |—— licenseonlyint.rknn             # YOLOv8 detection and keypoint model
|   |—— aterecognitioncolortest3,rknn   # CRNN character and color recognition model
|——— src/
    |—— main.cc                   # entry point, three run modes selected by macros
    |—— SourceHanSansSC-Extralight.otf   # Chinese rendering font
    |—— engine/                   # thin wrapper for RKNNEngine
    |—— process/                  # preprocessing and postprocessing
    |—— threadpoo1/               # two model classes and the detection thread pool
    |—— draw/                     # drawing with OpenCV and FreeType
    |—— uti1s/                    # data types, logging, and helper utilities
```

### 4.1 Setting Up the On-Board Runtime Environment

```bash
sudo apt update
sudo apt install cmake
sudo apt install libudev-dev
sudo apt install libharfbuzz-dev
sudo apt install libopencv-dev
sudo apt install libopencv-contrib-dev
```

### 4.2 Building the Test Demo

```bash
cd /RK3568_license_plate_detection # enter the source directory
cmake -S . -B build && cmake --build build
cp build/lib* /lib # requires sudo privileges
cp build/main . # place the main file in the same directory as the weights folder

sudo chmod 777 main # grant execution permission to main
./main # run the test
```

### 4.3 Model Deployment Test

Connect the USB camera and LVDS display, and then run `./main`.

Note: The display must be unlocked when the command is executed.

![On-board license plate recognition test result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1784190580314_c28469d6_13a2_43c4_8f78_f587fd3e9677.png)

## 5. On-Board Video Stream Inference with YOLOv8

To visualize the model performance, the trained YOLOv8 model can be connected to the inference script for real-time inference.

Note: This script currently supports only Ubuntu and YOLOv8 models.

- [object_identification_RK3576.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1789976794683-0bc632fb-18a1-4aad-8df4-394b7d838cfb.rar)
- [rknn3_toolkit_lite-1.0.0-cp310-cp310-linux_aarch64.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1789976794707-34df3343-5b7a-4597-bf41-9caeb3142158.rar)
- [3588yolov8.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1789976794702-5a9e5e0b-7a61-4215-8cf6-341212e9a428.rar)

Open the `object_identification_RK3576` inference script and follow the Readme to set up the Python environment on the development board.

After setup, modify the camera node and model path in `main_camera_fps_v8.py`. Both are provided in the attachments above.

```text
python3 main_camera_fps_v8.py
```

![On-board real-time video stream inference result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3568-5-10-160-forlinx-desktop-22-04-deploying-a-license-plate-recognition-model-en/1788225958305_058f041d_4efb_4dac_8a2a_53865e38c098.png)

The inference output is normal.
