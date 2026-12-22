# OK3576 Ubuntu 24.04 Fixed-frequency and Preset Configuration for AW-CM358 WiFi

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/12/2025 | V1.0 | Initial release |

## Overview

This article mainly covers two test methods for AW-CM358 fixed-frequency and preset output power, applicable to both Ubuntu and Buildroot systems.

# I. AW-CM358 Fixed Frequency (Non-Signaling)
RF Test commands are used here to set a fixed frequency.

1. Ensure the normal firmware is loaded and remove loading of the preset txpwrlimit.bin firmware.

```c
root@ok3576-ubuntu24:~# cat /etc/rcS.d/S11-wifibt.sh 
#!/bin/bash
insmod /data/mlan.ko
insmod /data/moal.ko cal_data_cfg=none fw_name=sdiouart8987_combo_v0.bin sta_name=wlan cfg80211_wext=12
```

2. Disable cfg80211 to prevent scanning during the test.

```c
systemctl stop NetworkManager

```

3. Test according to AW-CM358_Linux OS RF Test Commands User Guide_v02(hcitool)_20231012.

[AW-CM358_Linux_OS_RF_Test_Commands_User_Guide_v02(hcitool)_20231012.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2025/pdf/34340616/1767078659461-c0c0525a-d34e-4ce7-9cc1-cead61dbd5ba.pdf)

Parameter descriptions (similar for other parameters):

```c
echo "tx_frame=0" >> /proc/mwlan/adapter0/config        // Stop any test frames currently being transmitted
echo "rf_test_mode=1" >> /proc/mwlan/adapter0/config     // Enable general RF test mode
echo "tx_antenna=1" >> /proc/mwlan/adapter0/config       // Select transmit antenna
echo "rx_antenna=1" >> /proc/mwlan/adapter0/config       // Select receive antenna
echo "band=0" >> /proc/mwlan/adapter0/config             // Band selection: 0 = 2.4 GHz, 1 = 5 GHz
echo "bw=0" >> /proc/mwlan/adapter0/config               // Bandwidth selection: 0 = 20 MHz, 1 = 40 MHz
echo "channel=7" >> /proc/mwlan/adapter0/config          // Set the current channel:
                                                                                                                // 2.4G：1~14
                                                                                                                // 5G: 36, 40, 44, 48, 52, 56, 60, 64, 149, 153, 157, 161, 165, etc.
echo "tx_power=18 0 0" >> /proc/mwlan/adapter0/config   // Set transmit power to 18 (dBm)
echo "tx_frame=0" >> /proc/mwlan/adapter0/config
echo "tx_frame=1 3 0xAAA 0x100 1 20 0 0 0 0 0 0 0 00:05:43:3f:c4:51" >> /proc/mwlan/adapter0/config // Start transmitting test packets
cat /proc/mwlan/adapter0/config
```

# II. Preset Output Power (Signaling Mode)
The txpwrlimit.bin firmware must be specified when loading the driver module in order to output at the preset values in the firmware.

1. Copy the following file to /lib/firmware/nxp

[txpwrlimit.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/34340616/1767078717824-685770a5-6663-429f-a2de-86e984e6fc44.zip)

```c
cp /run/media/sda1/txpwrlimit.bin /lib/firmware/nxp
```

2. Modify the highlighted section of /etc/rcS.d/S11-wifibt.sh to load the driver

```c
#!/bin/bash
insmod /data/mlan.ko
insmod /data/moal.ko txpwrlimit_cfg=txpwrlimit.bin cal_data_cfg=none fw_name=sdiouart8987_combo_v0.bin sta_name=wlan cfg80211_wext=12
```

3. After modification, save and reboot.


Note: To customize the RF values in txpwrlimit.bin, refer to sections 1.5/1.6 of the following article.

[https://forlinx-book.yuque.com/rh74yu/rkword/qtvp48k9ol6z1u17#ecCpu](https://forlinx-book.yuque.com/rh74yu/rkword/qtvp48k9ol6z1u17#ecCpu)
