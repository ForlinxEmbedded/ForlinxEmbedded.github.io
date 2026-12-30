# FCU3501 4G/5G Dial-Up Fails When Using the Command Line and UI Simultaneously

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 28/12/2026 | V1.0 | Initial release |

## Overview

This article describes how to resolve 4G/5G dial-up failure on the FCU3501 when the command line and the graphical interface are used at the same time.

## 1. Solution

When testing 4G/5G dial-up from the command line, first run `systemctl disable ModemManager` to stop the ModemManager service. This service seizes the `ttyUSB2` serial port and interferes with command-line dial-up.
