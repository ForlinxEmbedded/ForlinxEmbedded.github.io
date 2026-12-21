# OK3568 5.10.160 Buildroot Auto-Starting a Qt Application at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/10/2024 | V1.0 | Initial release |

## 1. Overview
This document uses the camera Qt application included with the development board as an example to describe how to start an application automatically at boot.

## 2. Modification Method

```text
root@OK3568-buildroot:~# vi /etc/init.d/S99matrix-browser
```

Add the absolute path of the application to be auto-started in the highlighted area. The crossed-out entries are related to the desktop environment and must be commented out; otherwise, the desktop environment will replace the auto-started application.

![Auto-start configuration](https://cdn.nlark.com/yuque/0/2024/png/46863139/1729492624149-5ad9c529-070c-447e-8391-87bdfffbec86.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_40%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)
