# OKMX6ULx Linux 4.1.15 Bluetooth BLE Mode: Data Transfer Between Bluetooth and Mobile Phone

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/10/2026 | V1.0 | Initial Version |

## Overview

This document uses the Linux 4.1.15 image on the OKMX6ULL-S development board for testing and verification. It implements Bluetooth BLE mode, allowing a mobile app to connect over Bluetooth for data transfer.

## 1. Checking Environment Compatibility

Confirm the BlueZ version (any 5.x version works).

```text
$ bluetoothctl --version
```

Confirm Python 2.7 and its dependencies.

```text
 $ python -V
 $ python -c 'import dbus, dbus.mainloop.glib; from gi.repository import GLib;print("ok")'
```

Start the BlueZ daemon.

```text
root@imx6ulevk:~# source /usr/bin/bt.sh
Starting bluetooth
bluetoothd
```

Confirm that the daemon is running.

```text
$ pgrep bluetoothd
```

## 2. Script Overview

The script mainly performs the following:

+ Registers a GATT application and an LE advertisement with BlueZ via **D-Bus**.
+ When the phone writes to the **RX characteristic**, the data is logged to `/root/ble_rx.log`.
+ When an external program writes data to the FIFO **`/root/ble_tx`**, it is pushed to the phone as a Notify on the **TX characteristic**.

Power on Bluetooth manually and set the alias (BlueZ 5 does not power on automatically; `Powered=True` must be set explicitly).

![](https://cdn.nlark.com/yuque/0/2026/png/67773916/1793086751000-08ef8520-4bb5-468c-a8a1-624e89593cc3.png)

The **TX flags** are **`notify`**, with a CCC descriptor.

The **RX flags** are **`write`** / **`write-without-response`**, without notify or descriptor.

Registrations are asynchronous: avoid blocking the main loop.

![](https://cdn.nlark.com/yuque/0/2026/png/67773916/1793086855804-c6e69f85-03ad-437e-a790-6c13535b5d5f.png)

**TX direction: FIFO + GLib I/O Watch**

Opening the FIFO with `O_NONBLOCK + O_RDONLY` does not block; reading when no data is available raises `OSError` (`EAGAIN`), so use `try/except` to treat it as an idle loop.

When data is available, call `tx.send(d)`, which triggers `PropertiesChanged` and makes BlueZ push a Notify to the phone.

If the phone has not subscribed (`notifying=False`), `send()` prints "drop" and returns False — this is the packet-drop policy; no buffering is performed.

![](https://cdn.nlark.com/yuque/0/2026/png/67773916/1793087054476-8ed51872-1260-49dd-b391-12a87fc069be.png)

**Phone writes RX → **`**WriteValue**`** → **`**log_rx**`** → appended to **`**/root/ble_rx.log**`**.**

![](https://cdn.nlark.com/yuque/0/2026/png/67773916/1793087279534-0f1dfed5-ed45-4e42-af52-74a2dab8f505.png)

## 3. Deployment Steps

### 3.1 Creating the Directory and Saving the Scripts

Save `nus.py` and `start_ble.sh` below in the `/root/ble/` directory.

```text
$ mkdir -p /root/ble
```

[nus.py](https://forlinx-book.yuque.com/attachments/yuque/0/2026/py/67773916/1793087789194-05402136-e635-4223-aef4-b4de80b0098f.py)

[start_ble.sh](https://forlinx-book.yuque.com/attachments/yuque/0/2026/sh/67773916/1793087789405-7ce5cae9-f088-440f-b685-2512bb357ace.sh)

### 3.2 Adding Execute Permission

```text
$ chmod +x /root/ble/start_ble.sh
```

### 3.3 Starting the One-Click Startup Script

```text
$ sh /root/ble/start_ble.sh
```

After starting the one-click script normally, the development board and the phone can transfer data over Bluetooth.

### 3.4 Steps After Reboot

After rebooting the board, Bluetooth "disappears" and the link does not start automatically. The required order is: `bluetoothd` running → `hci0 up` → run `nus.py` again.

After starting the BlueZ daemon, run `sh /root/ble/start_ble.sh` directly; the script automatically performs the steps above.

This script also generates the data log file and the runtime log file.

![](https://cdn.nlark.com/yuque/0/2026/png/67773916/1793088009620-becb7fc1-2149-4383-89e6-f3e11434a570.png)

## 4. Usage Demo

### 4.1 Finding Bluetooth and Connecting

![](https://cdn.nlark.com/yuque/0/2026/png/67773916/1793088304740-db85088b-47a6-4e2d-8c52-6a9f074a1545.png)

![](https://cdn.nlark.com/yuque/0/2026/png/67773916/1793088382983-be726ac4-e2cd-432c-aca9-56837ace3c95.png)

### 4.2 Subscribing to the Service in the Bluetooth App and Setting the Desired Send/Receive Format

![](https://cdn.nlark.com/yuque/0/2026/png/67773916/1793088601396-7a68cebc-16f3-4d87-a3f0-3c5b04b26821.png)

### 4.3 Command-Line Testing

#### 4.3.1 Sending Data from the Board to the Phone

```text
 $ echo "hello from 6ull" > /root/ble_tx
```

![](https://cdn.nlark.com/yuque/0/2026/png/67773916/1793089956774-e68d5f99-be4a-458d-8e9a-a521a0665373.png)

#### 4.3.2 Sending Data from the Phone to the Board

![](https://cdn.nlark.com/yuque/0/2026/png/67773916/1793088790705-65c51dd5-121e-405d-8179-9d90fd513c54.png)

Check with the following command:

```text
$ cat /root/ble_rx.log
```

#### 4.3.3 Command to View Logs

The log records both sent and received data.

```text
$ cat /root/ble.log
```

![](https://cdn.nlark.com/yuque/0/2026/png/67773916/1793089015415-7853ad26-8a96-409a-8b46-3bbddc0c4272.png)

## 5. File List

| File | Purpose |
| --- | --- |
| /root/ble/nus.py | Main NUS service program |
| /root/ble/start_ble.sh | One-click recovery/startup script |
| /root/ble_tx | FIFO; writing here sends data to the phone |
| /root/ble_rx.log | Receive log (created when data is received) |
| /root/ble.log | Runtime log (service and advertising status) |
