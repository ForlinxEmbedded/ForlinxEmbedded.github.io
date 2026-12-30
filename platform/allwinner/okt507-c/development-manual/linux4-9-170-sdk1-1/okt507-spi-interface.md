# OKT507 SPI Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Linux 4.9.170. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/03/2022 | V1.0 | Initial Version |
| 26/07/2022 | V1.1 | Added the storage path of the test tools. |
| 15/11/2022 | V1.2 | Updated the CAN test tool path and added related tools to the document directory. |
| 20/06/2023 | V1.3 | Fixed issues in the manual. |
| 26/04/2024 | V1.4 | Added the method for testing SPI independently. |

## Overview

This document introduces how to use the SPI interface on the OKT507-C development board; users can refer to it for operation.

## Implementing SPI-to-CAN on OKT507

- Note: this method applies to SPI-to-CAN conversion using the MCP2515 module.

### I. Software Modification

#### Selecting Pins

The pins on the OKT507 development board are not configured for SPI by default. First identify the pins needed for SPI-to-CAN: the SPI function pins and an interrupt pin for the CAN module.

SPI requires four pins (CS0, CLK, MOSI, MISO) and the CAN module requires one interrupt pin, which can be any pin with interrupt capability. According to the FETT507 Pin Multiplexing Table (in the hardware documentation), two pin groups can be used for SPI. PC3 and PC4 are currently used as BOOT-SEL1 and BOOT-SEL2, so **spi1** is selected here.

The pins corresponding to `spi1` are used for audio by default. Multiplexing them to SPI means the audio function cannot be used.

| Pin Name | Default Function | Function as SPI |
| --- | --- | --- |
| PC0 | SPI0-CLK | SPI0_CLK |
| PC2 | SPI0-MOSI | SPI0_MOSI |
| PC3 | BOOT-SEL1 | SPI0_CS0 |
| PC4 | BOOT-SEL2 | SPI0_MISO |
| **PH5** | **I2S3-MCLK** | **SPI1_CS0** |
| **PH6** | **I2S3-BCLK** | **SPI1_CLK** |
| **PH7** | **I2S3-LRCK** | **SPI1_MOSI** |
| **PH8** | **I2S3-DOUT0** | **SPI1_MISO** |

PH9 is selected as the interrupt pin of the CAN module (users can choose any pin with interrupt capability according to their actual situation).

| Pin Name | Default Function | Function as Interrupt Pin |
| --- | --- | --- |
| **PH9** | **I2S3-DIN0** | **PH_EINT9** |

#### Related Device Trees

The device trees used in this task are as follows:

kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi

kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi

kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-clk.dtsi

#### Removing the Original Configuration of Selected Pins

According to the FETT507-C Pin Multiplexing Table (in the hardware documentation), the default functions of the selected pin group are as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-spi-interface/1725420041555_b6032083_682e_4764_a48c_1c895663a52f.png)

Search for PH5 in `sun50iw9p1-pinctrl.dtsi`: `ahub_daudio3_pins_a` and `ahub_daudio3_pins_b` are used for audio. Using `grep "ahub_daudio3_pins_a" ./ -nr` in the device tree path shows that they are referenced in `sun50iw9p1.dtsi`:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-spi-interface/1725420041831_fb1850b6_ea8f_4371_963b_dbc50f22ec9f.png)

Open `sun50iw9p1.dtsi`: the `ahub_daudio3` node references them, with `status` set to `disabled` (disabled by default).

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-spi-interface/1725420042063_c21e2553_be35_4711_857c_eb910857cccd.png)

Since this device tree sets `disabled`, continue to its parent device tree `OKT507-C-Common.dtsi`. `OKT507-C-Common.dtsi` enables it; disable `ahub_daudio3` with `status = "disabled"`. This releases PH5, PH6, PH7, PH8, and PH9.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-spi-interface/1725420042285_8f1c8e28_f382_4699_ab8c_37309c02523e.png)

#### Configuring `spi1`

##### 4.1 Adding the `spi1` Configuration

Open `kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi` and add the `spi1` device after `spi0`.

