# OK1012A-C Ubuntu 18.04 Auto-Starting Applications at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx LS1012 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/03/2024 | V1.0 | Initial Version |

On the OK1012A-C platform, you can use systemd to configure any application to start automatically at boot.

Create a shell script from the command line and change its permissions:

```text

root@localhost:~# vi time.sh
#!/bin/bash

date -s "20240131 14:09:00"
root@localhost:~# chmod 777 time.sh

```

Go to the `/lib/systemd/system/` directory and create a `time.service` file as follows:

```text

root@localhost:~# vi /etc/systemd/system/time.service
[Unit]
Description=time
After=basic.service X.service thermal-zone-init.service
[Service]
ExecStart=/root/time.sh
[Install]
WantedBy=multi-user.target
root@localhost:~# systemctl enable time.service
root@localhost:~# systemctl status time.service
● time.service - time
Loaded: loaded (/etc/systemd/system/time.service; enabled; vendor preset: enabled)
Active: inactive (dead)

```

In the `Description` line, enter the service name; in `ExecStart`, enter the absolute path of the executable.

Use `enable` to enable automatic startup of the service file, and `status` to check its auto-start status.

Reboot the development board and log in; you will see that the custom time point is displayed.

```text

Ubuntu 18.04.1 LTS localhost ttyS0

localhost login: root
Last login: Wed Jan 31 14:09:08 UTC 2024 on ttyS0
Welcome to Ubuntu 18.04.1 LTS (GNU/Linux 4.14.47 aarch64)

* Documentation:  https://help.ubuntu.com
* Management:     https://landscape.canonical.com
* Support:        https://ubuntu.com/advantage

* Strictly confined Kubernetes makes edge and IoT secure. Learn how MicroK8s
just raised the bar for easy, resilient and secure K8s cluster deployment.

https://ubuntu.com/engage/secure-kubernetes-at-the-edge
root@localhost:~#

```
