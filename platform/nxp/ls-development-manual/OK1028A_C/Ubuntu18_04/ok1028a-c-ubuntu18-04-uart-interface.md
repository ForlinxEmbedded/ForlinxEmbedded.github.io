# OK1028A-C Ubuntu 18.04 UART Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx **OK1028A-C** platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/04/2022 | V1.0 | Initial Version |
| 22/08/2023 | V1.1 | Corrected the LPUART application note |

## 1. LPUART Interface Configuration

LS1028 natively supports two UARTs and six LPUARTs, while the OK1028A-C base board uses only two UARTs. In practical applications, customers may find too few serial ports and want to use LPUART. This document describes how to configure LPUART in software.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1722047311387_6ac20c71_8068_4c32_8274_a8b0ecbf3fc8.png)

## 1.1 U-Boot Configuration

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1722047356751_bf8e4bbc_26dd_4413_aaa9_cbb967e4eb9b.png)

Configuration file path: `OK1028-linux-fs/packages/firmware/u-boot/configs/ls1028ardb_tfa_defconfig`. Add:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1722047391870_2e35aa51_bbb3_48fd_8c03_176c0ecbf36f.png)

```text

CONFIG_LPUART=y
CONFIG_FSL_LPUART=y
CONFIG_LPUART_32B_REG=y

```

## 1.2 Kernel Configuration

Set environment variables:

```text

root@ubuntu:~/work/OK1028-linux-fs# source setup.env

```

Clean previous build files:

```text

root@ubuntu:~/work/OK1028-linux-fs# flex-builder -i clean-linux

```

Configure the kernel (can be skipped if using the default configuration); run menuconfig:

```text

root@ubuntu:~/work/OK1028-linux-fs# flex-builder -c linux:custom -m ls1028ardb -a arm64

```

Follow the path below to open the configuration interface:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1722047465516_ca8a3e37_6ed2_495d_9b19_70c60b8e1506.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1722047495484_d6294606_78b7_434e_aeb6_406790692eef.png)

Replace the kernel configuration file:

```text

root@ubuntu:~/work/OK1028-linux-fs# cp build/linux/linux/arm64/LS/output/.config ./packages/linux/linux/arch/arm64/configs/ok1028_defconfig

```

Check the kernel configuration file:

Kernel configuration file path: `OK1028-linux-fs/packages/linux/linux/arch/arm64/configs/ok1028_defconfig`

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1722047545917_a038fb1f_e006_4c93_812d_df41e292e218.png)

Seeing this item indicates that the kernel configuration succeeded

## 1.3 Modifying the RCW

RCW path:

OK1028-linux-fs/packages/firmware/rcw/ls1028ardb/R_SQPP_0x85bb/rcw_1500_gpu600.rcw

Here the pin functions are multiplexed as LPUART1 and LPUART2, generating device nodes `ttyLP0` and `ttyLP1` by default. On the Forlinx base board, LPUART1 pins are used for CAN1_RX/TX and LPUART2 pins for GPIO by default; once multiplexed as LPUART, those original functions are no longer available.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1722047637343_a6d2b574_ba01_42dc_acab_a4d96c93981a.png)

```text

IIC3_PMUX=3
XSPI1_A_DATA74_PMUX=3

```

## 1.4 Device Tree Node Registration

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1722047685315_6011f8b7_bff9_4557_b0c5_f41804c987f9.png)

Device tree path: `OK1028-linux-fs/packages/linux/linux/arch/arm64/boot/dts/freescale/fsl-ls1028a.dtsi`

Add the following LPUART device node:

```text

lpuart0: serial@2260000 {
compatible = "fsl,ls1028a-lpuart";
reg = <0x0 0x2260000 0x0 0x1000>;
interrupts = <GIC_SPI 232 IRQ_TYPE_LEVEL_HIGH>;
clocks = <&clockgen 4 1>;
clock-names = "ipg";
dma-names = "rx","tx";
dmas = <&edma0 1 32>,
       <&edma0 1 33>;
status = "okay";
};
lpuart1: serial@2270000 {
compatible = "fsl,ls1028a-lpuart";
reg = <0x0 0x2270000 0x0 0x1000>;
interrupts = <GIC_SPI 233 IRQ_TYPE_LEVEL_HIGH>;
clocks = <&clockgen 4 1>;
clock-names = "ipg";
dma-names = "rx","tx";
dmas = <&edma0 1 30>,
       <&edma0 1 31>;
status = "okay";
};

```

Finally, perform a full build:

```text

root@ubuntu:~/work//OK1028-linux-fs# flex-builder -i clean-linux
INSTRUCTION: clean-linux    //clean the compiled kernel modules
clean /home/forlinx/work/OK1028-linux-fs/build/linux     [Done] 
root@ubuntu:~/work/OK1028-linux-fs# flex-builder -i clean-apps
INSTRUCTION: clean-apps     //clean the compiled apps
clean /home/forlinx/work/OK1028-linux-fs/build/apps/components_LS_arm64_ubuntu  [Done] 
root@ubuntu:~/work/OK1028-linux-fs$# flex-builder -a arm64 -m ls1028ardb

```

Flash the image to the development board, power it on again, and verify success (note: according to the vendor errata, a 4.7 kΩ pull-up resistor must be soldered after LPUART pin multiplexing)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1722047767292_aabf0687_4350_4f7c_be5f_4bf0ba6961d0.png)

Once the above nodes appear, refer to section 4.1.17 UART Test in the command-line test chapter of the user manual: use COM51 of a TTL-to-USB module and a PC serial tool to send and receive data with the multiplexed LPUART2 (`ttyLP1`) node on the development board.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1755077108751_a5d3c0b0_c48a_4394_9764_50bbbda2e213.png)![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1755077114905_7dcbb66d_000e_4e4e_a675_8e815a5fae80.png)

LPUART1 (`ttyLP0`) test result:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1755077803255_6bf8ec0f_d844_4bc5_9329_c6cc0a79155b.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1755077818938_b4ac1aaa_7265_45b1_a1f1_1bc8cb1a9b29.png)

The RCW in the successfully tested image is:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-uart-interface/1755077486003_2751c881_86c8_4e8d_a155_0812cb8cd522.png)

## 1.5 Reference Files

Reference document path: User Materials / Vendor Materials / `LSDKUG_Rev20.04.pdf`

Reference source for LPUART device tree node definition: `OK1028-linux-fs/packages/linux/OK1028-linux-kernel/Documentation/devicetree/bindings/serial/fsl-lpuart.txt`

Reference document for Clock definitions: `OK1028-linux-fs/packages/linux/OK1028-linux-kernel/Documentation/devicetree/bindings/clock/qoriq-clock.txt`
