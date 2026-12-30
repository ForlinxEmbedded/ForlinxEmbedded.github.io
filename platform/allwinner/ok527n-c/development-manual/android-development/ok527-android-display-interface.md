# OK527 Android Display Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK527 platforms running Android 13. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

Date: 30/08/2025

## Changing the Default Display

This test is based on the OK527-C Android 13 user documentation and changes the default display through environment variables.

### Introduction

The default display selection on OK527 is implemented by modifying U-Boot environment variables. The location of the U-Boot environment variables in Android is as follows:

device/softwinner/saturn/common/system/env.cfg

### Modification Method

Open the file above; the following parameters can be seen at the end:

```text
boot_normal=sunxi_flash read 50000000 boot;bootm 50000000
boot_recovery=sunxi_flash read 50000000 recovery;bootm 50000000
boot_fastboot=fastboot

disp0_type=3
disp1_type=2
device_pcie_or_usb=0

#uboot system env config
bootdelay=1
#default bootcmd, will change at runtime according to key press
bootcmd=run setargs_nand boot_normal#default nand boot
```

Here `disp0_type=3` and `disp1_type=2` are the default parameters for `display0` and `display1` in the display selection description in [section 2.4.1 of the User Manual](https://forlinx-book.yuque.com/pxh4d1/xrit1g/06d155ff5c6fde9da6f717a94063e87a#ULuHD).

`disp0_type`: `0`: none; `1`: lcd-1024x600; `2`: mipi-1024x600; `3`: lvds-1280x800

`disp1_type`: `0`: none; `1`: hdmi1280x720p60; `2`: hdmi1920x1080p60; `3`: hdmi3840x2160p60; `4`: dp1920x1080P60; `5`: dp2560x1600p60

Set the parameters corresponding to your display in the environment variables.
