# OK3568 Forlinx Desktop 22.04 Serial Console Freezes When tail Prints Logs

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 02/07/2026 | V1.0 | Initial release |


## Overview

This manual describes the issue where the debug serial console freezes when commands such as `tail` output more than 1,500 lines of log data, and provides an analysis of the root cause along with solutions.

## 1. Issue

When the `forlinx` user runs `sudo tail` to view more than 1,500 lines of system logs, the debug serial console freezes. The command can only be terminated forcefully with Ctrl+C or Ctrl+Z.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-forlinx-desktop-22-04-serial-console-freezes-when-tail-prints-logs-en/1782956507630_dbcfea04_126c_46a2_a6b1_9cde95db4c97.jpeg)

## 2. Root Cause

When a command involving large amounts of data read/write is executed with elevated privileges through `sudo`, its internal security mechanism creates a pipe buffer with a default size of 64 KB. At the same time, the kernel allocates a default software buffer of only 4 KB for the serial device. At a serial baud rate of 115200 bps, the small kernel serial buffer cannot be drained quickly enough, while the `sudo` pipe buffer fills rapidly when reading large log files. Once both buffers are full, the read/write operations block and a software-level deadlock occurs with commands such as `tail`.

Testing shows that on the OK3568 Desktop 22.04 platform, when a log file exceeds 160 KB (approximately 1,500 lines), running `sudo tail` or similar commands as the `forlinx` user causes the debug serial console to freeze.

## 3. Solutions

### 3.1 Run tail directly as the root user

Running `tail` directly as `root` uses line buffering by default, which avoids large amounts of data piling up in the pipe.

### 3.2 Avoid sending large output directly to the serial console with sudo + tail

Redirect the log output to a text file and view it with `cat`, or use `journalctl` instead of `tail` to inspect system logs.

```text
forlinx@OK3568-C-buildroot:~# sudo tail /var/log/kern.log > /tmp/tail.log
forlinx@OK3568-C-buildroot:~# cat /tmp/tail.log
```text
### 3.3 Manually enlarge the buffer

Ubuntu 22.04 does not support `pipesz` for directly modifying the pipe buffer size. Instead, install the intermediate buffering tool `buffer` to allocate a larger buffer for the command.

Install `buffer`:

```text
forlinx@OK3568-C-buildroot:~# sudo apt install buffer
```text
The command now prints normally. The two parameters of `buffer` specify the input and output buffer sizes:

```text
forlinx@OK3568-C-buildroot:~# sudo tail /var/log/kern.log | buffer -s 256k -S 256k
```text
