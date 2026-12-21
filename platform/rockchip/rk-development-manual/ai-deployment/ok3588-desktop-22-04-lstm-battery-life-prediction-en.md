# OK3588 Desktop 22.04 LSTM Battery Life Prediction

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/12/2026 | V1.0 | Initial release |

## Overview

This guide describes how to port an LSTM battery life prediction model to the OK3588. Other platforms can use this guide as a reference, but you must pay attention to the library versions and switch to the corresponding target platform during model conversion.

## Background

Battery life prediction uses historical charge and discharge data to predict the capacity, that is, the state of health, in the next cycle. This guide uses four types of historical data, voltage, current, and temperature during charging, and capacity during discharging, to predict the battery capacity in the next cycle. It is mainly used in battery monitoring scenarios.

For example, a new phone battery has a capacity of 5000 mAh. If the capacity drops below 4000 mAh, the phone cannot last for a full day on standby. To anticipate this, you need to know in advance how long the battery will last after the next charge. Feed the voltage, current, and temperature from the first five charging cycles and the capacity after full discharge into the model. The model then predicts the capacity after the next charge. If the prediction is below 4000 mAh, the phone will no longer meet the one-day standby requirement after another charge, so action can be taken in advance.

The model in this guide is built with LSTM+CNN. Three CNN branches receive voltage, current, and temperature data, and one LSTM branch receives capacity data.

The environment used in this guide is:

User materials version: OK3588-C_Forlinx_Desktop22.04_User_Materials_R5.

Hardware platform: FET3588-C SoM and OK3588-C v1.2 carrier board.

## 1. Source Code

[LSTM_RK3588.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/67652719/1796793506953-0c0b056b-3109-4651-ae50-791ead04df76.zip)

```text
LSTM_RK3588/
├── ModelTraining/          # PC: model training and ONNX export
├── ModelConversion/        # PC/Linux: ONNX to RKNN conversion and encryption
└── OnDeviceInference/      # RK3588 board: RKNNLite inference, evaluation, and plotting
```

The three directories correspond to three independent runtime environments, each with different dependency versions (see the `requirements.txt` in each directory). They are coupled through intermediate artifacts (`.onnx`, `.rknn`, and `.crypt.rknn`). In practice, use conda to create a separate environment for each directory. The Python version is 3.10.

## 2. Build and Deployment

### 2.1 Model Training

Model training directory structure:

```text
ModelTraining/
├── data/NASA/{charge,discharge}/           # NASA B0005/B0006/B0007/B0018 dataset
├── Battery_Remaining_Useful_Life-main/     # Full training project including RUL inference scripts
│   └── train/
│       ├── MC-SCNN+LSTM.py        # Main training script with K-fold cross-validation
│       ├── MC_LSTM.py / SC-LSTM.py / SC-CNN+LSTM.py  # Ablation comparison models
│       ├── Predict_RUL.py         # Training and multi-step extrapolation for future RUL
│       ├── Inference_RUL.py       # Load a trained Keras model to infer RUL
│       ├── convert_to_onnx.py     # Keras to ONNX conversion and simplification
│       ├── utils.py / utils_new.py        # Feature extraction utilities
│       ├── param_*.py             # Multiple hyperparameter configurations
│       └── saved/                 # Training artifacts from K-fold models
└── MC-SCNN+LSTM/                   # Simplified project with the same name, main flow only
    ├── MC-SCNN+LSTM.py
    ├── convert_to_onnx.py
    └── lstm_cnn_model[_simplified].onnx   # Exported ONNX model
```

Key modules:

- `MC-SCNN+LSTM.py`: defines and trains the four-input, single-output model.
  - Inputs: `LSTM_Input (5, 1)`, `CNN_Input_V/i/t (5, 10)`.
  - Structure: three `Conv1D(32, k=5)` branches, followed by `concatenate` and `Conv1D(32, k=5)` for fusion; a parallel `LSTM(32)` branch; the two branches are concatenated and passed through `Flatten`, `Dense(32)`, and `Dense(1)`.
  - Training: `Adam(lr=1e-3)`, `mse` loss, 3-fold `KFold`. Files are sorted numerically by name to ensure reproducibility.
  - Output: each fold saves `saved_model_and_weight/`, `eval_metrics.txt`, `test_predict.txt`, `test_true.txt`, and loss and prediction curve PNG files.
