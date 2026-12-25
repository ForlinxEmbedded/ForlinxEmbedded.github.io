# OKMX9352 Linux 6.1.36 SPI Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2023 | V1.0 | Initial Version |

## Overview

This document describes how to use SPI on the OKMX93xx series development board.

> **Note:** Please refer to [Kernel and Device Tree Modification](../kernel-device-tree/okmx9352-linux6-1-36-kernel-and-device-tree-modification.md) to confirm which device tree you are using.

## 1. SPI Master Mode

The OKMX93 carrier board exposes the LCD interface via a pin header. When the LCD display is not needed, the LCD pins can be multiplexed for other functions. The following describes how to multiplex LCD pins as SPI.

### 1.1 Check the Pin Multiplexing Table

Open `FET-MX93xx-C Pin Multiplexing Reference` in the hardware materials. In the first column, find GPIO under the function category; the first few columns show the functions on the development board, while the Alt0–Alt7 columns show the functions that each pin can be multiplexed to. Taking SPI3 as an example, the table shows that `GPIO_IO07`–`GPIO_IO11` can be used as SPI3:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870385354_8bc46b80_53b2_40e5_b6ae_e762f86ddbed.png)

### 1.2 Check the Macro Definitions

Enter the kernel source directory:

```plain
forlinx@ubuntu:~$ cd /home/forlinx/ok-mx93/OKMX93-linux-sdk
forlinx@ubuntu:~/ok-mx93/OKMX93-linux-sdk$ vi OKMX93-linux-kernel/arch/arm64/boot/dts/freescale/imx93-pinfunc.h
```

Find `MX93_PAD_GPIO_IO07` to see the macro definitions for the SPI function:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870385640_7f07b029_3629_47a7_8a52_99ad11b6d300.png)

To multiplex as SPI3, the following macro definitions are required:

```plain
#define MX93_PAD_GPIO_IO08__LPSPI3_PCS0            0x0030 0x01E0  0x0000 0x1 0x0
#define MX93_PAD_GPIO_IO09__LPSPI3_SIN             0x0034 0x01E4  0x0000 0x1 0x0
#define MX93_PAD_GPIO_IO10__LPSPI3_SOUT            0x0038 0x01E8  0x0000 0x1 0x0
#define MX93_PAD_GPIO_IO11__LPSPI3_SCK             0x003C 0x01EC  0x0000 0x1 0x0
```

### 1.3 Modify the Device Tree

Open the device tree in use; the factory default is:

