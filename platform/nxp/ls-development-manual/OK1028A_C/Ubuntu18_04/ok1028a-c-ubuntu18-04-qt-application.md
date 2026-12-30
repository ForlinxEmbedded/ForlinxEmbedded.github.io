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

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-qt-application/1722046059944_7917bf2b_90e2_44b1_96c9_b238391b498e.png)

Click "Qt Widgets Application":

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-qt-application/1722046076285_df9e2ce0_b7f1_4635_8e3e_6b0dba14080f.png)

Enter the project name, using "hello" as an example:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-qt-application/1722046100463_d03bbe97_6298_47a9_b725_c4c1463cc5d9.png)

Click "Next":

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-qt-application/1722046120058_0453421e_a3a8_46a9_9abc_78870dacd865.png)

Click "Next":

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-qt-application/1722046143095_032807e9_93db_43ea_915a_f737e2b6eb0b.png)

Click "Finish":

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-qt-application/1722046175940_8c3b8583_e0dd_46ab_8a03_3f2fed383bb4.png)

Click the Run button in the lower-left corner:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-qt-application/1722046317980_880af851_54d9_4cad_a2eb_27a050c37285.png)

It will compile and run automatically.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-qt-application/1722046377759_e3f0712a_a909_49d7_921b_c3917c1edd46.png)

**Note:** To save disk space, the file system provided by Forlinx includes only essential core modules such as `qtbase` and `qtwayland`. For other modules, install them using `apt-get`.

## 2. Disabling the Virtual Keyboard

Add the following fields to the `/etc/xdg/weston/weston.ini` configuration file:

```text

[input-method]
path=

```

Save and exit, then reboot; the virtual keyboard will be disabled.
