# RK Platform AI Issues Summary

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## General

### Q: Supported Models

RK3588, RK3576, RK3568, RK3562, RV1126B:

[RKNN Model Performance Summary (HTML)](https://forlinx-book.yuque.com/attachments/yuque/0/2026/html/60079601/1793173609972-43b7803a-fae7-441a-acd5-7c624a0853fe.html)

RK182x compute card:

[RK1820/RK1828 Compute Card Development Guide](https://forlinx-book.yuque.com/rh74yu/rk18xx/qtrtzd2odvt4fp55#mivr7)

RK3572 currently supports CNN models only; VLM and LLM models have not been verified.

### Q: Model Deployment

Take the common CNN, LLM, and VLM models as examples.

CNN models mostly involve YOLO models. Refer to [OK3568 5.10.160 Forlinx Desktop 22.04 License Plate Recognition Model Deployment](https://forlinx-book.yuque.com/rh74yu/rkword/ng0qiu59e6gc13l4#mFm66).

For other vision models, refer to the RK examples in `rknn-model-zoo`:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/rk-platform-ai-issues-summary-en/1789983237381_1a0ff932_a243_407a_9cb8_1dbf69545bed.png)

If an RK example is not available and your development capability permits, follow the RK manuals for model conversion, performance analysis, deployment, and debugging. For details, refer to the corresponding `rknn-toolkit2` and `rknn-toolkit3` documentation.

LLM and VLM models are language models whose practical application is text (or image) input and text output. They do not require training to select specific objects to recognize from a pre-trained model as CNN models do, so using the models provided by Rockchip is recommended.

Link:

`rknn-toolkit2`: [https://console.box.lenovo.com/l/l0tXb8](https://console.box.lenovo.com/l/l0tXb8), access code `rkllm`.

Only the `rknn-llm` repository needs to be pulled to compile the corresponding demo:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/rk-platform-ai-issues-summary-en/1789983847028_86e21de5_a0e5_4e10_baba_3ca496b10f19.png)

The VLM demo is on the left and the LLM demo is in the middle.

For RK182x, quantize the model following the RK manual or pull it from the RK cloud drive:

Cloud drive: [https://meta.box.lenovo.com/v/link/view/347a716ec0b84e0799675a3f45dfdc23](https://meta.box.lenovo.com/v/link/view/347a716ec0b84e0799675a3f45dfdc23), access code `rknn`.

Path: `RKNN3_SDK/rknn3_models/v1.1.0`.

Compile and run the demo in `rknn3-model-zoo`. For details, refer to [RK1820/RK1828 Compute Card Development Guide](https://forlinx-book.yuque.com/rh74yu/rk18xx/qtrtzd2odvt4fp55#eRqj9).

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/rk-platform-ai-issues-summary-en/1790038080523_3f6423d8_0e41_45da_8374_f878c80ed670.png)

### Q: Overview of Git Repositories for the RK Platform

| Name | Supported Platforms | Purpose |
| --- | --- | --- |
| rknn-toolkit2 | RK3588, RK3576, RK3568, RK3562, RV1126B | Model conversion, inference, and performance evaluation |
| rknn_model_zoo | RK3588, RK3576, RK3568, RK3562, RV1126B | Official Rockchip model test library (requires rknn-toolkit2 for model conversion) |
| rknn-llm | RK3588, RK3576, RK3562, RV1126B | Model conversion for LLMs |
| rknn3-toolkit | RK1820, RK1828, RK3572 | Model conversion, inference, and performance evaluation |
| rknn3-model-zoo | RK1820, RK1828, RK3572 | Official Rockchip model test library (requires rknn3-toolkit for model conversion) |

### Q: Reference Materials for AI Development

RKNPU3 version 1.1.0: [docs.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1793177183204-b56ff90f-86d3-4442-a4f9-0bce9dd09ae1.rar)

RKNPU3 version 1.0.4: [doc.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1790039674041-10391921-4ec2-4e95-b59d-1386572ed257.rar)

RKNPU version 2.3.2: [doc.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1790039724898-90d21d95-41b5-45b8-a7d8-10e8fe38c2e6.rar)

### Q: Checking the NPU Driver Version on RK Boards

```text
dmesg | grep -i "rknpu"
```

Preliminary findings:

- RK3588 Linux 6.1.118: 0.9.8
- RK3572 Linux 6.12.58: 1.0.1

### Q: Checking NPU Utilization on Each Platform

RK3588, RK3576, RK3568, RK3562, RV1126B:

```text
cat /sys/kernel/debug/rknpu/load
```

RK1820, RK1828:

```text
rknn-smi info
```

Note: The `rknn-smi` command is available only after the RK182x driver has been adapted.

### Q: Model Deployment Fails with a Warning That the NPU Driver Version Is Too Old

First check whether the libraries in the demo's `lib` directory have replaced the original libraries in the environment.

If you do not want to replace them, declare an environment variable for a temporary test:

```text
export LD_LIBRARY_PATH=./lib
```

### Q: Differences Between the Supported YOLO Models

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/rk-platform-ai-issues-summary-en/1793179052595_17aa8a11_851f_4266_b4e8_43c91b10c579.png)

There are few differences in application. Actual training results depend more directly on the dataset. If there are no special requirements, YOLOv8 is a good choice when considering inference frame rate.

## Development Board

### Q: Compute Power Summary for RK Platform Boards

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/rk-platform-ai-issues-summary-en/1793173987795_537c0276_0dcc_469c_8105_855676f0a5a3.png)

### Q: Inference Frame Rates of Models on Different Boards

Refer to [this guide](https://forlinx-book.yuque.com/rh74yu/rkword/trqcobt1kctsk037#EtPru).

## Compute Card

### Q: Compute Cards and Their Driver Adaptation

| Name | Compute Power | Adaptation Guide |
| --- | --- | --- |
| RK1820/RK1828 | 20 TOPS | [https://forlinx-book.yuque.com/rh74yu/rk18xx/1de07a288e59ad6443282a397cb4dab8](https://forlinx-book.yuque.com/rh74yu/rk18xx/1de07a288e59ad6443282a397cb4dab8) |
| DeepX | 25 TOPS | [https://forlinx-book.yuque.com/rh74yu/rkword/sxcvcgqvvrtgk09q](https://forlinx-book.yuque.com/rh74yu/rkword/sxcvcgqvvrtgk09q) |
| Hailo8 | 26 TOPS | [https://forlinx-book.yuque.com/rh74yu/rkword/wcmad74pz7octpv6](https://forlinx-book.yuque.com/rh74yu/rkword/wcmad74pz7octpv6) |

### Q: Hardware Connection and Software Adaptation Between RK1828 and the Development Board

Reference: [RK182x Compute Card Assembly and Power-On Guide](https://forlinx-book.yuque.com/rh74yu/rk18xx/8ef4124cbe8ce6cae5019dd190140723)

Insert the compute card into a PCIe-to-M.2 adapter board:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/rk-platform-ai-issues-summary-en/1789982250495_611e471d_c5da_4b59_b74f_7ef007d8010c.png)

Connect the power cable at the other end and supply power with a 12 V 3 A power adapter:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/rk-platform-ai-issues-summary-en/1789982293776_9c1d72b7_1d9c_4e4c_a5ed_ca33f95d841e.png)

Insert the whole assembly into the development board. **Power off both the compute card and the board before insertion.**

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/rk-platform-ai-issues-summary-en/1790057460772_8bd93588_2dc0_4714_a7d3_c6828d574f4f.png)

For software adaptation, refer to [https://forlinx-book.yuque.com/rh74yu/rk18xx/1de07a288e59ad6443282a397cb4dab8](https://forlinx-book.yuque.com/rh74yu/rk18xx/1de07a288e59ad6443282a397cb4dab8).

The compute card driver is built by porting the build script into the corresponding system source tree:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/rk-platform-ai-issues-summary-en/1790060396023_27c8e5e4_4d64_44fe_aaca_08d07f3eb706.png)

Obtain the build script from your Forlinx sales engineer. Its location after extraction is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/rk-platform-ai-issues-summary-en/1790061299974_776d5421_d12e_4662_8248_757185ad76a6.png)

### Q: Operating Temperature Range Supported by RK1828 (0–85 °C)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/rk-platform-ai-issues-summary-en/1787723087576_aba7c001_0f24_4927_98d1_65b019996bad.png)
