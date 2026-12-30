# OKA40i SPI Interface Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/03/2021 | V1.0 | Initial Version |
| 07/11/2023 | V1.1 | 1. Test tools are included in the provided file system and can also be built separately; 2. Added CAN test commands; 3. Added a description of the interrupt pin. |
| 25/09/2024 | V1.2 | Added the method for changing the SPI frequency. |

## Overview

This document introduces how to use the SPI interface on the OKA40i-C development board; users can refer to it for operation.

## SPI-Related Modifications

The method for multiplexing UART2 as SPI1 and then using SPI1-to-CAN is described below.

### 1. Multiplexing UART2 as SPI1

We need to use the UART2 pins for SPI1, so we must ensure the pins are only used by SPI1; we disable UART2 to achieve this.

Modify `lichee/tools/pack/chips/sun8iw11p1/configs/OKA40i_C/sys_config1024x600.fex` (choose the specific file according to the resolution).

Disable and comment out the UART2 content as shown below, at the location shown in the figure.

```text
[uart2]
uart2_used       = 0
;uart2_port       = 2
;uart2_type       = 4
;uart2_tx         = port: PI18<3><1><default><default>
;uart2_rx         = port: PI19<3><1><default><default>
;uart2_rts        = port: PI16<3><1><default><default>
;uart2_cts        = port: PI17<3><1><default><default>

[uart2_suspend]
;uart2_tx         = port: PI18<7><1><default><default>
;uart2_rx         = port: PI19<7><1><default><default>
;uart2_rts        = port: PI16<7><1><default><default>
;uart2_cts        = port: PI17<7><1><default><default>
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1719456878117_c9c0552e_a928_41ab_9abf_0c5a9969c881.png)

Enable the SPI1 configuration and modify the content as shown below, at the location shown in the figure.

```text
[spi1]
spi1_used       = 1
spi1_cs_number  = 1
spi1_cs_bitmap  = 1
spi1_cs0        = port: PI16<2><1><default><default>
;spi1_cs1        = port: PA4<3><1><default><default>
spi1_sclk       = port: PI17<2><default><default><default>
spi1_mosi       = port: PI18<2><default><default><default>
spi1_miso       = port: PI19<2><default><default><default>
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1719456878462_193ee75d_bd8b_435f_a77a_59076a01f04d.png)

Modify the device tree `lichee/linux-3.10/arch/arm/boot/dts/sun8iw11p1-OKA40i_C.dts` to add the SPI interface registration:

```text
&spi1 {
      status = "okay";

spidev1_cs0: spi1_cs0@0{
#address-cells=<1>;
#size-cells=<1>;
compatible = "spidev";
spi-max-frequency = <33000000>;
reg               = <0>;
mode=<0>;
};
};
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1719456878845_f4833c03_3838_40f8_b48a_bd5180f2b566.png)

This completes the addition of SPI1.

### 2. Converting SPI1 to CAN

Based on multiplexing UART2 as SPI1 above, perform the SPI-to-CAN modification.

2.1. Device tree modification: `lichee/linux-3.10/arch/arm/boot/dts/sun8iw11p1-OKA40i_C.dts`

Add a `clocks` registration to define a clock for the MCP2515, as shown in the code below at the location in the figure.

```text
	clocks {
		mcp251x_clock: mcp251x_clock{
			compatible = "fixed-clock";
			#clock-cells = <0>;
			clock-frequency = <8000000>;
		};
	};
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1719456879055_eb4cd66b_82ab_45a7_bc86_5303b4c3105a.png)

Modify the SPI1 registration to replace the SPI1 CS device registration with a CAN device, as shown in the code below at the location in the figure.

