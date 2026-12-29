# OKMX6ULx Linux 4.1.15 Using GDB

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial Version |

## Overview

This document describes how to use GDB on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. What Is GDB

## 2. Debugging an Application Over the Network

Set the environment variables to make the cross-compiler available

```text
root@ubuntu:~# . /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
```

Compile the application to be debugged; the `-g` option must be included

```text
root@ubuntu:~# $CC -g 485-test.c -o 485-test -lpthread
```

Copy `485-test` to the `/` directory of the development board

2. Set the IP address and port number on the development board

```text
root@imx6ulevk:~# ifconfig eth0 172.16.0.77
root@imx6ulevk:~# gdbserver 172.16.0.77:2345 485-test
Process 485-test created; pid = 862
Listening on port 2345
```

3. Set an IP address in the same subnet for the virtual machine and ensure that it can ping the board IP
4. Debugging

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-gdb-usage/1721963848822_c63ea660_a972_4789_9f1d_b46163f51793.png)

You can now debug as needed.

5. Common commands are listed below

(1) `l`: list all source code

(2) `break main`: set a breakpoint at `main`

        `break test_debug.c:11`: set a breakpoint at line 11 of `test_debug.c`

(3) `c`: continue running until a breakpoint

(4) `step`: single-step execution

(5) `next`: single-step execution; `step` enters functions while `next` does not

(6) `print a`: print the value of variable `a`

(7) `quit`: exit; entering this command also exits `gdbserver` on the board

