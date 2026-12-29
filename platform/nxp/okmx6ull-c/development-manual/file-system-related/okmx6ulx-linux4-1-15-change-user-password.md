# OKMX6ULx Linux 4.1.15 Changing the User Password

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
| 30/11/2022 | V1.1 | Added the method for including a default password right after reflashing |

## Overview

This document describes how to change the login password on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. Changing the User Password

```text
root@imx6ulevk:~# passwd root
Changing password for root
Enter the new password (minimum of 5 characters)
Please use a combination of upper and lower case letters and numbers.
New password:
Re-enter new password:
passwd: password changed.
```

The password is now changed successfully.

Restart the board and log in with the new password.

On the i.MX6UL, the `root` user has no password by default and you can set one with the `passwd` command. However, setting passwords one by one in mass production is inconvenient, so a method is needed to include a default password right after reflashing.

Method:

1. After the board boots, set a password with the `passwd` command

2. Two new files, `passwd` and `shadow`, are generated under `/etc`

3. Unpack the file system image in the development environment, replace the files of the same names under `/etc` with the two files above, and repackage it

4. Reflash this file system image