```text
&spi1 {
	status = "okay";

mcp2515: mcp2515@0 {
#address-cells=<1>;
#size-cells=<1>;
compatible = "microchip,mcp2515";
pinctrl-names = "default";
reg=<0>;
spi-max-frequency = <1000000>;
clocks = <&mcp251x_clock>;
interrupt-parent = <&pio>;
interrupts = <8 0>;
};
};
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1719456879295_ed45a40a_eab3_4162_8352_522c606a6cde.png)

The MCP2515 chip needs an interrupt pin; here PH08 is registered as the interrupt pin for the MCP2515. Comment out other multiplexed uses of this pin.

In `lichee/tools/pack/chips/sun8iw11p1/configs/OKA40i_C/sys_config1024x600.fex`, comment out the interrupt pin used in the device tree, as shown in the figure.

```text
;gpio_pin_3      = port: PH08<1><3><default><1>
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1719456879523_e23ed070_f337_4f7e_ae86_df9f1edeae35.png)

The first parameter can be selected from the EINT column of the pin multiplexing table as a suitable interrupt pin; EINT0 is number 0,

EINT1 is number 1, and so on.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1719456879895_dc13052a_0966_465a_b091_35d92891956e.png)

The second parameter is defined in the following file and can modify the interrupt trigger state:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1719456880101_94fa5bb6_1ab8_4bbb_931f_283f4af108a2.png)

2.2. Add the driver file `mcp251x.c` to `lichee/linux-3.10/drivers/net/can/mcp251x.c`.

Modify `lichee/linux-3.10/.config` to configure the driver.

Add the content shown below, replacing `# CONFIG_CAN is not set`, at the location shown in the figure.

