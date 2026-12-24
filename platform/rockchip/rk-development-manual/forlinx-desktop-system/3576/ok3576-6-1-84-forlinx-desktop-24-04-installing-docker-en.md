# OK3576 6.1.84 Forlinx Desktop 24.04 Installing Docker

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 16/10/2025 | V1.0 | Initial release |


## Notes

1. For Docker deployment and installation, follow the official installation procedure; many third-party tutorials found online are outdated.
2. Complete a full source build before applying the kernel configuration described in this manual.

## 1. Kernel Configuration

Edit the kernel configuration file directly. Open `kernel/arch/arm64/configs/OK3576-C-ubuntu_defconfig` and append the following options at the end:

```text
CONFIG_OVERLAY_FS=y
CONFIG_BRIDGE=y
CONFIG_POSIX_MQUEUE=y
```text
After making the changes, rebuild the image.

## 2. Docker Deployment and Installation

Official documentation: [Install Docker Engine on Ubuntu | Docker Docs](https://docs.docker.com/engine/install/ubuntu/#uninstall-docker-engine)

Docker provides three installation methods. This manual uses the first method, installing from the apt repository, following the official procedure.

### 2.1 Network Connection and Repository Update

See the OK3576 Ubuntu 24.04 User Manual for network configuration details.

Online user manual: [04_OK3576 Command-Line Tool Applications and Tests](https://forlinx-book.yuque.com/rh74yu/ok3576/0e7ab94bc06b25b73b68e71a5016273c#pDhLU)

Refer to section 4.11, Ethernet Configuration, to make sure the development board can access the network.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-installing-docker-en/1760598533383_089b74ab_bb9c_4e63_91f9_97346bceba5c.png)

```text
root@localhost:~# nmcli con mod 'Ethernet connection 1' ipv4.method manual ipv4.addresses 172.20.2.165/24 ipv4.gateway 172.20.2.254 ipv4.dns 8.8.8.8 connection.autoconnect yes

root@localhost:~# nmcli con up 'Ethernet connection 1'
Connection successfully activated (D-Bus active path: /org/freedesktop/NetworkManager/ActiveConnection/3)
```text
### 2.2 Set Up the Docker Repository

```text
apt-get update
```text
```text
# Add Docker's official GPG key:
root@localhost:~# apt-get install ca-certificates curl
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
ca-certificates is already the newest version (20240203).
ca-certificates set to manually installed.
The following additional packages will be installed:
  libcurl3t64-gnutls libcurl4t64
The following NEW packages will be installed:
  curl
The following packages will be upgraded:
  libcurl3t64-gnutls libcurl4t64
2 upgraded, 1 newly installed, 0 to remove and 339 not upgraded.
Need to get 883 kB of archives.
After this operation, 566 kB of additional disk space will be used.
Do you want to continue? [Y/n] Y
Get:1 http://ports.ubuntu.com/ubuntu-ports noble-updates/main arm64 libcurl4t64 arm64 8.5.0-2ubuntu10.6 [333 kB]
Get:2 http://ports.ubuntu.com/ubuntu-ports noble-updates/main arm64 curl arm64 8.5.0-2ubuntu10.6 [222 kB]
Get:3 http://ports.ubuntu.com/ubuntu-ports noble-updates/main arm64 libcurl3t64-gnutls arm64 8.5.0-2ubuntu10.6 [328 kB]
Fetched 883 kB in 3s (346 kB/s)
debconf: delaying package configuration, since apt-utils is not installed
(Reading database ... 146264 files and directories currently installed.)
Preparing to unpack .../libcurl4t64_8.5.0-2ubuntu10.6_arm64.deb ...
Unpacking libcurl4t64:arm64 (8.5.0-2ubuntu10.6) over (8.5.0-2ubuntu10.5) ...
Selecting previously unselected package curl.
Preparing to unpack .../curl_8.5.0-2ubuntu10.6_arm64.deb ...
Unpacking curl (8.5.0-2ubuntu10.6) ...
Preparing to unpack .../libcurl3t64-gnutls_8.5.0-2ubuntu10.6_arm64.deb ...
Unpacking libcurl3t64-gnutls:arm64 (8.5.0-2ubuntu10.6) over (8.5.0-2ubuntu10.5) ...
Setting up libcurl4t64:arm64 (8.5.0-2ubuntu10.6) ...
Setting up libcurl3t64-gnutls:arm64 (8.5.0-2ubuntu10.6) ...
Setting up curl (8.5.0-2ubuntu10.6) ...
Processing triggers for man-db (2.12.0-4build2) ...
Processing triggers for libc-bin (2.39-0ubuntu8.3) ...
```text
```text
root@localhost:~# install -m 0755 -d /etc/apt/keyrings
```text
```text
root@localhost:~# curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
```text
```text
root@localhost:~# chmod a+r /etc/apt/keyrings/docker.asc
```text
```text
root@localhost:~# echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu \
  $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```text
```text
root@localhost:~# apt-get update
Ign:1 https://download.docker.com/linux/ubuntu noble InRelease
Hit:2 http://ports.ubuntu.com/ubuntu-ports noble InRelease
Hit:3 http://ports.ubuntu.com/ubuntu-ports noble-updates InRelease
Hit:4 http://ports.ubuntu.com/ubuntu-ports noble-backports InRelease
Hit:5 https://ppa.launchpadcontent.net/mozillateam/ppa/ubuntu noble InRelease
Hit:6 http://ports.ubuntu.com/ubuntu-ports noble-security InRelease
Get:1 https://download.docker.com/linux/ubuntu noble InRelease [48.8 kB]
Get:7 https://download.docker.com/linux/ubuntu noble/stable arm64 Packages [23.9 kB]
Fetched 72.8 kB in 4s (17.1 kB/s)
Reading package lists... Done
```text
### 2.3 Install the Latest Docker Packages

```text
root@localhost:~# apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```text
Check the Docker service with `systemctl status docker`: the service has failed to start.

Issue: Docker normally uses `iptables-legacy` to manage firewall rules because it is more compatible with Docker networking. The current system uses `iptables-nft`, whose `iptables` rules are incompatible with or differ from those expected by Docker.

```text
root@ok3588:~# systemctl status docker
× docker.service - Docker Application Container Engine
     Loaded: loaded (/lib/systemd/system/docker.service; enabled; vendor preset: enabled)
     Active: failed (Result: exit-code) since Mon 2024-04-29 15:12:43 CST; 1min 33s ago
TriggeredBy: × docker.socket
       Docs: https://docs.docker.com
    Process: 4772 ExecStart=/usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock (code=exited, status=1/FAILURE)
   Main PID: 4772 (code=exited, status=1/FAILURE)
        CPU: 204ms

Apr 29 15:12:41 ok3588 systemd[1]: docker.service: Main process exited, code=exited, status=1/FAILURE
Apr 29 15:12:41 ok3588 systemd[1]: docker.service: Failed with result 'exit-code'.
Apr 29 15:12:41 ok3588 systemd[1]: Failed to start Docker Application Container Engine.
Apr 29 15:12:43 ok3588 systemd[1]: docker.service: Scheduled restart job, restart counter is at 3.
Apr 29 15:12:43 ok3588 systemd[1]: Stopped Docker Application Container Engine.
Apr 29 15:12:43 ok3588 systemd[1]: docker.service: Start request repeated too quickly.
Apr 29 15:12:43 ok3588 systemd[1]: docker.service: Failed with result 'exit-code'.
Apr 29 15:12:43 ok3588 systemd[1]: Failed to start Docker Application Container Engine.
```text
### 2.4 Switch to `iptables-legacy` for Firewall Rule Management

```text
root@localhost:~# update-alternatives --set iptables /usr/sbin/iptables-legacy
update-alternatives: using /usr/sbin/iptables-legacy to provide /usr/sbin/iptables (iptables) in manual mode
```text
### 2.5 Restart the Docker Service

```text
root@localhost:~# systemctl restart docker
root@localhost:~# systemctl status docker
● docker.service - Docker Application Container Engine
     Loaded: loaded (/usr/lib/systemd/system/docker.service; enabled; preset: enabled)
     Active: active (running) since Tue 2025-05-27 05:33:23 UTC; 1min 30s ago
TriggeredBy: ● docker.socket
       Docs: https://docs.docker.com
   Main PID: 2970 (dockerd)
        CPU: 986ms
     CGroup: /system.slice/docker.service
             └─2970 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock

May 27 05:33:22 localhost.localdomain dockerd[2970]: time="2025-05-27T05:33:22.792194400Z" level=warning msg="WARNING: No >
May 27 05:33:22 localhost.localdomain dockerd[2970]: time="2025-05-27T05:33:22.792358836Z" level=warning msg="WARNING: No >
May 27 05:33:22 localhost.localdomain dockerd[2970]: time="2025-05-27T05:33:22.792514599Z" level=warning msg="WARNING: No >
May 27 05:33:22 localhost.localdomain dockerd[2970]: time="2025-05-27T05:33:22.792674620Z" level=warning msg="WARNING: No >
May 27 05:33:22 localhost.localdomain dockerd[2970]: time="2025-05-27T05:33:22.792919668Z" level=warning msg="WARNING: No >
May 27 05:33:22 localhost.localdomain dockerd[2970]: time="2025-05-27T05:33:22.794641377Z" level=info msg="Docker daemon" >
May 27 05:33:22 localhost.localdomain dockerd[2970]: time="2025-05-27T05:33:22.794641377Z" level=info msg="Initializing bu>
May 27 05:33:23 localhost.localdomain dockerd[2970]: time="2025-05-27T05:33:23.054675065Z" level=info msg="Completed build>
May 27 05:33:23 localhost.localdomain dockerd[2970]: time="2025-05-27T05:33:23.100531127Z" level=info msg="Daemon has comp>
May 27 05:33:23 localhost.localdomain dockerd[2970]: time="2025-05-27T05:33:23.100868423Z" level=info msg="API listen on />
May 27 05:33:23 localhost.localdomain systemd[1]: Started docker.service - Docker Application Container Engine.
```text
### Additional Information

```text
journalctl -xr  -u docker.service   # View logs related to the docker.service
```text
#### Viewing Detailed `dockerd` Error Messages

Run the following command to obtain more complete error logs:

```text
journalctl -u docker.service --no-pager --since "3 minutes ago"
```text
Once Docker starts normally:

```text
root@localhost:~# docker ps
CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES
```text
If you encounter the following error:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-installing-docker-en/1784787329248_8c6b9942_9cde_4613_b3ea_8b39546262d6.png)

Refer to the following workaround:

```text
# Stop Docker and related dependency services
sudo systemctl stop docker containerd
# Remove the old Docker network data directory
sudo rm -rf /var/lib/docker/network
# Delete the leftover docker0 bridge and custom bridge interfaces
sudo ip link delete docker0 2>/dev/null || true
sudo ip link show | grep br- | awk '{print $2}' | cut -d: -f1 | xargs -I {} sudo ip link delete {} 2>/dev/null || true
# Flush leftover Docker-related rules in nftables
sudo nft delete table ip docker-bridges 2>/dev/null || true
sudo nft delete table ip6 docker-bridges 2>/dev/null || true
```text
