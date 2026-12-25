# FCU2601 4.19.206 Forlinx Desktop 20.04 Manual Time Synchronization

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 29/05/2025 | V1.0 | Initial release |

## Overview

By default, the system enables an automatic time synchronization service. If you require more precise time control or do not want automatic synchronization, you can configure time manually using the method in this document.

## 1. Introduction
In some field deployments, such as remote mountains or at sea, the device cannot connect to the Internet at all times and only has brief network access at specific times. In such cases, you may want to disable the automatic time synchronization service to save system resources and perform manual time synchronization immediately when network access is available.

## 2. Procedure
### 2.1 Disabling the Default Automatic Time Synchronization Service
```plain
systemctl disable systemd-timesyncd.service
```

This is the default auto-start time synchronization service. Whenever external network access is available, it periodically synchronizes the system time and writes it to the RTC.

The command above removes the service symlink and disables auto-start.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-manual-time-synchronization-en-root-en/d30_img001.png)

### 2.2 Manual Time Synchronization
Install the time synchronization program in the following order:

```plain
apt-get update  # update the package lists on the local system
apt-get install ntp
```

After installation, the `ntp` service also provides automatic synchronization and starts automatically, so disable its auto-start as well to enable manual synchronization:

```plain
systemctl disable ntp
```

After disabling the service, reboot or stop the running service.

Afterwards, whenever time synchronization is needed, use the following command to synchronize manually:

```plain
ntpd -gq
```


### 2.3 Saving the Time to the RTC
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-manual-time-synchronization-en-root-en/d30_img002.png)

After manual synchronization with `ntp`, only the system time is updated. Decide whether to save the time to the RTC chip.

You can also set the system time manually if needed:

```plain
date -s "2024-11-11 11:11:00" # the time inside the quotes is the time to set
```


Use the following command to save the system time to the RTC chip:

```plain
hwclock -wu
```


## 3. FAQ
If special configuration or manual service operations prevent the command that disables auto-start from taking effect, use the service disable command:

```plain
systemctl mask systemd-timesyncd.service
```
