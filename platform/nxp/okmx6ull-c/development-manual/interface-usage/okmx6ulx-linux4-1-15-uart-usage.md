# OKMX6ULx Linux 4.1.15 UART Usage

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
| 20/02/2022 | V1.0 | Initial Version |

## Overview

This document describes how to use UART on the OKMX6ULx series development board. Users can follow this document to perform the operations.

## 1. Using the Serial Port

### 1.1 Adding a Serial Port

1. This section uses the `uart4` configuration as an example.

Open the pin multiplexing table in the hardware materials / user manual. From the table, `UART4_TXD` and `UART4_RXD` can be used as `uart4` pins.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1724738141961_dfbfeb05_8f23_443b_adc0_ac357a3e9f7f.png)

Other pins can also be multiplexed as `uart4`; all of them can be found in the pin multiplexing table.

2. Modify the corresponding device tree file and add the `&uart4` node under `&uart3`.

Refer to [Kernel and Device Tree Modification](https://forlinx-book.yuque.com/okypkp/okmx6ull-s/mnpbcfqz3qd0aehm) to select the required device tree file. OKMX6ULL-S is used as an example here.

```text
&uart4 {
    pinctrl-names = "default";
    pinctrl-0 = <&pinctrl_uart4>;
    status = "okay";
};
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1721977668343_866b08ae_8f2a_462c_b4b6_5ba35ad1f5d0.png)

3. Add the `pinctrl_uart4` pin multiplexing configuration

```text
pinctrl_uart4: uart4grp {
  fsl,pins = <
    MX6UL_PAD_UART4_TX_DATA__UART4_DCE_TX 0x1b0b1
    MX6UL_PAD_UART4_RX_DATA__UART4_DCE_RX 0x1b0b1
  >;
};
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1721977668624_283f4806_4ae0_4e80_965e_5542ec1373b6.png)

4. Remove or disable other places that use these two pins. Search the device tree file for `MX6UL_PAD_UART4_TX_DATA`; you can see that `i2c1` uses these two pins.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1721977669279_ffe7b659_79b5_4006_8e27_5e7fdd93519a.png)

Therefore, disable `i2c1`.

```text
&i2c1 {
  clock-frequency = <100000>;
  pinctrl-names = "default";
  pinctrl-0 = <&pinctrl_i2c1>;
  status = "disabled";

  /*RX8010*/
  rx8010:rtc@32{
    compatible = "epson,rx8010";
    reg = <0x32>;
  };
};
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1721977669561_df52ec71_49a8_4371_b230_2bb5ba8da5ca.png)

5. Compile and generate the DTB, then replace and flash it.
6. Check that a `ttymxc3` node is generated under `/dev` on the development board, indicating that the driver is loaded successfully.

The test method is the same as for other serial ports.

### 1.2 Disabling DMA for a Serial Port

Regarding DMA configuration in the `.dtsi` file, note that in Linux 4.1.15, IMX6UL and IMX6ULL do not use the same `.dtsi` file. The `.dtsi` files used by each platform are listed below:

| okmx6ul-c | arch\arm\boot\dts\imx6ul.dtsi |
| :---: | :---: |
| okmx6ull-s | arch\arm\boot\dts\imx6ull.dtsi |
| okmx6ull-c  | |

Modify the `.dtsi` file; take `uart7` as an example to disable serial port DMA:

Comment out `dmas = <&sdma 43 4 0>, <&sdma 44 4 0>;`

```text
uart7: serial@02018000 {
  compatible = "fsl,imx6ul-uart",
  "fsl,imx6q-uart", "fsl,imx21-uart";
  reg = <0x02018000 0x4000>;
  interrupts = <GIC_SPI 39 IRQ_TYPE_LEVEL_HIGH>;
  clocks = <&clks IMX6UL_CLK_UART7_IPG>,
  <&clks IMX6UL_CLK_UART7_SERIAL>;
  clock-names = "ipg", "per";
  //dmas = <&sdma 43 4 0>, <&sdma 44 4 0>;
  dma-names = "rx", "tx";
  status = "disabled";
};
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1721977669788_5737f580_1e1c_4e62_9fe1_a5948bc62021.png)

## 2. Using a USB-to-Serial Adapter

1. Confirm the USB device PID and VID

```text
root@fl-imx6ull:~# lsusb
Bus 001 Device 004: ID 0bda:b720
Bus 001 Device 005: ID 0d28:0204
Bus 001 Device 002: ID 0424:2514
Bus 001 Device 001: ID 1d6b:0002
```

