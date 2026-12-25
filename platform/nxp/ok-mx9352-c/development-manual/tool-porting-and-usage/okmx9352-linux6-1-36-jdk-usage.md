# OKMX9352 Linux 6.1.36 JDK Usage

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

This document describes how to use JDK on the OKMX93xx series development board.

## 1. JDK Support

Download from: [Oracle Java SE 8 Archive Downloads](http://www.oracle.com/technetwork/java/javase/downloads/jdk8-downloads-2133151.html)

Download `jdk-8u381-linux-aarch64.tar.gz` and `jdk-8-linux-aarch64-demos.tar.gz` from this page.

1. Copy `jdk-8u381-linux-aarch64.tar.gz` to the board, for example `/home/root/`, and extract it to generate the `jdk1.8.0_381` folder:

```plain
root@ok-mx93:~# tar -xvf jdk-8u381-linux-aarch64.tar.gz
root@ok-mx93:~# ls
```

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718870655469-73fada82-cbe2-4ac0-9d15-0f218d4b5833.png)

2. Add the following at the end of `/etc/profile`:

```plain
JAVA_HOME=/home/root/jdk1.8.0_381
CLASSPATH=.:$JAVA_HOME/jre/lib/rt.jar:$JAVA_HOME/lib/dt.jar:$JAVA_HOME/lib/tools.jar
PATH=$JAVA_HOME/bin:$PATH
export JAVA_HOME CLASSPATH PATH
```

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718870655674-e8b52785-e595-4d98-bca2-87ab75be7ce3.png)

3. Run `source /etc/profile`.
4. Run `java -version` to check the version:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718870655883-47290c27-c1b1-4edc-8334-72f654fc7ae8.png)

5. Verification.

   Copy the test program into the current directory:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718870656092-d551e9e4-5aa6-4b3f-96be-05e50a58bb50.png)

   Run the test program:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718870656298-a0a57943-d7c5-4b8e-a284-5e6a9dcb034d.png)

   The result is correct, indicating that JDK is basically usable.

6. Further testing with complex programs.

   `jdk-8-linux-aarch64-demos.tar.gz` contains many test programs. After extraction, it produces `jdk1.8.0_341`, which contains the `sample` and `demo` folders.

   Enter `jdk1.8.0_341/sample/forkjoin/mergesort/`:

```plain
root@ok-mx93:~# cd jdk1.8.0_341/sample/forkjoin/mergesort/
root@ok-mx93:~/jdk1.8.0_341/sample/forkjoin/mergesort$ javac MergeDemo.java
```

   After compilation, the following files are present:

```plain
root@ok-mx93:~/jdk1.8.0_341/sample/forkjoin/mergesort# ls
MergeDemo$1.class              MergeDemo.java
MergeDemo$Configuration.class  MergeSort$MergeSortTask.class
MergeDemo$Range.class          MergeSort.class
MergeDemo.class                MergeSort.java
```

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718870656519-1f3b0897-9f8d-489e-87f6-b840f6a6d669.png)

   Run the test:

```plain
root@ok-mx93:~/jdk1.8.0_341/sample/forkjoin/mergesort$ java MergeDemo
```

   The output is as follows:

```plain
Default configuration. Running with parameters: 20000 20000 10 2 2 10
Time in milliseconds. Y-axis: number of elements. X-axis parallelism used.
             2    4    6    8   10   12   14   16   18   20
   20000:    7    8    9    5    7    8    6    7    6    5
   40000:    9    9   11   11   11   12   11   10   13   14
   60000:   13   14   15   15   14   16   16   17   16   15
   80000:   19   20   21   21   22   23   22   21   22   23
  100000:   24   25   26   25   28   26   28   27   28   26
  120000:   28   29   31   31   31   31   36   33   32   31
  140000:   34   35   40   35   38   42   38   42   37   38
  160000:   53   58   54   57   57   56   45   46   46   47
  180000:   61   61   61   64   63   65   63   60   62   52
  200000:   68   65   65   66   68   73   73   69   75   67
   Total:  316  324  333  330  339  352  338  332  337  318
```

   The test program works.

> **Note:** After execution, the first line appears immediately; the table of numbers appears after a short wait.

Other sample programs can be tested in the same way.
