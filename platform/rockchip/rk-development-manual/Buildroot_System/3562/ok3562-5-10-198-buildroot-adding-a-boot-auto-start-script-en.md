# OK3562 5.10.198 Buildroot Adding a Boot Auto-Start Script

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 02/12/2024 | V1.0 | Initial release |

## 1. Introduction

A boot auto-start script example already exists for OK3568. This document adds a boot auto-start script on OK3562, using `qcamera` as an example.

## 2. Modification Method

### 2.1 Create the Script

Use `vi` in the `/etc/init.d` directory to create a script named `autoqcamera` (the name is arbitrary; testing shows that the `.sh` suffix is not required for boot auto-start).

![Creating the autoqcamera script](https://cdn.nlark.com/yuque/0/2024/png/45781369/1733108323333-e46e996a-7e96-48b7-9efe-df7b2c8e2926.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_51%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_937%2Climit_0)

### 2.2 Add the Script Content

![Contents of the autoqcamera script](https://cdn.nlark.com/yuque/0/2024/png/45781369/1733108332265-435f5b78-4549-411a-b46a-fc974d95fcac.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_20%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_692%2Climit_0)

```text
#!/bin/sh
sleep 5
source /etc/profile.d/qt.sh
export XDG_RUNTIME_DIR=${XDG_RUNTIME_DIR:-/var/run}
/usr/bin/fltest_qt_qcamera &
```

### 2.3 Set Permissions and Verify

3. Add executable permission to the file.

4. Run `sync` to save the changes, then reboot; the application starts automatically.
