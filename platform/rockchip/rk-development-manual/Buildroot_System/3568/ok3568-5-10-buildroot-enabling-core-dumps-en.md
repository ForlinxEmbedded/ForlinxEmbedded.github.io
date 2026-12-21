# OK3568 5.10 Buildroot Enabling Core Dumps

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Overview
A core dump records a process's memory, register state, stack information, and other context when the program terminates abnormally, and writes them to a file.

## 2. Enabling Core Dump
Core dump is disabled by default on the OK3568 platform running Linux 5.10.

![Default core dump setting](https://cdn.nlark.com/yuque/0/2025/png/58711201/1761360566883-e5e2b469-9eeb-4426-a8c6-1127da78be2a.png)

To enable core dump on the board, proceed as follows.

1. Create a directory for dump files:

```text
mkdir -p /userdata/core
```

![Core dump directory created](https://cdn.nlark.com/yuque/0/2025/png/58711201/1761360621162-2072529a-c4ea-413d-92b6-5607451d0495.png)

2. Set the directory permissions:

```text
chmod 777 /userdata/core
```

![Core dump directory permissions](https://cdn.nlark.com/yuque/0/2025/png/58711201/1761360665703-b1a65228-48ac-4c2a-96c9-1be8231cf8ec.png)

3. Set the path for core files:

```text
echo "/userdata/core/core.%e.%p" > /proc/sys/kernel/core_pattern
```

4. Allow core dump generation:

```text
ulimit -c unlimited
```

5. Verify that core dump is enabled:

```text
ulimit -c
```

An output of `0` means core dump is disabled. An output of `unlimited` means it is enabled.

![Core dump verification](https://cdn.nlark.com/yuque/0/2025/png/58711201/1761360750413-05074483-6ce7-4cb7-8194-5d52c86991c7.png)

Then run the application. If the program crashes (for example, with a segmentation fault), the system generates the following file in `/userdata/core/`:

```text
core.<program-name>.<PID>
```

6. Debug the generated dump file with GDB:

```text
gdb <program-path> /userdata/core/core.<program-name>.<PID>
```

For example:

```text
gdb /userdata/myapp /userdata/core/core.myapp.1234
```

After entering GDB, run:

```text
bt
```

The crash backtrace is displayed.
