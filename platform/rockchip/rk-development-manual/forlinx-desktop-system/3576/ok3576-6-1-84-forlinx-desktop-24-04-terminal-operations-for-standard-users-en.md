# OK3576 6.1.84 Forlinx Desktop 24.04 Terminal Operations for Standard Users

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/05/2025 | V1.0 | Initial release |


## Overview

Make terminal operations more convenient for standard (non-root) users after login.

> **Note:** Verified on OK3576-C Forlinx Desktop 24.04 User Documentation R1.

## 1. Background

Some users need to log in over SSH with the standard `forlinx` account to avoid excessive privileges. However, the terminal for a standard account does not show the path and does not support Tab completion, making it less convenient than the `root` account.

## 2. Procedure

The following uses the `forlinx` account as an example. If you want to use another standard account, create it first and then perform the checks below.

1. Log in to `root` through the debug serial port.
2. Edit `/etc/passwd` and change the shell for the corresponding account to `/bin/bash`:

```text
#forlinx:x:1000:1000::/home/forlinx:/bin/sh            # Before
forlinx:x:1000:1000::/home/forlinx:/bin/bash       # After
```text
3. Run `sync` to save, then exit `root` and log in with the standard account to verify.