```plain
forlinx@ubuntu:~/ok-mx93/OKMX93-linux-sdk$ vi OKMX93-linux-kernel/arch/arm64/boot/dts/freescale/OK-MX93-C.dts
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870385873_4883b426_ea1d_4b4b_a698_4e305bdedfb7.png)

Configure the `lpspi3` node as follows:

```plain
&lpspi3 {
          fsl,spi-num-chipselects = <1>;
          pinctrl-names = "default", "sleep";
          pinctrl-0 = <&pinctrl_lpspi3>;
          pinctrl-1 = <&pinctrl_lpspi3>;
          cs-gpios = <&gpio2 8 GPIO_ACTIVE_LOW>;
          status = "okay";

          spidev0: spi@0 {
                  reg = <0>;
                  compatible = "lwn,bk4";
                  spi-max-frequency = <1000000>;
              };
};
```

Configure pin multiplexing by creating the `pinctrl_spi3` node under `&iomuxc`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870386106_6955304e_a881_41a8_8500_dc900305f7a9.png)

```plain
pinctrl_lpspi3: lpspi3grp {
        fsl,pins = <
                MX93_PAD_GPIO_IO08__GPIO2_IO08          0x3fe
                MX93_PAD_GPIO_IO09__LPSPI3_SIN          0x3fe
                MX93_PAD_GPIO_IO10__LPSPI3_SOUT         0x3fe
                MX93_PAD_GPIO_IO11__LPSPI3_SCK          0x3fe
        >;
};
```

Because LCD pins are used, disable the LCD node and comment out the conflicting pin multiplexing sections:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870386324_b2c3a198_305c_41f5_87a4_526972770a68.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870386538_597bcc2c_5b67_401a_89e1_48b8f2646b1e.png)

Turn off the RGB-LCD node:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870386741_350b9d75_6f60_46c0_b740_73ff6aebba07.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870386920_f6faff80_81bc_4090_ae08_63a7151cc298.png)

### 1.4 Rebuild the Device Tree

```plain
forlinx@ubuntu:~/ok-mx93/OKMX93-linux-sdk$ ./build.sh kernel
```

> **Note:** Set up the environment variables before compiling.

### 1.5 Update the Device Tree Separately

Copy `/home/forlinx/ok-mx93/OKMX93-linux-sdk/images/OK-MX93-C.dtb` to `/run/media/Boot-mmcblk0p1` on the board, then reboot the board.

### 1.6 Compile an Application for Verification

Put `spi.c` from the attachments into `OKMX93-linux-sdk/appsrc/forlinx-cmd` and cross-compile it into an arm64 executable.

Cross-compile with the following command; an executable named `fltest-spi` is generated in the current directory:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870387123_8de712ec_f7dd_4029_afb8_bc9803992a74.png)

```plain
forlinx@ubuntu:~/ok-mx93/OKMX93-linux-sdk/appsrc/forlinx-cmd$ $CC spi.c -o fltest-spi
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870387384_a2e96b3d_a99c_43bd_b101_20eae4509e38.png)

Copy the generated executable to `/usr/bin` on the development board, short pins 6 and 7 of P6, and test with the following command. If the received data is as shown, SPI communication is working normally:

```plain
root@ok-mx93:~# fltest-spi -D /dev/spidev0.0
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870387587_cda2df61_111c_46f8_a04a_1b75a7a2ff91.png)

To attach multiple devices to one SPI bus, make the following changes:

Add a CS pin:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870387800_2b569aba_a120_4127_8c04_abe8f46d0416.png)

Create another SPI device:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870388003_5d950a4c_c13f_4254_a905_f5b547fd9bc8.png)

After rebuilding the device tree, `spi0.0` and `spi0.1` nodes are generated under `/dev`; operating the corresponding nodes enables one-master/multiple-slave communication:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1718870388207_fadb161b_3635_4716_903b_3aa49424f1dc.png)

[spi.c](https://forlinx-book.yuque.com/attachments/yuque/0/2024/c/22794272/1730873160739-e18ccaf6-2ad6-4011-9a14-fac8d0adeaba.c)

## 2. SPI Slave Mode

### 2.1 Modify the Device Tree

Open the device tree in use; the factory default is:

```plain
forlinx@ubuntu:~/ok-mx93/OKMX93-linux-sdk$ vi OKMX93-linux-kernel/arch/arm64/boot/dts/freescale/OK-MX93-C.dts
```

Add the `&lpspi` node:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1730957425535_3ed8b203_b195_4d06_b3d4_0cba067b5edc.png)

```plain
&lpspi6{
        #address-cells = <0>;
        fsl,spi-num-chipselects = <1>;
        pinctrl-names = "default", "sleep";
        pinctrl-0 = <&pinctrl_lpspi6>;
        pinctrl-1 = <&pinctrl_lpspi6>;

        spi-slave;
        status = "okay";
};
```

Add the pin multiplexing:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1730957478373_3f01f033_53c8_496a_add3_1fb653cf872b.png)

```plain
pinctrl_lpspi6: lpspi6grp {
                fsl,pins = <
                        MX93_PAD_GPIO_IO00__LPSPI6_PCS0         0x3fe
                        MX93_PAD_GPIO_IO01__LPSPI6_SIN          0x3fe
                        MX93_PAD_GPIO_IO02__LPSPI6_SOUT         0x3fe
                        MX93_PAD_GPIO_IO03__LPSPI6_SCK          0x3fe
                >;
        };
