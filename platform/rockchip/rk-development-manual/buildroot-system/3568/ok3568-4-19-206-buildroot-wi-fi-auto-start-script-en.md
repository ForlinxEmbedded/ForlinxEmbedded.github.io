# OK3568 4.19.206 Buildroot Wi-Fi Auto-Start Script

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.   
Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.  
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## WiFi Auto-Start Script

1\. Create /etc/init.d/S99mywifi.sh

**Note: The prefix S99 is mandatory.**

Add the followings:

#!/bin/sh

/usr/bin/fltest_wifi.sh -i mlan0 -s "chenkang" -p 12345678 \&

Here, "chenkang" is the Wi-Fi hotspot name, and 12345678 is the Wi-Fi hotspot password.

Grant executable permissions to the S99mywifi.sh script:

chmod +x S99mywifi.sh

2\. Execution Effect:

If the script displays the information shown in the red box, it indicates a successful connection.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_WiFi_Auto_Start_Script/1719646274543_6dc783de_6c7d_4d6d_ab5d_125be9d190ea.png)
