# OKMX9352 Linux 6.1.36 GDB Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2023 | V1.0 | Initial Version |

## Overview

This document describes how to use GDB on the OKMX93xx series development board.

## 1. Using GDB

GDB stands for *The GNU Project Debugger*, a full-featured debugging tool under Linux. GDB supports breakpoints, single stepping, printing variables, watching variables, viewing registers, viewing the call stack, and more. In Linux software development, GDB is the primary tool for debugging C and C++ programs. OK-MX93-C supports `gdbserver` by default, and the provided development environment includes `gdb` by default.

1. Compile the application in the development environment.

   Set up the environment variables:

```plain
forlinx@ubuntu:~$ . /opt/fsl-imx-xwayland/6.1-mickledore/environment-setup-armv8a-poky-linux
```

   Compile the application to be debugged; the `-g` option is required:

```plain
forlinx@ubuntu:~$ $CC -g 485-test.c -o 485_gdbtest
```

   Copy `485_gdbtest` to `/` on the development board:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/tool-porting-and-usage/okmx9352-linux6-1-36-gdb-usage/1718870548434_b9597a6f_111a_41fc_b068_1decbd9ce1f0.png)

2. Set the board's IP address and port number:

```plain
root@ok-mx93:~# ifconfig eth0 172.16.0.177
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/tool-porting-and-usage/okmx9352-linux6-1-36-gdb-usage/1718870548637_3ca74312_de2a_4cfe_bf93_2b3da72ebbf4.png)

```plain
root@ok-mx93:/# chmod 777 485_gdbtest
root@ok-mx93:/# gdbserver 172.16.0.177:2345 485_gdbtest
Process /485_gdbtest created; pid = 740
Listening on port 2345
```

3. Set an IP address in the same subnet for the virtual machine and make sure it can ping the board's IP.
4. Start debugging:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/tool-porting-and-usage/okmx9352-linux6-1-36-gdb-usage/1718870548944_6e2c42c7_f5ef_4f04_af7f_e6babe527b17.png)

You can now debug as needed.

Commonly used commands:

- `l`: List the source code.
- `break main`: Set a breakpoint at `main`.
  `break test_debug.c:11`: Set a breakpoint at line 11 of `test_debug.c`.
- `c`: Continue running until a breakpoint is hit.
- `step`: Single-step (enters functions).
- `next`: Single-step (does not enter functions).
- `print a`: Print the value of variable `a`.
- `quit`: Exit; entering this command also exits `gdbserver` on the development board.

## 2. Offline Debugging of Multi-threaded Applications

1. Compile the application in the development environment.

   Set up the environment variables so the cross-compiler is available:

```plain
forlinx@ubuntu:~$ . /opt/fsl-imx-xwayland/6.1-mickledore/environment-setup-armv8a-poky-linux
```

   Compile the application to be debugged; the `-g` option is required:

```plain
forlinx@ubuntu:~# $CC -g test1.c -o test1
```

2. Copy the compiled program to the development board and run it in the background. Check with `ps` to see the background PID:

```plain
root@ok-mx93:~# ./test1 > test.log &
[1] 780
root@ok-mx93:~# ps
    PID TTY          TIME CMD
    237 ttyLP0   00:00:00 login
    503 ttyLP0   00:00:00 sh
    780 ttyLP0   00:00:00 test1
    783 ttyLP0   00:00:00 ps
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/tool-porting-and-usage/okmx9352-linux6-1-36-gdb-usage/1727405978270_0483091a_6883_45ee_940d_e52a7b6bdec2.png)

3. Use `pstree -p <id>` to view the relationship between the main thread and child threads:

```plain
root@ok-mx93:~# pstree -p 780
test1(780)-+-{test1}(781)
           `-{test1}(782)
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/tool-porting-and-usage/okmx9352-linux6-1-36-gdb-usage/1727406031854_a977a9e6_752a_4683_addb_e0bc9fb76d42.png)

