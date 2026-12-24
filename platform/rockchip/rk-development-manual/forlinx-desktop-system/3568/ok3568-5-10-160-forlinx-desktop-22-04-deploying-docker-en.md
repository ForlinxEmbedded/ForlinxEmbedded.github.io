# OK3568 5.10.160 Forlinx Desktop 22.04 Deploying Docker

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/07/2025 | V1.0 | Initial release |


## Requirements

This manual applies to deploying Docker on Forlinx Desktop 22.04 R1.

Customers developing on Forlinx Desktop 22.04 can follow this manual to install Docker.

**Note:** For Docker deployment and installation, follow the official installation procedure: [Install Docker Engine on Ubuntu | Docker Docs](https://docs.docker.com/engine/install/ubuntu/#uninstall-docker-engine). Docker provides three installation methods; this manual uses the first method, downloading and installing from the apt repository.

## 1. Installation Procedure

### 1.1 Configure the Network

First, refer to the Ethernet configuration section of the User Manual to configure network access to the external network.

Reference link: [https://forlinx-book.yuque.com/rh74yu/ok3568/3dcc476ca239bf2b0bb116ceae6916c4#kieXs](https://forlinx-book.yuque.com/rh74yu/ok3568/3dcc476ca239bf2b0bb116ceae6916c4#kieXs)

### 1.2 Set Up the Docker Repository

```text
root@ok3568:~# apt-get update 
# Add Docker's official GPG key:
root@ok3568:~# apt-get install --fix-missing
root@ok3568:~# apt-get install ca-certificates curl
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
ca-certificates is already the newest version (20230311ubuntu0.22.04.1).
The following packages will be upgraded:
  curl libcurl4
2 upgraded, 0 newly installed, 0 to remove and 301 not upgraded.
Need to get 474 kB of archives.
After this operation, 4,096 B of additional disk space will be used.
Get:1 http://ports.ubuntu.com/ubuntu-ports jammy-updates/main arm64 curl arm64 7.81.0-1ubuntu1.16 [190 kB]
Get:2 http://ports.ubuntu.com/ubuntu-ports jammy-updates/main arm64 libcurl4 arm64 7.81.0-1ubuntu1.16 [284 kB]
Fetched 474 kB in 5s (94.1 kB/s)   
(Reading database ... 137536 files and directories currently installed.)
Preparing to unpack .../curl_7.81.0-1ubuntu1.16_arm64.deb ...
Unpacking curl (7.81.0-1ubuntu1.16) over (7.81.0-1ubuntu1.13) ...
Preparing to unpack .../libcurl4_7.81.0-1ubuntu1.16_arm64.deb ...
Unpacking libcurl4:arm64 (7.81.0-1ubuntu1.16) over (7.81.0-1ubuntu1.13) ...
Setting up libcurl4:arm64 (7.81.0-1ubuntu1.16) ...
Setting up curl (7.81.0-1ubuntu1.16) ...
Processing triggers for man-db (2.10.2-1) ...
Processing triggers for libc-bin (2.35-0ubuntu3.4) ...
```text
```text
root@ok3568:~# install -m 0755 -d /etc/apt/keyrings
```text
```text
root@ok3568:~# curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrigs/docker.asc
```text
```text
root@ok3568:~# chmod a+r /etc/apt/keyrings/docker.asc
```text
```text
root@ok3568:~# echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```text
```text
root@ok3568:~# apt-get update
Hit:1 http://ports.ubuntu.com/ubuntu-ports jammy InRelease                       
Hit:2 http://ports.ubuntu.com/ubuntu-ports jammy-updates InRelease                               
Get:3 https://download.docker.com/linux/ubuntu jammy InRelease [48.8 kB]                        
Get:4 https://download.docker.com/linux/ubuntu jammy/stable arm64 Packages [30.5 kB]
Hit:5 https://ppa.launchpadcontent.net/jjriek/rockchip/ubuntu jammy InRelease  
Hit:6 https://ppa.launchpadcontent.net/liujianfeng1994/panfork-mesa/ubuntu jammy InRelease
Hit:7 http://ports.ubuntu.com/ubuntu-ports jammy-backports InRelease
Hit:8 https://ppa.launchpadcontent.net/liujianfeng1994/rockchip-multimedia/ubuntu jammy InRelease
Hit:9 http://ports.ubuntu.com/ubuntu-ports jammy-security InRelease
Fetched 79.4 kB in 3s (23.7 kB/s)
Reading package lists... Done
```text
### 1.3 Install the Docker Packages

```text
root@ok3568:~# apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
The following additional packages will be installed:
  docker-ce-rootless-extras libslirp0 slirp4netns
Suggested packages:
  cgroupfs-mount | cgroup-lite
The following NEW packages will be installed:
  containerd.io docker-buildx-plugin docker-ce docker-ce-cli docker-ce-rootless-extras docker-compose-plugin libslirp0 slirp4netns
0 upgraded, 8 newly installed, 0 to remove and 301 not upgraded.
Need to get 96.5 MB of archives.
After this operation, 373 MB of additional disk space will be used.
Do you want to continue? [Y/n] Y
Get:1 http://ports.ubuntu.com/ubuntu-ports jammy/main arm64 libslirp0 arm64 4.6.1-1build1 [60.8 kB]
Get:2 https://download.docker.com/linux/ubuntu jammy/stable arm64 containerd.io arm64 1.6.31-1 [21.5 MB]
Get:3 http://ports.ubuntu.com/ubuntu-ports jammy/universe arm64 slirp4netns arm64 1.0.1-2 [27.0 kB]
Get:4 https://download.docker.com/linux/ubuntu jammy/stable arm64 docker-buildx-plugin arm64 0.14.0-1~ubuntu.22.04~jammy [27.2 MB]                                                                  
Get:5 https://download.docker.com/linux/ubuntu jammy/stable arm64 docker-ce-cli arm64 5:26.1.0-1~ubuntu.22.04~jammy [13.2 MB]                                                                       
Get:6 https://download.docker.com/linux/ubuntu jammy/stable arm64 docker-ce arm64 5:26.1.0-1~ubuntu.22.04~jammy [15.4 MB]                                                                           
Get:7 https://download.docker.com/linux/ubuntu jammy/stable arm64 docker-ce-rootless-extras arm64 5:26.1.0-1~ubuntu.22.04~jammy [8,402 kB]                                                          
Get:8 https://download.docker.com/linux/ubuntu jammy/stable arm64 docker-compose-plugin arm64 2.26.1-1~ubuntu.22.04~jammy [10.7 MB]                                                                 
Fetched 96.5 MB in 28s (3,388 kB/s)                                                                                                                                                                 
Selecting previously unselected package containerd.io.
(Reading database ... 137536 files and directories currently installed.)
Preparing to unpack .../0-containerd.io_1.6.31-1_arm64.deb ...
Unpacking containerd.io (1.6.31-1) ...
Selecting previously unselected package docker-buildx-plugin.
Preparing to unpack .../1-docker-buildx-plugin_0.14.0-1~ubuntu.22.04~jammy_arm64.deb ...
Unpacking docker-buildx-plugin (0.14.0-1~ubuntu.22.04~jammy) ...
Selecting previously unselected package docker-ce-cli.
Preparing to unpack .../2-docker-ce-cli_5%3a26.1.0-1~ubuntu.22.04~jammy_arm64.deb ...
Unpacking docker-ce-cli (5:26.1.0-1~ubuntu.22.04~jammy) ...
Selecting previously unselected package docker-ce.
Preparing to unpack .../3-docker-ce_5%3a26.1.0-1~ubuntu.22.04~jammy_arm64.deb ...
Unpacking docker-ce (5:26.1.0-1~ubuntu.22.04~jammy) ...
Selecting previously unselected package docker-ce-rootless-extras.
Preparing to unpack .../4-docker-ce-rootless-extras_5%3a26.1.0-1~ubuntu.22.04~jammy_arm64.deb ...
Unpacking docker-ce-rootless-extras (5:26.1.0-1~ubuntu.22.04~jammy) ...
Selecting previously unselected package docker-compose-plugin.
Preparing to unpack .../5-docker-compose-plugin_2.26.1-1~ubuntu.22.04~jammy_arm64.deb ...
Unpacking docker-compose-plugin (2.26.1-1~ubuntu.22.04~jammy) ...
Selecting previously unselected package libslirp0:arm64.
Preparing to unpack .../6-libslirp0_4.6.1-1build1_arm64.deb ...
Unpacking libslirp0:arm64 (4.6.1-1build1) ...
Selecting previously unselected package slirp4netns.
Preparing to unpack .../7-slirp4netns_1.0.1-2_arm64.deb ...
Unpacking slirp4netns (1.0.1-2) ...
Setting up docker-buildx-plugin (0.14.0-1~ubuntu.22.04~jammy) ...
Setting up containerd.io (1.6.31-1) ...
Created symlink /etc/systemd/system/multi-user.target.wants/containerd.service → /lib/systemd/system/containerd.service.
Setting up docker-compose-plugin (2.26.1-1~ubuntu.22.04~jammy) ...
Setting up docker-ce-cli (5:26.1.0-1~ubuntu.22.04~jammy) ...
Setting up libslirp0:arm64 (4.6.1-1build1) ...
Setting up docker-ce-rootless-extras (5:26.1.0-1~ubuntu.22.04~jammy) ...
Setting up slirp4netns (1.0.1-2) ...
Setting up docker-ce (5:26.1.0-1~ubuntu.22.04~jammy) ...
Created symlink /etc/systemd/system/multi-user.target.wants/docker.service → /lib/systemd/system/docker.service.
Created symlink /etc/systemd/system/sockets.target.wants/docker.socket → /lib/systemd/system/docker.socket.
Could not execute systemctl:  at /usr/bin/deb-systemd-invoke line 142.
Processing triggers for man-db (2.10.2-1) ...
Processing triggers for libc-bin (2.35-0ubuntu3.4) ...
```text
Check the Docker service with `systemctl status docker`: the service has failed to start.

Issue: Docker normally uses `iptables-legacy` to manage firewall rules because it is more compatible with Docker networking. The current system uses `iptables-nft`, whose `iptables` rules are incompatible with or differ from those expected by Docker.

```text
root@ok3568:~# systemctl status docker
× docker.service - Docker Application Container Engine
     Loaded: loaded (/lib/systemd/system/docker.service; enabled; vendor preset: enabled)
     Active: failed (Result: exit-code) since Mon 2024-04-29 15:12:43 CST; 1min 33s ago
TriggeredBy: × docker.socket
       Docs: https://docs.docker.com
    Process: 4772 ExecStart=/usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock (code=exited, status=1/FAILURE)
   Main PID: 4772 (code=exited, status=1/FAILURE)
        CPU: 204ms

Apr 29 15:12:41 ok3568 systemd[1]: docker.service: Main process exited, code=exited, status=1/FAILURE
Apr 29 15:12:41 ok3568 systemd[1]: docker.service: Failed with result 'exit-code'.
Apr 29 15:12:41 ok3568 systemd[1]: Failed to start Docker Application Container Engine.
Apr 29 15:12:43 ok3568 systemd[1]: docker.service: Scheduled restart job, restart counter is at 3.
Apr 29 15:12:43 ok3568 systemd[1]: Stopped Docker Application Container Engine.
Apr 29 15:12:43 ok3568 systemd[1]: docker.service: Start request repeated too quickly.
Apr 29 15:12:43 ok3568 systemd[1]: docker.service: Failed with result 'exit-code'.
Apr 29 15:12:43 ok3568 systemd[1]: Failed to start Docker Application Container Engine.
```text
### 1.4 Switch to `iptables-legacy` for Firewall Rule Management

```text
root@ok3568:~# update-alternatives --set iptables /usr/sbin/iptables-legacy
update-alternatives: using /usr/sbin/iptables-legacy to provide /usr/sbin/iptables (iptables) in manual mode
```text
### 1.5 Restart the Docker Service

```text
root@ok3568:/run/media# systemctl restart docker
root@ok3568:/run/media# systemctl status docker
● docker.service - Docker Application Container Engine
     Loaded: loaded (/lib/systemd/system/docker.service; enabled; vendor preset: enabled)
     Active: active (running) since Mon 2024-04-29 16:01:52 CST; 1s ago
TriggeredBy: ● docker.socket
       Docs: https://docs.docker.com
   Main PID: 2789 (dockerd)
        CPU: 362ms
     CGroup: /system.slice/docker.service
             └─2789 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock

Apr 29 16:01:52 ok3568 dockerd[2789]: time="2024-04-29T08:01:52.793592591Z" level=warning msg="WARNING: No io.weight support"
Apr 29 16:01:52 ok3568 dockerd[2789]: time="2024-04-29T08:01:52.793841086Z" level=warning msg="WARNING: No io.weight (per device) support"
Apr 29 16:01:52 ok3568 dockerd[2789]: time="2024-04-29T08:01:52.795967584Z" level=warning msg="WARNING: No io.max (rbps) support"
Apr 29 16:01:52 ok3568 dockerd[2789]: time="2024-04-29T08:01:52.797014062Z" level=warning msg="WARNING: No io.max (wbps) support"
Apr 29 16:01:52 ok3568 dockerd[2789]: time="2024-04-29T08:01:52.797250015Z" level=warning msg="WARNING: No io.max (riops) support"
Apr 29 16:01:52 ok3568 dockerd[2789]: time="2024-04-29T08:01:52.797479844Z" level=warning msg="WARNING: No io.max (wiops) support"
Apr 29 16:01:52 ok3568 dockerd[2789]: time="2024-04-29T08:01:52.797751088Z" level=info msg="Docker daemon" commit=c8af8eb containerd-snapshotter=false storage-driver=overlay2 version=26.1.0
Apr 29 16:01:52 ok3568 dockerd[2789]: time="2024-04-29T08:01:52.798072790Z" level=info msg="Daemon has completed initialization"
Apr 29 16:01:52 ok3568 dockerd[2789]: time="2024-04-29T08:01:52.856171004Z" level=info msg="API listen on /run/docker.sock"
Apr 29 16:01:52 ok3568 systemd[1]: Started Docker Application Container Engine.
```text
