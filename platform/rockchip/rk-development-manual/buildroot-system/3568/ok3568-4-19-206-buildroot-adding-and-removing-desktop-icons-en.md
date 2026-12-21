# OK3568 4.19.206 Buildroot Adding and Removing Desktop Icons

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
This document describes how to add and remove desktop icons.

## 2. Removing a Desktop Icon
Delete the following entry from `/usr/share/matrix-gui-2.0/json.txt` on the development board to remove the RTC desktop icon. Other applications can be removed in the same way.

```text
{"Name":"RTC","Order":999,"Icon":"apps\/images\/forlinx\/rtc-icon.png","Type":"application","Exec":"fltest_qt_rtc","ProgramType":"gui","Description_Link":-1,"Lock":-1,"Category":-1},
```

![json.txt content](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-4-19-206-buildroot-adding-and-removing-desktop-icons-en/1723106325708_ba686f09_56da_4ba8_bedf_6f964d6cfcb7.png)

Delete the highlighted entry. It is recommended to copy `json.txt` to a Windows PC for editing to avoid file format errors.
