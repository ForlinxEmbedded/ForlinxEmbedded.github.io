# OKMX8MP Linux 5.4.70 Porting an SPI-to-CAN Module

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
| 06/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to port an SPI-to-CAN module on the OKMX8MP Linux 5.4.70 system.

**Notes:**

+ **This chapter provides porting methods for two SPI-to-CAN chips: MCP2515 and MCP2518.**
+ **MCP2515 is a standard SPI-to-CAN chip, supported by default on the OKMX8MM development board.**
+ **MCP2518 is an SPI-to-CAN FD chip, supported by default on the OKMX8MQ development board.**

## 1. Using the MCP2515 SPI-to-CAN Chip

**Note: The OKMX8MP kernel source already includes the MCP2515 driver; only the device tree and driver configuration need to be modified.**

Driver path: `OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/net/can/spi/mcp251x.c`

### 1.1 Driver Configuration

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk/OK8MP-linux-kernel/$ vi arch/arm64/configs/OK8MP-C_defconfig
```

Add the following at any position:

```plain
CONFIG_CAN_MCP251X=y
```

### 1.2 Modifying the Device Tree

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk/OK8MP-linux-kernel/$ vi arch/arm64/boot/dts/freescale/OK8MP-C.dts
```

1. Add the clock node:

```plain
[……]
/ {
        model = "Forlinx OK8MPlus-C board";
compatible = "forlinx,ok8mp-c", "fsl,imx8mp-evk", "fsl,imx8mp";

        clocks {
                mcp251x_clock: mcp251x_clock{
                        compatible = "fixed-clock";
                        #clock-cells = <0>;
                        clock-frequency = <8000000>;
                };
        };

        reserved-memory {
                #address-cells = <2>;
[……]
```

2. In the `ecspi2` node, disable the existing `spidev1` child node and add the MCP2515 child node:

```plain
[……]
&ecspi2 {
        #address-cells = <1>;
        #size-cells = <0>;
        fsl,spi-num-chipselects = <1>;
        pinctrl-names = "default";
        pinctrl-0 = <&pinctrl_ecspi2 &pinctrl_ecspi2_cs>;
        cs-gpios = <&gpio5 13 GPIO_ACTIVE_LOW>;
        status = "okay";
/*
        spidev1: spi@0 {
                reg = <0>;
                compatible = "rohm,dh2228fv";
                spi-max-frequency = <500000>;
        };
*/
 can0: mcp2515@0 {
                compatible = "microchip,mcp2515";
                reg = <0>;
                spi-max-frequency = <10000000>;
                clocks = <&mcp251x_clock>;
                interrupt-parent = <&gpio4>;
                interrupts = <21 0x2>;
        };
};
[……]
```

3. Add the interrupt pin configuration:

```plain
[……]
pinctrl_ecspi2: ecspi2grp {
        fsl,pins = <
                MX8MP_IOMUXC_ECSPI2_SCLK__ECSPI2_SCLK		0x82
                MX8MP_IOMUXC_ECSPI2_MOSI__ECSPI2_MOSI		0x82
                MX8MP_IOMUXC_ECSPI2_MISO__ECSPI2_MISO		0x82
                MX8MP_IOMUXC_SAI2_RXFS__GPIO4_IO21			0x40000
                >;
        };
[……]
```

4. Build the source code and flash the image.

### 1.3 Verification After Boot

1. Connect an MCP2515 adapter board to the SPI2 interface on the development board and boot the board.
2. Check whether the driver was loaded successfully:

```plain
root@OK8MP:~# lsmod
Module						Size			Used			by
can_raw						20480		1
can							28672		1				can_raw
vvcam_video					32768		0
moal						716800		1
mlan						499712		1				moal
cdc_acm					32768		0
xr_usb_serial_common		45056		0
vvcam_isp					69632		1
vvcam_dwe					20480		1
imx8_media_dev				20480		0
basler_camera_driver			16384		0
crct10dif_ce					16384		1
edt_ft5x06					24576		0
basler_camera_driver_vvcam	16384		0
goodix						24576		0
mcp251x					24576		0
flexcan						32768		0
can_dev						36864		2				mcp251x,flexcan
```

3. Check whether the device nodes were created:

```plain
root@OK8MP:~# ifconfig -a
can0	Link encap:UNSPEC  HWaddr 00-00-00-00-00-00-00-00-00-00-00-00-00-00-00-00
        UP RUNNING NOARP  MTU:16  Metric:1
        RX packets:2 errors:0 dropped:0 overruns:0 frame:0
        TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
        collisions:0 txqueuelen:10
        RX bytes:16 (16.0 B)  TX bytes:0 (0.0 B)
        Interrupt:31

can1	Link encap:UNSPEC  HWaddr 00-00-00-00-00-00-00-00-00-00-00-00-00-00-00-00
        NOARP  MTU:16  Metric:1
        RX packets:0 errors:0 dropped:0 overruns:0 frame:0
        TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
        collisions:0 txqueuelen:10
        RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)

can2	Link encap:UNSPEC  HWaddr 00-00-00-00-00-00-00-00-00-00-00-00-00-00-00-00
        NOARP  MTU:16  Metric:1
        RX packets:0 errors:0 dropped:0 overruns:0 frame:0
        TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
        collisions:0 txqueuelen:10
        RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)
        Interrupt:32
[……]
```

> **Note:**
>
> + **The CAN node number created by the SPI-to-CAN chip is not fixed; determine which node belongs to SPI-to-CAN by elimination.**
> + **Native CAN nodes have an `Interrupt` property: native CAN1 has interrupt value 31 and native CAN2 has 32. The node without an interrupt is the MCP2515 SPI-to-CAN node.**
> + **In the results above, the SPI-to-CAN software node is `can1`;**
>
> **CAN1 corresponds to software node `can0`;**
>
> **CAN2 corresponds to software node `can2`.**

### 1.4 Testing SPI-to-CAN Functionality

Connect the SPI-to-CAN interface to native CAN1 for testing:

Connect the H terminal of CAN1 to the H terminal of the SPI-to-CAN device, and the L terminal of CAN1 to the L terminal of the SPI-to-CAN device.

1. Set the bitrate of CAN devices `can0` and `can1` to 500 KHz (500000).

```plain
root@OK8MP:~# ip link set can0 type can bitrate 500000 triple-sampling on
root@OK8MP:~# ip link set can1 type can bitrate 500000 triple-sampling on
```

1. Bring up CAN devices `can0` and `can1`:

```plain
root@OK8MP:~# ifconfig can0 up
root@OK8MP:~# ifconfig can1 up
```

1. Configure `can0` as the receiver and `can1` as the transmitter:

```plain
root@OK8MP:~# candump can0 &
root@OK8MP:~# cansend can1 1F334455#1122334455667788
can0 1F334455 [8] 11 22 33 44 55 66 77 88
```

Send a standard CAN frame with default ID `0x1F334455` and data `0x11 22 33 44 55 66 77 88`.

## 2. Using the MCP2518 SPI-to-CAN FD Chip

**Note: The OKMX8MP kernel source does not include the MCP2518 driver. Obtain the driver source yourself or contact Forlinx.**

Driver path: the MCP2518 source copied from the OKMX8MQ source tree is used here.

### 2.1 Porting the Driver

1. Place the MCP2518 driver source in a folder named `mcp25xxfd` under `OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/net/can/spi/`. The folder contains the following files:

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk/OK8MP-linux-kernel/$ ls drivers/net/can/spi/mcp25xxfd/
Kconfig     Makefile    mcp251xfd-core.c   mcp251xfd-crc16.c   mcp251xfd.h   mcp251xfd-regmap.c
```

2. Modify `Kconfig` under `drivers/net/can/spi/`:

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk/OK8MP-linux-kernel/$ vi drivers/net/can/spi/Kconfig
[……]
       Driver for the Microchip MCP251x and MCP25625 SPI CAN
       controllers.
source "drivers/net/can/spi/mcp25xxfd/Kconfig"
endmenu
```

