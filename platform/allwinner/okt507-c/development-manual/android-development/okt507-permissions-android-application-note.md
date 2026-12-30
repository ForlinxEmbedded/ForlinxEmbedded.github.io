# OKT507 Permissions (Android Application Note)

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
| 08/10/2023 | V1.0 | Initial Version |
| 01/07/2024 | V1.1 | Corrected the manual content. |

## Overview

This document introduces permission issues on the OKT507-C development board; users can refer to it for operation.

## I. Permanently Disabling the Security Policy on OKT507 Android

### 1. Modifying the Source Code

vi OKT507-android-source/android/system/core/init/selinux.cpp

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-permissions-android-application-note/1719900674859_28cd1d2b_92be_47f0_8ec6_c7b0894f4f5f.png)

After modification, compile and package the image.

### 2. Actual Effect

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-permissions-android-application-note/1719900675112_17b1c0c1_ad8f_4563_bfc2_c8d3e3f76a9b.png)

Enter `su` for root mode and use `getenforce` to check the SELinux status. `permissive` is permissive mode, which only logs app behavior without restricting it.

### 3. Precautions

SELinux is a Mandatory Access Control (MAC) system that provides fine-grained access control over processes and files. By limiting process privileges and access scope, SELinux helps prevent the spread of malicious code and misuse of system resources.

Disabling SELinux may have the following impacts:

1. Reduced system security: SELinux provides an additional security layer to help prevent unauthorized access and malicious behavior.

2. Breaking features that depend on SELinux: some applications or services may rely on SELinux security policies to operate normally.

3. Not recommended in high-risk environments: in high-risk environments such as Internet-exposed servers or critical systems, disabling SELinux is generally considered a high-risk practice.
