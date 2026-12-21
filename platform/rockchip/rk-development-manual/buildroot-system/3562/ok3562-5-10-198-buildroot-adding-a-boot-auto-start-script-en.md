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

![Creating the autoqcamera script](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-adding-a-boot-auto-start-script-en/1733108323333_e46e996a_7e96_48b7_9efe_df7b2c8e2926.webp)

### 2.2 Add the Script Content

![Contents of the autoqcamera script](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-adding-a-boot-auto-start-script-en/1733108332265_435f5b78_4549_411a_b46a_fc974d95fcac.webp)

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