- `utils_new.extract_VIT_capacity(...)`: core data preprocessing.
  - Reads `cycle, voltage_battery, current_battery, temp_battery` from `charge/*.csv`.
  - Reads `capacity` from `discharge/*.csv`.
  - Downsamples with `sample=10`, cuts windows with `seq_len=5`, and slides with `hop=1`.
  - Normalizes with `MinMaxScaler(0,1)` and returns `(X, y, scaler_C)`. `scaler_C` is used to de-normalize capacity during inference.
- `convert_to_onnx.py`: loads the second fold model from K-fold (`new_prepSEP_CNN_CNN+LSTM_5_B07_k2`) and generates `lstm_cnn_model_simplified.onnx` with `tf2onnx.convert.from_keras` and `onnxsim.simplify`.
- `param_separated.py`: global hyperparameters (`seq_len_lstm=5`, `seq_len_cnn=5`, `hop=1`, `sample=10`, `k=3`, `lr=1e-3`, `batch_size=50`, `epochs=100`). Training and inference share the same parameter file to ensure consistency.

Create and activate a Python 3.10 environment with conda:

```bash
conda create -n demo_LSTM python=3.10
conda activate demo_LSTM
```

Install the required libraries:

```bash
cd /LSTM_RK3588/ModelTraining    # enter the training directory
pip install -r requirements     # install libraries required by the training environment
```

Run the training program:

```bash
python MC-SCNN+LSTM.py
```

### 2.2 Model Conversion

Model conversion directory structure:

```text
ModelConversion/
├── LSTM_Convert_To_RKNN/
│   ├── fix_onnx_batch.py              # fix the dynamic batch dimension to 1
│   ├── convert_to_rknn.py             # ONNX to RKNN
│   ├── encrypt_existing_rknn_model.py # RKNN to encrypted RKNN with level 3 encryption
│   ├── utils_new.py / param_separated.py  # synchronized with the training side
│   └── models/
│       ├── lstm_cnn_model_simplified.onnx
│       ├── lstm_cnn_model_simplified_fixed.onnx
│       ├── lstm_cnn_model_simplified_fixed.rknn
│       └── lstm_cnn_model_simplified_fixed.crypt.rknn   <- final artifact
└── README.md
```

Build the conversion environment:

```bash
pip install -r requirements.txt
pip install rknn_toolkit2-2.3.2-cp310-cp310-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
```

Run the conversion commands:

```bash
# 1. Fix the batch dimension of the four inputs from dynamic to 1
python fix_onnx_batch.py

# 2. ONNX to RKNN, default fp, target platform rk3588
python convert_to_rknn.py ./models/lstm_cnn_model_simplified_fixed.onnx rk3588 fp

# 3. Encrypt the model to prevent reverse engineering after deployment, crypt_level=3
python encrypt_existing_rknn_model.py
```

Key points:

- `fix_onnx_batch.py` must be run first. Otherwise, RKNN cannot load the ONNX model with a dynamic batch dimension.
- `convert_to_rknn.py` supports `i8`, `u8`, and `fp` data types. The default is `fp`, which is not quantized and preserves floating-point precision for LSTM.
- The encrypted `.crypt.rknn` file is the final deliverable deployed to the RK3588.

## 3. On-Board Inference Test

Run on the RK3588 with aarch64 Linux, Python 3.10, and `rknn_toolkit_lite2 2.3.2`.

On-board inference directory structure:

