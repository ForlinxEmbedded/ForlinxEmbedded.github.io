# OKT153-S Changing the UART Baud Rate (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ok153 platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/03/2026 | V1.0 | Document Created |

## Overview

Some customers require non-standard baud rates such as 230400. This document describes how to modify the clock to support such baud rates.

## Checking the Current UART Clock Source

```text
root@OKT153:/# mount -t debugfs none /sys/kernel/debug
root@OKT153:/# cat /sys/kernel/debug/clk/clk_summary
                                 enable  prepare  protect                                duty  hardware
   clock                          count    count    count        rate   accuracy phase  cycle    enable
-------------------------------------------------------------------------------------------------------
 ext-32k                              0        0        0       32768          0     0  50000         Y
    ext32k-gate                       0        0        0       32768          0     0  50000         Y
       osc32k                         0        0        0       32768          0     0  50000         Y
          osc32k-out                  0        0        0       32768          0     0  50000         N
          rtc32k                      0        0        0       32768          0     0  50000         Y
             rtc-1k                   0        0        0        1024          0     0  50000         Y
    ir-rx3                            0        0        0       32768          0     0  50000         N
    ir-rx1                            0        0        0       32768          0     0  50000         N
    ir-rx0                            0        0        0       32768          0     0  50000         N
...
...
...
usb2p0-sys-ahb-sw-cfg-bus         1        1        0    24000000          0     0  50000         Y
    spif-ahb-sw-cfg-bus               0        0        0    24000000          0     0  50000         Y
    pll-stby-peri0-cfg-bus            0        0        0    24000000          0     0  50000         Y
    apb-uart                          2        2        0    24000000          0     0  50000         Y
       uart9-apb-bus                  0        0        0    24000000          0     0  50000         N
       uart8-apb-bus                  0        0        0    24000000          0     0  50000         N
       uart7-apb-bus                  0        0        0    24000000          0     0  50000         N
       uart6-apb-bus                  0        0        0    24000000          0     0  50000         N
       uart5-apb-bus                  0        0        0    24000000          0     0  50000         N
       uart4-apb-bus                  0        0        0    24000000          0     0  50000         N
       uart3-apb-bus                  0        0        0    24000000          0     0  50000         N
       uart2-apb-bus                  0        0        0    24000000          0     0  50000         N
       uart1-apb-bus                  1        1        0    24000000          0     0  50000         Y
       uart0-apb-bus                  1        1        0    24000000          0     0  50000         Y
    apb1                              4        4        0    24000000          0     0  50000         Y
       twi5-apb-bus                   0        0        0    24000000          0     0  50000         N
       twi4-apb-bus                   0        0        0    24000000          0     0  50000         N
       twi3-apb-bus                   0        0        0    24000000          0     0  50000         N
       twi2-apb-bus                   0        0        0    24000000          0     0  50000         N
       twi1-apb-bus                   0        0        0    24000000          0     0  50000         N
       twi0-apb-bus                   0        0        0    24000000          0     0  50000         N
```

From the log above, the clock source is 24M.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-uart-baudrate-change-linux5-10-198/1760146984377_4a1f671d_4ff6_4955_8b29_bd80d9350e87.png)

The clock source of UART is `APB_UART`, whose parent clock source is:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-uart-baudrate-change-linux5-10-198/1760149026241_27905b19_9cf0_47d7_b692_a30a2a0cc570.png)

Baud rate support table path (for reference only; the figure above is authoritative): `bsp/drivers/uart/sunxi-uart-ng-core.c`

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-uart-baudrate-change-linux5-10-198/1760171335867_4de83ec1_02e3_4cda_af97_253fe41dde84.png)

Precautions:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-uart-baudrate-change-linux5-10-198/1764136964402_428454c5_3e7f_499a_af26_4f3081f2428d.png)

## Clock Modification

Taking a 230400 baud rate as an example, the clock source macro is `CLK_PLL_PERI0_480M` and the APB parent clock is 480000000. According to the figure above, the APB clock must be configured as 48000000.

When modifying the clock source, note that the selected clock must be able to generate the 115200 baud rate; otherwise the debug console will display garbled output after entering the kernel.

Modification:

```text
diff --git a/bsp/configs/linux-5.10-origin/sun8iw22p1.dtsi b/bsp/configs/linux-5.10-origin/sun8iw22p1.dtsi
index 1a1560ecb..b54256da7 100644
--- a/bsp/configs/linux-5.10-origin/sun8iw22p1.dtsi
+++ b/bsp/configs/linux-5.10-origin/sun8iw22p1.dtsi
@@ -830,7 +830,10 @@
                        device_type = "uart0";
                        reg = <0x0 0x02600000 0x0 0x400>;
                        interrupts = <GIC_SPI 2 IRQ_TYPE_LEVEL_HIGH>;
-                       clocks = <&ccu CLK_BUS_UART0_APB>;
+                       clocks = <&ccu CLK_BUS_UART0_APB>,
+                                        <&ccu CLK_APB_UART>,
+                                        <&ccu CLK_PLL_PERI0_480M>;
+                       clock-frequency = <48000000>;
                        resets = <&ccu RST_BUS_UART0>;
                        uart0_port = <0>;
                        uart0_type = <2>;
@@ -846,7 +849,10 @@
                        device_type = "uart1";
                        reg = <0x0 0x02601000 0x0 0x400>;
                        interrupts = <GIC_SPI 3 IRQ_TYPE_LEVEL_HIGH>;
-                       clocks = <&ccu CLK_BUS_UART1_APB>;
+                       clocks = <&ccu CLK_BUS_UART1_APB>,
+                                        <&ccu CLK_APB_UART>,
+                                        <&ccu CLK_PLL_PERI0_480M>;
+                       clock-frequency = <48000000>;
                        resets = <&ccu RST_BUS_UART1>;
                        uart1_port = <1>;
                        uart1_type = <4>;
@@ -910,7 +916,10 @@
                        device_type = "uart5";
                        reg = <0x0 0x02605000 0x0 0x400>;
                        interrupts = <GIC_SPI 7 IRQ_TYPE_LEVEL_HIGH>;
-                       clocks = <&ccu CLK_BUS_UART5_APB>;
+                       clocks = <&ccu CLK_BUS_UART5_APB>,
+                                        <&ccu CLK_APB_UART>,
+                                        <&ccu CLK_PLL_PERI0_480M>;
+                       clock-frequency = <48000000>;
                        resets = <&ccu RST_BUS_UART5>;
                        uart5_port = <5>;
                        uart5_type = <4>;
@@ -942,10 +951,13 @@
                        device_type = "uart7";
                        reg = <0x0 0x02607000 0x0 0x400>;
                        interrupts = <GIC_SPI 9 IRQ_TYPE_LEVEL_HIGH>;
-                       clocks = <&ccu CLK_BUS_UART7_APB>;
+                       clocks = <&ccu CLK_BUS_UART7_APB>,
+                                        <&ccu CLK_APB_UART>,
+                                        <&ccu CLK_PLL_PERI0_480M>;
+                       clock-frequency = <48000000>;
                        resets = <&ccu RST_BUS_UART7>;
                        uart7_port = <7>;
-                       uart7_type = <4>;
+                       uart7_type = <2>;
                        sunxi,uart-fifosize = <64>;
                        dmas = <&dma 21>, <&dma 21>;
                        dma-names = "fake_tx", "fake_rx";
```

By default the device tree enables `uart0`, `1`, `5`, and `7`, so add the modification to all corresponding nodes. In fact, after changing one of them, the other clocks change accordingly. Build and flash afterwards.

## Testing

Check whether the clock was modified successfully:

```text
root@OKT153:/# mount -t debugfs none /sys/kernel/debug
root@OKT153:/# cat /sys/kernel/debug/clk/clk_summary
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-uart-baudrate-change-linux5-10-198/1764140135249_2f25d6e3_974d_48f7_9199_3c9ad24e8bdc.png)

Connect a PC USB-to-serial converter to the RS485 port routed from UART7 on the board.

Test command:

```text
root@OKT153:/# fltest_uarttest -d /dev/ttyAS7 -b 230400 -D 8 -s 1 -c N -w  # transmit
root@OKT153:/# fltest_uarttest -d /dev/ttyAS7 -b 230400 -D 8 -s 1 -c N -r  # receive
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-uart-baudrate-change-linux5-10-198/1764141219707_b1e347a9_ee1d_414c_a303_b0174554e249.png)
