# OKMX8MP Linux 5.4.70 RPMSG Dual-Core Communication

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to use RPMSG for dual-core communication on the OKMX8MP Linux 5.4.70 system.

## 1. Background

As demand for embedded device functionality grows, a traditional MCU or embedded processor alone can no longer meet all requirements, so products increasingly integrate both an embedded processor and an MCU. In practical applications, large amounts of frequent data must be exchanged between processors, so inter-processor communication efficiency strongly affects product performance.

Take power distribution terminals as an example: traditional protection products could rely on an MCU for measurement, signaling, control, communication, and display. However, State Grid standards require multi-network, multi-serial, and multi-wireless communication as well as rich features such as file systems, encryption, and display, making the A-core + M-core architecture mainstream for protection products. The M-core handles real-time tasks such as analog acquisition, computation, protection logic, digital input acquisition, and output actions, while the A-core handles serial ports, networking, 4G, Bluetooth, Wi-Fi, encryption, and touch display. The two cores exchange large volumes of real-time analog values, status data, control commands, clock synchronization, and fault records. Two main interfaces are used: the first is serial (SPI, CAN, UART), simple in hardware but low in throughput; the other is parallel or PCIe, high in throughput but complex in hardware, using many pins and increasing cost. Therefore single-chip heterogeneous multiprocessor solutions have become increasingly important.

## 2. Single-Chip Heterogeneous Multiprocessor

In recent years, major chip vendors have launched single-chip heterogeneous multiprocessors, notably ST's STM32MP157 series, NXP's i.MX8 series, and Renesas' RZ/G2L series. Their principles are essentially the same: data is transferred through shared memory, while status is conveyed through registers and interrupts. This document uses NXP's i.MX8 as an example to explain dual-core data exchange and its application.

## 2.1 Messaging Unit (MU)

The Messaging Unit (MU) module enables two cores within the chip to communicate and coordinate by passing messages (data, status, and control) through the MU interface. The MU also allows one core to signal the other with an interrupt.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/m-core-related/okmx8mp-linux5-4-70-rpmsg-dual-core-communication/1719630409947_a283b85f_f32e_4e95_bf73_94c71b3041df.jpeg)

### 2.1.1 Register-Based Command Passing

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/m-core-related/okmx8mp-linux5-4-70-rpmsg-dual-core-communication/1719630410240_861724d9_99f6_432e_8627_1b29c15fe9bb.jpeg)

1. Core A writes data;
2. MU clears the Tx-empty bit and sets the Rx-full bit;
3. A receive interrupt request is generated, notifying Core B that the receiver-full bit in the status register is set and data can be read;
4. Core B responds to the interrupt and reads the data;
5. After Core B finishes reading, MU clears the Rx-full bit and sets the Tx-empty bit;
6. The status register generates a transmit interrupt request to Core A, indicating that Core B has read the data and the transmit register is empty.

### 2.1.2 Data Transfer Process

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/m-core-related/okmx8mp-linux5-4-70-rpmsg-dual-core-communication/1719630410475_a0731509_4a90_4eff_b7c9_e0932bed711e.jpeg)

① Core A initiates data transfer

Core A sends a DMA request to start the transfer.

② DMA data transfer

1. DMA acknowledges;
2. DMA transfers data from the location specified by Core A to the designated shared memory;
3. DMA generates an interrupt to notify Core A that the transfer is complete.

③ Core A notifies Core B that data is in shared memory

Using the transmit register on the Core A side of the MU, Core A sends a message to Core B informing it that new data is stored in shared memory. The message contains the command, location, and length of the data.

④ Core B receives the interrupt

Core B receives an interrupt, its pending task becomes active, and it processes the data packet from memory.

⑤ Core B reads data and writes the processing result

1. Core B reads data from shared memory.
2. Core B writes the result to a separate buffer.

⑥ Core B notifies Core A that the transfer is complete

After processing the data, Core B notifies Core A that the data has been read and more data can be sent.

## 3. Program Example

## 3.1 Program Architecture

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/m-core-related/okmx8mp-linux5-4-70-rpmsg-dual-core-communication/1719630416815_76e072f0_b68d_4ad3_a785_6417762180fb.png)

## 3.2 Function Implementation

### 3.2.1 Linux

The official SDK and online materials provide no ready-made application-layer example; only a ping-pong demo encapsulated in a module is available, which users cannot modify. By examining the `driver` folder in the Linux source, a method to access the application layer through the tty driver was found.

