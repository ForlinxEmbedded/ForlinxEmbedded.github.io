# OKA40i Ubuntu Core File Generation Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Forlinx Desktop 16.04. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/09/2024 | V1.0 | Initial Version |

## Overview

This document describes how to generate core files on the OKA40i-C Forlinx Desktop system; users can refer to it for operation.

## Basic Commands

A series of configurations are needed to generate Core files. The basic commands for core file configuration are as follows:

```text
ulimit -c           # check whether core files are enabled
ulimit -a           # also check whether core files are enabled
ulimit -c 0         # disable core file generation
ulimit -c unlimited # set the core file size limit to unlimited
ulimit -c 1024      # limit the generated core file size to at most 1024 KB
```

The command to set the formatted save location or filename of the core file is `echo "/var/core-%e-%p-%t" > /proc/sys/kernel/core_pattern`, where the parameters mean:

```text
%p - insert pid into filename add the PID
%u - insert current uid into filename add the current UID
%g - insert current gid into filename add the current GID
%s - insert signal that caused the coredump into the filename add the signal that caused the core dump
%t - insert UNIX time that the coredump occurred into filename add the UNIX time when the core file was generated
%h - insert hostname where the coredump happened into filename add the hostname
%e - insert coredumping executable name into filename add the executable name
```

## Generating Core Files from Foreground Applications

Foreground and background applications differ in how they generate Core files. First, how to generate Core files from foreground applications.

1. Remove the core file size limit with `ulimit -c unlimited`;

2. Set the formatted Core file save location: `echo "/var/core-%e-%p-%t" > /proc/sys/kernel/core_pattern`;

3. Run the test application; when it triggers an error (such as Segmentation fault), a Core file is generated automatically.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-core-file-generation/1727248800995_08caa0a3_16c2_43b8_9e95_d74b98708593.png)

## Generating Core Files from Background Applications

Background programs generate core files differently from foreground programs. The `ulimit` command has a scope: it restricts the current shell process and its derived child processes, so changing core size with `ulimit` only affects child processes started in the current shell and cannot affect processes started in other shells.

Therefore, after configuring core dump generation, a process executed directly in the current shell can generate a core file when it crashes, but a background program started automatically at boot cannot. In practice, applications usually start automatically at boot, and crashes occur unpredictably, so this method cannot reliably capture coredump files. In this case, enable core dump inside the process code.

```text
#include <stdio.h>
#include <stdlib.h>
#include <sys/time.h>
#include <sys/resource.h>

#define SHELL_CMD_CONF_CORE_FILE    "echo /var/core-%e-%p-%t > /proc/sys/kernel/core_pattern"
#define SHELL_CMD_DEL_CORE_FILE     "rm -f /var/core*"

static int enable_core_dump(void)
{
int ret = -1;
int resource = RLIMIT_CORE;
struct rlimit rlim;

rlim.rlim_cur = 1 ? RLIM_INFINITY : 0;
rlim.rlim_max = 1 ? RLIM_INFINITY : 0;

system(SHELL_CMD_DEL_CORE_FILE);

if (0 != setrlimit(resource, &rlim))
{
printf("setrlimit error!n");
return -1;
}
else
{
system(SHELL_CMD_CONF_CORE_FILE);
printf("SHELL_CMD_CONF_CORE_FILEn");
return 0;
}

return ret;
}

int main(int argc, char **argv)
{
enable_core_dump();

printf("==================segmentation fault test==================n");

int *p = NULL;
*p = 1234;

return 0;
}
```

Add your own auto-start program to `/autorun.sh`:

```text
#!/bin/sh
./test
```

Reboot the device; a Core file is generated automatically when the program crashes.

## Core File Debugging Method

You can debug the core file generated by the program in the Ubuntu virtual machine using `arm-linux-gnueabihf-gdb`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-core-file-generation/1727248977244_b0617e38_424f_4c20_bda3_b1b3ec6dc125.png)
