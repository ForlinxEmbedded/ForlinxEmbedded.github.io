# OK3568 4.19.206 Forlinx Desktop 20.04 Installing .NET Core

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

This document applies primarily to the Forlinx OKT3568-C platform running Linux 4.19.206. Other platforms may use it as a reference, but differences exist and customers should adapt the steps to their own systems.

## Installing .NET Core

Update the APT package repository cache:

```text
forlinx@ubuntu:~$ sudo apt
```text
Install `apt-transport-https`:

```text
forlinx@ubuntu:~$ sudo apt install -y apt-transport-https
```text
Enable the Universe repository from the command line (skip if already enabled):

```text
forlinx@ubuntu:~$ sudo add-apt-repository universe
```text
Add the Microsoft package repository:

```text
forlinx@ubuntu:~$ wget https://packages.microsoft.com/config/ubuntu/18.04/packages-microsoft-prod.deb -O packages-microsoft-prod.deb
```text
Install the `.deb` package:

```text
forlinx@ubuntu:~$ sudo dpkg -i packages-microsoft-prod.deb
forlinx@ubuntu:~$ rm packages-microsoft-prod.deb
```text
Install the .NET Core SDK:

```text
sudo apt-get update
sudo apt-get install -y dotnet-sdk-7.0
```text
Check that the .NET Core SDK works:

```text
forlinx@ubuntu:~$ dotnet --version
```text