Here `0d28` is the VID and `0204` is the PID.

2. Add the PID and VID to the kernel

```text
vi drivers/usb/serial/option.c
```

Add the following two macro definitions:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1726215086364_aa2050b3_1d25_4a45_a8b3_0bd3ef98e794.png)

Add them to the USB-to-serial device:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1726215127304_a65ae051_fb78_4ce3_80d3_a366026743f7.png)

3. Recompile the kernel and update it

4. Test method

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1726215445833_d3ee8870_8f68_4c5f_9106_72a85a325493.png)

## 3. Parity Check

The `tty_test.c` application includes the `<termios.h>` header file, which defines the terminal control structure and POSIX control functions.

The most important part is this structure:

```text
struct termios
  {
    tcflag_t c_iflag;
    tcflag_t c_oflag;
    tcflag_t c_cflag;
    tcflag_t c_lflag;
```

The `c_cflag` control options include the baud rate, data bits, parity bits, and stop bits.

Setting parity requires two members of `termios`: `c_cflag` and `c_iflag`. First enable the parity enable flag `PARENB` in `c_cflag` and specify odd or even parity, and also enable parity checking in `c_iflag`.

First comment out the no-parity flag:

```text
newtio.c_cflag &= ~PARENB;
newtio.c_iflag = IGNPAR;
```

Set odd parity:

```text
newtio.c_cflag |= PARENB;
newtio.c_iflag |= (INPCK | ISTRIP);
newtio.c_cflag |= PARODD;
```

Set even parity:

```text
newtio.c_cflag |= PARENB;
newtio.c_iflag |= (INPCK | ISTRIP);
newtio.c_cflag &= ~PARODD;
```

Recompile the application.

Parity checking is then applied to transmitted and received data.

[tty_test.c](https://forlinx-book.yuque.com/attachments/yuque/0/2024/c/22794272/1724305643254-a5902eac-fbf2-4e06-a184-272c76952d27.c)

## 4. Mark/Space Parity

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1722041280078_597648f2_284d_4232_80f4_5bb177fd16ae.png)

The corresponding driver must be configured for 9 data bits. When the 9th bit is 0, data information is transmitted, which is space parity; when it is 1, address information is transmitted, which is mark parity.

How is this used in an application?

When opening the serial port, configure as follows:

```text
/
newtio.c_cflag |= PARENB | CMSPAR | PARODD;
newtio.c_oflag = 0;
/
 newtio.c_cflag |= PARENB | CMSPAR;
 newtio.c_cflag &= ~PARODD;
```

## 5. Hardware Flow Control

1. Add flow control support to the device

```text
&uart3 {
    pinctrl-names = "default";
    pinctrl-0 = <&pinctrl_uart3>;
    fsl,uart-has-rtscts;
    status = "okay";
};
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1722041301317_00864374_8236_4c28_92c1_9c80dd201a16.png)

2. Add the CTS and RTS pins in the device tree

```text
pinctrl_uart3: uart3grp {
            fsl,pins = <
                MX6UL_PAD_UART3_TX_DATA__UART3_DCE_TX 0x1b0b1
                MX6UL_PAD_UART3_RX_DATA__UART3_DCE_RX 0x1b0b1
                MX6UL_PAD_UART3_RTS_B__UART3_DCE_RTS  0x1b0b1
                MX6UL_PAD_UART3_CTS_B__UART3_DCE_CTS  0x1b0b1
            >;
        };
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1722041301537_440fe88b_952b_4fa9_95f4_b9a613a700b3.png)

Also find other functions multiplexed on these two pins and disable them. The multiplexed function is `CAN1`; disable `can1`.

```text
&flexcan1 {
    pinctrl-names = "default";
    pinctrl-0 = <&pinctrl_flexcan1>;
    xceiver-supply = <&reg_can_3v3>;
    status = "disabled";
};
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1722041301745_259e71ff_ca5e_479b_a4c2_5e21b8128969.png)

3. Recompile the device tree, replace and flash it; the resulting image supports hardware flow control.
4. Test:

   a. Connection method (note: ground wires must also be connected):

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1722041301965_37d286c4_5a15_4898_bbd0_687e1557b61c.png)

   b. Test program modification:

Add `newtio.c_cflag |= CRTSCTS;` to the test program to enable flow control; in our simple test, add it here:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-uart-usage/1722041302164_5011b001_7f94_47d8_8965_ce3727d22e76.png)

Recompile the executable and copy it to the board for testing. During the test, you can measure the CTS pin on the transmitter: it is high when no data is being sent and low when data is being sent.
