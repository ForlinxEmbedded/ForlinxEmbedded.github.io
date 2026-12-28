# OKMX8MP Linux 5.4.70 Displaying Images

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to preview images on the OKMX8MP Linux 5.4.70 system.

+ **Method 1: Use Video Player in the Qt desktop's qml test application.**

Click the three horizontal lines in the upper-left corner, select **Open image**, navigate to the target image directory, and click the desired image to open it.

Image formats verified to work: JPG, PNG, and BMP.

+ **Method 2: Open the `imageviewer` application from the command line.**

```plain
root@OK8MP:~# cd /usr/share/examples/widgets/widgets/imageviewer
root@OK8MP:/usr/share/examples/widgets/widgets/imageviewer# ./imageviewer
```

Navigate to the image directory to open the target image; currently only the JPG format is supported in this test.
