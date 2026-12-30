# OK1028A-C Ubuntu 18.04 Screen Rotation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the OK1028A-C platform running Ubuntu 18.04. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

Weston supports 0°, 90°, 180°, and 270° screen rotation. Modify the configuration file `/etc/xdg/weston/weston.ini`; for example, to rotate by 90°, set the `transform` option to `90`.

```text

root@forlinx:~# vi /etc/xdg/weston/weston.ini
……
[output]
name=DP-1
mode=1280x800@60
force-on=true
transform=90                                  //uncomment this line by removing the leading "#" to rotate by 90 degrees
……

```
