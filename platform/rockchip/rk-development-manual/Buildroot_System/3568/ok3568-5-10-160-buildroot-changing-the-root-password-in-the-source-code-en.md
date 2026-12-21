# OK3568 5.10.160 Buildroot Changing the root Password in the Source Code

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/08/2024 | V1.0 | Initial release |

## 1. Overview
This document describes how to change the `root` password in the source code.

## 2. Modification Method
![common.config](https://cdn.nlark.com/yuque/0/2026/png/58711201/1786610585744-cd25b92f-4e7d-429d-a382-8e633b880aa7.png)

Modify `common.config`:

```text
BR2_TARGET_GENERIC_ROOT_PASSWD="root"
```

Replace `root` with the desired password. The change takes effect after a full build or a separate filesystem build.
