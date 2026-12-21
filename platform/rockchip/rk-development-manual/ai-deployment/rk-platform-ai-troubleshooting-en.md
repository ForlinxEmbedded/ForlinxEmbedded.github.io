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

   ![RK3572 model support status](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1794880799234_fbdfdc7b_8a20_4997_951f_93b1b0552730.png)

### Q: Model Deployment

Take common CNN, LLM, and VLM models as examples.

CNN models are mostly YOLO models.

Reference:

[OK3568 5.10.160 Forlinx Desktop 22.04 Deploying a License Plate Recognition Model](https://forlinx-book.yuque.com/rh74yu/rkword/ng0qiu59e6gc13l4#mFm66)

For other vision models, refer to the Rockchip examples in `rknn-model-zoo`.

![Rockchip examples in rknn-model-zoo](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1789983237381_1a0ff932_a243_407a_9cb8_1dbf69545bed.png)

If the Rockchip examples do not cover your model, and you have sufficient development experience, you can refer to the RK manual for model conversion, performance analysis, and deployment debugging. For details, see the `rknn-toolkit2` and `rknn-toolkit3` documentation.

LLM and VLM models are language models. Their real applications use text or image input and text output. They do not require the training-based object selection needed for CNN models. Therefore, using models provided by Rockchip is recommended.

Link:

`rknn-toolkit2`: [https://console.box.lenovo.com/l/l0tXb8](https://console.box.lenovo.com/l/l0tXb8), extraction code `rkllm`.

You only need to clone the `rknn-llm` repository and build the corresponding demo.

![VLM and LLM demos in rknn-llm](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1789983847028_86e21de5_a0e5_4e10_baba_3ca496b10f19.png)

The left side shows the VLM demo and the middle shows the LLM demo.

For 182x models, you can quantize them according to the RK manual or download them from the RK cloud drive.

**Note: Because RKNN3 is updated frequently, only the latest model version is kept on the cloud drive.**

![RKNN3 model versions on the cloud drive](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1794971854876_d3c7825c_06e7_42f7_a9e4_d6c5331a835d.png)

Tests show that a v1.2.0 model cannot be deployed on a 182x device running v1.1.0. We recommend that customers use the model version that matches their own converted SDK.

Cloud drive link: [https://meta.box.lenovo.com/v/link/view/347a716ec0b84e0799675a3f45dfdc23](https://meta.box.lenovo.com/v/link/view/347a716ec0b84e0799675a3f45dfdc23), extraction code `rknn`.

Path: `RKNN3_SDK/rknn3_models/v1.1.0`.

Build and run the demo in `rknn3-model-zoo`.

For details, refer to [RK1820 and RK1828 AI Accelerator Development Guide](https://forlinx-book.yuque.com/rh74yu/rk18xx/qtrtzd2odvt4fp55#eRqj9).

![Running the RKNN3 model zoo demo](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1790038080523_3f6423d8_0e41_45da_8374_f878c80ed670.png)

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

![Comparison of supported YOLO models](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1793179052595_17aa8a11_851f_4266_b4e8_43c91b10c579.png)

There is little difference in application. Actual training performance is more directly related to the dataset. If you have no special requirements, choosing YOLOv8 based on inference frame rate is acceptable.

### Q: RK3572 Model Conversion and Deployment Fails with rknn-toolkit2 and librknnrt.so

The error looks like this:

![RK3572 conversion error](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1794276482319_07da6e95_d5d7_4894_a9a4_97b8eea198c6.png)

The reason is that RK3572 and the 182x AI accelerator use the same NPU architecture, which differs from the NPU2 architecture used by RK3576 and RK3588. Their Runtime libraries are also different. You must switch to RKNN3.

![Switching to RKNN3 for RK3572](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1794276593837_109b5491_9c4a_4ffe_8b84_05b6ab0dcfa3.png)

### Q: CNN Inference on RK1828 Uses Less Than 12.5% NPU Utilization

The RK1828 NPU has eight cores, with an average of 12.5% per core. For CNN models, only single-core execution is recommended. With multiple cores, PCIe bandwidth becomes a bottleneck. According to test data, eight cores only increase the inference frame rate by about four times, so the accelerator performance is not fully utilized. We recommend running multiple models with multiple threads to increase the overall inference frame rate at the application level.

![RK1828 CNN inference utilization](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1794817887623_13907711_6d02_4f39_a33e_b484b9f9de46.png)

![RK1828 multi-core inference performance](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1794817909801_845bee36_0881_4648_9c3f_1c337177b846.png)

![RK1828 multi-model multi-thread performance](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1794817998928_38d6f714_d200_4f6c_8046_b357f89dc4a1.png)

## Development Board

### Q: Computing Power of RK Platform Boards

![Computing power of RK platform boards](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1793173987795_537c0276_0dcc_469c_8105_855676f0a5a3.png)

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

![RK182x accelerator inserted into a PCIe-to-M.2 adapter](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1789982250495_611e471d_c5da_4b59_b74f_7ef007d8010c.png)

Connect the power cable to the other end and use a 12 V, 3 A power adapter.

![Powering the RK182x accelerator with a 12 V 3 A adapter](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1789982293776_9c1d72b7_1d9c_4e4c_a5ed_ca33f95d841e.png)

Insert the whole assembly into the development board. Make sure both the accelerator and the development board are powered off while inserting.

![Inserting the accelerator assembly into the development board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1790057460772_8bd93588_2dc0_4714_a7d3_c6828d574f4f.png)

For software adaptation, refer to [https://forlinx-book.yuque.com/rh74yu/rk18xx/1de07a288e59ad6443282a397cb4dab8](https://forlinx-book.yuque.com/rh74yu/rk18xx/1de07a288e59ad6443282a397cb4dab8).

The AI accelerator driver must be built by porting the build script into the corresponding system source tree.

![Porting the driver build script into the system source tree](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1790060396023_27c8e5e4_4d64_44fe_aaca_08d07f3eb706.png)

Obtain the build script from your Forlinx sales engineer. Its location is shown below.

![Location of the driver build script](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1790061299974_776d5421_d12e_4662_8248_757185ad76a6.png)

### Q: RK1828 Operating Temperature Range: 0 to 85 °C

![RK1828 operating temperature range](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/rk-platform-ai-troubleshooting-en/1787723087576_aba7c001_0f24_4927_98d1_65b019996bad.png)
