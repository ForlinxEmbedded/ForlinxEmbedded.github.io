# OK1126B 6.1.141 Buildroot Scheduling Tasks with crond

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 17/12/2026 | V1.0 | Initial release |

## Overview

This article describes a complete solution for scheduled tasks on OK1126B Buildroot. The factory firmware already includes the BusyBox `crond`/`crontab` tools, so no source porting or BusyBox rebuild is required.

## 1. Default crond

The tools are built in. Log in to the board over the serial port to confirm:

```plain
root@OK1126B-buildroot:~# which crond crontab
/usr/sbin/crond
/usr/bin/crontab
root@OK1126B-buildroot:~# crond --help
BusyBox v1.36.1 (2024-04-30 17:10:09 CST) multi-call binary.

Usage: crond [-fbS] [-l N] [-d N] [-L LOGFILE] [-c DIR]
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-scheduling-tasks-with-crond-en/e15_07_img009.png)

A `crond` instance is already running on the board, started through the following chain:

```plain
systemd -> sysv-compat.service (runs /etc/init.d/rcS_compat, which executes /etc/init.d/S* scripts)
        -> /etc/init.d/S99mmcinfo start
          -> crond -l 8 -L /var/log/cron.log -c /etc/mycron/
```

The factory `crond` reads only the `/etc/mycron/` directory and writes logs to `/var/log/cron.log`. A factory task file `/etc/mycron/root` is preset in this directory:

```plain
root@OK1126B-buildroot:~# cat /etc/mycron/root
0 0 * * * mmcinfo  /dev/mmcblk0 -y 10 -debug >> /dev/ttyFIQ0 2>&1
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-scheduling-tasks-with-crond-en/e15_07_img010.png)

It runs `mmcinfo` at 00:00 every day to record the eMMC status.

## 2. Using the Factory crond

### 2.1 Adding a Task

Append the task in crontab format to `/etc/mycron/root`:

```bash
root@OK1126B-buildroot:~# echo '* * * * * date >> /tmp/mycron_test.log' >> /etc/mycron/root
```

### 2.2 Applying the New Task

BusyBox `crond` does not automatically detect changes to the task file. After editing the file, choose one of the following:

```bash
root@OK1126B-buildroot:~# touch /etc/mycron/cron.update      # Method A: notify crond to reload
root@OK1126B-buildroot:~# /etc/init.d/S99mmcinfo restart     # Method B: restart the factory crond
```

In testing, appending to the file without notifying `crond` does not run the task after one minute; after `touch /etc/mycron/cron.update`, the task runs on the next whole minute.

### 2.3 Test Results

After appending a per-minute task and running `touch /etc/mycron/cron.update`:

```plain
root@OK1126B-buildroot:~# cat /tmp/mycron_test.log
Wed Jan 24 22:50:00 UTC 2024
root@OK1126B-buildroot:~# tail /var/log/cron.log
crond: USER root pid 1831 cmd date >> /tmp/mycron_test.log
```

The task runs exactly on the whole minute, and `crond` records the execution in its log.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-scheduling-tasks-with-crond-en/e15_07_img011.png)

## 3. Alternative Method (Standard crontab)

The standard Linux approach uses `crontab -e`/`crontab -l` to manage tasks stored in `/var/spool/cron/crontabs/`. This directory does not exist in the factory firmware, so two steps are needed: create the directory and start a `crond` service that reads the standard directory.

### 3.1 Modifying the Overlay

#### 3.1.1 Adding crond.service and the Auto-Start Symlink

Add three entries under `buildroot/board/rockchip/rv1126b/fs-overlay/` in the source directory:

```plain
fs-overlay/
├── etc/systemd/system/crond.service                                  <- unit file, see below
├── etc/systemd/system/multi-user.target.wants/crond.service          <- symlink -> ../crond.service
└── var/spool/cron/crontabs/                                          <- empty directory so it exists in factory images
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-scheduling-tasks-with-crond-en/e15_07_img012.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-scheduling-tasks-with-crond-en/e15_07_img013.png)

Unit file `/etc/systemd/system/crond.service`:

```ini
[Unit]
Description=BusyBox crond daemon
Documentation=man:crond(1)
After=time-sync.target

