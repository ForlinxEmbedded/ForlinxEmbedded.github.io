# Optimizing UART Test Performance and Packet Loss on the RK Platform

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

This document describes common UART debugging methods and performance optimization for the RK platform.

## 1. UART Continuity Test

```text
[root@ rk3568:/]# stty -echo -F /dev/ttyS0 115200
[root@ rk3568:/]# stty -echo -F /dev/ttyS7 115200
// The stty command sets serial port attributes; see stty --help for all options.
// -echo disables serial echo; otherwise the board receives back the commands it sends.
// -F specifies the device node to configure.
// 115200 is the baud rate; RK platforms support baud rates up to 4000000.
[root@ rk3568:/]# cat /dev/ttyS0 &
[root@ rk3568:/]# cat /dev/ttyS7 &
// Use cat to listen on a serial port and print incoming data to the debug terminal.
[root@ rk3568:/]# echo 1122334aabbccd > /dev/ttyS0
1122334aabbccd
// Verify that ttyS7 receives the data sent by ttyS0.
```text
## 2. Sending AT Commands from the Command Line

```text
[root@ rk3568:/]# stty -echo -F /dev/ttyS8 9600
// -echo disables serial echo; otherwise the board receives back the commands it sends.
// -F specifies the device node to configure.
// 9600 is the baud rate; NB modules default to 9600. Change this if you modified the module baud rate.
[root@ rk3568:/]# cat /dev/ttyS8 &
// Use cat to listen on the serial port and print incoming data to the debug terminal.
[root@ rk3568:/]# echo AT+CSQ > /dev/ttyS8
+CSQ:10,99
OK
// Response received from the module: signal strength 10, OK.

[root@ rk3568:/]# echo 'AT+CSCS="IRA"' > /dev/ttyS8
// When sending a command containing double quotes with echo, wrap it in single quotes
// to prevent escape-character mangling that would corrupt the AT command.
[root@ rk3568:/]# echo '\x1A' > /dev/ttyS6
// Use \x to send hexadecimal data with echo; the command above sends 0x1A.
```text
## 3. UART Performance Optimization

Consider the following test scenario: the development board sends 1002 KB of data through `ttyS3` and `ttyS4` receives it, with packet loss occurring.

| Optimization | Result 1 | Result 2 |
| --- | --- | --- |
| Enable DMA receive on the UART RX port | Blocking TX + 5 ms delay: no loss | Blocking TX + 4 ms delay: packet loss |
| 1. Increase the application receive buffer<br/>2. Reduce `printf` and `sleep` overhead | Blocking TX + 4 ms delay: no loss | Blocking TX + 3 ms delay: packet loss |
| Increase the RX DMA buffer in the driver | Blocking TX + 4 ms delay: no loss | Blocking TX + 3 ms delay: packet loss |
| Enable DMA transmit on the UART TX port | Blocking TX + 1 ms delay: no loss | Blocking TX + 20 us delay: packet loss |
| Bind the receive interrupt to a CPU core | Blocking TX with no application delay: no loss | — |

### 3.1 UART DMA Mode

UART interfaces on the RK platform use interrupt mode by default, but can also be configured for DMA mode. Add the following property under the corresponding UART node in the device tree:

```text
dma-names = "tx", "rx";
```text
![Adding DMA properties to a UART device tree node](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/optimizing-uart-test-performance-and-packet-loss-on-the-rk-platform-en/1749174258972_e5dd282e_08b9_418f_815a_73b71fe4f895.png)

DMA channels are limited, so UART ports are configured for interrupt mode by default.

### 3.2 DMA Buffer

According to the Rockchip UART FAQ document:

[Rockchip_Developer_Guide_UART_FAQ_CN(1).pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2025/pdf/45387297/1749177644057-4bfa5b60-f4b3-4a50-ae8f-841418ceb603.pdf)

if data is occasionally lost in DMA mode, try increasing the buffer size:

![UART DMA buffer configuration 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/optimizing-uart-test-performance-and-packet-loss-on-the-rk-platform-en/1749177147937_5e410496_43ed_43b9_8ace_841835f0f2cb.png)![UART DMA buffer configuration 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/optimizing-uart-test-performance-and-packet-loss-on-the-rk-platform-en/1749177190471_4af11869_8907_4d93_8d3e_01593c60f04e.png)

Increase the corresponding value slightly and retest for intermittent data loss. Note that if data loss occurs consistently, changing this value will not help.

### 3.3 Bind the Receive Interrupt to a CPU Core

```text
cat /proc/interrupts | grep ttyS4 # Find the interrupt number; ttyS4 is 73 here
cat /proc/irq/73/smp_affinity     # Check IRQ 73 affinity; default is f (cpu0~cpu3)
echo 8 > /proc/irq/73/smp_affinity # Bind the receive interrupt to cpu3
```text
![UART interrupt affinity configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/optimizing-uart-test-performance-and-packet-loss-on-the-rk-platform-en/1749177371061_935bb4eb_8752_46db_a0e4_743123d1384c.png)

