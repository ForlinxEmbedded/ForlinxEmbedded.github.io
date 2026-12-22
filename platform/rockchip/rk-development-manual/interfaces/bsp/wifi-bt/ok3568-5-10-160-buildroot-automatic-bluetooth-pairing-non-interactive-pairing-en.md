# OK3568 5.10.160 Buildroot Automatic Bluetooth Pairing (Non-interactive Pairing)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/05/2025 | V1.0 | Initial release |

## Overview

In some user scenarios, the board has no interactive interface; the usual Bluetooth connection method requires the interactive bluetoothctl interface. This article uses the bt-agent tool in bluez-tools to skip interaction and complete pairing directly.

# 1. Interactive Bluetooth Pairing
## 1.1 Standard Interactive Pairing
Manually confirm the PIN code; the connection is established after interaction.

```c
root@OK3568-buildroot:~# bluetoothctl
Agent registered
[CHG] Controller E8:FB:1C:67:39:DA Pairable: yes
[bluetooth]# power on
Changing power on succeeded
[bluetooth]# pairable on
Changing pairable on succeeded
[bluetooth]# discoverable on	// Configure the device as discoverable
Changing discoverable on succeeded
[CHG] Controller E8:FB:1C:67:39:DA Discoverable: yes
[NEW] Device 30:BB:7D:65:CF:8E opycfpo
Request confirmation
[agent] Confirm passkey 999513 (yes/no): yes  // Confirm the PIN when the phone initiates a connection and allow pairing
```

## 1.2 Setting the Agent to NoInputNoOutput
Skips the pairing step, but device registration still requires interaction.

```c
[bluetooth]# agent off
Agent unregistered
[CHG] Controller E8:FB:1C:67:39:DA Pairable: no
[bluetooth]# agent NoInputNoOutput
Agent registered
[CHG] Controller E8:FB:1C:67:39:DA Pairable: yes
[bluetooth]# discoverable on
Changing discoverable on succeeded
[CHG] Controller E8:FB:1C:67:39:DA Discoverable: yes
[NEW] Device 30:BB:7D:65:CF:8E opycfpo
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 00001112-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E Modalias: bluetooth:v001Dp0000d0000
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 00001105-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 0000110a-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 0000110c-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 0000110e-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 00001112-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 00001115-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 00001116-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 0000111f-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 0000112f-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 00001132-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 00001200-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 00001800-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 00001801-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 0000aa15-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: 0000afaf-0000-1000-8000-00805f9b34fb
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: a49eaa15-cb06-495c-9f4f-bb80a90cdf00
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: a49ecc15-cb06-495c-9f4f-bb80a90cdf00
[CHG] Device 30:BB:7D:65:CF:8E UUIDs: a49eee15-cb06-495c-9f4f-bb80a90cdf00
[CHG] Device 30:BB:7D:65:CF:8E ServicesResolved: yes
[CHG] Device 30:BB:7D:65:CF:8E Paired: yes	// Pairing succeeded
Authorize service
[agent] Authorize service 00001108-0000-1000-8000-00805f9b34fb (yes/no):  // Device registration interaction is still required
```

## 1.3 Using bt-agent to Configure NoInputNoOutput
Skips all interaction for both pairing and device registration.

```c
root@OK3568-buildroot:~# bt-agent --capability=NoInputNoOutput &
root@OK3568-buildroot:~# bluetoothctl paired-devices
Device 30:BB:7D:65:CF:8E opycfpo
root@OK3568-buildroot:~# bluetoothctl remove 30:BB:7D:65:CF:8E
[DEL] Device 30:BB:7D:65:CF:8E opycfpo
Device has been removed
root@OK3568-buildroot:~# bluetoothctl discoverable on    
```

## Final Result
[Yuque card (click the link to view)](https://www.yuque.com/docs/220843203#M5huv)

[Yuque card (click the link to view)](https://www.yuque.com/docs/220843203#x60XV)

# 4. Frequently Asked Questions
## Q: Bluetooth connection fails after configuring with bt-agent
A: With the bt-agent method, after the phone has paired with the BT module and then unpairs on the phone side, the board still retains the pairing information, so the connection will fail.

Check the paired device list on the board with `bluetoothctl paired-devices` and remove the device with `bluetoothctl remove XX:XX:XX:XX`, then try connecting again.

## Q: How to Obtain the bt-agent Tool
A: It is part of the bluez-tools package. For Buildroot, enable it in the Buildroot configuration; on Ubuntu, run apt-get install bluez-tools.

# 3. Reference Demo for Bluetooth Pairing in a C Application
[bluetooth_demo.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45387297/1747971561340-928b15ac-7188-49cb-b2c5-caa37efec4bb.zip)

The application supports both central and peripheral roles. Two OK3568 development boards were used for testing, with the following results:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/wifi-bt/ok3568-5-10-160-buildroot-automatic-bluetooth-pairing-non-interactive-pairing-en/1747971571666_e2bdf16c_fa62_4c26_986e_cc0e70855971.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/wifi-bt/ok3568-5-10-160-buildroot-automatic-bluetooth-pairing-non-interactive-pairing-en/1747971576732_491f5a2e_6445_4df0_9133_123a8538037c.png)

This method has the application client actively initiate a connection request; the pairing step can also be skipped.

## RK BT-API Introduction
If the above methods do not fit your use case, you can refer to the BT API files provided by Rockchip.
[Rockchip_Developer_Guide_DeviceIo_Bluetooth_CN.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2025/pdf/45387297/1747971723578-86a0bca9-99bc-4459-bc04-845d6cbbf488.pdf)
