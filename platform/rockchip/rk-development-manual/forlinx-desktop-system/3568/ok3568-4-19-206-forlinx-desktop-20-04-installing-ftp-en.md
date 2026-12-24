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

![SFTP connection 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ftp-en/1719554316732_d1b29592_d340_4389_8b53_af10bb672365.webp)

![SFTP connection 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ftp-en/1719554316950_177e3d78_bc99_4021_b3a9_ae2f69d42503.webp)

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
![FTP service running](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ftp-en/1719554317196_a0d50cf8_5eb2_4600_9fc2_418230bf2b24.webp)

## 3. Concepts

- **FTP:** File Transfer Protocol
- **SFTP:** SSH File Transfer Protocol
- **SSH:** Secure Shell

**Differences between FTP and SFTP:** Linux does not provide FTP by default, so an FTP server must be installed. FTP requires installation; SFTP does not. SFTP encrypts data in transit and is therefore more secure, at the cost of lower efficiency than FTP.

**Garbled Chinese file names:**

![Garbled Chinese characters over FTP](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ftp-en/1719554321804_93f5c866_ce12_437c_9b65_55a7b257acf7.webp)

Solution:

![FTP client encoding setting](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ftp-en/1719554322066_7eeb82df_40de_423b_82e7_91c035aeb8b5.webp)
