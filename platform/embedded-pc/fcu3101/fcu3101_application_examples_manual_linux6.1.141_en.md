# Linux6.1.14_Application Examples User's Manual

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.

Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms. 

The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## 1. Serial Ports

### 1.1 Program Description

Process name: `tty_demo`

Usage: `./tty_demo device [options]...`

| [Option] | `device [-l databit] [-s] [-o] [-e] [-n] [-m] [-s] [-hw] [-b baudrate] [-t data time] [-L] [-v]` | |
| --- | --- | --- |
| Parameter | Meaning | Description |
| `device` | Device name | Serial device name, for example `ttymxc1` |
| `[-l databit]` | Data bits | Supports 5, 6, 7, or 8 data bits |
| `[-s]` | Stop bits | With `-s`: 2 stop bits; without `-s`: 1 stop bit |
| `[-o]` | Odd parity | |
| `[-e]` | Even parity | |
| `[-n]` | No parity | |
| `[-m]` | MARK parity | |
| `[-s]` | SPACE parity | |
| `[-hw]` | Hardware flow control | |
| `[-b baudrate]` | Baud rate | The demo supports 600 to 1152000 bps. |
| `[-t data time]` | Transmit | Sends the string `data` repeatedly at `time` intervals |
| `[-L]` | Data loopback | Sends data received on a serial port back out through the same port. |
| `[-v]` | Version | Displays the version number |

### 1.2 Procedure

**Step 1: Build the demo program**

- Copy the `tty_demo` folder to the Linux virtual machine. For toolchain installation, see *FCU3101 Application Update Manual V1.0-20260520*.
- Edit the `Makefile` in the `tty_demo` folder to add the GCC toolchain path.
- Run `make` in the `tty_demo` folder: `/tty_demo$ make`.
- A successful build produces the `tty_demo` executable.
- Copy the executable to the board, for example to `/usr/bin`.

**Step 2: Test the demo program**

+ Connect the board's two RS232 ports to each other.
+ Using the debug serial console, enter the `/dev` directory and list the serial device names. Consult the board schematic to identify the device node for the port under test. On the FCU3101, test `ttyS2` and `ttyS4`.
+ To observe both directions clearly, use the debug serial console and an SSH terminal separately for transmitting and receiving. Transmit from serial port 2 and receive on serial port 4.
+ Run `tty_demo` in the debug serial console.
+ `tty_demo ttyS2 -l 8 -o -b 115200 -t aabbccddeeff 1` opens `ttyS2` at 115200 bps with 8 data bits, odd parity, 1 stop bit (the default, since `-s` is omitted), and no hardware flow control (since `-hw` is omitted). It then sends `aabbccddeeff` once per second continuously.
+ On the peer port `ttyS4`, run `stty -F /dev/ttyS4 115200 cs8 parenb parodd -cstopb -crtscts raw -echo`, then `cat /dev/ttyS4` to display the string received every second.

Debug terminal output:

Transmitting side:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1787728465391_531da414_4d8c_4ef6_a862_57ac95a75160.png){width=800px}

Receiving side:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1787728465775_4eb570d1_de67_46bd_bc1d_f270ea2b941f.png){width=800px}

## 2. Ethernet Port Test

### 2.1 Program Description

Process name: `net_demo`

Usage: `./net_demo [options]...`

| [Option] | `[-ip ip] [-p port] [-t] [-u] [-c] [-s listen_port] [-T data time] [-L] [-v]` | |
| --- | --- | --- |
| Parameter | Meaning | Description |
| `[-ip ip]` | Destination IP | Sets the destination IP address |
| `[-p port]` | Destination port | Sets the destination port |
| `[-t]` | TCP | Uses the TCP protocol |
| `[-u]` | UDP | Uses the UDP protocol |
| `[-c]` | Client | The board acts as a client |
| `[-s listen_port]` | Server | The board acts as a server |
| `[-T data time]` | Transmit | After a connection is established, sends the string `data` repeatedly at `time` intervals |
| `[-L]` | Application data loopback | Sends data received on the Ethernet port back out through the same port |
| `[-v]` | Version | Displays the version number |

### 2.2 Procedure

**Step 1: Build the demo program**

1. Copy the `net_demo` folder to the Linux virtual machine. For toolchain installation, see *FCU3101 Application Update Manual V1.0-20260520*.
2. Edit the `Makefile` in the `net_demo` folder to add the GCC toolchain path.
3. Run `make` in the `net_demo` folder.
4. A successful build produces the `net_demo` executable.
5. Copy the executable to the board, for example to `/usr/bin`.

**Step 2: Test the demo program. The following example uses TCP.**

#### 2.2.1 Board as a TCP Client

+ Open a TCP/UDP test tool, for example ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1787728466184_b45059b0_6c65_4884_86c7_4924163d52b8.png), create a server, and start it.

   ![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1796365738745_3.png)

  (The tool is located at `Software\3. Tools\Serial Assistant Tools\TCP&UDP Test Tool.zip`.)

