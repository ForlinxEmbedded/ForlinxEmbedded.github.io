# OKT153-S Qt Remote Debugging (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ok153 platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/03/2026 | V1.0 | Document Created |

## Overview

This article applies to the T153 platform and describes how to implement Qt remote debugging.

## 1. Overview

### 1.1 Objective

To facilitate Qt application development and quickly verify how Qt runs on the board, this document provides a method for Qt remote debugging.

### 1.2 Hardware Environment

The virtual machine development environment and the board must be connected over the network and allow SSH login.

## 2. Modification Procedure

First install and configure Qt Creator following sections 3.3 and 3.4 of the compilation manual to prepare for Qt development.

## 2.1 Configuring the Network Environment

Follow section 3.1.4 of the compilation manual to change or add a network adapter in bridged mode on the virtual machine and configure an IP address so that the board and the virtual machine can communicate.

## 2.2 Configuring Qt

First build the application once following section 4.3 of the compilation manual, then configure remote debugging in Qt Creator.

In Qt Creator, select Tools -> Options. In the configuration window, select Kits, find the added 153 kits, change "Device type:" from Desktop to Generic Linux Device, and click Apply to save.

![](https://cdn.nlark.com/yuque/0/2026/png/45417194/1772759195706-779b2a05-00f6-41f0-a74d-4c449ebf58ee.png)

In Options, select Devices, click Add on the right, choose Generic Linux Device, and click Start Wizard.

![](https://cdn.nlark.com/yuque/0/2026/png/45417194/1772759272362-ff656040-3eb7-4170-8bf8-4c0a3ad8ebf2.png)

Enter the board IP address and the SSH login user name, then click Next.

![](https://cdn.nlark.com/yuque/0/2026/png/45417194/1772759353945-40d0c3eb-8ef6-419a-8c48-49f322c7cbe3.png)

Click Browse and select the compiled executable of the Qt project, then click Next.

![](https://cdn.nlark.com/yuque/0/2026/png/45417194/1772759408914-2103a76c-16c9-4a78-8920-a3e8dacf7dd8.png)

Click Finish. A test runs automatically; the message "Device test finished successfully." indicates that the connection succeeded. Click Apply or OK to save the configuration.

Return to the project view, select the Projects tab, and choose Run under Build & Run on the left. On the right under Run, add a new run configuration for the project (here the project is `hello`, so select the `hello` configuration). Then modify Working directory, which is the execution directory on the board; the application run command is executed in this path in combination with the Executable on device path. (For example, if the application must run from a specific directory, set it here. In this case, Executable on device is an absolute path and the application has no path requirement, so any path can be used.)

![](https://cdn.nlark.com/yuque/0/2026/png/45417194/1772759987598-8b30e713-f5cc-4bae-a149-1ed420f6ea22.png)

## 3. Verification Method

After modifying the application source code, you can click the green Run triangle at the lower left. Qt Creator builds the application, uploads it to the board automatically over SSH, and runs it on the board so you can check the result.

## 4. Common Issues

None.
