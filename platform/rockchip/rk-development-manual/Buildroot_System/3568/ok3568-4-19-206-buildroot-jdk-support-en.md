# OK3568 4.19.206 Buildroot JDK Support

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## JDK Support

1\. SDK Download

[http://www.oracle.com/technetwork/java/javase/downloads/jdk8-downloads-2133151.html](http://www.oracle.com/technetwork/java/javase/downloads/jdk8-downloads-2133151.html)

Download:

jdk-8u351-linux-aarch64.tar.gz

jdk-8-linux-aarch64-demos.tar.gz

2\. Extract jdk-8u351-linux-aarch64.tar.gz to generate jdk1.8.0_351. For example, extract it to /home/forlinx/.

    gzip -d jdk-8u351-linux-aarch64.tar.gz
    
    tar xvf jdk-8u351-linux-aarch64.tar
    
    ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_JDK_Support/1719646083092_036d29c4_fb24_4f98_a9c5_189b2788fff6.png)

3\. Append the Following to /etc/profile (at the end of the file):

<font style="color:#0000FF;">JAVA_HOME=/home/forlinx/jdk1.8.0_351</font>

<font style="color:#0000FF;">CLASSPATH=.:$JAVA_HOME/jre/lib/rt.jar:$JAVA_HOME/lib/dt.jar:$JAVA_HOME/lib/tools.jar</font>

<font style="color:#0000FF;">PATH=$JAVA_HOME/bin:$PATH</font>

<font style="color:#0000FF;">export JAVA_HOME CLASSPATH PATH</font>

4\. Source /etc/profile

In theory, it should appear:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_JDK_Support/1719646083307_b7ecdda5_c1f7_4e51_9be6_b3542ec36a71.png)

5\. Verification

There are many test programs in jdk-8-linux-aarch64-demos.tar.gz.

Extract it to jdk1.8.0_341.

<font style="color:#0000FF;">The routine d jdk1.8.0_341/sample/forkjoin/mergesort/ requires running javac in the routine directory, otherwise an error will be reported.</font>

Test (Here, due to version mismatch between the demo and JDK, two files from jdk1.8.0_341 were copied to jdk1.8.0_351):

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_JDK_Support/1719646083512_dee2ad25_4f89_4c55_b5eb_23ad4077151b.png)

The test programs should now work correctly.

Other sample routines can be tested in the same way.
