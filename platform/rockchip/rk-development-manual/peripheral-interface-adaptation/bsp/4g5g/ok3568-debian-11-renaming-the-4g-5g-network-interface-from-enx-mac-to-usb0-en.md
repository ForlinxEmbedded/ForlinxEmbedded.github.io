# OK3568 Debian 11 Renaming the 4G/5G Network Interface from enx+MAC to usb0

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/12/2026 | V1.0 | Initial release |

## Overview

Note: the naming of 4G/5G module network interfaces is related to the `cdc_ether` driver.

## 1. Creating the Script File

```bash
#!/bin/bash
for interface in $(ifconfig -a | grep -o -E 'enx[0-9a-fA-F]{12}')
do
        ip link set dev $interface down
        ifconfig $interface down
        ip link set dev $interface name usb0
        ip link set dev usb0 up
        ifconfig usb0 up
        break
done
```

## 2. Adding It to the Startup Script

```bash
#!/bin/sh -e
#
# rc.local
#
# This script is executed at the end of each multiuser runlevel.
# Make sure that the script will "exit 0" on success or any other
# value on error.
#
# In order to enable or disable this script just change the execution
# bits.
#
# By default this script does nothing.
# Generate the SSH keys if non-existent
if [ ! -f /etc/ssh/ssh_host_rsa_key ]
then
    # else ssh service start in dpkg-reconfigure will fail
    systemctl stop ssh.socket||true
    dpkg-reconfigure openssh-server
fi

sleep 10										# Wait to ensure preceding services have fully started
ln -sf /dev/rtc1 /dev/rtc
/usr/local/bin/rename_network_interface.sh		# Detect and rename the network interface at boot

exit 0
```

Reboot to verify.
