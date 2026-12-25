# File Transfer Between Windows and the Virtual Machine

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to the i.MX93 development environment based on Ubuntu 22.04. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Overview

The i.MX93 development environment uses Ubuntu 22.04. Even with VMware Tools installed, file transfer from Windows to the virtual machine may not work. To resolve this, change the desktop session to Xorg as shown below.

![](https://cdn.nlark.com/yuque/0/2024/png/43558080/1723251439837-81996bde-7eab-414b-954e-d30fc2fee8e8.png)
