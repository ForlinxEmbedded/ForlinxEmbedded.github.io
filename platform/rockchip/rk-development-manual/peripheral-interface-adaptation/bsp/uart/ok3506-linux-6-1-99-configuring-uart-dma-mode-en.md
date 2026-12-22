# OK3506 Linux 6.1.99 Configuring UART DMA Mode

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/06/2026 | V1.0 | Initial release |

## Overview

This article explains how to enable the UART DMA mode on OK3506 and the related precautions.

1. Introduction
By default, UART on OK3506 uses interrupt mode; to configure DMA mode, the source code must be modified. OK3506 has two DMA controllers: dma0 and dma1.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3506-linux-6-1-99-configuring-uart-dma-mode-en/1781350361409_f84bd52b_1282_4807_be40_82def89dae6a.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3506-linux-6-1-99-configuring-uart-dma-mode-en/1781350375900_61cae601_e8f0_4466_8c4d_32a1e21ddef9.png)

Each DMA controller supports a fixed set of interfaces: uart0-3 (uart0 is the default debug serial port) use dma0, while uart4 and uart5 use dma1. Note also that dma0 supports up to 6 channels and dma1 supports up to 8 channels:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3506-linux-6-1-99-configuring-uart-dma-mode-en/1781350975120_9ad7834c_53bf_4528_9126_034b5ed15547.png)

By default, spi0 and spi1 are enabled on dma0, already occupying 4 channels. To enable DMA mode for multiple UARTs on dma0, either disable SPI DMA or enable only RX DMA for UART. The following takes uart2 as an example to describe the code changes for both approaches.

# 2. Modification Method
## 2.1 Disabling SPI DMA and Enabling UART2 DMA
1. Disable SPI DMA:

```diff
diff --git a/kernel/arch/arm/boot/dts/rk3502.dtsi b/kernel/arch/arm/boot/dts/rk3502.dtsi
index 1ad8c6d72..64172d2df 100644
--- a/kernel/arch/arm/boot/dts/rk3502.dtsi
+++ b/kernel/arch/arm/boot/dts/rk3502.dtsi
@@ -547,7 +547,7 @@ spi0: spi@ff120000 {
                clock-names = "spiclk", "apb_pclk";
                dmas = <&dmac0 0 0xff2880a8 0x00030001 0x0 0x0>,
                       <&dmac0 1 0xff2880a8 0x000c0004 0x0 0x0>;
-               dma-names = "tx", "rx";
+       //      dma-names = "tx", "rx";
                num-cs = <2>;
                pinctrl-names = "default";
                pinctrl-0 = <&spi0_csn0_pins &spi0_csn1_pins &spi0_clk_pins>;
@@ -564,7 +564,7 @@ spi1: spi@ff130000 {
                clock-names = "spiclk", "apb_pclk";
                dmas = <&dmac0 2 0xff2880a8 0x00300010 0x0 0x0>,
                       <&dmac0 3 0xff2880a8 0x00c00040 0x0 0x0>;
-               dma-names = "tx", "rx";
+       //      dma-names = "tx", "rx";
                num-cs = <2>;
                pinctrl-names = "default";
                pinctrl-0 = <&spi1_csn0_pins &spi1_csn1_pins &spi1_clk_pins>;
```

2. Enable UART2 DMA:

```diff
iff --git a/kernel/arch/arm/boot/dts/OK3506-S-common.dtsi b/kernel/arch/arm/boot/dts/OK3506-S-common.dtsi
index 4c6f947ee..32fe6277f 100644
--- a/kernel/arch/arm/boot/dts/OK3506-S-common.dtsi
+++ b/kernel/arch/arm/boot/dts/OK3506-S-common.dtsi
@@ -339,6 +339,7 @@ &usb20_otg1 {
 &uart2 {
        pinctrl-names = "default";
        pinctrl-0 = <&rm_io0_uart2_rx &rm_io2_uart2_tx>;
+       dma-names = "tx", "rx";
        status = "okay";
 };
```

Modify the default configuration file.

```diff
diff --git a/kernel/arch/arm/configs/OK3506-S_linux_defconfig b/kernel/arch/arm/configs/OK3506-S_linux_defconfig
index 2dedc717b..758bc01c0 100644
--- a/kernel/arch/arm/configs/OK3506-S_linux_defconfig
+++ b/kernel/arch/arm/configs/OK3506-S_linux_defconfig
@@ -326,6 +326,7 @@ CONFIG_RTC_DRV_PCF8563=y
 CONFIG_RTC_DRV_RX8010=y
 CONFIG_DMADEVICES=y
 CONFIG_PL330_DMA=y
+CONFIG_DW_DMAC=y
 CONFIG_DMABUF_HEAPS=y
 CONFIG_DMABUF_HEAPS_CMA=y
 # CONFIG_VIRTIO_MENU is not set
```

4. Build and flash

## 2.2 Enabling Only UART2 RX DMA
1. Check the address corresponding to UART RX DMA:

```diff
forlinx@ubuntu:~/work/OK3506-linux-source$ vi kernel/^Cch/arm/boot/dts/rk3502.dtsi
uart2: serial@ff0c0000 {
        compatible = "rockchip,rk3506-uart", "snps,dw-apb-uart";
        reg = <0xff0c0000 0x100>;
        interrupts = <GIC_SPI 36 IRQ_TYPE_LEVEL_HIGH>;
        reg-shift = <2>;
        reg-io-width = <4>;
        dmas = <&dmac0 8 0xff2880ac 0x00030001 0x0 0x0>,
              <&dmac0 9 0xff2880ac 0x000c0004 0x0 0x0>;
        clocks = <&cru SCLK_UART2>, <&cru PCLK_UART2>;
        clock-names = "baudclk", "apb_pclk";
        status = "disabled";
};
```

The same applies to other UARTs:
uart1：dmas = <&dmac0 7 0xff2880a8 0xc0004000 0x0 0x0>;  
uart3：dmas = <&dmac0 11 0xff2880ac 0x00c00040 0x0 0x0>;  
uart4：dmas = <&dmac1 13 0x0 0x0 0x0 0x0>;  
uart5：dmas = <&dmac1 15 0x0 0x0 0x0 0x0>;  

2. Modify the device tree:

```diff
diff --git a/kernel/arch/arm/boot/dts/OK3506-S-common.dtsi b/kernel/arch/arm/boot/dts/OK3506-S-common.dtsi
index 4c6f947ee..9b6f95d21 100644
--- a/kernel/arch/arm/boot/dts/OK3506-S-common.dtsi
+++ b/kernel/arch/arm/boot/dts/OK3506-S-common.dtsi
@@ -339,6 +339,8 @@ &usb20_otg1 {
 &uart2 {
        pinctrl-names = "default";
        pinctrl-0 = <&rm_io0_uart2_rx &rm_io2_uart2_tx>;
+       dmas = <&dmac0 9 0xff2880ac 0x000c0004 0x0 0x0>;
+       dma-names = "rx";
        status = "okay";
 };

```

Modify the default configuration file.

```diff
diff --git a/kernel/arch/arm/configs/OK3506-S_linux_defconfig b/kernel/arch/arm/configs/OK3506-S_linux_defconfig
index 2dedc717b..758bc01c0 100644
--- a/kernel/arch/arm/configs/OK3506-S_linux_defconfig
+++ b/kernel/arch/arm/configs/OK3506-S_linux_defconfig
@@ -326,6 +326,7 @@ CONFIG_RTC_DRV_PCF8563=y
 CONFIG_RTC_DRV_RX8010=y
 CONFIG_DMADEVICES=y
 CONFIG_PL330_DMA=y
+CONFIG_DW_DMAC=y
 CONFIG_DMABUF_HEAPS=y
 CONFIG_DMABUF_HEAPS_CMA=y
 # CONFIG_VIRTIO_MENU is not set
```

4. Build and flash

# 3. Verification Method
After completing the above changes, you can verify on the development board:

```diff
root@ok3506-buildroot:/# stty -echo -F /dev/ttyS2 115200  
[  244.852876] dw-apb-uart ff0c0000.serial: got rx and tx dma channels
```

If only RX DMA is enabled, the printed information is as follows:

```diff
dw-apb-uart ff0c0000.serial: got rx dma channels
```


Check the DMA status when both RX and TX are enabled:

```diff
root@ok3506-buildroot:/# cat /sys/kernel/debug/dmaengine/summary
dma0 (ff000000.dma-controller): number of channels: 12
 dma0chan8    | ff0c0000.serial:tx
 dma0chan9    | ff0c0000.serial:rx
root@ok3506-buildroot:/# cat /sys/class/dma/dma0chan8/in_use			// tx
1
root@ok3506-buildroot:/# cat /sys/class/dma/dma0chan9/in_use			// rx
1
```

# 4. Frequently Asked Questions
If the error "Break interrupt!" occurs during actual UART reception:

```diff
root@ok3506-buildroot:/# fltest_uarttest -d /dev/ttyS2 -b 115200 -r
[   36.116529] dw-apb-uart ff0c0000.serial: got rx and tx dma channels
[   39.374993] ttyS2: Frame error!
[   39.375068] ttyS2: Break interrupt!
[   39.375095] ttyS2: maybe rx pin is low or baudrate is not correct!
[   39.375361] ttyS2: Frame error!
[   39.375403] ttyS2: Break interrupt!
```

Solution:

```diff
diff --git a/kernel/drivers/tty/serial/8250/8250_dma.c b/kernel/drivers/tty/serial/8250/8250_dma.c
index c3816168a..6eaee9a23 100644
--- a/kernel/drivers/tty/serial/8250/8250_dma.c
+++ b/kernel/drivers/tty/serial/8250/8250_dma.c
@@ -338,10 +338,10 @@ int serial8250_request_dma(struct uart_8250_port *p)
 	/* RX buffer */
 #if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
 	if (!dma->rx_size)
-		dma->rx_size = PAGE_SIZE * 2;
+		dma->rx_size = PAGE_SIZE * 4;
 #else
 	if (!dma->rx_size)
-		dma->rx_size = PAGE_SIZE;
+		dma->rx_size = PAGE_SIZE * 2;
 #endif
 
 	dma->rx_buf = dma_alloc_coherent(dma->rxchan->device->dev, dma->rx_size,
```
