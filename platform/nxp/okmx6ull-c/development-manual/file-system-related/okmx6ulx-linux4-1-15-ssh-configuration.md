# OKMX6ULx Linux 4.1.15 Common SSH Configuration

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

This document describes common SSH operations on OKMX6UL series development boards. Users can follow this document to perform the operations.

The OKMX6UL series uses `dropbear` as the default SSH server. This document introduces some common SSH configurations.

## 1. Enabling/Disabling root Login

Enter `dropbear -h` on the command line to view the available `dropbear` options:

```text
root@fl-imx6ull:~# dropbear -h
Dropbear server v2015.71 https://matt.ucc.asn.au/dropbear/dropbear.html
Usage: dropbear [options]
-b bannerfile	Display the contents of bannerfile before user login
		(default: none)
-r keyfile  Specify hostkeys (repeatable)
		defaults:
		dss /etc/dropbear/dropbear_dss_host_key
		rsa /etc/dropbear/dropbear_rsa_host_key
		ecdsa /etc/dropbear/dropbear_ecdsa_host_key
-R		Create hostkeys as required
-F		Don't fork into background
-E		Log to stderr rather than syslog
-m		Don't display the motd on login
-w		Disallow root logins
-s		Disable password logins
-g		Disable password logins for root
-B		Allow blank password logins
-j		Disable local port forwarding
-k		Disable remote port forwarding
-a		Allow connections to forwarded ports from any host
-p [address:]port
		Listen on specified tcp port (and optionally address),
		up to 10 can be specified
		(default port is 22 if none specified)
-P PidFile	Create pid file PidFile
		(default /var/run/dropbear.pid)
-i		Start for inetd
-W <receive_window_buffer> (default 24576, larger may be faster, max 1MB)
-K <keepalive>  (0 is never, default 0, in seconds)
-I <idle_timeout>  (0 is never, default 0, in seconds)
-V    Version
```

Among them, `-w` disables root login, and `-B` allows passwordless login.

Open the `dropbear` configuration file:

```text
root@fl-imx6ull:~# vi /etc/default/dropbear
```

you can see the following content:

```text
DROPBEAR_EXTRA_ARGS="-B"
```

If you change the `-B` option to `-w`, root login will be disabled.

## 2. Using SFTP

Note: Some file systems for the OKMX6UL series include SFTP. If it is not present, you can copy the SFTP files from the attachment into the file system.

Extract the SFTP package from the attachment to the root directory:

```text
$ tar -xvf sftp.tar -C /
```

After reboot, the SFTP service starts automatically; simply log in with an FTP tool.

[sftp.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2024/zip/43558080/1727426718689-66cb79a2-d057-4112-8167-9c7a915f6548.zip)
