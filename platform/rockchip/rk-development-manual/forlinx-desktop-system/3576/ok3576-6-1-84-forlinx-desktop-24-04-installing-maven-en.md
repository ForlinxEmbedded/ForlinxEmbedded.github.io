# OK3576 6.1.84 Forlinx Desktop 24.04 Installing Maven

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/07/2025 | V1.0 | Initial release |


## Overview

Install the Maven build tool.

> **Note:** Verified on OK3576-C Forlinx Desktop 24.04 User Documentation R1.

## 1. Background

Maven is a project management tool used to build Java projects and manage dependencies. On Ubuntu 24.04, `sudo apt install maven` fails with the error shown below, so install it manually.

![apt install maven error](https://cdn.nlark.com/yuque/0/2025/png/43555823/1753843217848-020b6ee9-5116-441b-a65c-c9c924f01932.png)

## 2. Procedure

Extract the Maven archive under `/opt` and move it to `/usr/local`:

```text
root@localhost:/opt# tar xvf apache-maven-3.9.10-bin.tar.gz
root@localhost:/opt# mv apache-maven-3.9.10 /usr/local/
```text
Install Java:

```text
root@localhost:/usr# apt update
root@localhost:/usr# apt install openjdk-11-jdk
```text
Edit `/etc/profile` and add the following lines at the end:

```text
export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-arm64
export PATH=$JAVA_HOME/bin:$PATH
export MAVEN_HOME=/usr/local/apache-maven-3.9.10
export PATH=$MAVEN_HOME/bin:$PATH
```text
Save and exit, then apply the environment:

```text
source /etc/profile
```text
Edit the Maven configuration file `/usr/local/apache-maven-3.9.10/conf/settings.xml` to use the Aliyun mirror:

```text
<mirror>
    <id>alimaven</id>
    <mirrorOf>central</mirrorOf>
    <name>aliyun maven</name>
    <url>http://maven.aliyun.com/nexus/content/groups/public/</url>
</mirror>
```text
Verification:

![Maven version output](https://cdn.nlark.com/yuque/0/2025/png/43555823/1753841242284-3ab840da-ea6d-4c7b-882d-a5a509a3bd03.png)

## 3. Attachment

[apache-maven-3.9.10-bin.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2025/gz/43555823/1753844862215-b461e195-cd38-46f8-bb03-b75015493a82.gz)
