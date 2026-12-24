# OK3576 Ubuntu 24.04 Adding a Boot Service

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/05/2026 | V1.0 | Initial release |


## Overview

Adding a boot service on OK3576 Ubuntu 24.04.

## 1. Create a systemd Service File

Create `/etc/systemd/system/fltest-watchdogrestart.service`:

```text
vi /etc/systemd/system/fltest-watchdogrestart.service
```text
Write the following content (adjust parameters as needed):

```text
[Unit]
Description=fltest watchdog restart service
After=network.target

[Service]
Type=simple
ExecStart=/usr/bin/fltest_watchdogrestart
Restart=no
# If the program requires root privileges, it runs as root by default
# To specify a user, add User=xxx
# Optional working directory: WorkingDirectory=/path

[Install]
WantedBy=multi-user.target
```text
**Parameter descriptions:**

- `After=network.target`: ensures basic services such as networking have started (remove this or change to `basic.target` if the program does not depend on the network).
- `Restart=no`: does not restart automatically after the program exits; it runs only once at boot. Set to `on-failure` if you want a restart after a crash.
- `ExecStart` must be the absolute path to an executable. To pass arguments, use `ExecStart=/usr/bin/fltest_watchdogrestart --arg`.

## 2. Load and Enable the Service

```text
# Reload the systemd configuration
sudo systemctl daemon-reload

# Enable auto-start at boot (creates a symlink)
sudo systemctl enable fltest-watchdogrestart.service

# Optional: start the service immediately for testing
sudo systemctl start fltest-watchdogrestart.service
```text
## 3. Check the Service Status

```text
# Check whether it is enabled at boot
sudo systemctl is-enabled fltest-watchdogrestart.service

# Check the current status (running, logs, etc.)
sudo systemctl status fltest-watchdogrestart.service
```text