**(1) Loading the Module and Creating the Device File**

① Enter `insmod /lib/modules/5.4.70-2.3.0-00009-gd79f62857237/kernel/drivers/rpmsg/imx_rpmsg_tty.ko` in the shell. This only needs to be done once; it is unnecessary after subsequent power-ons.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/m-core-related/okmx8mp-linux5-4-70-rpmsg-dual-core-communication/1719630417134_9a0721e2_4d28_4c07_90e9_072db83f5545.jpeg)

② On subsequent power-ons, simply enter `modprobe imx_rpmsg_tty` or run it automatically from a script. Enter `ls /dev` to see the device file `ttyRPMSG30`. At this point the A-core sends the 12 characters `hello world!` to the M-core, which performs ping-pong send and receive processing.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/m-core-related/okmx8mp-linux5-4-70-rpmsg-dual-core-communication/1719630417409_52a015ff_09ef_4cc6_8b82_4dc39f40d0eb.jpeg)

**(2) Application Code**

The Linux application performs three main functions: initializing the device, sending data, and receiving data. The A-core first sends data to the M-core; the M-core increments the received value and returns it to the A-core. When the received value exceeds 100, transmission stops.

```c
int main(int argc, char *argv[])

{

int date = 0;

fd = init_rpmsg(RPMSG_DEV);

while(date <= 100)

{

rpmsg_send(fd,sizeof(date),&date);

rpmsg_recv(fd,sizeof(date),&date);

printf("A7 rx data: %d \n",date);

date++;

usleep(50000);

}

close(fd);

return 0;

}
```

1. RPMSG Initialization

RPMSG initialization consists of two parts: opening the device file to obtain `fd`, and configuring it as a tty device. Experiments show the second step is necessary; otherwise large data transfers experience slow processing.

```c
int init_rpmsg(char *dev)

{

struct termios ti;

// 1. Open the device file to obtain fd

fd = open(dev, O_RDWR | O_NOCTTY | O_NDELAY);

if (fd < 0)

{

perror("open rpmsg tty failed \n");

return -1;

}

else

{

printf("open rpmsg tty successed \n");

}

// 2. Initialize the device file; without this, data transmission is unstable.

cfmakeraw(&ti);                           // Raw mode: no special processing or ASCII interpretation

bzero(&ti,sizeof(ti));                    // Reset configuration to default

ti.c_cflag = B115200|CS8|CLOCAL|CREAD;    // 115200 baud, 8 data bits, ignore modem control lines, enable receiver

ti.c_cflag &= ~CSTOPB;                    // 1 stop bit

ti.c_cflag &= ~PARENB;                    // Disable parity check

ti.c_iflag = IGNPAR;                      // Ignore framing and parity errors

ti.c_oflag = 0;                           // No special output processing

tcflush(fd, TCIOFLUSH);                   // Flush input and output buffers

if (tcsetattr(fd, TCSANOW, &ti) < 0)      // Apply configuration immediately

{

perror("rpmsg tty set failed \n");

return -1;

}

else

{

printf("rpmsg tty set successed \n");

}

// 3. Creation succeeded; return the file descriptor

return fd;

}
```

2. Sending Data

```c
int rpmsg_send(int fd, int len, int *pdata)

{

int ret = 0;

ret = write(fd, pdata, len);

if (ret == -1)

{

perror("rpmsg write failed \n");

}

return ret;

}
```

3. Receiving Data

```c
int rpmsg_recv(int fd, int len, int *pdata)

{

int ret;

do

{

ret = read(fd, pdata,len);

if (ret == -1)

{

perror("rpmsg read failed \n");

return ret;

}

len -= ret;

} while(len);

return len;

}
```

### 3.2.2 M-Core

The M-core code is modified from the `rpmsg_lite_pingpong_rtos` project in the official SDK `SDK_2_11_0_EVK-MIMX8MP`. Main changes: (1) enable the message notification mechanism on the M-core to avoid the 15-second wait when the A-core sends 64 KB without receiving confirmation; (2) remove unnecessary precompilation to simplify the program; (3) rename the executable so it can be copied directly to the A-core without renaming.

1. Main function

The main function performs two tasks: initializing M-core hardware (memory, RDC configuration, debug UART, bus clocks, shared memory), and creating tasks and starting the scheduler.