```text
spi1: spi@05011000 {
        #pinctrl-0 = <&spi1_pins_a &spi1_pins_b>;
        #pinctrl-1 = <&spi1_pins_c>;
        spi_slave_mode = <0>;
        status = "okay";
        spidev1_cs0: spi1_cs0@0{
                #address-cells=<1>;
                #size-cells=<1>;
                compatible = "spidev";
                spi-max-frequency = <1000000>;
                reg               = <0>;
                mode=<0>;
                status = "okay";
        };
};
```

##### 4.2 Enabling the `spi1` Configuration

Open the `sun50iw9p1.dtsi` device tree file and change `status` to `okay`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-spi-interface/1725420042510_4a21d000_8e3c_4093_8506_48fd1eea3676.png)

##### 4.3 Clock and Pin Configuration for `spi1`

**Clock**: By inspecting `sun50iw9p1-clk.dtsi` you can see the contents of `clk_pll_periph0` and `clk_spi1`; the default configuration is sufficient. Images are not repeated here; you may check them yourself.

**Pins**: By inspecting `sun50iw9p1-pinctrl.dtsi` you can see the contents of `spi1_pins_a`, `spi1_pins_b`, and `spi1_pins_c`. The pins used are PH5, PH6, PH7, and PH8.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-spi-interface/1725420042722_96d754ef_c8d7_48b0_b8c1_a41451436ab6.png)

#### SPI Test

Flash the built image to the development board (see the OKT507 User Manual) and copy `fltest_spi` from the SPI test tool in the materials to the board. You can copy it directly to `/usr/bin` so that its path does not need to be specified when running it.

- The SPI test tool can be found in the attachment: **SPI Test Tool**

Log in to the development board and check whether a `spidev1.0` device node exists under `/dev`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-spi-interface/1725420914429_ab65eedf_dd54_4283_8608_e38e4f0fb046.png)

To test SPI, short the MOSI and MISO pins. Check the pin multiplexing table and the hardware schematic.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-spi-interface/1725420043347_91ec3e05_3658_48bc_9e19_f8b3fcd02060.png)

Consult the WM8960 chip datasheet to locate these two pins on the chip, then short them together.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-spi-interface/1725420043661_b2021e55_e2e4_4881_8cf4_87e7a8ba6c50.png)

Refer to the following test commands:

```text
root@forlinx:/# fltest_spi -D /dev/spidev1.0
spi mode: 0
bits per word: 8
max speed:  500000 Hz (500KHz)

FF FF FF FF FF FF
40 00 00 00 00 95
FF FF FF FF FF FF
FF FF FF FF FF FF
FF FF FF FF FF FF
DE AD BE EF BA AD
F0 0D
```

#### Configuring the SPI-to-CAN Device

##### 6.1 Adding the Device

In `OKT507-C-Common.dtsi`, add the SPI-to-CAN nodes after the `spi0` node, as shown below:

```text
spi1: spi@05011000 {
	pinctrl-0 = <&spi1_pins_a &spi1_pins_b>;
	pinctrl-1 = <&spi1_pins_c>;
	spi_slave_mode = <0>;
	status = "okay";

can0: can@0 {
compatible = "microchip,mcp2515";
pinctrl-names = "default";
pinctrl-0 = <&mcp2515_int>;
reg = <0>;
spi-max-frequency = <1000000>;
clocks = <&clk_osc8m>;
interrupt-parent = <&pio>;
interrupts = <PH 9 IRQ_TYPE_LEVEL_LOW>;
status = "okay";
};
};
```

##### 6.2 Clock Configuration

Registering CAN uses a clock and an interrupt pin. PH9 became available earlier when audio was disabled, but the 8 MHz clock `clk_osc8m` used here has not yet been registered.

Open `sun50iw9p1-clk.dtsi` and add `clk_osc8m` under `clk_osc48m`.

```text
clk_osc8m: osc8m {
	#clock-cells = <0>;
	compatible = "allwinner,fixed-clock";
	clock-frequency = <8000000>;
	clock-output-names = "osc8m";
};
```

If a 24 MHz crystal is used, you can also register `clk_osc24m` and change `clock-frequency` to `24000000`.

##### 6.3 Interrupt Pin Configuration

Add to `OKT507-C-Common.dtsi`. Search this device tree for `pio: pinctrl@0300b000` and add the following configuration to that node.