4. Enter `gdb test1 <id>` to attach for debugging, and use `bt` to view the stack.

   (1) Main thread information:

```plain
root@ok-mx93:~# gdb test1 780
GNU gdb (GDB) 11.2
Copyright (C) 2022 Free Software Foundation, Inc.
License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.
Type "show copying" and "show warranty" for details.
This GDB was configured as "aarch64-poky-linux".
Type "show configuration" for configuration details.
For bug reporting instructions, please see:
<https://www.gnu.org/software/gdb/bugs/>.
Find the GDB manual and other documentation resources online at:
    <http://www.gnu.org/software/gdb/documentation/>.

For help, type "help".
Type "apropos word" to search for commands related to "word"...
Reading symbols from test1...
Attaching to program: /home/root/test1, process 780
[New LWP 781]
[New LWP 782]
[Thread debugging using libthread_db enabled]
Using host libthread_db library "/lib/libthread_db.so.1".
__futex_abstimed_wait_common64 (private=<optimized out>, cancel=true, abstime=0x0, op=265, expected=781, futex_word=0xffffbdf4f1f0) at futex-internal.c:57
57      futex-internal.c: No such file or directory.
(gdb) bt
#0  __futex_abstimed_wait_common64 (private=<optimized out>, cancel=true, abstime=0x0, op=265, expected=781, futex_word=0xffffbdf4f1f0) at futex-internal.c:57
#1  __futex_abstimed_wait_common (cancel=true, private=<optimized out>, abstime=0x0, clockid=<optimized out>, expected=781, futex_word=0xffffbdf4f1f0) at futex-internal.c:87
#2  __GI___futex_abstimed_wait_cancelable64 (futex_word=0xffffbdf4f1f0, expected=781, clockid=<optimized out>, abstime=0x0, private=<optimized out>) at futex-internal.c:139
#3  0x0000ffffbdfd1b78 in __pthread_clockjoin_ex (threadid=281473868689696, thread_return=thread_return@entry=0x0, clockid=clockid@entry=0, abstime=abstime@entry=0x0, block=block@entry=true)
    at pthread_join_common.c:102
#4  0x0000ffffbdfd1a54 in ___pthread_join (threadid=<optimized out>, thread_return=thread_return@entry=0x0) at pthread_join.c:24
#5  0x0000aaaab07309e8 in main () at test1.c:41
```

   (2) Child thread information:

```plain
root@ok-mx93:~# gdb test1 781
GNU gdb (GDB) 11.2
Copyright (C) 2022 Free Software Foundation, Inc.
License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.
Type "show copying" and "show warranty" for details.
This GDB was configured as "aarch64-poky-linux".
Type "show configuration" for configuration details.
For bug reporting instructions, please see:
<https://www.gnu.org/software/gdb/bugs/>.
Find the GDB manual and other documentation resources online at:
    <http://www.gnu.org/software/gdb/documentation/>.

For help, type "help".
Type "apropos word" to search for commands related to "word"...
Reading symbols from test1...
Attaching to program: /home/root/test1, process 781
Reading symbols from /lib/libpthread.so.0...
Reading symbols from /lib/.debug/libpthread.so.0...
Reading symbols from /lib/libc.so.6...
Reading symbols from /lib/.debug/libc.so.6...
Reading symbols from /lib/ld-linux-aarch64.so.1...
Reading symbols from /lib/.debug/ld-linux-aarch64.so.1...
[Thread debugging using libthread_db enabled]
Using host libthread_db library "/lib/libthread_db.so.1".
0x0000ffffbe004790 in __GI___clock_nanosleep (clock_id=<optimized out>, clock_id@entry=0, flags=flags@entry=0, req=req@entry=0xffffbdf4e810, rem=rem@entry=0xffffbdf4e810) at ../sysdeps/unix/sysv/linux/clock_nanosleep.c:48
48      ../sysdeps/unix/sysv/linux/clock_nanosleep.c: No such file or directory.
(gdb) bt
#0  0x0000ffffbe004790 in __GI___clock_nanosleep (clock_id=<optimized out>, clock_id@entry=0, flags=flags@entry=0, req=req@entry=0xffffbdf4e810, rem=rem@entry=0xffffbdf4e810)
    at ../sysdeps/unix/sysv/linux/clock_nanosleep.c:48
#1  0x0000ffffbe0096e0 in __GI___nanosleep (req=req@entry=0xffffbdf4e810, rem=rem@entry=0xffffbdf4e810) at ../sysdeps/unix/sysv/linux/nanosleep.c:25
#2  0x0000ffffbe0095b8 in __sleep (seconds=0, seconds@entry=1) at ../sysdeps/posix/sleep.c:55
#3  0x0000aaaab0730b98 in pthread_run1 (arg=<optimized out>) at test1.c:14
#4  0x0000ffffbdfd02a8 in start_thread (arg=0xfffffd77f6d7) at pthread_create.c:442
#5  0x0000ffffbe037ddc in thread_start () at ../sysdeps/unix/sysv/linux/aarch64/clone.S:79
```

