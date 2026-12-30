# OKT507 32-Bit RTC Time Overflow Issue in Android

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Android 10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This document describes the 2038 RTC time overflow issue in Android on the OKT507-C development board; users can refer to it for operation.

## 1. Symptom

In a 32-bit environment, the `time_t` type used to represent time is a 32-bit signed integer, whose upper time limit stops at 19/01/2038 03:14:07 UTC. Dates beyond this range cannot be represented correctly by the system, and the `date` command rejects them during internal validation.

![](https://cdn.nlark.com/yuque/0/2026/png/28753519/1794360464808-4caf2bb6-d71f-499c-8d12-4be9f4340dbc.png)

## 2. Solution

Deploy the patch provided by Allwinner.

After applying it, rebuild and package the image.
