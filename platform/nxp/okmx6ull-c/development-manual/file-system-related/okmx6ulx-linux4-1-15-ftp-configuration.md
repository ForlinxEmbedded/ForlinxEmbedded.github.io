# OKMX6ULx Linux 4.1.15 Common FTP Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6UL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/09/2024 | V1.0 | Initial Version |

## Overview

This document describes common FTP operations on OKMX6UL series development boards. Users can follow this document to perform the operations.

The OKMX6UL series uses `vsftpd` as the default FTP server. This document introduces common FTP configurations. `vsftpd` has many configuration options, and only a small subset is covered here. The FTP configuration file is `/etc/vsftpd.conf`.

## 1. Transfer Format Settings

The transfer format can be set to ASCII or hex. You can find the following content in the FTP configuration file:

```text
# ASCII mangling is a horrible feature of the protocol.

#ascii_upload_enable=YES
#ascii_download_enable=YES
```

It is recommended to disable ASCII transfer. If this option is enabled and the FTP client is also set to ASCII, transferred files may become corrupted.