```text
CONFIG_CAN=y
CONFIG_CAN_RAW=y
CONFIG_CAN_BCM=y
CONFIG_CAN_GW=y
# CAN Device Drivers
# CONFIG_CAN_VCAN is not set
# CONFIG_CAN_SLCAN is not set
CONFIG_CAN_DEV=y
CONFIG_CAN_CALC_BITTIMING=y
# CONFIG_CAN_LEDS is not set
# CONFIG_CAN_AT91 is not set
CONFIG_CAN_MCP251X=y
# CONFIG_CAN_GRCAN is not set
# CONFIG_CAN_SUN4I is not set
# CONFIG_CAN_SJA1000 is not set
# CONFIG_CAN_C_CAN is not set
# CONFIG_CAN_CC770 is not set
# CAN USB interfaces
# CONFIG_CAN_EMS_USB is not set
# CONFIG_CAN_ESD_USB2 is not set
# CONFIG_CAN_KVASER_USB is not set
# CONFIG_CAN_PEAK_USB is not set
# CONFIG_CAN_8DEV_USB is not set
# CONFIG_CAN_SOFTING is not set
CONFIG_CAN_DEBUG_DEVICES=y
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1719456880423_1b750828_f249_4ab5_bb36_15b5709bee1a.png)

Copy `.config` to `lichee/linux-3.10/arch/arm/configs/` and rename it to `sun8iw11p1smp_oka40i_c_defconfig`.

(`sun8iw11p1smp_oka40i_c_defconfig` is the initial configuration file and `.config` is used during compilation; when `.config` is absent, `sun8iw11p1smp_oka40i_c_defconfig` is called to generate a new `.config`.)

2.3. Adding test commands

**The file system extracted from the provided source already includes the `iproute` tool, so you can skip Section 2.3 and directly use the provided file system.**

If you generate the file system yourself, perform Section 2.3 to build the CAN test tools: run `make menuconfig ARCH=arm` in `lichee/buildroot201611`.

Configure according to the options shown in the figure.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1719469859300_9aeb2fe3_4415_42bf_bb0f_fb2d389a07a1.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1719469958582_e530ca4c_ecfd_4792_aa2c_96b86f0c725f.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1719456881174_e850f151_af4a_480f_ace7_af27921b2813.png)

2.4. Full source build and image packaging

After completing the modifications above, compile the kernel, package the file system, and package the image.

Solder the SPI-to-CAN module according to the hardware wiring diagram.

**Note: The existing SPI interface on the development board requires hardware level shifting from 1.8 V to 3.3 V before it can be used for SPI-to-CAN.**

2.5. Test commands

```text
ifconfig can0 down
ip link set can0 up type can bitrate 125000 triple-sampling on 
ifconfig can0 up
# send data
cansend can0 123#12345678
# receive data
candump can0
```

### 3. Modifying the SPI Frequency

Because of clock division limits, different SPI frequencies require specific input frequencies. This document takes a 30 MHz output frequency as an example to describe SPI frequency adaptation.

3.1. Device tree modification

linux-3.10\arch\arm\boot\dts\sun8iw11p1-OKA40i_C.dts

```text
&spi2 {
      status = "okay";
      clock-frequency = <60000000>;  // adjust the SPI controller clock input to 60 MHz
      spidev_cs0: spi2_cs0@0{
                 #address-cells=<1>;
                 #size-cells=<1>;
                 compatible = "spidev";
                 spi-max-frequency = <80000000>;  // this value cannot exceed 80 MHz; the SPI driver checks it
                 reg               = <0>;
                 mode=<0>;
      };

spidev_cs1: spi2_cs1@1{
#address-cells=<1>;
#size-cells=<1>;
compatible = "spidev";
spi-max-frequency = <80000000>;
reg               = <1>;
mode=<0>;

};
};
```

linux-3.10\arch\arm\boot\dts\sun8iw11p1-pwm1.dtsi

```text
spi2: spi@01c17000 {
        #address-cells = <1>;
        #size-cells = <0>;
        compatible = "allwinner,sun8i-spi";
        device_type = "spi2";
        reg = <0x0 0x01c17000 0x0 0x1000>;
        interrupts = <GIC_SPI 12 IRQ_TYPE_LEVEL_HIGH>;
        clocks = <&clk_pll_periph0>, <&clk_spi2>;
        clock-frequency = <60000000>;  // also modify the clock here to prevent the change from failing
        pinctrl-names = "default", "sleep";
        pinctrl-0 = <&spi2_pins_a &spi2_pins_b>;
        pinctrl-1 = <&spi2_pins_c>;
        spi2_cs_number = <2>;
        spi2_cs_bitmap = <3>;
        status = "okay";  // change to okay
};
```

In `lichee/linux-3.10/drivers/spi/spi-sunxi.c`, comment out the content in the box to enable delayed sampling.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1727228665825_7c34d713_ff33_414c_ad07_f792f1eeb242.png)

3.2. Clock check

After flashing to the core board, use the debug function in the system to check whether the frequency was modified successfully.

```text
# mount -t debugfs none /sys/kernel/debug  // mount the debug interface at /sys/kernel/debug
# cat /sys/kernel/debug/clk/clk_summary  // check the SPI-related clock frequencies (only SPI clock information is kept here)
   clock                        enable_cnt  prepare_cnt  rate
---------------------------------------------------------------------
    pll_periph0                 3           3            600000000  # 600MHz
       spi2                     1           1            60000000   #  60MHz
       spi0                     1           1            100000000  # 100MHz
```

The debug information confirms that the clock was successfully changed to 60 MHz.

3.3. Test

Use the `fltest_spi` application to check whether SPI works properly at 30 MHz.

```text
# fltest_spi -s 30000000  // set the clock frequency to 30 MHz
spi mode: 0
bits per word: 8
max speed: 30000000 Hz (30000 KHz)

FF FF FF FF FF FF
40 00 00 00 00 95
FF FF FF FF FF FF
FF FF FF FF FF FF
FF FF FF FF FF FF
DE AD BE EF BA AD
F0 0D
```

Use an oscilloscope to verify that the clock frequency meets the requirement; here the CLK pin waveform is checked.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-spi-interface/1723276698214_2d029976_c08d_4db2_81a5_d9d32dd342ff.png)

The result shows a frequency of approximately 30 MHz. The actual waveform is affected by PIO toggle rate, hardware design, and other factors.
