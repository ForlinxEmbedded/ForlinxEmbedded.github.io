# OK3568 4.19.206 Buildroot Porting a Browser

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/08/2024 | V1.0 | Initial release |

## Browser Porting

After testing, the default demo browser exhibits lagging and high CPU usage.

Actual testing revealed that the high CPU usage when opening web pages is related to the rendering size of web files. Due to hardware limitations, performance cannot be significantly improved through software optimization.

**Adding Method**

Written using qwidget, you can try to use the quick below to make a browser, and the performance will be improved.

[quicknanobrowser.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45781369/1739869631584-52533393-9cf4-407d-866e-c65455681fa9.zip)

The source code of this browser can be compiled as a regular Qt program by following the instructions in the compilation manual.

**Note: Opening the source code in QtCreator may trigger syntax errors due to differences in syntax usage between versions, but this does not affect the actual compilation process.**![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Browser_Porting/1724375293123_5b336fbd_a4b8_4565_88b2_33f39d175e50.png)
