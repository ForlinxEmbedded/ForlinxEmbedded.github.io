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

![SSH configuration file](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-ssh-login-as-root-en-root-en/1730087397200_559f932e_23ce_4ffb_b9d8_aff0c31d21f1.webp)

### 2.2 Add the Following Line to the Configuration File

```text
permitRootLogin yes
```
![PermitRootLogin setting](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-ssh-login-as-root-en-root-en/1730087479813_154f0f19_59dc_44fd_9ff1_1ff5e1e20aba.webp)

### 2.3 Restart the SSH Service

```text
systemctl restart ssh.service
```
You can now log in to the SSH terminal as `root`.