[485-test.c](https://forlinx-book.yuque.com/attachments/yuque/0/2024/c/22794272/1723441244920-3b003f0a-c5b7-4f42-8f42-f5d9abcb9732.c)

## 3. Offline Debugging of a Multi-Threaded Application

Set the environment variables to make the cross-compiler available

```text
root@ubuntu:~# . /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
```

Compile the application to be debugged; the `-g` option must be included

```text
root@ubuntu:~# $CC -g test1.c -o test1 -lpthread
```

2. Copy the compiled program to the board, run it in the background, and check with `ps` to see the background ID of the running program

```text
root@fl-imx6ull:~# ./test1 > test.log &
[1] 1149
root@fl-imx6ull:~# ps
  PID TTY          TIME CMD
  667 ttymxc0  00:00:02 sh
 1149 ttymxc0  00:00:00 test1
 1152 ttymxc0  00:00:00 ps
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-gdb-usage/1723427897632_05297eca_2fcf_428d_8a93_2ad1515c83e7.png)

3. Use `pstree -p <id>` to view the relationship between the main thread and child threads

```text
root@fl-imx6ull:~# pstree -p 1149
test1(1149)-+-{test1}(1150)
            `-{test1}(1151)
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-gdb-usage/1723427957901_abd6f5cf_d050_42b4_a650_4bb5f6786788.png)

4. Run `gdb test1 <id>` to enter debugging and use `bt` to view the stack

(1) View main thread information

```text
root@fl-imx6ull:~# gdb test1 1149
GNU gdb (GDB) 7.10.1
Copyright (C) 2015 Free Software Foundation, Inc.
License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.  Type "show copying"
and "show warranty" for details.
This GDB was configured as "arm-poky-linux-gnueabi".
Type "show configuration" for configuration details.
For bug reporting instructions, please see:
<http://www.gnu.org/software/gdb/bugs/>.
Find the GDB manual and other documentation resources online at:
<http://www.gnu.org/software/gdb/documentation/>.
For help, type "help".
Type "apropos word" to search for commands related to "word"...
Reading symbols from test1...done.
Attaching to program: /home/root/test1, process 1149
Reading symbols from /lib/libpthread.so.0...(no debugging symbols found)...done.

warning: File "/lib/libthread_db-1.0.so" auto-loading has been declined by your `auto-load safe-path' set to "$debugdir:$datadir/auto-load".
To enable execution of this file add
        add-auto-load-safe-path /lib/libthread_db-1.0.so
line to your configuration file "/home/root/.gdbinit".
To completely disable this security protection add
        set auto-load safe-path /
line to your configuration file "/home/root/.gdbinit".
For more information about this security protection see the
"Auto-loading safe path" section in the GDB manual.  E.g., run from the shell:
        info "(gdb)Auto-loading safe path"

warning: Unable to find libthread_db matching inferior's thread library, thread debugging will not be available.
Reading symbols from /lib/libc.so.6...(no debugging symbols found)...done.
Reading symbols from /lib/ld-linux-armhf.so.3...(no debugging symbols found)...done.

warning: File "/lib/libthread_db-1.0.so" auto-loading has been declined by your `auto-load safe-path' set to "$debugdir:$datadir/auto-load".

warning: Unable to find libthread_db matching inferior's thread library, thread debugging will not be available.
0x76ef33c4 in pthread_join () from /lib/libpthread.so.0
(gdb) bt
#0  0x76ef33c4 in pthread_join () from /lib/libpthread.so.0
#1  0x00000000 in ?? ()
Backtrace stopped: previous frame identical to this frame (corrupt stack?)
```

(2) View child thread information

```text
root@fl-imx6ull:~# gdb test1 1150
GNU gdb (GDB) 7.10.1
Copyright (C) 2015 Free Software Foundation, Inc.
License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.  Type "show copying"
and "show warranty" for details.
This GDB was configured as "arm-poky-linux-gnueabi".
Type "show configuration" for configuration details.
For bug reporting instructions, please see:
<http://www.gnu.org/software/gdb/bugs/>.
Find the GDB manual and other documentation resources online at:
<http://www.gnu.org/software/gdb/documentation/>.
For help, type "help".
Type "apropos word" to search for commands related to "word"...
Reading symbols from test1...done.
Attaching to program: /home/root/test1, process 1150

warning: process 1150 is a cloned process
Reading symbols from /lib/libpthread.so.0...(no debugging symbols found)...done.

warning: File "/lib/libthread_db-1.0.so" auto-loading has been declined by your `auto-load safe-path' set to "$debugdir:$datadir/auto-load".
To enable execution of this file add
        add-auto-load-safe-path /lib/libthread_db-1.0.so
line to your configuration file "/home/root/.gdbinit".
To completely disable this security protection add
        set auto-load safe-path /
line to your configuration file "/home/root/.gdbinit".
For more information about this security protection see the
"Auto-loading safe path" section in the GDB manual.  E.g., run from the shell:
        info "(gdb)Auto-loading safe path"

warning: Unable to find libthread_db matching inferior's thread library, thread debugging will not be available.
Reading symbols from /lib/libc.so.6...(no debugging symbols found)...done.
Reading symbols from /lib/ld-linux-armhf.so.3...(no debugging symbols found)...done.

warning: File "/lib/libthread_db-1.0.so" auto-loading has been declined by your `auto-load safe-path' set to "$debugdir:$datadir/auto-load".

warning: Unable to find libthread_db matching inferior's thread library, thread debugging will not be available.
0x76e4bf74 in nanosleep () from /lib/libc.so.6
(gdb) bt
#0  0x76e4bf74 in nanosleep () from /lib/libc.so.6
#1  0x76db2930 in ?? ()
Backtrace stopped: previous frame identical to this frame (corrupt stack?)
```

```text
root@fl-imx6ull:~# gdb test1 1151
GNU gdb (GDB) 7.10.1
Copyright (C) 2015 Free Software Foundation, Inc.
License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.  Type "show copying"
and "show warranty" for details.
This GDB was configured as "arm-poky-linux-gnueabi".
Type "show configuration" for configuration details.
For bug reporting instructions, please see:
<http://www.gnu.org/software/gdb/bugs/>.
Find the GDB manual and other documentation resources online at:
<http://www.gnu.org/software/gdb/documentation/>.
For help, type "help".
Type "apropos word" to search for commands related to "word"...
Reading symbols from test1...done.
Attaching to program: /home/root/test1, process 1151

warning: process 1151 is a cloned process
Reading symbols from /lib/libpthread.so.0...(no debugging symbols found)...done.

warning: File "/lib/libthread_db-1.0.so" auto-loading has been declined by your `auto-load safe-path' set to "$debugdir:$datadir/auto-load".
To enable execution of this file add
        add-auto-load-safe-path /lib/libthread_db-1.0.so
line to your configuration file "/home/root/.gdbinit".
To completely disable this security protection add
        set auto-load safe-path /
line to your configuration file "/home/root/.gdbinit".
For more information about this security protection see the
"Auto-loading safe path" section in the GDB manual.  E.g., run from the shell:
        info "(gdb)Auto-loading safe path"

warning: Unable to find libthread_db matching inferior's thread library, thread debugging will not be available.
Reading symbols from /lib/libc.so.6...(no debugging symbols found)...done.
Reading symbols from /lib/ld-linux-armhf.so.3...(no debugging symbols found)...done.

warning: File "/lib/libthread_db-1.0.so" auto-loading has been declined by your `auto-load safe-path' set to "$debugdir:$datadir/auto-load".

warning: Unable to find libthread_db matching inferior's thread library, thread debugging will not be available.
0x76e4bf74 in nanosleep () from /lib/libc.so.6
(gdb) bt
#0  0x76e4bf74 in nanosleep () from /lib/libc.so.6
#1  0x765b2930 in ?? ()
Backtrace stopped: previous frame identical to this frame (corrupt stack?)
```

After debugging, enter `quit` to exit.

[test1.c](https://forlinx-book.yuque.com/attachments/yuque/0/2024/c/22794272/1723441282955-56d3af59-1fef-4c28-8fa3-36f609bf3be1.c)
