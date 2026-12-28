# OKMX8MM Linux 4.14.78 Long Command Line Wrapping Issue

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MM platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to resolve the issue where overly long commands entered on the debug console are overwritten on the OKMX8MM Linux 4.14.78 system.

**Note: When entering a long command on the OKMX8MM command line, the newly typed characters overwrite earlier ones so the command cannot be displayed completely. This chapter provides a method to display the full command.**

**Take entering a video playback command as an example:**

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719371547139-6e775599-b33d-4307-a7ec-e5994e1d12a5.png)

1. Boot the development board and open `/etc/profile` in the command line:

```plain
root@okmx8mm:~# vi /etc/profile
```

2. Modify `profile` and add the following under `umask 022`:

```plain
#set tty size
stty columns 200
stty rows 50
```

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719371547324-dea9308c-52a9-43a2-a0d2-5c1a0b6b8b29.png)

Save the changes in `vi` and return to the command line.

3. Save and reboot.

```plain
root@okmx8mm:~# sync
root@okmx8mm:~# reboot
```

The test result is as follows:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719371547514-458c91b8-599c-4d84-9696-342ea1ee7076.png)

> **Note: You can also modify the file directly in the virtual machine source directory; after flashing, automatic line wrapping takes effect. The source path is `OK8MM-linux-sdk/OK8MM-linux-fs/OK8MM-linux-fs/etc/profile`.**
