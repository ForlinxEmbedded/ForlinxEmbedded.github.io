# OKA40I Deploying Docker Containers

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx oka40i platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## I. Downloading the Docker Image

To use Docker, the first step is to download a usable Docker image. Normally it is downloaded from Docker Hub, but there is a GitHub project that makes downloading more convenient.

[https://github.com/topcss/docker-pull-tar](https://github.com/topcss/docker-pull-tar)

Here Ubuntu 20.04 is used as an example. Note that the architecture must match A40i, so select `arm32v7`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-deploy-docker-container/1765761516423_b4c01b5a_dd2c_4ec8_ab07_52f1fb76f575.png)

After download, you will see the image file `library_ubuntu_20.04_arm32v7.tar`.

## II. Source Code Modifications

To run Docker, corresponding dependencies must be enabled in both the kernel and Buildroot.

### Adding Kernel Dependencies

Enable the set of kernel dependencies required by Docker.

```text
diff --git a/device/config/chips/a40i_h/configs/OKA40i-C/linux-5.10/buildroot_bsp_defconfig b/device/config/chips/a40i_h/configs/OKA40i-C/linux-5.10/buildroot_bsp_defconfig
index e6802da5..c4198c6f 100644
--- a/device/config/chips/a40i_h/configs/OKA40i-C/linux-5.10/buildroot_bsp_defconfig
+++ b/device/config/chips/a40i_h/configs/OKA40i-C/linux-5.10/buildroot_bsp_defconfig
@@ -67,6 +67,7 @@ CONFIG_AW_MTD_RAWNAND=y
 CONFIG_AW_GPU_TYPE="mali400"
 # CONFIG_LOCALVERSION_AUTO is not set
 CONFIG_SYSVIPC=y
+CONFIG_POSIX_MQUEUE=y
 CONFIG_NO_HZ=y
 CONFIG_HIGH_RES_TIMERS=y
 CONFIG_PREEMPT=y
@@ -75,6 +76,15 @@ CONFIG_BSD_PROCESS_ACCT_V3=y
 CONFIG_IKCONFIG=y
 CONFIG_IKCONFIG_PROC=y
 CONFIG_LOG_BUF_SHIFT=14
+CONFIG_CGROUPS=y
+CONFIG_MEMCG=y
+CONFIG_CGROUP_SCHED=y
+CONFIG_CGROUP_PIDS=y
+CONFIG_CGROUP_FREEZER=y
+CONFIG_CGROUP_DEVICE=y
+CONFIG_CGROUP_CPUACCT=y
+CONFIG_NAMESPACES=y
+CONFIG_USER_NS=y
 CONFIG_CC_OPTIMIZE_FOR_SIZE=y
 # CONFIG_SYSFS_SYSCALL is not set
 CONFIG_KALLSYMS_ALL=y
@@ -126,14 +136,19 @@ CONFIG_IP_ADVANCED_ROUTER=y
 CONFIG_IP_FIB_TRIE_STATS=y
 CONFIG_IP_MULTIPLE_TABLES=y
 CONFIG_NETFILTER=y
+CONFIG_BRIDGE_NETFILTER=y
 CONFIG_NF_CONNTRACK=y
 CONFIG_NF_CONNTRACK_MARK=y
 CONFIG_NF_CONNTRACK_ZONES=y
 CONFIG_NF_CONNTRACK_EVENTS=y
 CONFIG_NF_CONNTRACK_TIMESTAMP=y
-CONFIG_NETFILTER_XT_TARGET_MASQUERADE=y
+CONFIG_NETFILTER_XT_MATCH_ADDRTYPE=y
+CONFIG_NETFILTER_XT_MATCH_CONNTRACK=y
 CONFIG_IP_NF_IPTABLES=y
+CONFIG_IP_NF_FILTER=y
 CONFIG_IP_NF_NAT=y
+CONFIG_IP_NF_TARGET_MASQUERADE=y
+CONFIG_BRIDGE=y
 CONFIG_BT=y
 CONFIG_BT_RFCOMM=y
 CONFIG_BT_RFCOMM_TTY=y
@@ -157,6 +172,7 @@ CONFIG_UEVENT_HELPER_PATH="/sbin/hotplug"
 CONFIG_DEVTMPFS=y
 # CONFIG_SUNXI_RSB is not set
 CONFIG_BLK_DEV_SD=y
+CONFIG_VETH=y
 # CONFIG_NET_VENDOR_ALLWINNER is not set
 CONFIG_MDIO_SUN4I=y
 CONFIG_USB_USBNET=y
@@ -254,6 +270,7 @@ CONFIG_ANDROID=y
 CONFIG_EXT4_FS=y
 # CONFIG_DNOTIFY is not set
 CONFIG_FUSE_FS=y
+CONFIG_OVERLAY_FS=y
 CONFIG_MSDOS_FS=y
 CONFIG_VFAT_FS=y
 CONFIG_TMPFS=y
```

