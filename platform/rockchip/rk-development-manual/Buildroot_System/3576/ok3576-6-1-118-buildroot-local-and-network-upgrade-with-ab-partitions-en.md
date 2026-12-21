# OK3576 6.1.118 Buildroot Local and Network Upgrade with A/B Partitions

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 16/09/2026 | V1.0 | Initial release |

## Overview
This document describes an OTA system upgrade test for the OK3576 Buildroot 6.1.118 version with A/B partitions. The system can be upgraded in two ways: a local upgrade and a network upgrade.

This is a full-image upgrade and can be used for complete flashing.

## Local Upgrade

### 1. Firmware Output
```text
./build.sh
```

The generated firmware is located at `OK3576-linux-source/output/update-ab/Image/update.img`.

![Firmware output directory](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-118-buildroot-local-and-network-upgrade-with-ab-partitions-en/1791601586830_1693ada8_6b89_498f_9343_6ca8f90a47f4.png)

Check the file creation time.

![File creation time](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-118-buildroot-local-and-network-upgrade-with-ab-partitions-en/1791601652575_d2340360_22bd_44eb_a82b_55f95ee0859b.png)

### 2. Local OTA Upgrade
If the board is currently running from slot A (system A), the target of this OTA upgrade is slot B: the set of B partitions `uboot_b / boot_b / system_b`.

![A/B slot status](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-118-buildroot-local-and-network-upgrade-with-ab-partitions-en/1791601494920_80c43b12_498e_4db7_a934_86fa33bca9c5.png)

Before starting the upgrade, place the firmware in `/userdata` or a subdirectory such as `/userdata/xxx`:

```text
root@OK3576-C-buildroot:~# updateEngine --image_url=/userdata/update.img --update --reboot
```

- `--image_url=/userdata/update.img`: specifies the firmware path as `/userdata/update.img`.
- `--update`: performs the OTA upgrade and writes to the standby partition.
- `--reboot`: reboots automatically after the write is complete.

After a successful upgrade and reboot, the system boots from partition B.

![Booting from partition B](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-118-buildroot-local-and-network-upgrade-with-ab-partitions-en/1791601458819_2a136fcd_e5c3_42ce_8b37_a636628d83af.png)

After the reboot, if the new firmware contains files that did not exist in the original system, you can check the post-upgrade file list to verify that the new firmware is as expected.

## Remote Network Upgrade

### 1. Firmware Output
The same as the local upgrade; refer to the steps above.

### 2. Network OTA Upgrade
Set up an HTTP server on the host PC:

```text
forlinx@OK3576:~/Desktop$ sudo apt-get update
forlinx@OK3576:~/Desktop$ sudo apt-get install apache2
forlinx@OK3576:~/Desktop$ sudo /etc/init.d/apache2 restart
forlinx@OK3576:~/Desktop$ sudo systemctl status apache2
apache2.service - The Apache HTTP Server
     Loaded: loaded (/lib/systemd/system/apache2.service; enabled; vendor prese>
     Active: active (running) since Mon 2026-09-21 10:32:19 CST; 1min 18s ago
       Docs: https://httpd.apache.org/docs/2.4/
    Process: 127223 ExecStart=/usr/sbin/apachectl start (code=exited, status=0/>
   Main PID: 127227 (apache2)
      Tasks: 55 (limit: 31087)
     Memory: 5.3M
        CPU: 22ms
     CGroup: /system.slice/apache2.service
             ├─127227 /usr/sbin/apache2 -k start
             ├─127228 /usr/sbin/apache2 -k start
             └─127229 /usr/sbin/apache2 -k start
...
forlinx@OK3576:~/Desktop$
forlinx@OK3576:~/Desktop$ sudo mkdir /var/www/html/file
forlinx@OK3576:~/Desktop$ ls
forlinx@OK3576:~/Desktop$ ls /var/www/html
file  index.html
forlinx@OK3576:~/Desktop$ sudo cp ~/aaa/OK3576-linux-source/output/update-ab/Image/update.img /var/www/html/file/
forlinx@OK3576:~/Desktop$ sudo chmod 755 /var/www/html/file
forlinx@OK3576:~/Desktop$ sudo chmod 644 /var/www/html/file/update.img
forlinx@OK3576:~$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host
       valid_lft forever preferred_lft forever
2: ens33: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc fq_codel state UP group default qlen 1000
    link/ether 00:0c:29:79:01:fc brd ff:ff:ff:ff:ff:ff
    altname enp2s1
    inet 10.10.22.36/22 brd 10.10.23.255 scope global dynamic noprefixroute ens33
       valid_lft 1211sec preferred_lft 1211sec
    inet6 fe80::2f72:5d03:6a11:2c2c/64 scope link noprefixroute
       valid_lft forever preferred_lft forever
forlinx@OK3576:~$
```

