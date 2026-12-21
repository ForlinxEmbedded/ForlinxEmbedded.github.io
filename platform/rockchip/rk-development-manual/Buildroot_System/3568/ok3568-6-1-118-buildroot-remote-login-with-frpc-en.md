# OK3568 6.1.118 Buildroot Remote Login with frpc

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/09/2026 | V1.0 | Initial release |

## 1. Overview
This document was verified against the R1 material version.

## 2. Background
This document can be used as a reference when frpc remote access is required during development. In this test, the OK3568 acts as the frpc client and the OK3562 board acts as the frps server. Remote login to the OK3568 is performed with `ssh -p 6000 root@127.0.0.1`.

## 3. Obtaining the Source
- [https://github.com/fatedier/frp/releases](https://github.com/fatedier/frp/releases)

  This example uses version v0.71.0.

  ![frp release](https://cdn.nlark.com/yuque/0/2026/png/45534390/1789982522252-eddb1527-d593-446e-ba39-6e0f08890f28.png)

## 4. Test Method
Preparation:

1. To set up the frp server, simply download the archive for the corresponding platform from GitHub. frp is written in Go, so no cross-compilation is required.
2. Both SoMs must support SSH. Test locally with `ssh root@127.0.0.1`; a successful login means the SSH service is working.
3. Configure the network interfaces so that the two boards can ping each other. In this example, the OK3568 frpc client uses IP address `172.20.2.159`, and the OK3562 frps server uses `172.20.2.158`.

The downloaded `frp_0.71.0_linux_arm64.tar.gz` contains five files: `LICENSE`, `frpc`, `frpc.toml`, `frps`, and `frps.toml`. `frpc.toml` is the client configuration file and `frps.toml` is the server configuration file.

![frp files](https://cdn.nlark.com/yuque/0/2026/png/45534390/1789983154353-fc0a2534-1108-40c2-be6d-5e84f36de4c3.png)

Configure `frpc.toml` on the client and `frps.toml` on the server:

Client configuration (`frpc.toml`):

```diff
serverAddr = "172.20.2.158"   # frps server IP address
serverPort = 7000
auth.token = "123456"

[[proxies]]
name = "test-tcp"
type = "tcp"
localIP = "127.0.0.1"
localPort = 22           # local SSH port
remotePort = 6000        # tunnel port opened on the frps server; used for login later
```

Server configuration (`frps.toml`):

```diff
bindPort = 7000
auth.token = "123456"    # token; must match the client
# Allow frp to use port 6000 externally
allowPorts = [
  { start  = 6000, end = 6000 }
]
```

Start frps on the OK3562 server:

```diff
./frps -c frps.toml
```

Start frpc on the OK3568 client:

```diff
./frpc -c frpc.toml
```

The logs indicate whether the tunnel was established successfully. Then run `ssh -p 6000 root@127.0.0.1` on the OK3562 server to connect to port 6000 and log in to the OK3568 remotely.

![Tunnel established 1](https://cdn.nlark.com/yuque/0/2026/png/45534390/1789984565577-b149241a-6d18-4054-a726-3ffe0c594ffc.png)
![Remote login](https://cdn.nlark.com/yuque/0/2026/png/45534390/1789984599881-86739c62-5eda-4cee-ba1a-2582d715c5be.png)

## 5. Common Issues
If the frpc client reports `connect to server error: dial tcp 47.102.221.38:7000: connect: network is unreachable`, check network connectivity.

![Network unreachable](https://cdn.nlark.com/yuque/0/2026/png/45534390/1789984708590-0b30bda6-9336-47c9-964e-d9000342b8fb.png)

If the frps server reports the error shown below when connecting different devices with the same IP address, clear the contents of `/root/.ssh/known_hosts`.

![known_hosts error](https://cdn.nlark.com/yuque/0/2026/png/45534390/1789984925000-4b6ac0eb-038f-49e3-bf44-0fb6b2b165b1.png)

On the frps server, run `ss -tlnp` to check whether port 6000 is being listened on.

![Port listening check](https://cdn.nlark.com/yuque/0/2026/png/45534390/1789985317099-87ce72c9-0205-4933-8c9e-8bbf45a68681.png)