```text
OnDeviceInference/
├── main.py                          # unified CLI entry point (--module all/plot/adapted/eval)
├── inference_rknn_all.py            # batch inference on the entire test set and evaluation
├── inference_rknn_rul_plot.py       # single-battery RUL prediction and capacity curve plotting
├── inference_rknn_rul_adapted.py    # single-battery RUL prediction without plotting for embedded use
├── evaluation_index.py              # offline evaluation with MAE/MSE/MAPE/RMSE
├── utils_new.py / param_separated.py  # preprocessing and hyperparameters synchronized with training
├── datasets/{charge,discharge}/test/  # on-board test data
├── models/lstm_cnn_model_simplified_fixed.crypt.rknn   # encrypted RKNN model
├── data/                            # inference outputs (txt and png)
└── dist/encrypted/                  # Python bytecode encrypted with pyarmor, optional delivery
```

Inference call relationships:

```text
main.py
 ├── --module all       -> inference_rknn_all.inference_rknn_all()
 ├── --module plot      -> inference_rknn_rul_plot.inference_rknn_rul_plot()
 ├── --module adapted   -> inference_rknn_rul_adapted.inference_rknn_rul_adapted()
 └── --module eval      -> evaluation_index.evaluation_index()
                          (pre-check that files such as data/test_predict_rknn_all.txt exist)
```

Build the on-board environment:

```bash
pip install -r requirements.txt
pip install rknn_toolkit_lite2-2.3.2-cp310-cp310-manylinux_2_17_aarch64.manylinux2014_aarch64.whl
sudo cp librknnrt.so /lib/
```

Run the inference command:

```bash
python3 main.py --module all
```

| Module | Description |
| --- | --- |
| `all` | Full inference on all files under `datasets` |
| `adapted` | Inference on a single battery, that is, only the B0018 battery data |
| `plot` | Inference on a single battery with a capacity curve plot |
| `eval` | No inference. Calculates evaluation metrics from outputs of other modules only |

Core inference flow, shared by all inference scripts:

1. **Load CSV** and use `utils_new.extract_VIT_capacity` to extract the four input tensors.
2. Initialize `RKNNLite()`, then call `load_rknn(crypt.rknn)` and `init_runtime()`.
3. **Infer sample by sample**. The batch size must be 1 to match the fixed model shape.

   ```python
   inputs = [testX_lstm[i:i+1], v_testX_cnn[i:i+1],
             i_testX_cnn[i:i+1], t_testX_cnn[i:i+1]]
   # Key: NHWC to NCHW, transpose(0, 2, 1)
   inputs = [inp.transpose(0, 2, 1) for inp in inputs]
   outputs = rknn.inference(inputs=inputs)
   ```

4. **De-normalize**: `SS_tt_lstm.inverse_transform(outputs[0])` restores the value to Ah.
5. **RUL calculation**: `calculate_rul(pred, init_cap, threshold=0.8)` returns the cycle index at which the capacity first falls below 80% of the initial capacity.

Output files:

| File | Source script | Contents |
| --- | --- | --- |
| `data/test_predict_rknn_all.txt` | `inference_rknn_all` | Predicted capacity for the full test set |
| `data/test_true_rknn_all.txt` | `inference_rknn_all` | Ground-truth capacity for the full test set |
| `data/rul_predicted_capacity.txt` | `inference_rknn_rul_plot/adapted` | Predicted capacity for each cycle of a single battery |
| `data/rul_result.txt` | `inference_rknn_rul_plot/adapted` | Initial capacity and RUL in cycles |
| `data/capacity_plot.png` | `inference_rknn_rul_plot` | Ground truth versus prediction plot at 300 DPI |

![Battery capacity prediction output](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-desktop-22-04-lstm-battery-life-prediction-en/1796795561394_854c6aa3_ea7c_4777_8601_97a7d138988e.png)

![Battery capacity curve plot](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-desktop-22-04-lstm-battery-life-prediction-en/1796795606835_07b023e1_09be_4708_8e3e_55aff03927ef.png)

## 4. Summary

The key requirement for implementing battery life prediction is to use the correct versions of all libraries. If you port the model to another platform, you must also ensure that the platform bound during model conversion is correct, in addition to using the correct libraries. Adjust the platform parameter during model conversion. The code is written for this specific model, so correct output cannot be guaranteed if the model is replaced with one of a different architecture.