```plain
root@ok-mx93:~# gdb test1 782
GNU gdb (GDB) 11.2
Copyright (C) 2022 Free Software Foundation, Inc.
License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.
Type "show copying" and "show warranty" for details.
This GDB was configured as "aarch64-poky-linux".
Type "show configuration" for configuration details.
For bug reporting instructions, please see:
<https://www.gnu.org/software/gdb/bugs/>.
Find the GDB manual and other documentation resources online at:
    <http://www.gnu.org/software/gdb/documentation/>.

For help, type "help".
Type "apropos word" to search for commands related to "word"...
Reading symbols from test1...
Attaching to program: /home/root/test1, process 782
Reading symbols from /lib/libpthread.so.0...
Reading symbols from /lib/.debug/libpthread.so.0...
Reading symbols from /lib/libc.so.6...
Reading symbols from /lib/.debug/libc.so.6...
Reading symbols from /lib/ld-linux-aarch64.so.1...
Reading symbols from /lib/.debug/ld-linux-aarch64.so.1...
[Thread debugging using libthread_db enabled]
Using host libthread_db library "/lib/libthread_db.so.1".
0x0000ffffbe004790 in __GI___clock_nanosleep (clock_id=<optimized out>, clock_id@entry=0, flags=flags@entry=0, req=req@entry=0xffffbd73e810, rem=rem@entry=0xffffbd73e810) at ../sysdeps/unix/sysv/linux/clock_nanosleep.c:48
48      ../sysdeps/unix/sysv/linux/clock_nanosleep.c: No such file or directory.
(gdb) bt
#0  0x0000ffffbe004790 in __GI___clock_nanosleep (clock_id=<optimized out>, clock_id@entry=0, flags=flags@entry=0, req=req@entry=0xffffbd73e810, rem=rem@entry=0xffffbd73e810)
    at ../sysdeps/unix/sysv/linux/clock_nanosleep.c:48
#1  0x0000ffffbe0096e0 in __GI___nanosleep (req=req@entry=0xffffbd73e810, rem=rem@entry=0xffffbd73e810) at ../sysdeps/unix/sysv/linux/nanosleep.c:25
#2  0x0000ffffbe0095b8 in __sleep (seconds=0, seconds@entry=1) at ../sysdeps/posix/sleep.c:55
#3  0x0000aaaab0730bd8 in pthread_run2 (arg=<optimized out>) at test1.c:25
#4  0x0000ffffbdfd02a8 in start_thread (arg=0xfffffd77f6d7) at pthread_create.c:442
#5  0x0000ffffbe037ddc in thread_start () at ../sysdeps/unix/sysv/linux/aarch64/clone.S:79
```

After debugging, enter `quit` to exit.

[test1.c](https://forlinx-book.yuque.com/attachments/yuque/0/2024/c/22794272/1727404941558-de9488ae-4758-453c-aed7-badeeaa1c840.c)
