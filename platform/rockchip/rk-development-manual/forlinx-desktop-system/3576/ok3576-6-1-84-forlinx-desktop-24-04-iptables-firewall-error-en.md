# OK3576 6.1.84 Forlinx Desktop 24.04 iptables Firewall Error

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 28/10/2025 | V1.0 | Initial release |


## Overview

This manual provides a solution to an iptables firewall error.

## 1. Scenario

The customer encountered the following error when using the Docker service:

```text
Oct 28 01:25:06 ok3576-ubuntu24.04 dockerd[3187]: time="2025-10-28T01:25:06.008138327Z" level=info msg="CDI directory does not exist, skipping: failed to monitor for changes: no such file or directory" dir=/etc/cdi
Oct 28 01:25:06 ok3576-ubuntu24.04 dockerd[3187]: time="2025-10-28T01:25:06.008303412Z" level=info msg="CDI directory does not exist, skipping: failed to monitor for changes: no such file or directory" dir=/var/run/cdi
Oct 28 01:25:06 ok3576-ubuntu24.04 dockerd[3187]: time="2025-10-28T01:25:06.614603210Z" level=info msg="stopping event stream following graceful shutdown" error="<nil>" module=libcontainerd namespace=moby
  Oct 28 01:25:06 ok3576-ubuntu24.04 dockerd[3187]: time="2025-10-28T01:25:06.627218797Z" level=info msg="stopping event stream following graceful shutdown" error="context canceled" module=libcontainerd namespace=plugins.moby
    Oct 28 01:25:06 ok3576-ubuntu24.04 dockerd[3187]: failed to start daemon: Error initializing network controller: error obtaining controller instance: failed to register "bridge" driver: failed to add jump rules to ipv4 NAT table: failed to append jump rules to nat-PREROUTING:  (iptables failed: iptables --wait -t nat -A PREROUTING -m addrtype --dst-type LOCAL -j DOCKER: Warning: Extension addrtype revision 0 not supported, missing kernel module?
      Oct 28 01:25:06 ok3576-ubuntu24.04 dockerd[3187]: iptables v1.8.10 (nf_tables):  CHAIN_ADD failed (No such file or directory): chain PREROUTING
      Oct 28 01:25:06 ok3576-ubuntu24.04 systemd[1]: docker.service: Failed with result 'exit-code'.
      Oct 28 01:25:06 ok3576-ubuntu24.04 systemd[1]: Failed to start docker.service - Docker Application Container Engine.
      Oct 28 01:25:08 ok3576-ubuntu24.04 systemd[1]: docker.service: Failed with result 'exit-code'.
      Oct 28 01:25:08 ok3576-ubuntu24.04 systemd[1]: Failed to start docker.service - Docker Application Container Engine.
```text
## 2. Solution

There are two causes for the iptables error: (1) required kernel modules are not loaded, and (2) Ubuntu 24.04 uses `nftables` rather than `iptables` as the default firewall backend.

```text
# First add the modules to defconfig, rebuild the kernel, and flash it
CONFIG_NF_TABLES=y
CONFIG_NF_TABLES_INET=y
CONFIG_NF_TABLES_NETDEV=y
CONFIG_NF_TABLES_IPV4=y
CONFIG_NF_TABLES_ARP=y
CONFIG_NF_TABLES_IPV6=y

# Then switch iptables to the legacy firewall backend
sudo update-alternatives --set iptables /usr/sbin/iptables-legacy
sudo update-alternatives --set ip6tables /usr/sbin/ip6tables-legacy
```text
## 3. Related Commands

```text
# List all current rules
iptables -t nat -L -n -v
```text
