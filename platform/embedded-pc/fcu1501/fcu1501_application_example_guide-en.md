# Application Example Guide

Document classification: □ Top secret □ Secret □ Internal information ■ Open                                                                                                              

## Copyright 

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.   
Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.  
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

---

## 1. Serial Port

**Program Description**

**Executable name:** `tty_demo`

**Usage:**

```bash
./tty_demo <device> [options]
```

```text
device [-l databit] [-s] [-o] [-e] [-n] [-m] [-s] [-hw] [-b baudrate] [-t data time] [-L] [-v]
```

| Parameter | Meaning | Description |
|---|---|---|
| `device` | Device name | Serial device name, for example `ttymxc1` |
| `-l <databit>` | Data length | Supports 5, 6, 7, or 8 data bits |
| `-s` | Number of stop bits | Add `-s` for 2 stop bits; omit it for 1 stop bit |
| `-o` | Odd parity | Enables odd parity |
| `-e` | Even parity | Enables even parity |
| `-n` | No parity | Disables parity |
| `-m` | MARK parity | Enables MARK parity |
| `-s` | SPACE parity | Enables SPACE parity |
| `-hw` | Hardware flow control | Enables hardware flow control |
| `-b <baudrate>` | Baud rate | Demo supports 600 to 1,152,000 baud |
| `-t <data> <time>` | Transmit | Sends the `data` string periodically at the specified `time` interval |
| `-L` | Data loopback | Sends data received from the serial port back out through the same port |
| `-v` | Version | Displays the version number |

### 2. Test procedure

**Step 1: Build the demo program**

1. Copy the `tty_demo` application folder to a Linux VM with the appropriate board GCC toolchain installed. Refer to the corresponding *User Manual* for toolchain installation instructions.
2. Edit the Makefile in the `tty_demo` folder and add the GCC toolchain path.
3. Run `make` in the `tty_demo` folder:

   ```bash
   /tty_demo$ make
   ```

4. If the build completes without errors, the `tty_demo` executable is generated.
5. Copy the executable to the board, for example to `/home/root/`.

**Step 2: Test the demo program**

**Board-to-PC Serial Test**

1. Connect the board's serial port to a PC serial port.
2. Open a serial terminal application, for example:

   ![Serial terminal application](images_app_guide/fig_01.png)

3. Configure the serial terminal: 115200 baud, 8 data bits, 1 stop bit, odd parity.

   ![Serial port settings](images_app_guide/fig_02.png)

4. From the board console, change to the `/dev` directory and check the serial device names. Find the device name of the port under test from the board hardware schematic. For example, on the 3506 platform the port under test is `ttyS1`.
5. From the board console, change to `/home/root` and run `tty_demo`:

   ```bash
   cd /home/root
   ./tty_demo ttyS1 -l 8 -o -b 115200 -t aabbccddeeff 1
   ```

This matches the PC serial terminal settings and sends the input string once every 1 second.

Debug terminal output:

![Debug terminal output](images_app_guide/fig_03.png)

PC serial terminal output:

   ![PC serial terminal output](images_app_guide/fig_04.png)

6. For serial loopback, run:

   ```bash
   ./tty_demo ttyS1 -l 8 -o -b 115200 -L
   ```

This matches the PC serial terminal settings and sends data received from the serial tool back to it.

Debug terminal output:   ![Loopback debug terminal output](images_app_guide/fig_05.png)

   PC serial terminal output:

   ![Loopback PC serial terminal output](images_app_guide/fig_06.png)

---

## 2. Ethernet test

**Program Description**

**Executable name:** `net_demo`

**Usage:**

```bash
./net_demo [options]
```

```text
[-ip ip] [-p port] [-t] [-u] [-c] [-s listen_port] [-T data time] [-L] [-v]
```

| Parameter | Meaning | Description |
|---|---|---|
| `-ip <ip>` | Destination IP | Configures the destination IP address |
| `-p <port>` | Destination port | Configures the destination port |
| `-t` | TCP | Uses the TCP protocol |
| `-u` | UDP | Uses the UDP protocol |
| `-c` | Client | The device acts as a client |
| `-s <listen_port>` | Server | The device acts as a server |
| `-T <data> <time>` | Transmit data | After the connection is established, sends the `data` string at the specified `time` interval |
| `-L` | Data loopback | Sends data received from the Ethernet port back out through the same port |
| `-v` | Version | Displays the version number |

**Test Procedure**

**Step 1: Build the demo program**

1. Copy the `net_demo` application folder to a Linux VM with the appropriate board GCC toolchain installed. Refer to the corresponding *User Manual* for toolchain installation instructions.
2. Edit the Makefile in the `net_demo` folder and add the GCC toolchain path.
3. Run `make` in the `net_demo` folder:

   ```bash
   /net_demo$ make
   ```

4. If the build completes without errors, the `net_demo` executable is generated.
5. Copy the executable to the board, for example to `/home/root/`.

**Step 2: Test the demo program**

**Board as TCP Client**