```c
int main(void)

{

// Initialize the MPU and configure memory attributes for each region

BOARD_InitMemory();

// Configure RDC for A7 and M7

BOARD_RdcInit();

// Configure UART4 pin multiplexing for serial use

BOARD_InitBootPins();

// Configure system and UART audio clocks

BOARD_BootClockRUN();

// Set debug UART4 baud rate to 115200

BOARD_InitDebugConsole();

// Set the shared memory base address and size (0xFFF00, about 1 MB in this example)

copyResourceTable();

// Create the task

app_create_task();

// Start task scheduling

vTaskStartScheduler();

(void)PRINTF("Failed to start FreeRTOS on M7.\r\n");

for (;;)

{

}

}
```

2. RPMSG Data Transmission and Reception

The task performs four functions: (1) initialize `rpmsg_lite`; (2) receive the message from the A-core and save channel information; (3) perform ping-pong data exchange through RPMSG send/receive functions; (4) destroy `rpmsg_lite` resources.

```c
static void app_task(void *param)

{

volatile uint32_t remote_addr;

volatile rpmsg_ns_handle ns_handle;

// 1. Initialize rpmsg_lite

(void)PRINTF("\r\nRPMSG Ping-Pong FreeRTOS RTOS API Demo...\r\n");

my_rpmsg = rpmsg_lite_remote_init((void *)RPMSG_LITE_SHMEM_BASE, RPMSG_LITE_LINK_ID, RL_NO_FLAGS);

while (0 == rpmsg_lite_is_link_up(my_rpmsg))

{

}

(void)PRINTF("Link is up!\r\n");

my_queue  = rpmsg_queue_create(my_rpmsg);// Create the rpmsg queue and related control variables and callbacks

my_ept    = rpmsg_lite_create_ept(my_rpmsg, LOCAL_EPT_ADDR, rpmsg_queue_rx_cb, my_queue);// Bind the receive callback to the underlying virtio buffer

ns_handle = rpmsg_ns_bind(my_rpmsg, app_nameservice_isr_cb, ((void *)0)); // Dual-core notification message callback

// Add a short delay so that the A-core name service announcement is not missed by the M-core

SDK_DelayAtLeastUs(1000000U, SDK_DEVICE_MAXIMUM_CPU_CLOCK_FREQUENCY);// 1 second

(void)rpmsg_ns_announce(my_rpmsg, my_ept, RPMSG_LITE_NS_ANNOUNCE_STRING, (uint32_t)RL_NS_CREATE);

(void)PRINTF("Nameservice announce sent.\r\n");

// Wait for the "hello world!" message from the A-core

(void)rpmsg_queue_recv(my_rpmsg, my_queue, (uint32_t *)&remote_addr, helloMsg, sizeof(helloMsg), ((void *)0),RL_BLOCK);

PRINTF("msg = %s\r\n",helloMsg);

// 2. Ping-pong data receive and transmit; no delay is needed for small data, add a few to tens of milliseconds between frames for large data

while (msg.DATA < 100)

{

(void)rpmsg_queue_recv(my_rpmsg, my_queue, (uint32_t *)&remote_addr, (char *)&msg, sizeof(THE_MESSAGE),((void *)0), RL_BLOCK);

(void)PRINTF("M7 rx data:%d\r\n",msg.DATA);

msg.DATA++;

(void)rpmsg_lite_send(my_rpmsg, my_ept, remote_addr, (char *)&msg,

sizeof(THE_MESSAGE), RL_BLOCK);

}

// 3. Clean up rpmsg_lite resources after data transfer

(void)rpmsg_lite_destroy_ept(my_rpmsg, my_ept);

my_ept = ((void *)0);

(void)rpmsg_queue_destroy(my_rpmsg, my_queue);

my_queue = ((void *)0);

(void)rpmsg_ns_unbind(my_rpmsg, ns_handle);

(void)rpmsg_lite_deinit(my_rpmsg);

my_rpmsg = ((void *)0);

// 4. Function ends; the task idles

(void)PRINTF("Looping end...\r\n");

for (;;)

{

}

}
```

## 3.3 Running on the Development Board

### 3.3.1 Serial Connection

Use a USB-to-serial cable to connect the PC to the DEBUG interface of the board. UART4 is the M-core debug port and UART2 is the A-core debug port.

