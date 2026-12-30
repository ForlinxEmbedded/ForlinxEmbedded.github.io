# OK1028A-C Real-time Edge V2.2 Auto-Start Script

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx OK1028A-C platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/02/2023 | V1.0 | Initial Version |

Auto-start script for the RTedge system:

To ensure real-time performance, the RTedge system does not use the previous systemd service mechanism for auto-start services. To use auto-start, you need to create the service yourself. This section uses `rc.local` as an example; the steps are as follows.

1. Create an executable script

```text

root@ls1028ardb:~# vi text.sh 
root@ls1028ardb:~# cat text.sh 
#!/bin/bash

echo $(date +%F%n%T) >> /home/root/net_text.txt
root@ls1028ardb:~# chmod 777 text.sh 
root@ls1028ardb:~# ls -l text.sh 
-rwxrwxrwx 1 root root 61 Mar  9 12:38 text.sh

```

2. Create the rc.local file

```text

root@ls1028ardb:~# vi /etc/rc.local
root@ls1028ardb:~# cat /etc/rc.local
#!/bin/bash

/home/root/text.sh
root@ls1028ardb:~# chmod 777 /etc/rc.local 
root@ls1028ardb:~# ls -l /etc/rc.local 
-rwxrwxrwx 1 root root 32 Mar  9 13:13 /etc/rc.local

```

3. Create a symbolic link in /etc/rc5.d/

```text

root@ls1028ardb:~# ln -s /etc/rc.local /etc/rc5.d/S99rc.local
root@ls1028ardb:~# ls -l /etc/rc5.d/S99rc.local 
lrwxrwxrwx 1 root root 13 Mar  9 13:16 /etc/rc5.d/S99rc.local -> /etc/rc.local

```

4. Reboot and check the result

```text

root@ls1028ardb:~# ls
net_text.txt  nservo_example  open62541_example  samples  text.sh
root@ls1028ardb:~# cat net_text.txt 
2018-03-09 13:19:02
root@ls1028ardb:~# date
Fri Mar  9 13:20:08 UTC 2018

```
