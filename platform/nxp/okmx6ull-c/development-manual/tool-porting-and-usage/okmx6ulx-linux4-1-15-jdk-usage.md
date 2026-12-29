# OKMX6ULx Linux 4.1.15 Using JDK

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

This document describes how to enable JDK support on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. Downloading the Image

Download address: [http://www.oracle.com/technetwork/java/javase/downloads/jdk8-downloads-2133151.html](http://www.oracle.com/technetwork/java/javase/downloads/jdk8-downloads-2133151.html)

Download the following two files:

> jdk-8u151-linux-arm32-vfp-hflt.tar.gz
>
> jdk-8u151-linux-arm32-vfp-hflt-demos.tar.gz
>

## 2. Extracting on the Development Board

Extract the two archives above, for example to `/home/root/jdk1.8.0_151`:

## 3. Modifying the Environment Variables

Add the following at the end of `/etc/profile`:

```text
JAVA_HOME=/home/root/jdk1.8.0_151
CLASSPATH=.:$JAVA_HOME/jre/lib/rt.jar:$JAVA_HOME/lib/dt.jar:$JAVA_HOME/lib/tools.jar
PATH=$JAVA_HOME/bin:$PATH
export JAVA_HOME CLASSPATH PATH
```

Run the following command to apply the environment variables immediately:

```text
$ source /etc/profile
```

## 4. Verifying the Installation

Enter the following command to check the Java version:

```text
$ java -version
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/tool-porting-and-usage/okmx6ulx-linux4-1-15-jdk-usage/1718864955938_eb007f51_ea00_4fdd_b50a_b0e09ad24c87.png)

## 5. Your First Java Program

First write a simple HelloWorld program by creating a new file:

```text
$ vi ArgsTest.java
```

with the following content:

```text
public class ArgsTest
{
	    public static void main(String[] args)
	    {
	        System.out.println(args.length);
		        for(int i=0;i<args.length;i++)
		        {
		            System.out.println(args[i]);
		        }
		        System.out.println("hello zhangdongguang,java ok");
	    }
}
```

Compile:

```text
$ javac ArgsTest.java
```

The following file is generated after compilation:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/tool-porting-and-usage/okmx6ulx-linux4-1-15-jdk-usage/1718864956172_b2312186_f1e6_4b5c_be75_735f4974127f.png)

Run the test program:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/tool-porting-and-usage/okmx6ulx-linux4-1-15-jdk-usage/1718864956363_cea632f4_8c7c_436c_9f2f_a08c1e8c6990.png)

The result is correct.

## 6. Official Java Demos

The `jdk-8u151-linux-arm32-vfp-hflt-demos.tar.gz` archive contains many test programs.

Extract it into the `sample` and `demo` folders.

```text
root@imx6ulevk:~# javac  sample/forkjoin/mergesort/MergeDemo.java
```

After compilation, you will have:

```text
root@imx6ulevk:~/jdk1.8.0_151/sample/forkjoin/mergesort# ls
MergeDemo$1.class              MergeDemo.java
MergeDemo$Configuration.class  MergeSort$MergeSortTask.class
MergeDemo$Range.class          MergeSort.class
MergeDemo.class                MergeSort.java
```

Run the tests again:

```text
root@imx6ulevk ~/jdk1.8.0_151/sample/forkjoin/mergesort$ java MergeDemo
```

The printed output is as follows:

```text
Default configuration. Running with parameters: 20000 20000 10 2 2 10
```

More demos are waiting for you to explore.
