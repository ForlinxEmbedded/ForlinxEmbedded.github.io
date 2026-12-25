# OK1126B 6.1.141 Buildroot Porting Java to the Development Board

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/09/2026 | V1.0 | Initial release |

## Overview

This article describes how to enable Java support on OK1126B. It applies to the OK1126B Linux 6.1.141 R1 materials. Other platforms may use this as a reference, but differences exist between platforms and customers should adapt the steps to their own use.

## 1. Downloading the Image

- Download link: [https://www.oracle.com/java/technologies/downloads/#java25](https://www.oracle.com/java/technologies/downloads/#java25)

Because the OK1126B uses an arm64 architecture, download the `jdk-25_linux-aarch64_bin.tar.gz` package.

## 2. Installing Java

Perform the following operations on the development board.

1. Extract the installation package:

```shell
root@OK1126B-buildroot:~# tar -xvf jdk-25_linux-aarch64_bin.tar.gz -C /root
```

2. Add environment variables:

Edit `/etc/profile` and append the following environment variables at the end:

```shell
JAVA_HOME=/root/jdk-25.0.4.1
CLASSPATH=.:$JAVA_HOME/jre/lib/rt.jar:$JAVA_HOME/lib/dt.jar:$JAVA_HOME/lib/tools.jar
PATH=$JAVA_HOME/bin:$PATH
export JAVA_HOME CLASSPATH PATH
```

`JAVA_HOME` is the path of the extracted Java installation package; adjust it to your actual path.

After editing, run the following command to apply the environment variables, or reboot the board:

```shell
root@OK1126B-buildroot:~# source /etc/profile
```

3. Verify the installation:

```shell
root@OK1126B-buildroot:~# java --version
java 25.0.4.1 2026-08-18 LTS
Java(TM) SE Runtime Environment (build 25.0.4.1+1-LTS-5)
Java HotSpot(TM) 64-Bit Server VM (build 25.0.4.1+1-LTS-5, mixed mode, sharing)
```

## 3. Testing

First write a simple HelloWorld program by creating a new file:

```shell
root@OK1126B-buildroot:~# vi ArgsTest.java
```

File contents:

```java
public class ArgsTest
{
            public static void main(String[] args)
            {
                System.out.println(args.length);
                        for(int i=0;i<args.length;i++)
                        {
                            System.out.println(args[i]);
                        }
                        System.out.println("hello world,java ok");
            }
}
```

Compile it:

```shell
root@OK1126B-buildroot:~# javac ArgsTest.java
```

The following file is generated after compilation:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-porting-java-to-the-development-board-en/e15_01_img001.png)

Run the test program:

```shell
root@OK1126B-buildroot:~# java ArgsTest
0
hello world,java ok
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-porting-java-to-the-development-board-en/e15_01_img002.png)
