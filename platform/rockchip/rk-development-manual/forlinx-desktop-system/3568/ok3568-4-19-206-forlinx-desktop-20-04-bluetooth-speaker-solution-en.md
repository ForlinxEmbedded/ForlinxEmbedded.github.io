# OK3568 4.19.206 Forlinx Desktop 20.04 Bluetooth Speaker Solution

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 15/12/2025 | V1.0 | Initial release |


## Overview

This manual configures the OK3568 development board as a Bluetooth speaker that works as soon as a phone connects.

## Requirements

The customer wants to connect a phone to the board over Bluetooth and play audio through the board.

## Default Board Behavior

1. The board uses the AW-CM358 Wi-Fi + Bluetooth module with the BT baud rate set to 115200. Bluetooth audio playback is choppy with pop-like noise, and the debug console is flooded with messages:

![](https://cdn.nlark.com/yuque/0/2025/png/45387297/1765764451155-039f50cf-d3eb-497a-a33c-2b4e02697023.png)

2. Bluetooth is configured interactively with `bluetoothctl`: power on, pair, connect, and confirm the passkey:

```text
forlinx@ok3568:~$ bluetoothctl
Agent registered
[CHG] Controller 28:D0:43:15:71:2C Pairable: yes
[bluetooth]# pairable on
Changing pairable on succeeded
[bluetooth]# discoverable on
Changing discoverable on succeeded
[bluetooth]# agent on
Agent is already registered
[bluetooth]# default-agent
Default agent request successful
[bluetooth]# discoverable on
Changing discoverable on succeeded   # The phone can now scan for the OK3568 Bluetooth device
Request confirmation
[agent] Confirm passkey 030384 (yes/no): yes
[CHG] Device 30:BB:7D:65:CF:8E Connected: yes
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 00001105-0000-1000-8000-00805f9b34fb
... (repeated UUID and service authorization lines omitted) ...
[CHG] Device 30:BB:7D:65:CF:8E ServicesResolved: yes
[CHG] Device 30:BB:7D:65:CF:8E Paired: yes
Authorize service
[agent] Authorize service 00001108-0000-1000-8000-00805f9b34fb (yes/no): yes
Authorize service
[agent] Authorize service 0000110d-0000-1000-8000-00805f9b34fb (yes/no): yes
... (additional UUID lines omitted) ...
[opycfpo]#
```text
To implement a plug-and-play Bluetooth speaker, these two issues must be resolved.

## 1. Changing the Bluetooth Baud Rate (Fixes Choppy Playback)

```text
# The following commands must be run as root; normal users get a permission error
hciconfig hci0 up
hciconfig
hcitool -i hci0 cmd 0x3f 0x0009 0xc0 0xc6 0x2d 0x00
# 0xc0 0xc6 0x2d 0x00 encodes the baud rate
# Command 0x3f is vendor-defined and differs between modules; here it is for AW-CM358.
# For other modules, contact the vendor for the baud-rate change method.
# This command takes effect once; to make it permanent, add it to a boot startup script.
# Whether it can be permanently written into the module also depends on the vendor; AW-CM358 cannot.
killall hciattach
hciattach /dev/ttyS8 any -s 3000000 3000000 flow
# The system's default setting is in /etc/bluetooth-setting.sh
# Change the default 115200 to 3000000
hciconfig hci0 up
hciconfig
```text
![](https://cdn.nlark.com/yuque/0/2025/png/45387297/1765764883254-ac6736c7-52a9-41ba-bc87-df83d45870b7.png)

`0xc0 0xc6 0x2d 0x00` encodes the baud rate in little-endian byte order:

![](https://cdn.nlark.com/yuque/0/2025/png/45387297/1765764851078-08aa7940-c29a-4159-96b0-62e8581487b1.png)

After changing the baud rate, reconnect Bluetooth and play music; audio now plays normally.

## 2. Configuring BT NoInputNoOutput (Removes Interactive Prompts)

```text
apt-get install bluez-tools # Install the tool
bt-agent --capability=NoInputNoOutput & # Run the agent service
bluetoothctl discoverable on # Make Bluetooth discoverable
```text
Forlinx Desktop uses `bt-agent` from `bluez-tools` to listen for and handle these events automatically:

![](https://cdn.nlark.com/yuque/0/2025/gif/45387297/1765767152216-84af0420-e46d-474c-a122-7906a1af04a7.gif)

[View the Yuque card](https://www.yuque.com/docs/248848134#Om8rF)

Test results: without an antenna, playback is smooth up to about 1.5 m; with an antenna attached, playback is smooth up to about 29 m.

![](https://cdn.nlark.com/yuque/0/2025/png/45387297/1765768476149-c44119e3-c367-4267-ab43-a072f1974db0.png)