1. Open a TCP/UDP test tool, create a service, and start it.

   ![Create a service in the TCP/UDP test tool](images_app_guide/fig_07.png)

   ![Start the service](images_app_guide/fig_08.png)

2. From the board console, change to `/home/root` and run `net_demo`:

   ```bash
   ./net_demo -ip 192.168.0.2 -p 1001 -t -c -L
   ```

   The device establishes a connection with the TCP/UDP test tool.

3. When the TCP/UDP test tool sends data, the device echoes it back.

   ![TCP client echo test](images_app_guide/fig_09.png)

   Device console output:

   ![TCP client device output](images_app_guide/fig_10.png)

**Board as TCP Server**

1. From the board console, change to `/home/root` and run `net_demo`:

   ```bash
   ./net_demo -ip 192.168.0.2 -t -s 1002 -L
   ```

   The device starts listening.

2. In the TCP/UDP test tool, create a connection and click Connect.

   ![TCP client connecting to the board](images_app_guide/fig_11.png)

3. Send data from the TCP/UDP test tool.

   ![Sending data as a TCP client](images_app_guide/fig_12.png)

   Device console output:

   ![TCP server device output](images_app_guide/fig_13.png)

**Board as UDP Client**

> Because UDP is connectionless, the UDP client must send data first so that the UDP server can bind to the client's IP address and port before the two can communicate. In practice, the UDP client sends an initial packet and a UDP monitoring tool is used to obtain the client's IP address and port. The TCP/UDP test tool is then configured with that IP address and port and connected, enabling data transmission and reception.

1. Open the TCP-UDP server management tool and configure it as shown.

   ![TCP-UDP server management tool settings](images_app_guide/fig_14.png)

   ![TCP-UDP server management tool settings (continued)](images_app_guide/fig_15.png)

2. From the board console, change to `/home/root` and run `net_demo`:

   ```bash
   ./net_demo -ip 192.168.0.2 -p 1001 -u -c -L
   ```

   ![Running the UDP client demo](images_app_guide/fig_16.png)

3. The TCP-UDP server management tool receives the UDP client's IP address and port.

   ![UDP client IP and port received](images_app_guide/fig_17.png)

4. Because this tool cannot send data manually, Wireshark packet capture was used to confirm transmission. Data transmission and reception was verified using the TCP/UDP test tool instead.

   ![Wireshark packet capture](images_app_guide/fig_18.png)

5. Open the TCP/UDP test tool and configure it as shown.

   ![TCP/UDP test tool settings](images_app_guide/fig_19.png)

6. After the connection is created, the test tool sends data and receives a reply from the board.

   ![UDP client sending and receiving data](images_app_guide/fig_20.png)

   Device console output:

   ![UDP client device output](images_app_guide/fig_21.png)

**Board as UDP Server**

1. From the board console, change to `/home/root` and run `net_demo`:

   ```bash
   ./net_demo -ip 192.168.0.2 -u -s 1002 -L
   ```

   ![Running the UDP server demo](images_app_guide/fig_22.png)

2. Open the TCP/UDP test tool and configure it as shown.

   ![TCP/UDP test tool settings for UDP server](images_app_guide/fig_23.png)

3. After the connection is created, send data.

   ![Sending data to the UDP server](images_app_guide/fig_24.png)

   Device console output:

   ![UDP server device output](images_app_guide/fig_25.png)

## 3. CAN test

**Program description**

**Executable name:** `can_demo`

**Usage:**

```bash
./can_demo <device> [options]
```

```text
device [-b baudrate] [-id id_numb] [-filt id mask] [-e] [-fd dbaudrate] [-t data time] [-l] [-L] [-v]
```

| Parameter | Meaning | Description |
|---|---|---|
| `device` | Device name | For example, `can0` |
| `-b <baudrate>` | Baud rate | Range: 5 kbps to 5 Mbps. For example, use `-b 250` for 250 kbps. |
| `-id <id_numb>` | CAN identifier | Sets the local device CAN ID |
| `-filt <id> <mask>` | ID filter | Sets the filter ID and filter mask |
| `-e` | Extended frame | Adds `-e` for extended frames; omit it for standard frames |
| `-fd <dbaudrate>` | Data baud rate | Valid only in CAN FD mode. In CAN FD mode the data byte baud rate differs from the frame baud rate and must be set separately. A data byte baud rate of 1 to 8 times the frame baud rate is recommended. |
| `-t <data> <time>` | Transmit data | Sends the `data` string at the specified `time` interval |
| `-l` | CAN loopback | Enables or disables the CAN loopback function |
| `-L` | Data loopback | Sends data received from the CAN port back out through the same port |
| `-v` | Version | Displays the version number |

**Test Procedure**

**Step 1: Build the demo program**

1. Copy the `can_demo` application folder to a Linux VM with the appropriate board GCC toolchain installed. Refer to the corresponding *User Manual* for toolchain installation instructions.
2. Edit the Makefile in the `can_demo` folder and add the GCC toolchain path.
3. Run `make` in the `can_demo` folder:

   ```bash
   /can_demo$ make
   ```

