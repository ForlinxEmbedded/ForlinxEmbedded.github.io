# OK1028A-C Ubuntu 18.04 Qt Application

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx OK1028A-C Ubuntu 18.04 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/04/2022 | V1.0 | Initial Version |

## 1. Qt Creator Installation

The following briefly describes how to install and use Qt Creator on the OK1028-C development board.

**Note:** When running `apt-get` to download packages, set the system time to the current time to prevent certificate expiration errors that would make downloads fail.

```text

root@forlinx:~# apt-get install qtcreator
root@forlinx:~# qtcreator

```

Click "New Project" to create a new project:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722046059944-7917bf2b-90e2-44b1-96c9-b238391b498e.png)

Click "Qt Widgets Application":

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722046076285-df9e2ce0-b7f1-4635-8e3e-6b0dba14080f.png)

Enter the project name, using "hello" as an example:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722046100463-d03bbe97-6298-47a9-b725-c4c1463cc5d9.png)

Click "Next":

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722046120058-0453421e-a3a8-46a9-9abc-78870dacd865.png)

Click "Next":

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722046143095-032807e9-93db-43ea-915a-f737e2b6eb0b.png)

Click "Finish":

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722046175940-8c3b8583-e0dd-46ab-8a03-3f2fed383bb4.png)

Click the Run button in the lower-left corner:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722046317980-880af851-54d9-4cad-a2eb-27a050c37285.png)

It will compile and run automatically.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722046377759-e3f0712a-a909-49d7-921b-c3917c1edd46.png)

**Note:** To save disk space, the file system provided by Forlinx includes only essential core modules such as `qtbase` and `qtwayland`. For other modules, install them using `apt-get`.

## 2. Disabling the Virtual Keyboard

Add the following fields to the `/etc/xdg/weston/weston.ini` configuration file:

```text

[input-method]
path=

```

Save and exit, then reboot; the virtual keyboard will be disabled.