```text
mcp2515_int: can0@0 {
	allwinner,pins = "PH9";
	allwinner,pname = "mcp2515_int";
	allwinner,function = "irq";
	allwinner,muxsel = <6>;
	allwinner,drive = <1>;
	allwinner,pull = <0>;
};
```

##### 6.4 MCP2515 Driver Configuration

At this point, the device tree modifications are complete. Next, add the MCP2515 driver configuration. The driver is located at **kernel/linux-4.9/drivers/net/can/spi/**; you can see `mcp251x.c`. Open the `Makefile` in that directory; `CONFIG_CAN_MCP251X` is already configured there.

Enter the `kernel/linux-4.9` directory and run the following command:

```text
make sun50iw9p1smp_longan_defconfig ARCH=arm64
make menuconfig ARCH=arm64
```

In the graphical configuration interface, add the MCP2515 driver configuration, selecting the following option at each directory level:

```text
[*] Networking support  --->
	<*>CAN bus subsystem support  --->
		CAN Device Drivers  --->
			CAN SPI interfaces  --->
				<*> Microchip MCP251x SPI CAN controllers
```

The contents in the brackets `[ ]` above are toggled with the spacebar: `*` means built into the kernel, `M` means built as a module, and empty means not built. Here it must be built into the kernel.

After the modification, select save to save the file as `.config`.

Once the modification is complete, compile the source code according to the manual to generate the image.

**Note:**

- **After configuring menuconfig, save as `.config`; a single-step kernel build with `./build.sh kernel` will use this `.config`**

- **If you run `./build.sh` for a full build, `sun50iw9p1smp_longan_defconfig` will be loaded again as `.config`, and your previous configuration will be lost. Therefore, back up the saved `.config` after modifying it with menuconfig; before a full build, rename it to `sun50iw9p1smp_longan_defconfig` and replace the file of the same name under `kernel/linux-4.9/arch/arm64/configs`**

#### CAN Test

Flash the built image to the development board (see the OKT507 User Manual) and extract the relevant CAN test tools from the materials to the board.

- The CAN test tool can be found in the attachment: **CAN Test Tool**

Connect the SPI-to-CAN module to the development board and communicate with another CAN device. Refer to the following test commands:

```text
ifconfig can0 down            //disablecan0
ip link set can0 up type can bitrate 125000 triple-sampling on //set the can0 bitrate to 125000
ifconfig can0 up              //bring up can0
cansend can0 123#12345678     //can0send data
candump can0                  //can0receive data
```

### II. Hardware Modifications

To use an SPI-to-CAN module on the T507 development board, first remove components C132 and U18 from the board, then connect the SPI-to-CAN module to the board with jumper wires as follows:

| Core Board Signal Name | SPI-to-CAN Signal | Jumper Location in Figure 1 | Jumper Location in Figure 2 |
| --- | --- | --- | --- |
| B14 PH-I2S3-MCLK | SPI1_CS0 | 11: NetC133_2 | 3 SPICS_3V3 |
| A13 PH-I2S3-BCLK | SPI1_CLK | 12: NetC132_2 | 1 SPICLK_3V3 |
| E12 PH-I2S3-LRCK | SPI1_MOSI | 13: E12 PH-I2S3-LRCK | 8 SPIMOSI_3V3 |
| B11 PH-I2S3-DOUT0 | SPI1_MISO | 14: B11 PH-I2S3-DOUT0 | 10 SPIMISO_3V3 |
| C11 PH-I2S3-DIN0 | PH_EINT9 | 16: C11 PH-I2S3-DIN0 | 2 INT_3V3 |

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-spi-interface/1725420044105_667b0a73_7477_44ef_860e_b6bdaca5dfd9.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-spi-interface/1725420044303_4e118c0f_0fed_49a4_81ae_97e6ae264405.png)

The 5 V main power supply for the SPI-to-CAN module can be obtained from R194 and R199 directly below the audio chip, as shown in the figure below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-spi-interface/1725420044603_6de85d1a_ac85_4a87_bb39_52bac25f0477.png)

## Attachments

### SPI Test Tool

#### CAN Test Tool
