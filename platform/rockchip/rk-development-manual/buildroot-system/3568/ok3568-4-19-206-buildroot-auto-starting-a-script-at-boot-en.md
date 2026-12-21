# OK3568 4.19.206 Buildroot Auto-Starting a Script at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Add an Auto-start Script

**Note: This routine uses an auto-start script to initiate Wi-Fi hotspot connection upon boot.**

Method: Create/etc/init.d/S99mywifi.sh

**Note: The prefix S99 is mandatory.**

Add the followings:

#!/bin/sh

/usr/bin/fltest_wifi.sh -i mlan0 -s "forlinx" -p 12345678 \&

WiFi hotspot name: forlinx;  password: 12345678

Grant executable permissions to the S99mywifi.sh script:

chmod +x S99mywifi.sh

Execution Effect:

If the script displays the information shown in the red box, it indicates a successful connection.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Add_an_Auto_start_Script/1719646627292_f4cf12e4_c387_47bb_93e9_864d8120b118.png)
