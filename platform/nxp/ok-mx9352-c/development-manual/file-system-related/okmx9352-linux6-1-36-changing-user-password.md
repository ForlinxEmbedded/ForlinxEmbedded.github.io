# OKMX9352 Linux 6.1.36 Changing User Password

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2023 | V1.0 | Initial Version |

## Overview

This document describes how to change the user password on the OKMX93xx series development board.

## 1. Changing the User Password

```plain
root@ok-mx93:~# passwd root  // Command to change the root password
New password:               // Enter the new password; characters are not displayed, just type it
Retype new password:        // Enter the new password again as prompted
passwd: password updated successfully
```

The password has now been changed. On the next boot, log in with the new password.

By default, the `root` user on the i.MX93 has no password, and you can set one with `passwd`. However, setting passwords one by one in mass production is inconvenient, so a method is needed to include a default password right after re-flashing.

Procedure:

1. Boot the development board and set the password with `passwd`.
2. Two updated files, `passwd` and `shadow`, are generated in `/etc`.
3. Unpack the root file system image in the development environment, copy these two files into `/etc` to replace the existing ones, and repackage the image.
4. Re-flash this root file system image.