### Adding Docker-Related Packages

```text
diff --git a/buildroot-202205/configs/sun8iw11p1_hf_defconfig b/buildroot-202205/configs/sun8iw11p1_hf_defconfig
index 9b348062..6501081c 100644
--- a/buildroot-202205/configs/sun8iw11p1_hf_defconfig
+++ b/buildroot-202205/configs/sun8iw11p1_hf_defconfig
@@ -34,7 +34,6 @@ BR2_PACKAGE_KEYPAD_GUI=y
 BR2_PACKAGE_OPENGL_GUI=y
 BR2_PACKAGE_BROWSER_GUI=y
 BR2_PACKAGE_BACKLIGHT_GUI=y
-BR2_PACKAGE_MATRIX_BROWSER=n
 BR2_PACKAGE_BOOKS_GUI=y
 BR2_PACKAGE_WATCHDOG_GUI=y
 BR2_PACKAGE_ALSA_UTILS=y
@@ -98,7 +97,7 @@ BR2_PACKAGE_ETHTOOL=y
 BR2_PACKAGE_HOSTAPD=y
 BR2_PACKAGE_IPERF3=y
 BR2_PACKAGE_IPROUTE2=y
-BR2_PACKAGE_IPTABLES=y
+BR2_PACKAGE_IPTABLES_NFTABLES=y
 BR2_PACKAGE_IW=y
 BR2_PACKAGE_LIGHTTPD=y
 BR2_PACKAGE_LIGHTTPD_PCRE=y
@@ -121,6 +120,8 @@ BR2_PACKAGE_WPA_SUPPLICANT_WPA_CLIENT_SO=y
 BR2_PACKAGE_WPA_SUPPLICANT_PASSPHRASE=y
 BR2_PACKAGE_WPA_SUPPLICANT_DBUS=y
 BR2_PACKAGE_WPA_SUPPLICANT_DBUS_INTROSPECTION=y
+BR2_PACKAGE_DOCKER_CLI=y
+BR2_PACKAGE_DOCKER_ENGINE=y
 BR2_PACKAGE_SWUPDATE=y
 SWUPDATE_CONFIG_MTD=y
 SWUPDATE_CONFIG_UBIVOL=y
```

### III. Expanding the rootfs Partition

Loading a Docker image requires a relatively large user space, so allocate a larger storage area for rootfs here.

#### 1. Modifying the Partition Table

```text
diff --git a/device/config/chips/a40i_h/configs/OKA40i-C/buildroot/sys_partition.fex b/device/config/chips/a40i_h/configs/OKA40i-C/buildroot/sys_partition.fex
index e1fc8de8..6c696d3b 100755
--- a/device/config/chips/a40i_h/configs/OKA40i-C/buildroot/sys_partition.fex
+++ b/device/config/chips/a40i_h/configs/OKA40i-C/buildroot/sys_partition.fex
@@ -60,16 +60,16 @@ size = 16384
 [partition]
     name         = rootfsA
     ;size         = 524288
-    size         = 786432 
+    size         = 8388608 
     downloadfile = "rootfs.fex"
     user_type    = 0x8000

-[partition]
-    name         = rootfsB
+;[partition]
+;    name         = rootfsB
;size         = 524288
-    size         = 786432
-    downloadfile = "rootfs.fex"
-    user_type    = 0x8000
+ ;   size         = 786432
+  ;  downloadfile = "rootfs.fex"
+   ; user_type    = 0x8000

[partition]
name         = private
diff --git a/platform/Makefile b/platform/Makefile
index f1d0820e..7cae95ea 120000
--- a/platform/Makefile
+++ b/platform/Makefile
@@ -1 +1 @@
-/home/forlinx/work/pack/linux5.10/R/OKA40i-linux-sdk/build/Makefile
\ No newline at end of file
+/home/forlinx/work/OKA40i-linux-sdk/build/Makefile
\ No newline at end of file
```