```

Because LCD pins are used, disable the LCD node and comment out the conflicting pin multiplexing sections:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1730957548040_0c944417_3878_4d56_beca_8b01913b6f6a.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1730957595332_25ad187c_a521_47c8_b526_606efcf73edb.png)

Turn off the RGB-LCD node:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1730957640417_175d4f69_4303_4097_91c0_7b9b11c1234e.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1730957707014_49db7e84_5fef_49b9_a3f2_1e64237419c8.png)

### 2.2 Rebuild the Device Tree

```plain
forlinx@ubuntu:~/ok-mx93/OKMX93-linux-sdk $ . environment-setup-aarch64-toolchain
forlinx@ubuntu:~/ok-mx93/OKMX93-linux-sdk $ ./build.sh kernel
```

### 2.3 Update the Device Tree Separately

Copy the generated `OK-MX93-C.dtb` to `/run/media/Boot-mmcblk0p1` on the board, replace the previous device tree, and reboot the board.

### 2.4 Test

#### 2.4.1 Compile the Application

Put `spidev_test.c` from the attachments into `OKMX93-linux-sdk/appsrc/forlinx-cmd` and cross-compile it into an arm64 executable.

Cross-compile with the following command; an executable named `spidev_test` is generated in the current directory:

```plain
forlinx@ubuntu:~/ok-mx93/OKMX93-linux-sdk/appsrc/forlinx-cmd$ $CC spidev_test.c -o spidev_test
```

> **Note:** Set up the compilation environment variables first.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1730957119620_04576ae0_5369_405d_bb44_bf952425e80d.png)

Copy the generated executable to `/usr/bin` on the development board.

[spidev_test.c](https://forlinx-book.yuque.com/attachments/yuque/0/2024/c/22794272/1730957966239-bfbf2db3-1366-4bb8-a2b8-d8ce396f3e34.c)

#### 2.4.2 Generate Device Nodes

```plain
root@ok-mx93:~# echo bk4 > /sys/class/spi_slave/spi1/slave
root@ok-mx93:~# ls /dev/spidev*
/dev/spidev0.0  /dev/spidev1.0
```

#### 2.4.3 Wiring Test

Connect pins 5, 6, 7, and 8 of P6 on the OKMX9352 development board to pins 28, 27, 26, and 25 respectively, as shown below:

- Pin 5 (`GPIO2_IO08`) ----- Pin 28 (`LPSPI6_PCS0`)
- Pin 6 (`LPSPI3_SIN`) ----- Pin 27 (`LPSPI6_SIN`)
- Pin 7 (`LPSPI3_SOUT`) ----- Pin 26 (`LPSPI6_SOUT`)
- Pin 8 (`LPSPI3_SCK`) ----- Pin 25 (`LPSPI6_SCK`)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/interface-usage/okmx9352-linux6-1-36-spi-usage/1730958636616_107c5796_1b32_461d_b87d_e7d8134d5305.jpeg)

Run the command on the slave device first; the device blocks waiting to receive:

```plain
root@ok-mx93:~# spidev_test -D /dev/spidev1.0 -p slave-hello-to-master
spi mode: 0
bits per word: 8
max speed: 500000 Hz (500 KHz)
```

Then run the command on the master device:

```plain
root@ok-mx93:~# spidev_test -D /dev/spidev0.0 -v -p master-hello-to-slave
```

At this point both master and slave receive data, indicating normal SPI communication:

```plain
root@ok-mx93:~# ./spidev_test -D /dev/spidev0.0 -v -p master-hello-to-slave
spi mode: 0x0
bits per word: 8
max speed: 500000 Hz (500 KHz)
TX | 6D 61 73 74 65 72 2D 68 65 6C 6C 6F 2D 74 6F 2D 73 6C 61 76 65 __ __ __ __ __ __ __ __ __ __ __  | master-hello-to-slave
RX | 73 6C 61 76 65 2D 68 65 6C 6C 6F 2D 74 6F 2D 6D 61 73 74 65 72 __ __ __ __ __ __ __ __ __ __ __  | slave-hello-to-master
```

```plain
root@ok-mx93:~# ./spidev_test -D /dev/spidev1.0 -p slave-hello-to-master
spi mode: 0x0
bits per word: 8
max speed: 500000 Hz (500 KHz)
RX | 6D 61 73 74 65 72 2D 68 65 6C 6C 6F 2D 74 6F 2D 73 6C 61 76 65 __ __ __ __ __ __ __ __ __ __ __  | master-hello-to-slave
```

## 3. SPI to CAN FD (MCP2518)

### 3.1 Modify the Device Tree

Add a clock node:

```shell
  model = "Forlinx OK-MX93-C board";
	compatible = "fsl,imx93-11x11-evk", "fsl,imx93";
	clocks {                                               // Add clock node
                mcp2518fd_clock: mcp2518fd_clock{
                        compatible = "fixed-clock";
                        #clock-cells = <0>;
                        clock-frequency = <40000000>;         // Matches the crystal frequency on the module
                };
        };
