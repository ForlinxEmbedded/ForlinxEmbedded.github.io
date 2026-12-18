# RK Platform AI Troubleshooting

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | — | No revision history provided in the source. |

This document records common AI questions for the RK platform. Topics are grouped into **General**, **Development Board**, and **AI Accelerator**.

If you have an AI-related question, check this document first. If it is not covered, report it to Forlinx. This document will be updated continuously.

## General

### Q: Supported Models

1. RK3588, RK3576, RK3568, RK3562, and RV1126B.

   [RKNN Model Performance Summary.html](https://forlinx-book.yuque.com/attachments/yuque/0/2026/html/60079601/1793173609972-43b7803a-fae7-441a-acd5-7c624a0853fe.html)

2. 182x AI accelerators.

   [RK1820 and RK1828 AI Accelerator Development Guide](https://forlinx-book.yuque.com/rh74yu/rk18xx/qtrtzd2odvt4fp55#mivr7)

3. RK3572.

   Rockchip NPU support for RK3572 starts at version 1.0.4. RK3572 is currently in the alpha stage, and the factory source code does not include the Runtime libraries required to run models. Consult your Forlinx sales engineer to obtain `RK1820_RK1828_AI_SDK_V1.1.0`. Otherwise, RK3572 models cannot be converted. Support will be added to the source code in a later release. Currently, RK3572 supports CNN models only. VLM and LLM models have not been validated.

   ![RK3572 model support status](https://cdn.nlark.com/yuque/0/2026/png/60079601/1794880799234-fbdfdc7b-8a20-4997-951f-93b1b0552730.png)

### Q: Model Deployment

Take common CNN, LLM, and VLM models as examples.

CNN models are mostly YOLO models.

Reference:

[OK3568 5.10.160 Forlinx Desktop 22.04 Deploying a License Plate Recognition Model](https://forlinx-book.yuque.com/rh74yu/rkword/ng0qiu59e6gc13l4#mFm66)

For other vision models, refer to the Rockchip examples in `rknn-model-zoo`.

![Rockchip examples in rknn-model-zoo](https://cdn.nlark.com/yuque/0/2026/png/60079601/1789983237381-1a0ff932-a243-407a-9cb8-1dbf69545bed.png)

If the Rockchip examples do not cover your model, and you have sufficient development experience, you can refer to the RK manual for model conversion, performance analysis, and deployment debugging. For details, see the `rknn-toolkit2` and `rknn-toolkit3` documentation.

LLM and VLM models are language models. Their real applications use text or image input and text output. They do not require the training-based object selection needed for CNN models. Therefore, using models provided by Rockchip is recommended.

Link:

`rknn-toolkit2`: [https://console.box.lenovo.com/l/l0tXb8](https://console.box.lenovo.com/l/l0tXb8), extraction code `rkllm`.

You only need to clone the `rknn-llm` repository and build the corresponding demo.

![VLM and LLM demos in rknn-llm](https://cdn.nlark.com/yuque/0/2026/png/60079601/1789983847028-86e21de5-a0e5-4e10-baba-3ca496b10f19.png)

The left side shows the VLM demo and the middle shows the LLM demo.

For 182x models, you can quantize them according to the RK manual or download them from the RK cloud drive.

**Note: Because RKNN3 is updated frequently, only the latest model version is kept on the cloud drive.**

![RKNN3 model versions on the cloud drive](https://cdn.nlark.com/yuque/0/2026/png/60079601/1794971854876-d3c7825c-06e7-42f7-a9e4-d6c5331a835d.png)

Tests show that a v1.2.0 model cannot be deployed on a 182x device running v1.1.0. We recommend that customers use the model version that matches their own converted SDK.

Cloud drive link: [https://meta.box.lenovo.com/v/link/view/347a716ec0b84e0799675a3f45dfdc23](https://meta.box.lenovo.com/v/link/view/347a716ec0b84e0799675a3f45dfdc23), extraction code `rknn`.

Path: `RKNN3_SDK/rknn3_models/v1.1.0`.

Build and run the demo in `rknn3-model-zoo`.

For details, refer to [RK1820 and RK1828 AI Accelerator Development Guide](https://forlinx-book.yuque.com/rh74yu/rk18xx/qtrtzd2odvt4fp55#eRqj9).

![Running the RKNN3 model zoo demo](https://cdn.nlark.com/yuque/0/2026/png/60079601/1790038080523-3f6423d8-0e41-45da-8374-f878c80ed670.png)

### Q: Overview of RK Platform Git Repositories

| Name | Supported platforms | Purpose |
| --- | --- | --- |
| `rknn-toolkit2` | RK3588, RK3576, RK3568, RK3562, RV1126B | Model conversion, inference, and performance evaluation |
| `rknn_model_zoo` | RK3588, RK3576, RK3568, RK3562, RV1126B | Official Rockchip model test library, which depends on `rknn-toolkit2` for model conversion |
| `rknn-llm` | RK3588, RK3576, RK3562, RV1126B | Model conversion for LLMs |
| `rknn3-toolkit` | RK1820, RK1828, RK3572 | Model conversion, inference, and performance evaluation |
| `rknn3-model-zoo` | RK1820, RK1828, RK3572 | Official Rockchip model test library, which depends on `rknn3-toolkit` for model conversion |

### Q: AI Development Resources

RKNPU3 v1.1.0:

[docs.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1793755832151-49d72439-9b50-4d18-9b3f-2490e96dc5e3.rar)

RKNPU3 v1.0.4:

[doc.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1790039674041-10391921-4ec2-4e95-b59d-1386572ed257.rar)

RKNPU v2.3.2:

[doc.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1790039724898-90d21d95-41b5-45b8-a7d8-10e8fe38c2e6.rar)

### Q: Checking NPU Driver Versions on RK Platform Boards

```bash
dmesg | grep -i "rknpu"
```

Preliminary statistics:

- RK3588 with Linux 6.1.118: driver 0.9.8.
- RK3572 with Linux 6.12.58: driver 1.0.1.

### Q: Checking NPU Utilization on Each Platform

RK3588, RK3576, RK3568, RK3562, and RV1126B:

```bash
cat /sys/kernel/debug/rknpu/load
```

RK1820 and RK1828:

```bash
rknn-smi info
```

**Note: The `rknn-smi` command can be used on RK182x only after the driver has been adapted.**

### Q: Model Deployment Fails with an "NPU Driver Version Too Low" Warning

First check whether the libraries in the demo `lib` directory have replaced the original environment libraries.

If you do not want to replace them, you can declare an environment variable for a temporary test.

```bash
export LD_LIBRARY_PATH=./lib
```

### Q: What Are the Differences Between the Supported YOLO Models?

![Comparison of supported YOLO models](https://cdn.nlark.com/yuque/0/2026/png/60079601/1793179052595-17aa8a11-851f-4266-b4e8-43c91b10c579.png)

There is little difference in application. Actual training performance is more directly related to the dataset. If you have no special requirements, choosing YOLOv8 based on inference frame rate is acceptable.

### Q: RK3572 Model Conversion and Deployment Fails with rknn-toolkit2 and librknnrt.so

The error looks like this:

![RK3572 conversion error](https://cdn.nlark.com/yuque/0/2026/png/60079601/1794276482319-07da6e95-d5d7-4894-a9a4-97b8eea198c6.png)

The reason is that RK3572 and the 182x AI accelerator use the same NPU architecture, which differs from the NPU2 architecture used by RK3576 and RK3588. Their Runtime libraries are also different. You must switch to RKNN3.

![Switching to RKNN3 for RK3572](https://cdn.nlark.com/yuque/0/2026/png/60079601/1794276593837-109b5491-9c4a-4ffe-8b84-05b6ab0dcfa3.png)

### Q: CNN Inference on RK1828 Uses Less Than 12.5% NPU Utilization

The RK1828 NPU has eight cores, with an average of 12.5% per core. For CNN models, only single-core execution is recommended. With multiple cores, PCIe bandwidth becomes a bottleneck. According to test data, eight cores only increase the inference frame rate by about four times, so the accelerator performance is not fully utilized. We recommend running multiple models with multiple threads to increase the overall inference frame rate at the application level.

![RK1828 CNN inference utilization](https://cdn.nlark.com/yuque/0/2026/png/60079601/1794817887623-13907711-6d02-4f39-a33e-b484b9f9de46.png)

![RK1828 multi-core inference performance](https://cdn.nlark.com/yuque/0/2026/png/60079601/1794817909801-845bee36-0881-4648-9c3f-1c337177b846.png)

![RK1828 multi-model multi-thread performance](https://cdn.nlark.com/yuque/0/2026/png/60079601/1794817998928-38d6f714-d200-4f6c-8046-b357f89dc4a1.png)

## Development Board

### Q: Computing Power of RK Platform Boards

![Computing power of RK platform boards](https://cdn.nlark.com/yuque/0/2026/png/60079601/1793173987795-537c0276-0dcc-469c-8105-855676f0a5a3.png)

### Q: Inference Frame Rates of Models on Different Boards

Refer to [https://forlinx-book.yuque.com/rh74yu/rkword/trqcobt1kctsk037#EtPru](https://forlinx-book.yuque.com/rh74yu/rkword/trqcobt1kctsk037#EtPru).

## AI Accelerators

### Q: AI Accelerators and Driver Adaptation Methods

| Name | Computing power | Adaptation link |
| --- | --- | --- |
| RK1820/RK1828 | 20 TOPS | [https://forlinx-book.yuque.com/rh74yu/rk18xx/1de07a288e59ad6443282a397cb4dab8](https://forlinx-book.yuque.com/rh74yu/rk18xx/1de07a288e59ad6443282a397cb4dab8) |
| DeepX | 25 TOPS | [https://forlinx-book.yuque.com/rh74yu/rkword/sxcvcgqvvrtgk09q](https://forlinx-book.yuque.com/rh74yu/rkword/sxcvcgqvvrtgk09q) |
| Hailo-8 | 26 TOPS | [https://forlinx-book.yuque.com/rh74yu/rkword/wcmad74pz7octpv6](https://forlinx-book.yuque.com/rh74yu/rkword/wcmad74pz7octpv6) |

### Q: How to Connect the RK1828 to a Development Board and Adapt the Software

Reference:

[RK182x AI Accelerator Assembly and Power-On Guide](https://forlinx-book.yuque.com/rh74yu/rk18xx/8ef4124cbe8ce6cae5019dd190140723)

Insert the AI accelerator into a PCIe-to-M.2 adapter board.

![RK182x accelerator inserted into a PCIe-to-M.2 adapter](https://cdn.nlark.com/yuque/0/2026/png/60079601/1789982250495-611e471d-c5da-4b59-b74f-7ef007d8010c.png)

Connect the power cable to the other end and use a 12 V, 3 A power adapter.

![Powering the RK182x accelerator with a 12 V 3 A adapter](https://cdn.nlark.com/yuque/0/2026/png/60079601/1789982293776-9c1d72b7-1d9c-4e4c-a5ed-ca33f95d841e.png)

Insert the whole assembly into the development board. Make sure both the accelerator and the development board are powered off while inserting.

![Inserting the accelerator assembly into the development board](https://cdn.nlark.com/yuque/0/2026/png/60079601/1790057460772-8bd93588-2dc0-4714-a7d3-c6828d574f4f.png)

For software adaptation, refer to [https://forlinx-book.yuque.com/rh74yu/rk18xx/1de07a288e59ad6443282a397cb4dab8](https://forlinx-book.yuque.com/rh74yu/rk18xx/1de07a288e59ad6443282a397cb4dab8).

The AI accelerator driver must be built by porting the build script into the corresponding system source tree.

![Porting the driver build script into the system source tree](https://cdn.nlark.com/yuque/0/2026/png/60079601/1790060396023-27c8e5e4-4d64-44fe-aaca-08d07f3eb706.png)

Obtain the build script from your Forlinx sales engineer. Its location is shown below.

![Location of the driver build script](https://cdn.nlark.com/yuque/0/2026/png/60079601/1790061299974-776d5421-d12e-4662-8248-757185ad76a6.png)

### Q: RK1828 Operating Temperature Range: 0 to 85 °C

![RK1828 operating temperature range](https://cdn.nlark.com/yuque/0/2026/png/60079601/1787723087576-aba7c001-0f24-4927-98d1-65b019996bad.png)
