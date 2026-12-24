# OK3568 4.19.206 Forlinx Desktop 20.04 Installing FTP

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## Scope

This document applies primarily to the Forlinx OK3568-C platform running Linux 4.19.206. Other platforms may use it as a reference, but differences exist and customers should adapt the steps to their own systems.

## 1. Temporary Workaround: SFTP via SSH

Install the SSH server:

```text
forlinx@ubuntu:~$ sudo apt-get install openssh-server
```text
Check the SSH version:

```text
forlinx@ubuntu:~$ ssh -V
```text
Start the SSH service:

```text
forlinx@ubuntu:~$ sudo service ssh start
```text
Connect with an SFTP client:

![SFTP connection 1](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719554316732-d1b29592-d340-4389-8b53-af10bb672365.png?x-oss-process=image%2Fformat%2Cwebp)

![SFTP connection 2](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719554316950-177e3d78-bc99-4021-b3a9-ae2f69d42503.png?x-oss-process=image%2Fformat%2Cwebp)

## 2. Final Solution: vsftpd

Ensure the PC and the Ubuntu board are on the same subnet, and disable firewalls on both the PC and Ubuntu.

Enable the FTP service on Ubuntu:

```text
sudo apt-get install vsftpd
```text
Edit the configuration file:

```text
sudo vi /etc/vsftpd.conf
```text
Enable:

```text
local_enable=YES
write_enable=YES
```text
Restart the FTP service:

```text
sudo /etc/init.d/vsftpd restart
```text
![FTP service running](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719554317196-a0d50cf8-5eb2-4600-9fc2-418230bf2b24.png?x-oss-process=image%2Fformat%2Cwebp)

## 3. Concepts

- **FTP:** File Transfer Protocol
- **SFTP:** SSH File Transfer Protocol
- **SSH:** Secure Shell

**Differences between FTP and SFTP:** Linux does not provide FTP by default, so an FTP server must be installed. FTP requires installation; SFTP does not. SFTP encrypts data in transit and is therefore more secure, at the cost of lower efficiency than FTP.

**Garbled Chinese file names:**

![Garbled Chinese characters over FTP](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719554321804-93f5c866-ce12-437c-9b65-55a7b257acf7.png?x-oss-process=image%2Fformat%2Cwebp)

Solution:

![FTP client encoding setting](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719554322066-7eeb82df-40de-423b-82e7-91c035aeb8b5.png?x-oss-process=image%2Fformat%2Cwebp)
