# OK3568 4.19.206 Buildroot WiFi Auto-start Script

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/12/2026 | V1.0 | Initial release |

## WiFi Auto-Start Script

1\. Create /etc/init.d/S99mywifi.sh

**Note: The prefix S99 is mandatory.**

Add the followings:

#!/bin/sh

/usr/bin/fltest\_wifi.sh -i mlan0 -s "chenkang" -p 12345678 \&

Here, "chenkang" is the Wi-Fi hotspot name, and 12345678 is the Wi-Fi hotspot password.

Grant executable permissions to the S99mywifi.sh script:

chmod +x S99mywifi.sh

2\. Execution Effect:

If the script displays the information shown in the red box, it indicates a successful connection.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/wifi-bt/ok3568-4-19-206-buildroot-wifi-auto-start-script-en/1719646274543_6dc783de_6c7d_4d6d_ab5d_125be9d190ea.png)
