# OK3568 4.19.206 Buildroot Porting Java to the Development Board

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/02/2025 | V1.0 | Initial release |

## 1. Overview
This document describes how to port Java to the development board.

### Prerequisites
1. The `tar` command must support the `z` option. If it does not, refer to *OK3568 4.19.206 Buildroot Modifying the BusyBox Configuration* in the Rockchip knowledge base.
2. Download the Java source package and the demo package from [Oracle](http://www.oracle.com/technetwork/java/javase/downloads/jdk8-downloads-2133151.html).

This example uses:

```text
jdk-8-linux-aarch64-demos.tar.gz
jdk-8u421-linux-aarch64.tar.gz
```

## 2. Copying and Extracting the Packages
Copy the two packages to `/home/forlinx/work/java` on the board and extract them:

```text
[root@ok3568:/home/forlinx/work/java]# ls
jdk-8-linux-aarch64-demos.tar.gz
jdk-8u421-linux-aarch64.tar.gz

[root@ok3568:/home/forlinx/work/java]# tar zxvf jdk-8u421-linux-aarch64.tar.gz
jdk1.8.0_421/COPYRIGHT
jdk1.8.0_421/LICENSE
jdk1.8.0_421/README.html
jdk1.8.0_421/THIRDPARTYLICENSEREADME.txt
jdk1.8.0_421/bin/
......
......                    # output omitted
jdk1.8.0_421/man/man1/servertool.1
jdk1.8.0_421/man/man1/wsimport.1
jdk1.8.0_421/man/man1/jjs.1
jdk1.8.0_421/man/man1/rmiregistry.1
jdk1.8.0_421/release
jdk1.8.0_421/src.zip
```

## 3. Configuring the Environment

```text
[root@ok3568:/home/forlinx/work/java]# cd jdk1.8.0_421/
[root@ok3568:/home/forlinx/work/java/jdk1.8.0_421]# pwd
/home/forlinx/work/java/jdk1.8.0_421          # Java installation path
[root@ok3568:/home/forlinx/work/java]# vi /etc/profile   # edit the configuration file
```

Add the following Java environment variables at the end of `/etc/profile`:

```text
export PATH=/bin:/sbin:/usr/bin:/usr/sbin

if [ "$PS1" ]; then
        if [ "`id -u`" -eq 0 ]; then
                export PS1='[\u@\h:\w]# '
        else
                export PS1='[\u@\h:\w]$ '
        fi
fi

export PAGER='/bin/more '
export EDITOR='/bin/vi'

# Source configuration files from /etc/profile.d
for i in /etc/profile.d/*.sh ; do
        if [ -r "$i" ]; then
                . $i
        fi
        unset i
done
# Add Java environment variables at the end
JAVA_HOME=/home/forlinx/work/java/jdk1.8.0_421      # use your own version
CLASSPATH=.:$JAVA_HOME/jre/lib/rt.jar:$JAVA_HOME/lib/dt.jar:$JAVA_HOME/lib/tools.jar
PATH=$JAVA_HOME/bin:$PATH
export JAVA_HOME CLASSPATH PATH
```

Apply the settings and check the Java version:

```text
[root@ok3568:/home/forlinx/work/java]# source /etc/profile         # apply the settings
[root@ok3568:/home/forlinx/work/java]# java -version                # check the Java version
java version "1.8.0_421"
Java(TM) SE Runtime Environment (build 1.8.0_421-b09)
Java HotSpot(TM) 64-Bit Server VM (build 25.421-b09, mixed mode)
```

The Java version is displayed correctly, which means Java has been ported successfully.

## 4. Testing with the Demo Package
Extract the demo package:

```text
[root@ok3568:/home/forlinx/work/java]# tar zxvf jdk-8-linux-aarch64-demos.tar.gz

jdk1.8.0_341/demo/
jdk1.8.0_341/demo/DEMOS_LICENSE
jdk1.8.0_341/demo/jfc/
jdk1.8.0_341/demo/jfc/Java2D/
.......
.......                     # output omitted
jdk1.8.0_341/sample/webservices/EbayClient/eBaySvc.wsdl
jdk1.8.0_341/sample/webservices/EbayClient/index.html
jdk1.8.0_341/sample/webservices/EbayClient/build.xml
jdk1.8.0_341/sample/webservices/EbayClient/jax-ws-catalog.xml
# extraction complete
```

Because the demo version does not match the JDK version, copy the sample directory into the JDK directory:

```text
[root@ok3568:/home/forlinx/work/java]# cp -r jdk1.8.0_341/sample jdk1.8.0_421/
```

Run the test program:

```text
[root@ok3568:/home/forlinx/work/java]# cd jdk1.8.0_421/
[root@ok3568:/home/forlinx/work/java/jdk1.8.0_421]# cd sample/forkjoin/mergesort/
[root@ok3568:/home/forlinx/work/java/jdk1.8.0_421/sample/forkjoin/mergesort]# ls
MergeDemo.java  MergeSort.java
[root@ok3568:/home/forlinx/work/java/jdk1.8.0_421/sample/forkjoin/mergesort]# javac MergeDemo.java
# Run javac in the demo directory; otherwise, an error will occur.
[root@ok3568:/home/forlinx/work/java/jdk1.8.0_421/sample/forkjoin/mergesort]# ls
'MergeDemo$1.class'               MergeDemo.java
'MergeDemo$Configuration.class'  'MergeSort$MergeSortTask.class'
'MergeDemo$Range.class'           MergeSort.class
 MergeDemo.class                  MergeSort.java
[root@ok3568:/home/forlinx/work/java/jdk1.8.0_421/sample/forkjoin/mergesort]# java MergeDemo
Default configuration. Running with parameters: 20000 20000 10 2 2 10

Time in milliseconds. Y-axis: number of elements. X-axis parallelism used.
             2    4    6    8   10   12   14   16   18   20
   20000:    4    4    3    4    3    3    7    4    5    3
   40000:    7    6    6    6    5    6    6    6    6    6
   60000:   10    9    9    8    8    7   10   10    9    8
   80000:   13   11   11   11   12   10   11   11   13   11
  100000:   17   12   14   14   13   13   13   13   13   13
  120000:   20   15   15   15   16   15   15   17   16   16
  140000:   25   20   18   18   19   20   18   19   18   20
  160000:   28   22   21   22   21   22   23   23   45   22
  180000:   32   25   24   26   28   26   25   25   24   26
  200000:   36   25   25   28   26   27   27   27   27   26
   Total:  192  149  146  152  151  149  155  155  176  151
```
