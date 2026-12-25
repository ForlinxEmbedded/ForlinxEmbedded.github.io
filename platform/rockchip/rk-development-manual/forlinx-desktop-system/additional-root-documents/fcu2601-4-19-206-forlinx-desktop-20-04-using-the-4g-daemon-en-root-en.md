# FCU2601 4.19.206 Forlinx Desktop 20.04 Using the 4G daemon

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/06/2025 | V1.0 | Initial release |

## Overview

This method applies to the FCU2601 Forlinx Desktop 20.04 R3 system.
The `fl_4g` daemon is now recommended in place of the original `quectel-CM` dial-up program. This document introduces the 4G daemon, how to use it, and important considerations.

## 1. Introduction
The FCU2601 Forlinx Desktop 20.04 system includes `quectel-CM`, a 4G dial-up program that only performs dial-up and has no additional features.

In special cases — such as the dial-up program being terminated due to excessive memory usage, becoming unresponsive after an exception, or a user logging out due to network flapping — the 4G connection is interrupted.

It is now recommended to use the `fl_4g` 4G daemon instead of the standalone dial-up program.

This program periodically pings an external host to verify 4G connectivity. If the external host cannot be pinged for several consecutive rounds, it resets the module and re-dials, ensuring long-term stable 4G connectivity.

It also provides logging, making it easier to determine the cause when a 4G connection is interrupted.

## 2. Usage
### 2.1 Running the 4G Daemon
First create the log directory; the program exits with an error if the directory does not exist.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-using-the-4g-daemon-en-root-en/d28_img001.png)

Use the following command to create the directory:

```shell
root@FCU2601:~# mkdir -p /home/root/daemon_4g
```

After the directory is created, start the 4G daemon:

```shell
root@FCU2601:~# fl_4g &
```

If dial-up succeeds, the printed output is as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-using-the-4g-daemon-en-root-en/d28_img002.png)

### 2.2 4G Connectivity Detection
By default, after the 4G daemon starts, it pings `8.8.8.8` every 50 seconds. If five consecutive rounds fail, the 4G network is considered down, and the module is reset and re-dialed.

The figure below shows normal ping output after 4G dial-up completes:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-using-the-4g-daemon-en-root-en/d28_img003.png)

This feature can be modified in the following configuration file:

```shell
root@FCU2601:~# vi /etc/wiet/daemon_4g.conf
```

Modify the following fields:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-using-the-4g-daemon-en-root-en/d28_img004.png)

To disable this feature, set `ping_func = 0`.

If you do not want to reset the module and only want to re-dial when a network interruption occurs, set `ping_no_receipt_deal = 1`.

Save after modifying.

### 2.3 4G Logging
By default, the `fl_4g` daemon records logs in `/home/root/daemon_4g/`

This feature can be modified in the following configuration file:

```shell
root@FCU2601:~# vi /etc/wiet/daemon_4g.conf
```

Modify the log directory field below to change it to another path:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-using-the-4g-daemon-en-root-en/d28_img005.png)

Using this directory as an example, run the following command to view `fl_4g` logs:

```shell
root@FCU2601:~# cat /home/root/daemon_4g/wireless_log.txt
```

Common problems such as failure to detect a SIM card are recorded in this log:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-using-the-4g-daemon-en-root-en/d28_img006.png)

## 3. FAQ
1)

`fl_4g` log messages are not written to `wireless_log.txt` in real time. It is possible to see a "SIM card not found" message in the console output while the log file does not yet contain it.

Manually stop the `fl_4g` daemon; the corresponding text will then appear in the log file.

2)

Some units may not support hot-swapping SIM cards. This can be caused by a missing 4G module reset pin configuration. Updating to the latest system image resolves this issue.

If the device is already deployed on site and updating the image is inconvenient, refer to the `reset`-related settings at the end of `/etc/wiet/daemon_4g.conf` and modify the configuration file.

Note: Check whether `/sys/class/leds/4g-reset/brightness` exists on the industrial PC.

```shell
# Set whether there is a module reset pin, 0:no module reset pin available   1:reset pin is available
# Correctly set pin absolute path file if pin reset module is allowed
# Pin on 1:set 1 is cpu pin high to reset module   0: set 0 is cpu pin low to reset module
reset_pin_func = 1
#reset_pin_numb = 99
#reset_pin_out = /sys/class/gpio/gpio99/direction
reset_pin_path = /sys/class/leds/4g-reset/brightness
reset_pin_on = 1
```

3）

Most IoT SIM cards allow you to select the APN automatically, while a few require manual APN configuration in:

`/etc/wiet/daemon_4g.conf`; restart `fl_4g` after configuring for the change to take effect.

```shell
# Set the apn username, password, and the authentication mode
# authentication mode can be set to 0/1/2 .0:no auth   1:PAP   2:CHAP
# dial_ipv4v6 can be set 1 ipv4 2 ipv6 3 ipv4v6
dial_APN = cmnet
dial_username =
dial_password =
dial_auth = 1
dial_cid = 1
dial_ipv4v6 = 1
dial_carry_apn_to_attach = 0
```

4) The SIM card and antenna are normal, but there is no signal; replacing the module restores service:

This may be caused by the operating mode. For example, a module may be locked to 2G-only mode while no 2G signal is available nearby.

```shell
 AT+QCFG="nwscanmode"
+QCFG:"nwscanmode",1  // a reply of 1 means the module works in 2G-only mode
OK
AT+QCFG="nwscanmode",0  // set it to 0 to allow switching between 4G, 3G, and 2G, avoiding no signal
```

5）

Both `fl_4g` and `quectel-CM` dial-up support only QMI mode. If the following error appears, switch the module operating mode:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-using-the-4g-daemon-en-root-en/d28_img007.png)

AT command for switching modes:

Check that `usbnet` is set to `0` (QMI mode)

```shell
root@FCU2601:/home/root/daemon_4g# busybox microcom /dev/ttyUSB2
AT+QCFG="usbnet"
+QCFG: "usbnet",1

OK
AT+QCFG="usbnet",0
OK
root@FCU2601:/home/root/daemon_4g# fl_4g&
```

If switching fails, use the `ATI` command to query the firmware version. The firmware provided by Forlinx is standard public firmware that supports switching.

If the module was purchased from another supplier, consult the supplier about QMI mode support.