#### 2. Adding the resizefs Tool

Select `BR2_PACKAGE_E2FSPROGS_RESIZE2FS=y` in Buildroot to build this tool into the file system.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-deploy-docker-container/1774919271510_49671f1a_c3a8_4bb7_96c6_306906de0cd3.png)

#### 3. Adding the Space Expansion Script

Place `S99rootfs_resize` in `OKA40i-linux-sdk/buildroot/config/buildroot/custom/etc/init.d` and grant execute permission.

```text
#!/bin/sh

case "$1" in
start)
# Using the fixed by-name path is safest because it automatically points to the correct mmcblk0pX
if [ -x /sbin/resize2fs ]; then
echo "Auto resizing rootfs to fill 4GB partition..."
/sbin/resize2fs /dev/by-name/rootfsA
fi
;;
stop)
;;
*)
exit 0
;;
esac
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-deploy-docker-container/1774921001945_33dab489_b247_4ce7_b81e_b0d34ac7aeb8.png)

## Testing

### Deploying the Docker Environment

First adjust the current system time with the `date` command.

```text
[root@Tina5 /run/media/sda1]# date -s "2025-12-15 09: 30: 00"
Mon Dec 15 09: 30: 00 UTC 2025
```

Configure the network environment.

```text
[root@Tina5 /run/media/sda1]# ifconfig eth0 172.20.2.142
[root@Tina5 /run/media/sda1]# route add default gw 172.20.2.254
[root@Tina5 /run/media/sda1]# echo "nameserver 222.222.202.202" > /etc/resolv.conf  
[root@Tina5 /run/media/sda1]# ping www.baidu.com
PING www.baidu.com (220.181.111.1): 56 data bytes
64 bytes from 220.181.111.1: seq=0 ttl=53 time=9.119 ms
64 bytes from 220.181.111.1: seq=1 ttl=53 time=9.005 ms
64 bytes from 220.181.111.1: seq=2 ttl=53 time=8.035 ms
^C
--- www.baidu.com ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip min/avg/max = 8.035/8.719/9.119 ms
```

Load the image.

```text
[root@Tina5 /run/media/sda1]# docker load -i library_ubuntu_20.04_arm32v7.tar 
a4d89bc79ac4: Loading layer [==================================================>]  53.38MB/53.38MB
Loaded image: ubuntu: 20.04
[root@Tina5 /run/media/sda1]# docker images 
REPOSITORY   TAG       IMAGE ID       CREATED                  SIZE
ubuntu       20.04     c81ecbbfc239   Less than a second ago   51MB
```

Create the container.

```text
[root@Tina5 /run/media/sda1]# docker images
REPOSITORY   TAG       IMAGE ID       CREATED        SIZE
ubuntu       20.04     c81ecbbfc239   8 months ago   51MB
[root@Tina5 /run/media/sda1]# docker run -it c81ecbbfc239 /bin/bash
root@23952c9d2ccf:/# cat /etc/os-release 
NAME="Ubuntu"
VERSION="20.04.6 LTS (Focal Fossa)"
ID=ubuntu
ID_LIKE=debian
PRETTY_NAME="Ubuntu 20.04.6 LTS"
VERSION_ID="20.04"
HOME_URL="https://www.ubuntu.com/"
SUPPORT_URL="https://help.ubuntu.com/"
BUG_REPORT_URL="https://bugs.launchpad.net/ubuntu/"
PRIVACY_POLICY_URL="https://www.ubuntu.com/legal/terms-and-policies/privacy-policy"
VERSION_CODENAME=focal
UBUNTU_CODENAME=focal
```

You are now in the Ubuntu 20.04.6 environment.

Verify that Ubuntu is running properly with `apt-get`.

```text
root@23952c9d2ccf:/# apt-get update
Get: 1 http://ports.ubuntu.com/ubuntu-ports focal InRelease [265 kB]
Get: 2 http://ports.ubuntu.com/ubuntu-ports focal-updates InRelease [128 kB]
Get: 3 http://ports.ubuntu.com/ubuntu-ports focal-backports InRelease [128 kB]
Get: 4 http://ports.ubuntu.com/ubuntu-ports focal-security InRelease [128 kB]
Get: 5 http://ports.ubuntu.com/ubuntu-ports focal/multiverse armhf Packages [141 kB]
Get: 6 http://ports.ubuntu.com/ubuntu-ports focal/restricted armhf Packages [10.8 kB]
Get: 7 http://ports.ubuntu.com/ubuntu-ports focal/main armhf Packages [1227 kB]
Get: 8 http://ports.ubuntu.com/ubuntu-ports focal/universe armhf Packages [10.9 MB]
Get: 9 http://ports.ubuntu.com/ubuntu-ports focal-updates/multiverse armhf Packages [10.7 kB]                                                       
Get: 10 http://ports.ubuntu.com/ubuntu-ports focal-updates/main armhf Packages [2224 kB]                                                            
Get: 11 http://ports.ubuntu.com/ubuntu-ports focal-updates/restricted armhf Packages [26.6 kB]                                                      
Get: 12 http://ports.ubuntu.com/ubuntu-ports focal-updates/universe armhf Packages [1275 kB]                                                        
Get: 13 http://ports.ubuntu.com/ubuntu-ports focal-backports/universe armhf Packages [27.8 kB]                                                      
Get: 14 http://ports.ubuntu.com/ubuntu-ports focal-backports/main armhf Packages [54.7 kB]                                                          
Get: 15 http://ports.ubuntu.com/ubuntu-ports focal-security/multiverse armhf Packages [6243 B]                                                      
Get: 16 http://ports.ubuntu.com/ubuntu-ports focal-security/restricted armhf Packages [26.1 kB]                                                     
Get: 17 http://ports.ubuntu.com/ubuntu-ports focal-security/main armhf Packages [1858 kB]                                                           
Get: 18 http://ports.ubuntu.com/ubuntu-ports focal-security/universe armhf Packages [995 kB]                                                        
Fetched 19.5 MB in 14s (1420 kB/s)                                                                                                                 
Reading package lists... Done
root@23952c9d2ccf:/# apt install -y iputils-ping net-tools
Reading package lists... Done
Building dependency tree       
Reading state information... Done
The following additional packages will be installed:
  libcap2 libcap2-bin libpam-cap
