# FCU2601 4.19.206 Forlinx Desktop 20.04 Adjusting the Reboot Logic on Power Restoration After Power Loss

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2025/09/22 | V1.0 | Initial release |

## Overview

**FCU2601 4.19.206 Forlinx Desktop 20.04: Adjusting the Reboot Logic on Power Restoration After Power Loss**

By default, the FCU2601 Forlinx Desktop R2 image includes a script named `FCU2601_deamon.sh`.

This script repeatedly checks whether a power loss has occurred; if power was lost for more than two seconds and then restored, the script triggers a reboot.

The purpose of this script is that the FCU2601 may be installed in remote areas subject to power fluctuations. When power is lost, the built-in large capacitor keeps the system running for a short time so running programs can save data and avoid data loss.

During a power outage, to let the system stay running longer, USB and other external devices lose power before the system does; even after power is restored, they do not resume working and require a reboot to reset.

Hence this script proactively reboots the system after detecting a long power outage.

The recommended modification to `/usr/local/bin/FCU2601_deamon.sh` is as follows:

Due to power fluctuations, the capacitor may not be fully charged; even a power loss of less than two seconds can cut power to external USB devices. With the original script logic, no reboot would occur in this case.

Therefore, instead of rebooting only after a power loss longer than two seconds, reboot whenever power is restored after any detected power loss, 10 seconds after restoration.

```shell
#!/bin/bash

HDMI_STATUS="$(cat /sys/class/drm/card0-HDMI-A-1/status)"
if [ "$HDMI_STATUS" = "connected" ]
then
        echo '1' > /usr/local/bin/hdmistatus
else
        echo '0' > /usr/local/bin/hdmistatus
fi


STATE_FILE="/sys/class/gpio-input/POW_DET/state"
last_state=$(cat $STATE_FILE)
start_time=0
INTERVAL=0.1
THRESHOLD=0  # was 2 originally; reboot when the detected power-loss duration exceeds this value

while true; do
    current_state=$(cat $STATE_FILE)

    if [ "$current_state" -eq 1 ]; then
        if [ "$last_state" -eq 0 ]; then
            echo "FCU2601 power supply is disconnected !!"
            start_time=$(date +%s)
        fi
    else
        if [ "$last_state" -eq 1 ]; then
            end_time=$(date +%s)
            duration=$((end_time - start_time))

            if [ "$duration" -gt $THRESHOLD ]; then
                echo "FCU2601 power supply disconnected above two seconds !! System will rebooting"
                sleep 10  # newly added: wait 10 seconds before rebooting once a reboot is confirmed
                sudo reboot
            fi
            echo "FCU2601 power supply is connected !!"
            start_time=0
        fi
    fi

    last_state=$current_state

    sleep $INTERVAL
done

```
