# OK3568 4.19.206 Buildroot WiFi Renaming Operation Method (udev)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/12/2026 | V1.0 | Initial release |

## WIFI Renaming Operation Method

Create a new file named 99-com.rules in /etc/udev/rules.d and add the following content:

KERNEL is the original name.

NAME is the modified name.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719646277855-fb44ad77-18f2-427f-8682-9b866c7c1d58.png)