3. Modify `Makefile` under `drivers/net/can/spi/`:

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk/OK8MP-linux-kernel/$ vi drivers/net/can/spi/Makefile
[……]
obj-$(CONFIG_CAN_HI311X)	+=	hi311x.o
obj-$(CONFIG_CAN_MCP251X)	+=	mcp251x.o
obj-y				+=	mcp25xxfd/
```

4. Modify the relevant files under `drivers/net/can/` to add settings matching the MCP2518 driver:

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk/OK8MP-linux-kernel/$ vi include/linux/can/rx-offload.h
[……]
int can_rx_offload_add_fifo(struct net_device *dev,
                 struct can_rx_offload *offload,
                 unsigned int weight);
int can_rx_offload_add_manual(struct net_device *dev,
            struct can_rx_offload *offload,
            unsigned int weight);
 int can_rx_offload_irq_offload_timestamp(struct can_rx_offload *offload,
                      u64 reg);
 int can_rx_offload_irq_offload_fifo(struct can_rx_offload *offload);
[……]
```

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk/OK8MP-linux-kernel/$ vi drivers/net/can/rx-offload.c
[……]
EXPORT_SYMBOL_GPL(can_rx_offload_add_fifo);

int can_rx_offload_add_manual(struct net_device *dev,
                        struct can_rx_offload *offload,
                                        unsigned int weight)
{
        if (offload->mailbox_read)
                        return -EINVAL;
            return can_rx_offload_init_queue(dev, offload, weight);
}
EXPORT_SYMBOL_GPL(can_rx_offload_add_manual);

 void can_rx_offload_enable(struct can_rx_offload *offload)
 {
     napi_enable(&offload->napi);[……]
```

5. Add the driver configuration:

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk/OK8MP-linux-kernel/$ vi arch/arm64/configs/OK8MP-C_defconfig
```

Add the following at any position:

```plain
CONFIG_CAN_MCP25XXFD=y
```

### 2.2 Modifying the Device Tree

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk/OK8MP-linux-kernel/$ vi arch/arm64/boot/dts/freescale/OK8MP-C.dts
```

1. Add the clock node:

```plain
[……]
/ {
        model = "Forlinx OK8MPlus-C board";
compatible = "forlinx,ok8mp-c", "fsl,imx8mp-evk", "fsl,imx8mp";

        clocks {
                mcp2518fd_clock: mcp2518fd_clock{
                        compatible = "fixed-clock";
                        #clock-cells = <0>;
                        clock-frequency = <40000000>;
                };
        };

        reserved-memory {
                #address-cells = <2>;
[……]
```

2. In the `ecspi2` node, disable the existing `spidev1` child node and add the MCP2518 child node:

```plain
[……]
&ecspi2 {
        #address-cells = <1>;
        #size-cells = <0>;
        fsl,spi-num-chipselects = <1>;
        pinctrl-names = "default";
        pinctrl-0 = <&pinctrl_ecspi2 &pinctrl_ecspi2_cs>;
        cs-gpios = <&gpio5 13 GPIO_ACTIVE_LOW>;
        status = "okay";
/*
        spidev1: spi@0 {
                reg = <0>;
                compatible = "rohm,dh2228fv";
                spi-max-frequency = <500000>;
        };
*/
 mcp1:mcp2518fd@0 {
                compatible = "microchip,mcp2518fd";
                reg = <0>;
                spi-max-frequency = <20000000>;
                clocks = <&mcp2518fd_clock>;
                interrupts-extended = <&gpio4 21 IRQ_TYPE_LEVEL_LOW>;
        };
};
[……]
```

3. Add the interrupt pin configuration:

```plain
[……]
pinctrl_ecspi2: ecspi2grp {
        fsl,pins = <
                MX8MP_IOMUXC_ECSPI2_SCLK__ECSPI2_SCLK		0x82
                MX8MP_IOMUXC_ECSPI2_MOSI__ECSPI2_MOSI		0x82
                MX8MP_IOMUXC_ECSPI2_MISO__ECSPI2_MISO		0x82
                MX8MP_IOMUXC_SAI2_RXFS__GPIO4_IO21			0x40000
                >;
        };
[……]
```

4. Build the source code and flash the image.

### 2.3 Verification After Boot

1. Connect an MCP2518 adapter chip to the SPI2 interface on the development board (Forlinx does not sell an MCP2518 adapter module; customers must prepare their own module or a carrier board with MCP2518), and boot the board.
2. Use `ifconfig -a` to check whether the node was created:

```plain
root@OK8MP:~# ifconfig -a
can0	Link encap:UNSPEC  HWaddr 00-00-00-00-00-00-00-00-00-00-00-00-00-00-00-00
        UP RUNNING NOARP  MTU:16  Metric:1
        RX packets:2 errors:0 dropped:0 overruns:0 frame:0
        TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
        collisions:0 txqueuelen:10
        RX bytes:16 (16.0 B)  TX bytes:0 (0.0 B)
        Interrupt:31

can1	Link encap:UNSPEC  HWaddr 00-00-00-00-00-00-00-00-00-00-00-00-00-00-00-00
        NOARP  MTU:16  Metric:1
        RX packets:0 errors:0 dropped:0 overruns:0 frame:0
        TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
        collisions:0 txqueuelen:10
        RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)
Interrupt:198

can2	Link encap:UNSPEC  HWaddr 00-00-00-00-00-00-00-00-00-00-00-00-00-00-00-00
        NOARP  MTU:16  Metric:1
        RX packets:0 errors:0 dropped:0 overruns:0 frame:0
        TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
        collisions:0 txqueuelen:10
        RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)
        Interrupt:32
[……]
```

> **Note:**
>
> + **The CAN node number created by the SPI-to-CAN FD chip is not fixed; determine which node belongs to SPI-to-CAN FD by elimination.**
> + **Native CAN1 has interrupt value 31 and native CAN2 has 32; any other CAN node is the MCP2518 SPI-to-CAN FD node.**
> + **In the results above, the SPI-to-CAN FD software node is `can1`;**
>
> **CAN1 corresponds to software node `can0`;**
>
> **CAN2 corresponds to software node `can2`.**

### 2.4 Testing SPI-to-CAN FD Functionality

Connect the SPI-to-CAN FD interface to native CAN1 for testing:

Connect the H terminal of CAN1 to the H terminal of the SPI-to-CAN device, and the L terminal of CAN1 to the L terminal of the SPI-to-CAN device.

+ Standard CAN function test
1. Set the bitrate of CAN devices `can0` and `can1` to 500 KHz (500000).

```plain
root@OK8MP:~# ip link set can0 type can bitrate 500000 triple-sampling on
root@OK8MP:~# ip link set can1 type can bitrate 500000 triple-sampling on
```

2. Bring up CAN devices `can0` and `can1`:

```plain
root@OK8MP:~# ifconfig can0 up
root@OK8MP:~# ifconfig can1 up
```

3. Configure `can0` as the receiver and `can1` as the transmitter:

```plain
root@OK8MP:~# candump can0 &
root@OK8MP:~# cansend can1 1F334455#1122334455667788
can0 1F334455 [8] 11 22 33 44 55 66 77 88
```

Send a standard CAN frame with default ID `0x1F334455` and data `0x11 22 33 44 55 66 77 88`.

+ CAN FD function test
4. Shut down the `can0` and `can1` interfaces before applying the following configuration:

```plain
root@OK8MP:~# ifconfig can0 down
root@OK8MP:~# ifconfig can1 down
```

5. Configure `can0` with an arbitration bitrate of 500k and a data bitrate of 4M:

```plain
root@OK8MP:~# ip link set can0 up type can bitrate 500000 sample-point 0.75 dbitrate 4000000 dsample-point 0.8 fd on
```

6. Configure `can1` with an arbitration bitrate of 500k and a data bitrate of 4M:

```plain
root@OK8MP:~# ip link set can1 up type can bitrate 500000 sample-point 0.75 dbitrate 4000000 dsample-point 0.8 fd on
```

7. Bring up the `can0` and `can1` interfaces before running the following test:

```plain
root@OK8MP:~# ifconfig can0 up
root@OK8MP:~# ifconfig can1 up
```

8. Receive data on `can0` using `candump`:

```plain
root@OK8MP:~# candump can0 &
```

9. Send random frame data through `can1`:

```plain
root@OK8MP:~# cangen -m can1
can0 411 [20] 9B B9 80 05 67 E2 02 58 9B B9 80 05 67 E2 02 58 9B B9 80 05
can0 0CC7E232 [08] BF 54 31 17 05 A4 F6 2F
can0 02A7FEC5 [8] remote request
can0 64C [16] EA 67 E6 23 7F C9 3F 4B EA 67 E6 23 7F C9 3F 4B
can0 0177E789 [8] 71 C6 78 69 B4 26 46 54
[…]
```
