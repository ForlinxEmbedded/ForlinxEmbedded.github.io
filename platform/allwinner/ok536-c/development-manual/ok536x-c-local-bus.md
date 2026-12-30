# OK536x-C Local Bus Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK536x-C platforms running Linux 5.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their scenario. Note: if a different FPGA board is used, the results described in this document may not be reproducible.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Release Version: V1.0.0

Date: 27/05/2025

## Local Bus Pin Description

| | |
| --- | --- |
| LBUS-CS [3: 0] : | Local Bus chip-select pins |
| LBUS-DP [3: 0] : | Local Bus data parity pins |
| LBUS-WR : | Local Bus write-ready pin |
| LBUS-READY : | Local Bus read-ready pin |
| LBUS-ALE : | Local Bus address latch enable pin |
| LBUS-BURST [2: 0] : | Local Bus burst mode pins |
| LBUS-LCLK : | Local Bus clock output pin |
| LBUS-INTR : | Local Bus asynchronous interrupt |
| LBUS-DRO : | Local Bus asynchronous data request |
| LBUS-LBE : | Local Bus byte enable pin |
| LBUS-LD [31: 0] : | Local Bus data pins |
| | |

Among these pins, `LBUS-DP [3: 0]`, `LBUS-INTR`, `LBUS-DRO`, `LBUS-BURST [2: 0]`, and `LBUS-READY` are not used in this test and can be left unconnected. To test 8-bit transfer width, only connect data pins `LBUS-LD [7: 0]`.

## Test Devices

### ARM Side: OK536x-C Development Board

#### FPGA Side: Davinci Pro FPGA Development Board

## Pin Connections

| T536 Pin | FPGA Pin |
| --- | --- |
| LBUS-CS [0] | PACKAGE_PIN V17 |
| LBUS-WR | PACKAGE_PIN AA18 |
| LBUS-ALE | PACKAGE_PIN AB18 |
| LBUS-LCLK | PACKAGE_PIN W11 |
| LBUS-LBE | PACKAGE_PIN C13 |
| LBUS-LD [0] | PACKAGE_PIN P17 |
| LBUS-LD [1] | PACKAGE_PIN N17 |
| LBUS-LD [2] | PACKAGE_PIN N14 |
| LBUS-LD [3] | PACKAGE_PIN N13 |
| LBUS-LD [4] | PACKAGE_PIN R14 |
| LBUS-LD [5] | PACKAGE_PIN P14 |
| LBUS-LD [6] | PACKAGE_PIN R16 |
| LBUS-LD [7] | PACKAGE_PIN P15 |
| PA4 | PACKAGE_PIN B13 |
| | |

## Test Preparation

### 1. Apply the Local Bus patch to the kernel and replace the flashed kernel image.

#### 2. Connect the host Local Bus pins and `gpioa_4` pin to the FPGA device. Refer to the pin connection section above.

#### 3. Power on the FPGA board; when the red LED turns off and the green LED turns on, the FPGA has finished booting.

#### 4. After both devices are powered on and working normally, if one side reboots, the other side does not need to be rebooted; normal use can resume once the rebooting device finishes starting.

## Test Procedure

### Test Directory

```text
/sys/class/lbc/lbc
```

### Test File Functions

```text
lbc_init
Function: initialize the local bus interface
```

```text
lbc_write
Function: write data to the local bus
```

```text
lbc_read
Function: local bus receive data
```

```text
burst_mode
Function: view and set the transfer mode

List of modes:
0: SINGLE - 1 address followed by 1 data item
1: inc BEAT-2 - 1 address followed by 2 data items, address increments during transfer
2: fix BEAT-4 - 1 address followed by 4 data items, address does not increment
3: inc BEAT-4 - 1 address followed by 4 data items, address increments during transfer
4: fix BEAT-16 - 1 address followed by 16 data items, address does not increment
5: inc BEAT-16 - 1 address followed by 16 data items, address increments during transfer
6: fix BEAT-128 - 1 address followed by 128 data items, address does not increment
7: inc BEAT-128 - 1 address followed by 128 data items, address increments during transfer
```

```text
cs_num
Function: view and set the chip select

Four chip selects (0–3) are supported; the default chip select is 0
```

```text
chain_delay
Function: view and set the delay
```

```text
message
Function: view the local bus configuration
```

```text
clk_freq
Function: view and set the local bus clock
```

```text
transfer_width
Function: view and set the local bus transfer width

List of modes:
0: 8-bit transfer width
1: 16-bit transfer width
2: 32-bit transfer width
```

```text
transfer_mode
Function: view and set the local bus transfer mode

List of modes:
0: direct transfer
1: interrupt transfer
2: DMA transfer
```

### Test Example: 8-Bit Width Transfer

The test script to execute is as follows:

```text
#!/bin/sh

cd /sys/class/lbc/lbc

echo 2 > transfer_mode            // set transfer mode to DMA

echo 0 > transfer_width           // set transfer width to 8 bits

echo 1 > burst_mode               // set mode to BEAT-2

cat message                       // display Local Bus configuration

echo 1 > lbc_init                 // initialize Local Bus

echo 3c > lbc_write               // write data; the data content is the string 3c

echo 1 > lbc_read                 // receive data, which is the last data sent; if received normally, the ASCII code for 3c is printed; any input does not affect the read result.
```

### Executing the Test Script Step by Step

```text
root@OK536:~# cd /sys/class/lbc/lbc
root@OK536:/sys/class/lbc/lbc# 
root@OK536:/sys/class/lbc/lbc# echo 2 > transfer_mode			// set the transfer mode to DMA mode
root@OK536:/sys/class/lbc/lbc# 
root@OK536:/sys/class/lbc/lbc# echo 0 > transfer_width			// set the transfer width to 8-bit
root@OK536:/sys/class/lbc/lbc# 
root@OK536:/sys/class/lbc/lbc# echo 1 > burst_mode 				// set the mode to BEAT-2
root@OK536:/sys/class/lbc/lbc# 
root@OK536:/sys/class/lbc/lbc# cat message  					// check the local bus configuration to see whether it matches the previous settings
[  419.355117] lbc lbc: lbc version 1.0.3
[  419.359331] lbc lbc: now config message: 
[  419.359331] transfer_mode: 2
[  419.359331] transfer_width: 0
[  419.359331] lbc_freq: 50000000
[  419.359331] chain_delay: 30
[  419.359331] burst_mode: 1
[  419.359331] cs_num: 0 
[  419.382585] lbc lbc: [tx] desc virtual first address 0xffffffc011bdd000, physical first address 0x44392000
[  419.393411] lbc lbc: [rx] desc virtual first address 0xffffffc011be5000, physical first address 0x44393000
[  419.404207] lbc lbc: [tx] data virtual first address 0xffffffc011956000, physical first address 0x44390000
[  419.414997] lbc lbc: [rx] data virtual first address 0xffffffc011b06000, physical first address 0x44391000
root@OK536:/sys/class/lbc/lbc# 
root@OK536:/sys/class/lbc/lbc# echo 1 > lbc_init				// initialize the local bus
[  430.250881] sunxi-lbc 2810000.lbc-controller: lbc clks init done
[  431.257818] sunxi-lbc 2810000.lbc-controller: reg 0x00000000 , value = 0x80030002
[  431.266213] sunxi-lbc 2810000.lbc-controller: reg 0x00000004 , value = 0x00011004
[  431.274598] sunxi-lbc 2810000.lbc-controller: reg 0x00000034 , value = 0x000001f4
[  431.282983] sunxi-lbc 2810000.lbc-controller: reg 0x00000010 , value = 0x00010100
[  431.291364] sunxi-lbc 2810000.lbc-controller: reg 0x00000038 , value = 0x00000000
[  431.299746] sunxi-lbc 2810000.lbc-controller: reg 0x00000008 , value = 0x00ffd92f
[  431.308151] sunxi-lbc 2810000.lbc-controller: reg 0x0000003c , value = 0x00000000
[  431.316546] sunxi-lbc 2810000.lbc-controller: reg 0x00000014 , value = 0x00000000
[  431.324935]  0 [0xffffffc011bdd000]: a1010100 110e4000 110e4800 00000000
[  431.332442] 
[  431.334113]  0 [0xffffffc011be5000]: a3010100 110e4400 110e4c00 00000000
[  431.341617] 
root@OK536:/sys/class/lbc/lbc# 
root@OK536:/sys/class/lbc/lbc# echo 3c > lbc_write 				// write data (the string "3c"); "dma tx ok" indicates a successful transfer
[  476.018853]   dma -- iodl =  2 
[  476.027977] lbc lbc: lbc_write_ctrl->386, dma tx ok
root@OK536:/sys/class/lbc/lbc# 
root@OK536:/sys/class/lbc/lbc# echo 1 > lbc_read				// receive data; "dma tx ok" indicates successful reception; 0x33 is the ASCII code for "3" and 0x63 for lowercase "c"
[  483.700272] lbc lbc: lbc_read_ctrl->521 , dma rx ok 
[  483.711023] dma_rx_buffer[0] = 0x33
[  483.714938] dma_rx_buffer[1] = 0x63
```

## FPGA Side

### FPGA Transfer Mode

1. The FPGA currently supports an 8-bit transfer width.

2. The FPGA can store only one host transfer at a time. When the host sends data again, the FPGA overwrites the old data with the new data; when the host reads data, the FPGA sends the stored data back to the host.

3. The host's `gpioa_4` pin determines the FPGA read/write direction. When GPIO is high, the host writes data and the FPGA reads it; when GPIO is low, the host reads data and the FPGA writes it.

## Known Issues:

1. In direct transfer mode, only SINGLE mode is supported. Setting other modes gives the same result as SINGLE mode.

2. In direct transfer mode, reading data blocks and only displays the previously read data.

## Attachments