```

Add the SPI node:

```shell
&lpspi3 {
	#address-cells = <1>;
        #size-cells = <0>;
        fsl,spi-num-chipselects = <1>;
        pinctrl-names = "default";
        pinctrl-0 = <&pinctrl_lpspi3 &pinctrl_lpspi3cs>;
        cs-gpios = <&gpio2 8 GPIO_ACTIVE_LOW>;
        status = "okay";
		spican:can@0 {
			compatible = "microchip,mcp2518fd";
			reg = <0>;
			clocks = <&mcp2518fd_clock>;
			spi-max-frequency = <20000000>;
			interrupts-extended = <&gpio2 7 IRQ_TYPE_LEVEL_LOW>;
		};
};
```

Add the SPI pin multiplexing:

```shell
pinctrl_lpspi3: lpspi3grp {
			fsl,pins = <
					MX93_PAD_GPIO_IO07__GPIO2_IO07		0x15e
					/*MX93_PAD_GPIO_IO08__LPSPI3_PCS0		0x3fe*/
					MX93_PAD_GPIO_IO08__GPIO2_IO08 		0x3fe
					MX93_PAD_GPIO_IO09__LPSPI3_SIN		0x3fe
					MX93_PAD_GPIO_IO10__LPSPI3_SOUT		0x3fe
					MX93_PAD_GPIO_IO11__LPSPI3_SCK		0x3fe
			>;
	};
	pinctrl_lpspi3cs: lpspi3grpcs{
			fsl,pins = <
					MX93_PAD_GPIO_IO08__GPIO2_IO08 		0x3fe
					>;
	};
```

Add the SPI-to-CAN driver to the kernel.

After running `make menuconfig`, search for `CAN_MCP251XFD` and set MCP2518 to `*`. In the i.MX9352 kernel configuration, the *CAN bus direct access* options are built as modules; if these modules are not loaded after system startup, communication may fail. For example:

```shell
eg:
root@ok-mx93:~# ip link set can0 up type can bitrate 500000
[   24.116047] IPv6: ADDRCONF(NETDEV_CHANGE): can0: link becomes ready
root@ok-mx93:~# candump can0 &
[1] 665
[   24.748826] can: request_module (can-proto-1) failed.
root@ok-mx93:~# socket: Protocol not supported
```

If the above error occurs, set `CONFIG_CAN_RAW` and `CONFIG_CAN_BCM` to `*` in `menuconfig`. Then run `make Image` and `make dtbs`, copy the generated `Image` and `.dtb` to the development board, reboot, and refer to the i.MX9352 CAN test section.

Adaptation patch: [imx9352_mcp2518.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2024/patch/45411062/1734942159567-65b8ce5c-ea53-4bb4-9153-81af3faaea30.patch)
