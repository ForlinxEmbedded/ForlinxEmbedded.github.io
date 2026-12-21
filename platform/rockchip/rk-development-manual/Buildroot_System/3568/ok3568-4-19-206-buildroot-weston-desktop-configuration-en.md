# OK3568 4.19.206 Buildroot Weston Desktop Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Weston Desktop Reference Link

[https://www.mankier.com/5/weston.ini#Output_Section](https://www.mankier.com/5/weston.ini#Output_Section)

1. View Display Devices

Enter the command ls /sys/class/drm. Taking MIPI display as an example.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Weston_Desktop_Reference_Link/1719646158703_17fc4345_6ac8_4532_9add_4b8ea7cb3f10.png)

2. Adjust Screen Orientation

Modify the file /etc/xdg/weston/weston.ini:

<font style="color:#FF0000;">\[output]</font>

name=DSI-1       // Corresponds to the list above, remove "card0"

<font style="color:#FF0000;">transform=0/90/180/270</font> //Rotation angle

Note: For SDK versions with Linux kernel 5.10 and above, use transform = rotate-90 / rotate-180 / rotate-270.

3. Supported Resolutions

View the supported resolutions for the display adapter, using MIPI display as an example.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Weston_Desktop_Reference_Link/1719646158897_4875049f_3301_4ac1_a57b_fdb9288db427.png)

4. Configure Resolution

<font style="color:#FF0000;">\[output]</font>

name=DSI-1       // Corresponds to the list above, remove "card0"

mode=1024x600    // Must be a valid resolution supported by the screen

scale=2          // Must be an integer multiple

5. Remove Grid Background

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Weston_Desktop_Reference_Link/1719646159329_9b4d7271_beb5_4fcb_bf0f_fbad2ac4a869.png)

<font style="color:#FF0000;">\[shell]</font>

panel-position=none        // Remove the panel toolbar

background-color=0x00FFFFFF   // Set background to fully transparent