4. If the build completes without errors, the `can_demo` executable is generated.
5. Copy the executable to the board, for example to `/home/root/`.

> If the platform does not support CAN FD, use the `can_demo_only_can2_0` example instead.

**Step 2: Test the demo program**

Data is exchanged between two CAN devices.

1. On Device 1, configure `can0` to send the input string every 2 seconds:

   ```bash
   ./can_demo can0 -b 250 -id 123 -filt 105 1f0 -e -t abcdef 2
   ```

2. On Device 2, configure `can0` to loop back received data:

   ```bash
   ./can_demo can0 -b 250 -id 105 -filt 123 1f0 -L
   ```

   Device 2 console output:

   ![CAN Device 2 output](images_app_guide/fig_26.png)

   Device 1 console output:

   ![CAN Device 1 output](images_app_guide/fig_27.png)

3. Device 1 sends `abcdef`. Device 2 receives it and returns the data to Device 1. Device 1 then receives the data sent back by Device 2.

   ![CAN data exchange flow](images_app_guide/fig_28.png)

## **4. Bluetooth Communication Test**

**Program Description**

**Executable name:** `bluetooth_demo`

**Usage:**

```bash
./bluetooth_demo [options]
```

```text
[-r] [-l] [-s listen_port] [-c name port] [-t data time] [-L] [-v]
```

| Parameter | Meaning | Description |
|---|---|---|
| `-r` | RFCOMM | Uses the RFCOMM protocol for data exchange |
| `-l` | L2CAP | Uses the L2CAP protocol for data exchange |
| `-s <listen_port>` | Server mode | Sets the listening port. The RFCOMM port is 1; the L2CAP port is an odd number between 4097 and 32765. |
| `-c <name> <port>` | Client mode | Sets the Bluetooth name and listening port of the server to connect to |
| `-t <data> <time>` | Transmit data | Sends the `data` string at the specified `time` interval |
| `-L` | Data loopback | Sends data received over Bluetooth back out over Bluetooth |
| `-v` | Version | Displays the version number |

**Test Procedure**

**Step 1: Build the demo program**

1. Copy the `bluetooth_demo` application folder to a Linux VM with the appropriate board GCC toolchain installed. Refer to the corresponding *User Manual* for toolchain installation instructions.
2. Edit the Makefile in the `bluetooth_demo` folder and add the GCC toolchain path.
3. Run `make` in the `bluetooth_demo` folder:

   ```bash
   /bluetooth_demo$ make
   ```

4. If the build completes without errors, the `bluetooth_demo` executable is generated.
5. Copy the executable to the board, for example to `/home/root/`.

**Step 2: Test the demo program**

Bluetooth data communication between two devices using L2CAP

1. On Device 1, act as the server, listen on port 4097, and send received data back to the client:

   ```bash
   ./bluetooth_demo -l -s 4097 -L
   ```

2. On Device 2, act as the client, scan for the server's Bluetooth name (for example, `RTK`), connect to the server device, and send a string:

   ```bash
   ./bluetooth_demo -l -c RTK 4097 -t aabbcddee 2
   ```

> If a port-binding error occurs, stop the Bluetooth service before continuing the test:
>
> ```bash
> systemctl stop bluetooth
> ```
>
> Alternatively, use `service bluetooth stop`, or terminate the `/usr/libexec/bluetooth/obexd` process as shown below.

   ![Stopping the Bluetooth service](images_app_guide/fig_29.png)

Device 1 console output:

![L2CAP Device 1 output](images_app_guide/fig_30.png)

Device 2 console output:

![L2CAP Device 2 output](images_app_guide/fig_31.png)

**Bluetooth Data Communication Between Two Devices Using RFCOMM**

1. On Device 1, act as the server, listen on port 1, and send received data back to the client:

   ```bash
   ./bluetooth_demo -r -s 1 -L
   ```

2. On Device 2, act as the client, scan for the server's Bluetooth name (for example, `OK8MP`), connect to the server device, and send a string:

   ```bash
   ./bluetooth_demo -r -c OK8MP 1 -t aabbcddee 2
   ```

Device 1 console output:

![RFCOMM Device 1 output](images_app_guide/fig_32.png)

Device 2 console output:

![RFCOMM Device 2 output](images_app_guide/fig_33.png)

---

## 5. Watchdog

**Program Description**

**Executable name:** `watchdog`

**Usage:**

```bash
./watchdog
```

**Test Procedure**

**Step 1: Build the demo program**

1. Copy the `watchdog` application folder to a Linux VM with the appropriate board GCC toolchain installed. Refer to the corresponding *User Manual* for toolchain installation instructions.
2. Edit the Makefile in the `watchdog` folder and add the GCC toolchain path.
3. Run `make` in the `watchdog` folder:

   ```bash
   /watchdog$ make
   ```

4. If the build completes without errors, the `watchdog` executable is generated.
5. Copy the executable to the board, for example to `/home/root/`.

**Step 2: Test the demo program**

Run the watchdog script. A feeding operation occurs approximately every 5 seconds and the system does not reboot.

   ![Watchdog test output](images_app_guide/fig_34.png)
