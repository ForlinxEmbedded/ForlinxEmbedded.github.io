# Precautions for Using Firmware Images Correctly

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx LS series development boards.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/FAQ/incorrect-firmware-image-usage/1747017732905_75773b7a_b3dc_410e_8c0f_7c01f1706ba9.png)

To use an image matching the development board's memory configuration, you can compare it against the printed information below the first time you receive the board.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/FAQ/incorrect-firmware-image-usage/1747018068479_7e6cc8f9_b1ff_4644_a30e_3886dfd3f49f.png)![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/FAQ/incorrect-firmware-image-usage/1747018127654_c1cae955_af56_4162_9bdd_9ecbe35afb63.png)

After confirming the memory configuration, whenever you flash an image or work with source code, make sure the source path and version configuration of the image and source code correspond. V1 is for the 2 GB memory configuration and V2 is for the 4 GB memory configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/FAQ/incorrect-firmware-image-usage/1747018202081_93a8ef4c_f99d_4e84_b270_24eb6e4efdd7.png)
