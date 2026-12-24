# FCU1501 FAQ

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## 1. About the Software User Manual and the Web Management Manual

1. The software user manual provides test commands to help customers verify that device interfaces work properly. **Please note** that commands such as `fltest_wifi.sh` are for testing only and must not be used in production.
2. The web management manual describes how to use the web application. **FCU1501 uses the web server for management by default.** While the web application is running, do not manually configure interfaces such as Wi-Fi or 4G; resource contention will cause errors.

To disable web service autostart:

```text
#! /bin/sh
# env

# user command
#cd /usr/bin/lvgl/
#/usr/bin/lvgl/demo_lvgl &

echo 1 > /sys/class/leds/ec800k_4g_rst/brightness
#/web/shell/up.sh # Comment out this line to disable autostart

exit 0
```text
## 2. Ethernet Configuration Issue in the FCU1501 Buildroot R1 Web Server

**Issue:** In the FCU1501 web server, setting `eth1` to DHCP causes the information of all other network interfaces to disappear.

**Resolution:** This is a Forlinx software bug and will be fixed in a future system release. To fix it manually on R1 documentation:

1. Replace the `system` program:

```text
root@FCU1501:/# mv system /web/cgi-bin/system
```text
Replace `/web/cgi-bin/system` on the system with the `system` file from the attachment.

2. Replace `dist`:

```text
root@FCU1501:/# rm -rf /web/html/*
root@FCU1501:/# unzip dist.zip -d /web/html/
```text
[web-ui-network-configuration-fix.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/46863139/1781769851546-021160dc-1f93-46d6-a646-fc4c3e672eec.zip)
