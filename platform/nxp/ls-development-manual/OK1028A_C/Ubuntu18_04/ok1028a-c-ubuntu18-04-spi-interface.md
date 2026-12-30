# OK1028A-C Ubuntu 18.04 SPI Interface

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
| 11/05/2022 | V1.0 | Initial Version |

## 1. SPI1 Usage Scheme

LS1028 natively provides three SPI controllers: SPI2 is used on the SoM, while the base board uses two — SPI3 and SPI1. SPI1 is used for the TF card pins for system flashing. Note that if this pin group is multiplexed as SPI1, the TF card can no longer be used for flashing; use this with caution.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-spi-interface/1722046651506_c35480fe_d2b5_416d_8f71_126b2d727153.png)

## **1.1 Modifying the RCW**

RCW path: `OK1028-linux-fs/packages/firmware/rcw/ls1028ardb/R_SQPP_0x85bb/rcw_1500_gpu600.rcw`

```text

SDHC1_BASE_PMUX=2

```

## **1.2 Modifying the Device Tree**

DTSI path: `OK1028-linux-fs/packages/linux/linux/arch/arm64/boot/dts/freescale/fsl-ls1028a.dtsi`

Register the device node

```text

+dspi1: spi@2100000 {
+                        compatible = "fsl,ls1028a-dspi", "fsl,ls1021a-v1.0-dspi";
+                        #address-cells = <1>;
+                        #size-cells = <0>;
+                        reg = <0x0 0x2120000 0x0 0x10000>;
+                        interrupts = <GIC_SPI 26 IRQ_TYPE_LEVEL_HIGH>;
+                        clock-names = "dspi";
+                        clocks = <&clockgen 4 0>;
+                        spi-num-chipselects = <4>;
+                        little-endian;
+                        status = "disabled";
+                };
dspi2: spi@2120000 {
compatible = "fsl,ls1028a-dspi", "fsl,ls1021a-v1.0-dspi";
#address-cells = <1>;
#size-cells = <0>;
reg = <0x0 0x2120000 0x0 0x10000>;
interrupts = <GIC_SPI 26 IRQ_TYPE_LEVEL_HIGH>;
clock-names = "dspi";
clocks = <&clockgen 4 0>;
spi-num-chipselects = <3>;
little-endian;
status = "disabled";
};

```

Kernel device tree path: `OK1028-linux-fs/packages/linux/linux/arch/arm64/boot/dts/freescale/OK1028A-C.dts`

```text

&dspi1 {
bus-num = <0>;
status = "okay";
spidev@0 {
compatible = "spidev", "rohm,dh2228fv";
reg = <0>;
spi-max-frequency = <25000000>;
fsl,spi-cs-sck-delay = <100>;
fsl,spi-sck-cs-delay = <50>;
};
};

```

## 1.3 Reference Documents

Document path:

OK1028-linux-fs/packages/linux/OK1028-linux-kernel/Documentation/devicetree/bindings/spi/spi-fsl-dspi.txt