+ Run `net_demo` in the debug serial console.

+ Enter `net_demo -ip 172.20.0.24 -p 1001 -t -c -L` to establish a connection with the TCP/UDP test tool.

+ When the TCP/UDP test tool sends data, the board echoes it back. The interface is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1796365738745_4.png)

+ Output on the board:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1787728466957_b293bfdf_9ddb_4629_8752_aee4fb01be8a.png){width=800px}

#### 2.2.2 Board as a TCP Server

+ Run `net_demo` in the debug serial console. Enter `net_demo -ip 192.168.0.2 -t -s 1002 -L` to put the board into listening mode.
+ Open the TCP/UDP test tool, create a connection, and click Connect. The interface is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1796365738745_6.png)

+ Send data from the TCP/UDP test tool. The interface is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1796365738745_7.png)

+ Output on the board:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1787728467802_185803aa_b187_4f41_bebb_54b2aba61e37.png){width=800px}

## 3. Bluetooth Communication Test

### 3.1 Program Description

Process name: `bluetooth_demo`

Usage: `./bluetooth_demo [options]...`

| [Option] | `[-r] [-l] [-s listen_port] [-c name port] [-t data time] [-L] [-v]` | |
| --- | --- | --- |
| Parameter | Meaning | Description |
| `[-r]` | RFCOMM | Uses the RFCOMM protocol for data exchange |
| `[-l]` | L2CAP | Uses the L2CAP protocol for data exchange |
| `[-s listen_port]` | Server | Sets the listening port: 1 to 30 for RFCOMM; an odd number from 4097 to 32765 for L2CAP |
| `[-c name port]` | Client | Sets the Bluetooth name of the server and its listening port |
| `[-t data time]` | Transmit | Sends the string `data` repeatedly at `time` intervals |
| `[-L]` | Application data loopback | Sends data received over Bluetooth back out over Bluetooth |
| `[-v]` | Version | Displays the version number |

### 3.2 Procedure

Step 1: Build the demo program

+ Copy the `bluetooth_demo` folder to the Linux virtual machine. For toolchain installation, see *FCU3101 Application Update Manual V1.0-20260520*.
+ Edit the `Makefile` in the `bluetooth_demo` folder to add the GCC toolchain path.
+ Run `make` in the `bluetooth_demo` folder.
+ A successful build produces the `bluetooth_demo` executable.
+ Copy the executable to the board, for example to `/usr/bin`.

Step 2: Test the demo program

#### 3.2.1 Bluetooth Data Exchange Between Two Devices over L2CAP

+ Device 1 acts as the server, listens on port 4097, and sends data received from the client back to it. Enter `bluetooth_demo -l -s 4097 -L`.
+ Device 2 acts as the client. Scan for the server's Bluetooth name (for example, `FCU3101-buildroot`), connect to the `FCU3101-buildroot` server, and send a string.
+ Enter `bluetooth_demo -l -c FCU3101-buildroot 20001 -t aabbcddee 2`.

**Note: If a port-binding error occurs, stop the Bluetooth service first with `systemctl stop bluetooth` or `service bluetooth stop`, or terminate the `/usr/libexec/bluetooth/obexd` process, then continue the test.**

Output from device 1:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1787728469072_a346ec38_8231_4180_92cd_6326f4ead25e.png)

Output from device 2:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1787728470245_ad779003_719b_4c3c_b9b5_c3edadbd2237.png){width=800px}

#### 3.2.2 Bluetooth Data Exchange Between Two Devices over RFCOMM

+ Device 1 acts as the server, listens on port 1, and sends data received from the client back to it. Enter `bluetooth_demo -r -s 1 -L`.
+ Device 2 acts as the client. Scan for the server's Bluetooth name (for example, `FCU3101-buildroot`), connect to the `FCU3101-buildroot` server, and send a string. Enter `bluetooth_demo -r -c FCU3101-buildroot 1 -t aabbcddee 2`.

Output from device 1:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1787728470638_dbea5fae_ebdc_4880_8294_70cb7e41c7b9.png)

Output from device 2:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1787728470914_6bcc474e_22b8_4421_ae72_2e15fe2a2bde.png){width=800px}

## 4. Watchdog

### 4.1 Program Description

Process name: `watchdog`

Usage: `./watchdog`

### 4.2 Procedure

**Step 1: Build the demo program**

+ Copy the `watchdog` folder to the Linux virtual machine. For toolchain installation, see *FCU3101 Application Update Manual V1.0-20260520*.
+ Edit the `Makefile` in the `watchdog` folder to add the GCC toolchain path.
+ Run `make` in the `watchdog` folder.
+ A successful build produces the `watchdog` executable.
+ Copy the executable to the board, for example to `/usr/bin`.

**Step 2: Test the demo program**

Run the `watchdog` script. A keepalive (feed) operation occurs approximately every 5 seconds, and the system does not reboot. Output:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_application_examples_manual_linux6.1.141_en/1787728471535_b7bb344c_c98c_4d3a_adff_f779064ea7ab.png)
