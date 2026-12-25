# OK3576-C CAN Interface Modification

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20241108 | V1.0 | Initial release |

## Application Scope

This document applies to the CAN and CAN-FD interfaces on the Forlinx OK3576-C and OK3576-C21 platforms.

## 1. Current Issue and Cause

There are currently some issues when using DMA with CAN on the RK3576. The specific cause is as follows:

"DMA performs a burst of 16 bytes, while one CAN-FD frame contains 18 words. Continuously over-reading the FIFO may affect the FIFO counter."

Therefore, in the current version, if CAN or CAN-FD is required, please disable DMA first. The specific steps are as follows:

## 2. Modification Procedure

### 1) Using CAN-FD

```diff
@@ -5437,8 +5437,8 @@ can0: can@2ac00000 {
clock-names = "baudclk", "apb_pclk";
resets = <&cru SRST_CAN0>, <&cru SRST_H_CAN0>;
reset-names = "can", "can-apb";
- dmas = <&dmac0 20>;
- dma-names = "rx";
+ // dmas = <&dmac0 20>;
+ // dma-names = "rx"; status = "disabled";
};
@@ -5450,8 +5450,8 @@ can1: can@2ac10000 {
clock-names = "baudclk", "apb_pclk";
resets = <&cru SRST_CAN1>, <&cru SRST_H_CAN1>;
reset-names = "can", "can-apb";
- dmas = <&dmac1 21>;
- dma-names = "rx";
+ // dmas = <&dmac1 21>;
+ // dma-names = "rx"; status = "disabled";
};
```

### 2) Using CAN

```diff
@@ -5437,8 +5437,9 @@ can0: can@2ac00000 {
clock-names = "baudclk", "apb_pclk";
resets = <&cru SRST_CAN0>, <&cru SRST_H_CAN0>;
reset-names = "can", "can-apb";
- dmas = <&dmac0 20>;
- dma-names = "rx";
+ //dmas = <&dmac0 20>;
+ //dma-names = "rx";
+ rockchip,rx-max-data = <4>; status = "disabled";
};
@@ -5450,8 +5451,9 @@ can1: can@2ac10000 {
clock-names = "baudclk", "apb_pclk";
resets = <&cru SRST_CAN1>, <&cru SRST_H_CAN1>;
reset-names = "can", "can-apb";
- dmas = <&dmac1 21>;
- dma-names = "rx";
+ // dmas = <&dmac1 21>;
+ // dma-names = "rx";
+ rockchip,rx-max-data = <4>; status = "disabled";
};
```

## 3. Issues to Note During Use

### 1) CAN Initialization

To use the CAN protocol on the RK3576, CAN-FD must be disabled first. For normal CAN-FD usage, refer directly to the User Manual for configuration. The specific commands are as follows:

```bash
ip link set can0 down
ip link set can0 type can bitrate 100000 fd off
ip -details -statistics link show can0
ip link set can0 up
```

### 2) CAN-FD FIFO Full

When communicating over CAN-FD with very high CPU and memory load (over 85% on each core) and a very large CAN-FD data volume, the CAN-FD FIFO may become full, resulting in dropped or erroneous frames. If this occurs, consider reducing the CPU load or using a real-time kernel. The real-time kernel patch is located in the SDK root directory under `/docs/Patches/Real-Time-Performance/`; apply the patch as needed for testing.