1. By default, interrupts only trigger on CPU0.
2. Check affinity: `0xf` = `1111`, meaning affinity to cpu0~cpu3.
3. Change affinity: `0x8` = `1000`, meaning affinity to cpu3. The mask bits correspond to CPU cores from least significant bit = CPU0, next bit = CPU1, and so on.

### 3.4 Summary

The results above show that optimizing the application, binding interrupts to specific CPU cores, and enabling driver DMA transfers can all improve UART throughput. If the requirements of a microcontroller-like use case are still not met after these optimizations, standard Linux UART communication performance is insufficient and you should try a LinuxRT kernel.

#### Advanced Optimization

If you are already using a LinuxRT kernel, you can isolate a core exclusively as a real-time core:

![Isolating a real-time core in LinuxRT](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/optimizing-uart-test-performance-and-packet-loss-on-the-rk-platform-en/1752224079869_e2813109_b55a_4418_a623_e7815814184f.png)

Use `taskset` to bind the UART-related application task to the real-time core; this significantly improves real-time performance.

> **Tip:** You can also combine this with Method 3 above (binding the receive interrupt to a CPU core).

## 4. UART Packet Loss at High Baud Rates

We have received reports that RK UART shows no packet loss at 115200 baud or below, but loses packets above 115200 baud, and that the optimizations above do not resolve it.

> **Note:** UART DMA mode is required for high-baud-rate communication.

Rockchip provides a UART application test package:

[ts_uart.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2025/gz/45387297/1764295811642-c468f68d-c607-44f0-a088-d398da837bb5.gz)

Refer to the Rockchip document:

[Rockchip_Developer_Guide_UART_CN.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2025/pdf/45387297/1764295851830-4edc7633-5aff-4f4f-b064-d04475bc4b15.pdf)

![Rockchip UART guide extraction 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/optimizing-uart-test-performance-and-packet-loss-on-the-rk-platform-en/1764295937868_492847ed_4f60_43fb_90a8_71d22fdfd47b.png)

![Rockchip UART guide extraction 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/optimizing-uart-test-performance-and-packet-loss-on-the-rk-platform-en/1764295947211_3ea4fdb5_489f_4a7a_b07c_d01cc1c52810.png)

The Rockchip test application works without issues. Cross-testing with the same receiver application showed that the problem was in the sender application. Using `strace -e trace=read,write -T ./uart_send` to inspect system I/O overhead revealed the difference:

```text
# Test Rockchip sender application
strace -e trace=read,write -T ./ts_uart s send_0x55 4000000 0 0 0 /dev/ttyS3
```text
![strace output of the Rockchip sender application](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/optimizing-uart-test-performance-and-packet-loss-on-the-rk-platform-en/1764296107309_b73da075_839e_4e4c_b7d3_daab1e1088e9.png)

The Rockchip application reads 4096 bytes and sends them immediately, then reads the next 4096 bytes and sends them, repeating in a loop.

```text
# Test the customer's application
strace -e trace=read,write -T ./uart_send > /dev/null
```text
![strace output of the customer's application](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/optimizing-uart-test-performance-and-packet-loss-on-the-rk-platform-en/1764296141886_9b177e1f_c95a_4e27_8d2f_0e1365e8c2cf.png)

The customer's application reads the entire file and sends all bytes at once, whereas the Rockchip application sends data aligned to 4096-byte boundaries. Align the sender application's write size to 4096 bytes:

![Aligned send modification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/optimizing-uart-test-performance-and-packet-loss-on-the-rk-platform-en/1764297412026_4d409551_c933_4767_842f_78d838c5187c.png)

Modified files:

[uart_send.c](https://forlinx-book.yuque.com/attachments/yuque/0/2025/c/45387297/1764298099030-58ac983c-e478-4247-a04b-b52ff57ac1b0.c) · [uart_receive.c](https://forlinx-book.yuque.com/attachments/yuque/0/2025/c/45387297/1764298098964-845dd754-6745-414f-8add-8004564aed83.c)

System I/O overhead after the modification:

![System I/O overhead after alignment](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/optimizing-uart-test-performance-and-packet-loss-on-the-rk-platform-en/1764296988559_432c2d4d_6ad8_4414_b2e3_6e91ef0e3ddb.png)

Aligned sending takes the same time as sending the whole packet: 20000 bytes at 4 Mbaud takes about 0.05 s. With byte alignment, 4096 bytes take about 11 ms, so 40960 bytes take 110 ms and 409600 bytes take 1.1 s. Each byte plus start and stop bits is 10 bits; 4 Mb = 0.4 MB = 400000 ≈ 409600, which takes 1.1 s — consistent with the theoretical baud-rate calculation. The issue is resolved; this note is recorded for reference in case a similar problem occurs.
