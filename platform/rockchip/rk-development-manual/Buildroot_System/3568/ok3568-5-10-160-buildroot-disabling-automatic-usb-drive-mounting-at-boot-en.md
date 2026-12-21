# OK3568 5.10.160 Buildroot Disabling Automatic USB Drive Mounting at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/12/2024 | V1.0 | Initial release |

## 1. Overview
This document describes how to disable automatic mounting of USB drives at boot while still allowing manual mounting.

## 2. Modification Method
Two files need to be modified.

### 2.1 Comment Out the Code in the automount Configuration File

```text
vi etc/udev/rules.d/automount.rules
```

![Automount rules](https://cdn.nlark.com/yuque/0/2024/png/45781369/1734593396573-200e0b95-39f7-489c-b3ea-c404f497b03f.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_18%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)
![Automount rules after editing](https://cdn.nlark.com/yuque/0/2024/png/45781369/1734593414843-8bc26e0e-f127-4c71-88d5-9b5311e05e28.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_30%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

### 2.2 Change the Variable in the usbmount Configuration File

```text
vi etc/usbmount/usbmount.conf
```

![usbmount configuration](https://cdn.nlark.com/yuque/0/2024/png/45781369/1734593450311-f7fe4db5-9da0-4495-bd3b-dc91862254cc.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_17%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)
![usbmount configuration after editing](https://cdn.nlark.com/yuque/0/2024/png/45781369/1734593455580-47a33dd8-5e41-4722-a2fe-e0f01f2e6687.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_20%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_692%2Climit_0)

After both changes are made, USB drives will no longer be mounted automatically.

## 3. Verifying Manual Mounting
Manual mounting of a USB drive was verified to work normally.

![Manual mount result](https://cdn.nlark.com/yuque/0/2024/png/45781369/1734593487204-10161ce1-e692-47a4-a9c5-626c43414836.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_38%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)