### 3.3.2 Running the M-Core Binary from the A-Core

1. Follow section 1.5 (FreeRTOS Self-Startup Test) in *OKMX8MPQ-C_MCU Manual V1.1_2022.02.10.doc* to configure automatic loading of the M-core program during A-core U-Boot startup.
2. Copy `forlinx_m7_tcm_firmware.bin` to `/run/media/mmcblk2p1` using a USB drive or Xmodem over serial. **Note: Do not transfer files over FTP or SSH in this version, otherwise the kernel will boot from the network and the image must be reflashed.**

### 3.3.3 Copying the Linux Application

1. Copy `rpmsg_pingpang` to `/run/media/mmcblk2p1` using a USB drive or Xmodem over serial.

### 3.3.4 Power-On Run

1. The M-core starts during U-Boot and outputs debug information on UART4, indicating that the task was created, RPMSG was initialized, and the notification message was sent.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/m-core-related/okmx8mp-linux5-4-70-rpmsg-dual-core-communication/1719630417632_82ceb153_d486_428f_a2eb_88f1560bd79b.jpeg)

Note: The M-core receive timeout is approximately 66 seconds. Enter `modprobe imx_rpmsg_tty` within this time, otherwise subsequent programs will fail to receive data.

2. On the A-core, enter `modprobe imx_rpmsg_tty` on UART5 to load the module. The A-core sends `hello world!` to the M-core, and the M-core debug UART4 prints the received message.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/m-core-related/okmx8mp-linux5-4-70-rpmsg-dual-core-communication/1719630417836_0053ce57_e97e_4e1e_a33a_019f10bee225.jpeg)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/m-core-related/okmx8mp-linux5-4-70-rpmsg-dual-core-communication/1719630418070_c6587945_121e_48e1_869f_104db108492e.jpeg)

3. On the A-core, enter `cd /run/media/mmcblk2p1` and then `./rpmsg_pingpang` to start the ping-pong program.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/m-core-related/okmx8mp-linux5-4-70-rpmsg-dual-core-communication/1719630418286_58f97e2e_98a4_4e4b_9ecb_9de243c1b519.jpeg)

4. The M-core and A-core debug serial ports will display the data each receives; the loop ends when the value exceeds 100.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/m-core-related/okmx8mp-linux5-4-70-rpmsg-dual-core-communication/1719630418520_f76fd92f_7b47_4294_a52c_d01f4d605825.jpeg)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/m-core-related/okmx8mp-linux5-4-70-rpmsg-dual-core-communication/1719630418776_5656bd5b_867f_4f4d_b7a6_8102390a25b9.jpeg)

## 4. Performance Testing

Dual-core communication offers bandwidth and real-time advantages over serial bus communication. Users are also concerned about actual bandwidth. The two programs below test the send/receive performance of both cores; because the code is simple, only the test principles and results are described.

## 4.1 A-Core Sends, M-Core Receives

Principle: The A-core manually runs a single data-sending process with no sleep or task switching and sends 1 MB of data. The M-core receives the data, and both cores print the total sent and received counts. Comparing them confirms no data loss. Based on the total data and transfer time, the bandwidth is approximately 100 kbyte/s. Because the M-core has higher real-time performance than the A-core, the A-core can send continuously without delays between frames and the M-core can read in time.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/m-core-related/okmx8mp-linux5-4-70-rpmsg-dual-core-communication/1719630425605_e92d5e55_016f_43c9_aa9a_92c0ea5bf435.jpeg)

## 4.2 M-Core Sends, A-Core Receives

Principle: The M-core runs a single task sending 5 MB of data. The A-core receives it with a 50 ms process sleep to account for normal task switching. Both cores print the total sent and received counts for comparison. When the M-core sends without delay, the A-core application reads more slowly and buffers drop data due to the M-core's higher real-time performance; adding a 5 ms sending interval on the M-core eliminates data loss. Based on the total data and transfer time, the bandwidth is approximately 75 kbyte/s.

Note: When the M-core sends without delay, the A-core receives about 1.3 KB before the Linux buffer reports data loss, far below the 64 KB shared memory buffer. This is suspected to be related to the tty driver and requires further investigation.

## 4.3 Effect of Baud Rate

To verify whether different baud rates affect transfer speed, different baud rates were set during tty initialization and the same amount of data was sent 20 times at each rate; the average transfer times showed no difference.