[Service]
Type=simple
ExecStartPre=/bin/mkdir -p /var/spool/cron/crontabs
ExecStartPre=/bin/chmod 700 /var/spool/cron/crontabs
ExecStart=/usr/sbin/crond -f -l 8 -L /var/log/crond.log -c /var/spool/cron/crontabs
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

Create the symlink:

```bash
forlinx@ubuntu:~/OK1126B-linux-source/buildroot/board/rockchip/rv1126b/fs-overlay$ ln -sf ../crond.service etc/systemd/system/multi-user.target.wants/crond.service
```

#### 3.1.2 Pinning the BusyBox Configuration

In BusyBox 1.37, the default task directory for both `crond` and `crontab` is `CONFIG_FEATURE_CROND_DIR "/crontabs"`, while Buildroot defaults to `/etc/cron`. This causes the `crontab` storage path on new firmware to drift to `/etc/cron/crontabs`, inconsistent with the factory firmware behavior (`/var/spool/cron/crontabs`). Add one line to the BusyBox fragment to align it:

```bash
forlinx@ubuntu:~/OK1126B-linux-source$ echo 'CONFIG_FEATURE_CROND_DIR="/var/spool/cron"' >> buildroot/board/rockchip/common/base/busybox.fragment
```

### 3.2 Building the Full Image

```bash
forlinx@ubuntu:~/OK1126B-linux-source$ ./build.sh updateimg
```

### 3.3 Verifying on the Board

Step 1: Create the standard directory:

```bash
root@OK1126B-buildroot:~# mkdir -p /var/spool/cron/crontabs
root@OK1126B-buildroot:~# chmod 700 /var/spool/cron/crontabs
```

Step 2: Add a task:

```bash
root@OK1126B-buildroot:~# echo '* * * * * date >> /tmp/cron_test.log' | crontab -
root@OK1126B-buildroot:~# crontab -l
* * * * * date >> /tmp/cron_test.log
root@OK1126B-buildroot:~# ls -la /var/spool/cron/crontabs/
-rw------- 1 root root   37 ... root
```

Step 3: Add the systemd service `/etc/systemd/system/crond.service`:

```ini
[Unit]
Description=BusyBox crond daemon
Documentation=man:crond(1)
After=time-sync.target

[Service]
Type=simple
ExecStartPre=/bin/mkdir -p /var/spool/cron/crontabs
ExecStartPre=/bin/chmod 700 /var/spool/cron/crontabs
ExecStart=/usr/sbin/crond -f -l 8 -L /var/log/crond.log -c /var/spool/cron/crontabs
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

Step 4: Start the service and enable it at boot:

```bash
root@OK1126B-buildroot:~# systemctl daemon-reload
root@OK1126B-buildroot:~# systemctl enable --now crond
root@OK1126B-buildroot:~# systemctl is-active crond; systemctl is-enabled crond
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-scheduling-tasks-with-crond-en/e15_07_img014.png)

### 3.4 Verification After Reboot

After rebooting the board, verify that the service starts automatically, the task file persists (rootfs is a writable ext4 partition, so `/var/spool` is preserved), and the task continues to run:

```plain
root@OK1126B-buildroot:~# systemctl is-active crond
active
root@OK1126B-buildroot:~# crontab -l
* * * * * date >> /tmp/cron_test.log
root@OK1126B-buildroot:~# cat /tmp/cron_test.log
```

Exactly one entry is added per minute, with no duplicate executions.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-scheduling-tasks-with-crond-en/e15_07_img015.png)

### 3.5 crontab Format

Each `crontab` line has five time fields followed by the command:

```plain
Minute Hour Day Month Weekday   Command
*      *    *   *    *          Run every minute
*/5    *    *   *    *          Every 5 minutes
0      2    *   *    *          Every day at 02:00
30     8    1   *    0          08:30 on the 1st of each month (Sunday)
```
