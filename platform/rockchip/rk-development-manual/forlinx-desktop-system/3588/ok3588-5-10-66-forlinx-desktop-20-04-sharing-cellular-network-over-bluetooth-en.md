# OK3588 5.10.66 Forlinx Desktop 20.04 Sharing Cellular Network over Bluetooth

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/06/2025 | V1.0 | Initial release |


## Overview

This manual is for users debugging the Bluetooth Network Encapsulation Protocol (BNEP) and describes how to access the internet through a phone's Bluetooth connection on the OK3588-C development board.

## 1. Workflow

Bluetooth tethering relies on the BNEP driver to create a `bnep` network interface. The BNEP driver is already built into the default OK3588 kernel, so no `defconfig` changes are needed. Just perform the following steps:

1. Pair with the phone over Bluetooth and enable Bluetooth tethering on the phone.
2. Check whether NetworkManager controls the `bnep` interface.
3. Add the `bnep` interface to NetworkManager's managed list and activate its connection.

## 2. Procedure

### 2.1 Connecting the Bluetooth Device

```text
# Open bluetoothctl
root@ok3588:~# bluetoothctl
Agent registered

[bluetooth]# power on

# Scan for devices
[bluetooth]# scan on
Discovery started
[CHG] Controller E8:FB:1C:B3:E1:27 Discovering: yes

# Stop scanning after a while
[bluetooth]# scan off

# List devices
[bluetooth]# devices
Device 18:1E:A3:50:D9:1D 18-1E-A3-50-D9-1D
Device CC:4D:75:D6:BC:18 SMI-M14
Device 12:A5:01:08:84:02 12-A5-01-08-84-02
Device 44:C7:FC:CD:E1:8F kunle11111111
Device B4:A5:AC:EA:AC:88 OPPO Reno3 Pro 5G
Device 04:7A:0B:B4:0B:28 04-7A-0B-B4-0B-28
Device 7A:04:78:DC:F1:DD 7A-04-78-DC-F1-DD
Device 7A:B7:FB:CA:1A:C6 7A-B7-FB-CA-1A-C6
Device 74:38:22:91:0D:AF Customer Service Phone
Device 55:12:D1:40:95:3F 55-12-D1-40-95-3F

# Pair with the device
[bluetooth]# pair 74:38:22:91:0D:AF
Attempting to pair with 74:38:22:91:0D:AF
[CHG] Device 74:38:22:91:0D:AF Connected: yes
Request confirmation
[agent] Confirm passkey 156134 (yes/no): yes

[Customer Service Phone]# trust 74:38:22:91:0D:AF
[CHG] Device 74:38:22:91:0D:AF Trusted: yes
Changing 74:38:22:91:0D:AF trust succeeded

# Reconnect
[bluetooth]# connect 74:38:22:91:0D:AF
Attempting to connect to 74:38:22:91:0D:AF
[CHG] Device 74:38:22:91:0D:AF Connected: yes
Connection successful
[CHG] Device 74:38:22:91:0D:AF ServicesResolved: yes
[CHG] Device 74:38:22:91:0D:AF UUIDs: 00001105-0000-1000-8000-00805f9b34fb
... (additional UUID entries omitted) ...
[Customer Service Phone]# exit
```text
Then open **Settings → Personal Hotspot → Bluetooth Tethering** on the phone and turn it on.

### 2.2 Checking the Connection Configuration

Not all network connections are managed by NetworkManager, so check with `nmcli`:

```text
# Show connections
root@ok3588:~# nmcli conn show
NAME                      UUID                                  TYPE       DEVICE
eth0                      c1a3d6a5-62ba-44a5-9084-bb336a592d38  ethernet   eth0
Wired connection 1        8dc1fc6e-a964-3f4e-9138-068155f1bcf1  ethernet   --
Wired connection 2        8337590c-65be-3372-8f0a-95217f50efe9  ethernet   --
Customer Service Phone Network  f0d23ba1-8d31-4430-b4c6-b069b661cef2  bluetooth  --

# Show device status
root@ok3588:~# nmcli device
DEVICE             TYPE      STATE         CONNECTION
eth0               ethernet  connected     eth0
mlan0              wifi      disconnected  --
eth1               ethernet  unavailable   --
docker0            bridge    unmanaged     --
74:38:22:91:0D:AF  bt        unmanaged     --
can0               can       unmanaged     --
can1               can       unmanaged     --
lo                 loopback  unmanaged     --
mmlan0             wifi      unmanaged     --
muap0              wifi      unmanaged     --
mwfd0              wifi      unmanaged     --
uap0               wifi      unmanaged     --
wfd0               wifi      unmanaged     --
p2p-dev-mlan0      wifi-p2p  unmanaged     --

# Show configuration
root@ok3588:~# cat /etc/NetworkManager/conf.d/allow-ethernet.conf
[keyfile]
unmanaged-devices=*,except:interface-name:mlan0;except:type:gsm,except:type:cdma,except:type:ethernet
```text
These three commands show that:

1. The `bluetoothd` service created the connection entry automatically.
2. The `bt` device is not managed by NetworkManager.
3. The `keyfile` section of the NetworkManager configuration does not exclude `bt` devices.

### 2.3 Adding the bt Exception and Activating the Interface

In the NetworkManager `keyfile` section, `unmanaged-devices=*` adds all interfaces to the unmanaged list, while `except` removes specific devices from that list (i.e., hands them to NetworkManager). Add `,except:type:bt` at the end of `allow-ethernet.conf`:

```text
root@ok3588:~# vim /etc/NetworkManager/conf.d/allow-ethernet.conf
[keyfile]
unmanaged-devices=*,except:interface-name:mlan0;except:type:gsm,except:type:cdma,except:type:ethernet,except:type:bt

# Restart the network service
root@ok3588:~# systemctl restart NetworkManager

# Check status
root@ok3588:~# nmcli device
DEVICE             TYPE      STATE         CONNECTION
eth0               ethernet  connected     eth0
74:38:22:91:0D:AF  bt        disconnected  --
mlan0              wifi      disconnected  --
eth1               ethernet  unavailable   --
docker0            bridge    unmanaged     --
can0               can       unmanaged     --
can1               can       unmanaged     --
lo                 loopback  unmanaged     --
mmlan0             wifi      unmanaged     --
muap0              wifi      unmanaged     --
mwfd0              wifi      unmanaged     --
uap0               wifi      unmanaged     --
wfd0               wifi      unmanaged     --
p2p-dev-mlan0      wifi-p2p  unmanaged     --

# Activate the connection
root@ok3588:~# nmcli conn up f0d23ba1-8d31-4430-b4c6-b069b661cef2
Connection successfully activated (D-Bus active path: /org/freedesktop/NetworkManager/ActiveConnection/4)

# Test
root@ok3588:~# ping www.baidu.com -I bnep0
PING www.a.shifen.com (220.181.111.232) from 192.168.44.186 bnep0: 56(84) bytes of data.
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=1 ttl=51 time=321 ms
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=2 ttl=51 time=28.4 ms
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=3 ttl=51 time=68.9 ms
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=4 ttl=51 time=79.1 ms
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=5 ttl=51 time=72.3 ms
```text