The following NEW packages will be installed:
  iputils-ping libcap2 libcap2-bin libpam-cap net-tools
0 upgraded, 5 newly installed, 0 to remove and 5 not upgraded.
Need to get 264 kB of archives.
After this operation, 887 kB of additional disk space will be used.
Get: 1 http://ports.ubuntu.com/ubuntu-ports focal-updates/main armhf libcap2 armhf 1: 2.32-1ubuntu0.2 [13.9 kB]
Get: 2 http://ports.ubuntu.com/ubuntu-ports focal-updates/main armhf libcap2-bin armhf 1: 2.32-1ubuntu0.2 [25.2 kB]
Get: 3 http://ports.ubuntu.com/ubuntu-ports focal-updates/main armhf iputils-ping armhf 3: 20190709-3ubuntu1 [39.3 kB]
Get: 4 http://ports.ubuntu.com/ubuntu-ports focal-updates/main armhf libpam-cap armhf 1: 2.32-1ubuntu0.2 [7576 B]
Get: 5 http://ports.ubuntu.com/ubuntu-ports focal-updates/main armhf net-tools armhf 1.60+git20180626.aebd88e-1ubuntu1.3 [178 kB]
Fetched 264 kB in 2s (122 kB/s)   
debconf: delaying package configuration, since apt-utils is not installed
Selecting previously unselected package libcap2: armhf.
(Reading database ... 4118 files and directories currently installed.)
Preparing to unpack .../libcap2_1%3a2.32-1ubuntu0.2_armhf.deb ...
Unpacking libcap2: armhf (1: 2.32-1ubuntu0.2) ...
Selecting previously unselected package libcap2-bin.
Preparing to unpack .../libcap2-bin_1%3a2.32-1ubuntu0.2_armhf.deb ...
Unpacking libcap2-bin (1: 2.32-1ubuntu0.2) ...
Selecting previously unselected package iputils-ping.
Preparing to unpack .../iputils-ping_3%3a20190709-3ubuntu1_armhf.deb ...
Unpacking iputils-ping (3: 20190709-3ubuntu1) ...
Selecting previously unselected package libpam-cap: armhf.
Preparing to unpack .../libpam-cap_1%3a2.32-1ubuntu0.2_armhf.deb ...
Unpacking libpam-cap: armhf (1: 2.32-1ubuntu0.2) ...
Selecting previously unselected package net-tools.
Preparing to unpack .../net-tools_1.60+git20180626.aebd88e-1ubuntu1.3_armhf.deb ...
Unpacking net-tools (1.60+git20180626.aebd88e-1ubuntu1.3) ...
Setting up net-tools (1.60+git20180626.aebd88e-1ubuntu1.3) ...
Setting up libcap2: armhf (1: 2.32-1ubuntu0.2) ...
Setting up libcap2-bin (1: 2.32-1ubuntu0.2) ...
Setting up libpam-cap: armhf (1: 2.32-1ubuntu0.2) ...
debconf: unable to initialize frontend: Dialog
debconf: (No usable dialog-like program is installed, so the dialog based frontend cannot be used. at /usr/share/perl5/Debconf/FrontEnd/Dialog.pm line 76.)
debconf: falling back to frontend: Readline
debconf: unable to initialize frontend: Readline
debconf: (Can't locate Term/ReadLine.pm in @INC (you may need to install the Term::ReadLine module) (@INC contains: /etc/perl /usr/local/lib/arm-linux-gnueabihf/perl/5.30.0 /usr/local/share/perl/5.30.0 /usr/lib/arm-linux-gnueabihf/perl5/5.30 /usr/share/perl5 /usr/lib/arm-linux-gnueabihf/perl/5.30 /usr/share/perl/5.30 /usr/local/lib/site_perl /usr/lib/arm-linux-gnueabihf/perl-base) at /usr/share/perl5/Debconf/FrontEnd/Readline.pm line 7.)
debconf: falling back to frontend: Teletype
Setting up iputils-ping (3: 20190709-3ubuntu1) ...
Failed to set capabilities on file `/bin/ping' (Operation not supported)
The value of the capability argument is not permitted for a file. Or the file is not a regular (non-symlink) file
Setcap failed on /bin/ping, falling back to setuid
Processing triggers for libc-bin (2.31-0ubuntu9.17) ...
root@23952c9d2ccf:/# ping www.baidu.com
PING www.a.shifen.com (220.181.111.1) 56(84) bytes of data.
64 bytes from 220.181.111.1 (220.181.111.1): icmp_seq=1 ttl=52 time=9.10 ms
64 bytes from 220.181.111.1 (220.181.111.1): icmp_seq=2 ttl=52 time=8.01 ms
64 bytes from 220.181.111.1 (220.181.111.1): icmp_seq=3 ttl=52 time=8.82 ms
^C
--- www.a.shifen.com ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2002ms
rtt min/avg/max/mdev = 8.008/8.643/9.101/0.463 ms
root@23952c9d2ccf:/# ifconfig
eth0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 172.17.0.2  netmask 255.255.0.0  broadcast 172.17.255.255
        ether 02: 42: ac: 11: 00: 02  txqueuelen 0  (Ethernet)
        RX packets 13721  bytes 20652634 (20.6 MB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 5204  bytes 399092 (399.0 KB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0

lo: flags=73<UP,LOOPBACK,RUNNING>  mtu 65536
inet 127.0.0.1  netmask 255.0.0.0
loop  txqueuelen 1000  (Local Loopback)
RX packets 0  bytes 0 (0.0 B)
RX errors 0  dropped 0  overruns 0  frame 0
TX packets 0  bytes 0 (0.0 B)
TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0
```

After verification, exit the container directly with `exit`. To enter it again later, use `exec`.

```text
[root@Tina5 /run/media/sda1]# docker ps -a
CONTAINER ID   IMAGE          COMMAND       CREATED         STATUS                     PORTS     NAMES
23952c9d2ccf   c81ecbbfc239   "/bin/bash"   3 minutes ago   Exited (0) 2 seconds ago             laughing_jang
[root@Tina5 /run/media/sda1]# docker start 23952c9d2ccf
23952c9d2ccf
[root@Tina5 /run/media/sda1]# docker exec -it 23952c9d2ccf /bin/bash
root@23952c9d2ccf:/#
```