- `sudo apt-get update`: updates the package index.
- `sudo apt-get install apache2`: installs the Apache web server.
- `sudo /etc/init.d/apache2 restart`: restarts the Apache service.
- `sudo systemctl status apache2`: checks the Apache service status.
- `sudo mkdir /var/www/html/file`: creates a `file` folder in the web root.
- `ls /var/www/html`: lists the contents of the web root.
- `sudo cp xxx/update.img /var/www/html/file/`: copies the upgrade package to the web directory.
- `sudo chmod 755 /var/www/html/file`: sets the folder permissions.
- `sudo chmod 644 /var/www/html/file/update.img`: sets the firmware file permissions.
- `ip a`: displays network interfaces and IP information. The web address of this host is `http://10.10.22.36/file/update.img`.

You can open the address on a PC to confirm that the firmware under `file` is accessible.

![Accessing the firmware from a PC](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-118-buildroot-local-and-network-upgrade-with-ab-partitions-en/1789982558920_d8ba8dde_1e4a_41b6_b408_a3d0c21c1059.png)

On the board:

```text
fltest_wifi.sh -i wlan0 -s forlinx-wlan -p fl03123102650
```

If the board is currently running from slot A (system A), the target of this OTA upgrade is slot B: the set of B partitions `uboot_b / boot_b / system_b`.

Choose one of the following two methods.

Method 1: step by step.

```text
wget -P /userdata http://10.10.22.36/file/update.img
```

```text
updateEngine --image_url=/userdata/update.img --update --reboot
```

Method 2: single command.

```text
updateEngine --image_url=http://10.10.22.36/file/update.img \
             --savepath=/userdata/update.img --update --reboot
```

`--image_url=` specifies the firmware address; `--savepath=` specifies where to save the firmware.

```text
root@OK3576-C-buildroot:~# updateEngine --image_url=http://10.10.22.36/file/update.img \
  >              --savepath=/userdata/update.img --update --reboot
LOG_INFO: *** update_engine: V1.0.1-g<unknown> ***.
LOG_INFO: *** will upgrade firmware from normal system ***
LOG_INFO: main-285: is ota update
LOG_INFO: Current Mode is 'B' system.
LOG_INFO: start RK_ota_url url [http://10.10.22.36/file/update.img] save path [/userdata/update.img].
LOG_INFO: save image to /userdata/update.img.
LOG_INFO: url = http://10.10.22.36/file/update.img.
LOG_INFO: [MiscUpdate:90] save path: /userdata/update.img
LOG_INFO: In B system, now upgrade A system.
LOG_INFO: [RK_ota_set_partition:106] num [16]
LOG_INFO: need update parameter.
LOG_INFO: need update uboot_a.
LOG_INFO: Current device is not MTD
LOG_INFO: need update boot_a.
LOG_INFO: Current device is not MTD
LOG_INFO: need update system_a.
LOG_INFO: Current device is not MTD
LOG_INFO: start RK_ota_start.
LOG_INFO: rk m_status = 1.
LOG_INFO: down_processvalue is 0%
LOG_INFO: down_processvalue is 1%
LOG_INFO: down_processvalue is 2%
LOG_INFO: down_processvalue is 3%
LOG_INFO: down_processvalue is 4%
LOG_INFO: down_processvalue is 5%
LOG_INFO: down_processvalue is 6%
LOG_INFO: down_processvalue is 7%
...
LOG_INFO: down_processvalue is 98%
LOG_INFO: down_processvalue is 99%
LOG_INFO: down_processvalue is 100%
LOG_INFO: [RK_ota_set_partition:106] num [16]
LOG_DEBUG: uiTag = 57464b52.
LOG_DEBUG: usSize = 66.
LOG_DEBUG: dwVersion = 1000000.
LOG_DEBUG: btMajor = 1, btMinor = 0, usSmall = 00.
LOG_DEBUG: dwBootOffset = 66.
LOG_DEBUG: dwBootSize = c01f9.
LOG_DEBUG: dwFWOffset = c025f.
LOG_DEBUG: dwFWSize = 703e0004.
LOG_DEBUG: tag = 1178684242
LOG_DEBUG: size = 1883111424
LOG_DEBUG: machine_model =  RK3576
LOG_DEBUG: manufacturer =  RK3576
LOG_DEBUG: version = 16777216
LOG_DEBUG: item = 11.
LOG_INFO: ================================================
LOG_DEBUG: name = package-file
LOG_DEBUG: file = package-file
LOG_DEBUG: offset = 789087
LOG_DEBUG: flash_offset = -1
LOG_DEBUG: usespace = 1
LOG_DEBUG: size = 243
LOG_INFO: ================================================
...
# Reboot
```

After the reboot, the system switches to partition B. If the new firmware contains files that did not exist in the original system, you can check the post-upgrade file list to verify that the new firmware is as expected.
