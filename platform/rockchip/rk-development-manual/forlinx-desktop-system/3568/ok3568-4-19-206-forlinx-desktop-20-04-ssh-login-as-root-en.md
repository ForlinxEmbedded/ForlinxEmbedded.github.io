# OK3568 4.19.206 Forlinx Desktop 20.04 SSH Login as root

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2024 | V1.0 | Initial release |


## 1. Overview

This document describes how to enable SSH login as `root`, which makes file transfers with commands such as `scp` more convenient.

## 2. Procedure

Prerequisite: the PC and the board can ping each other.

### 2.1 Enable root Login in the SSH Configuration

![SSH configuration file](https://cdn.nlark.com/yuque/0/2024/png/45781369/1730087397200-559f932e-23ce-4ffb-b9d8-aff0c31d21f1.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_20%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_692%2Climit_0%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_20%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fresize%2Cw_692%2Climit_0)

### 2.2 Add the Following Line to the Configuration File

```text
permitRootLogin yes
```text
![PermitRootLogin setting](https://cdn.nlark.com/yuque/0/2024/png/45781369/1730087479813-154f0f19-59dc-44fd-9ff1-1ff5e1e20aba.png?x-oss-process=image%2Fformat%2Cwebp%2Fresize%2Cw_692%2Climit_0%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_20%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fresize%2Cw_692%2Climit_0)

### 2.3 Restart the SSH Service

```text
systemctl restart ssh.service
```text
You can now log in to the SSH terminal as `root`.
