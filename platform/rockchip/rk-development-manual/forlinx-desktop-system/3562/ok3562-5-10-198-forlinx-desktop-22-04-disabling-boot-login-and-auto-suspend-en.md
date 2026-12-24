# OK3562 5.10.198 Forlinx Desktop 22.04 Disabling Boot Login and Auto Suspend

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/09/2025 | V1.0 | Initial release |


## Overview

Two methods are provided: modifying the running system, and modifying the source file system image.

This Ubuntu 22.04 system shows a login screen at boot and has automatic suspend enabled; after waking from suspend, you must log in again to enter the desktop. The methods below disable the boot login screen and automatic suspend.

## 1. Modifying the Running System

### 1.1 Disable Boot Login

Create `/etc/lightdm/lightdm.conf.d/50-myconfig.conf` with the following content:

```text
[SeatDefaults]
autologin-user=forlinx
```text
### 1.2 Disable Automatic Suspend

Run the following commands on the system:

```text
export DISPLAY=:0.0
xset s off
xset -dpms
```text
Then check with:

```text
xset q | grep "DPMS is"
```text
If the result is `Disabled`, the configuration succeeded.

## 2. Modifying the Source

This method ensures that a flashed image has neither a login screen nor automatic suspend. All changes are made by mounting the file system image and editing the mounted file system.

### 2.1 Disable Boot Login

Mount the Ubuntu file system from the source:

```text
forlinx@ubuntu:~/3562/OK3562-linux-source/ubuntu$ mkdir mounts
forlinx@ubuntu:~/3562/OK3562-linux-source/ubuntu$ sudo mount jammy-rootfs.img mounts
forlinx@ubuntu:~/3562/OK3562-linux-source/ubuntu/mounts$ ls
bin   dev  home  lost+found  mnt  proc               root  sbin  srv  tmp  var
boot  etc  lib   media       opt  rknpu2-v1.5.0.tar  run   snap  sys  usr

/*
    The mounted directory matches what is seen in the running system.
    Create etc/lightdm/lightdm.conf.d/50-myconfig.conf and add:
    [SeatDefaults]
    autologin-user=forlinx
*/
forlinx@ubuntu:~/3562/OK3562-linux-source/ubuntu/mounts$ cat etc/lightdm/lightdm.conf.d/50-myconfig.conf
[SeatDefaults]
autologin-user=forlinx
```text
### 2.2 Disable Automatic Suspend

1. Create a script in `usr/local/bin`:

```text
forlinx@ubuntu:~/3562/OK3562-linux-source/ubuntu/mounts$ cat usr/local/bin/dpms_monitor.sh
#!/bin/bash

sleep 10

get_xuser() {
    local user
    user=$(who | grep -m1 "(:0)" | awk '{print $1}')
    [ -z "$user" ] && user=$(who | grep -m1 " (:0)" | awk '{print $1}')
    echo "$user"
}

while true; do
    XUSER=$(get_xuser)
    if [ -n "$XUSER" ]; then
        XAUTH="/home/$XUSER/.Xauthority"
        DISPLAY=":0"

        DPMS_STATUS=$(sudo -u $XUSER XAUTHORITY=$XAUTH DISPLAY=$DISPLAY xset q | grep "DPMS is")

        if [[ "$DPMS_STATUS" == *"Enabled"* ]]; then
            sudo -u $XUSER XAUTHORITY=$XAUTH DISPLAY=$DISPLAY export DISPLAY=:0.0
            sudo -u $XUSER XAUTHORITY=$XAUTH DISPLAY=$DISPLAY xset s off
            sudo -u $XUSER XAUTHORITY=$XAUTH DISPLAY=$DISPLAY xset -dpms
            echo "$(date): DPMS disabled"
        elif [[ "$DPMS_STATUS" == *"Disabled"* ]]; then
            echo "$(date): DPMS already disabled"
            sleep 5
            sudo -u $XUSER XAUTHORITY=$XAUTH DISPLAY=$DISPLAY export DISPLAY=:0.0
            sudo -u $XUSER XAUTHORITY=$XAUTH DISPLAY=$DISPLAY xset s off
            sudo -u $XUSER XAUTHORITY=$XAUTH DISPLAY=$DISPLAY xset -dpms
            sleep 1
            exit 0
        fi
    fi
    sleep 5
done
```text
2. Make the script executable:

```text
forlinx@ubuntu:~/3562/OK3562-linux-source/ubuntu/mounts$ sudo chmod +x usr/local/bin/dpms_monitor.sh
```text
3. Add the script to the boot startup script (`etc/rc.local`):

```text
/*
    Add to etc/rc.local
*/
forlinx@ubuntu:~/3562/OK3562-linux-source/ubuntu/mounts$ cat etc/rc.local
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

sleep 5

/usr/local/bin/dpms_monitor.sh

exit 0
forlinx@ubuntu:~/3562/OK3562-linux-source/ubuntu/mounts$
```text
After completing the changes, unmount the image and flash the modified file system image directly.
