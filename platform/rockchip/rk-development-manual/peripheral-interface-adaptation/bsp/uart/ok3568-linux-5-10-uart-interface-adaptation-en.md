# OK3568 Linux 5.10 UART Interface Adaptation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/01/2026 | V1.0 | Initial release |

## Overview

This article introduces how to use the GPIO on the OK3568 series development board. Users can refer to the document for operation. Intended Use This article is mainly applicable to the Linux 5.10 operating system on the Forlinx OK3568 series platform. Other platforms can also refer to it, but there may be differences between different versions of different platforms, and customers need to modify them on their own to suit their own use.

# 1. Using the Serial Port
## 1.1 Adding a UART
### 1.1.1 View the Pin Multiplexing Table
You can learn how to view the contents of the table by referring to [Detailed Guide to the Pin Multiplexing Reference Table](https://forlinx-book.yuque.com/rh74yu/rock/el58gkruiqaobnk6). (Click on the blue text to jump)

This section uses the OK3568-C development board as an example. First, you need to check /Hardware Information/1-Manual/1-FET3568-C Pin Multiplexing Reference Table 20250331.xlsx and select the SPI pins you want to use. Here, we use adding i2c5 as an example.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-linux-5-10-uart-interface-adaptation-en/1769996044339_c206afe6_51c1_4aed_95f9_be7821df8fed.png)

According to the pin multiplexing table, the device tree pin names corresponding to the two selected pins are 3 RX_PC4 and 3 RX_PC5. On the development board they default to PWM and LCD_nPWREN functions. To use these two pins as UART, the device tree must be modified.

### 1.1.2 Modifying the Device Tree
Device tree file path corresponding to OK3568-C:

**OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/rk3568-pinctrl.dtsi**

**OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi **

In rk3568-pinctrl.dtsi, find the uart7 pin definition; you will see that 3 RX_PC4 and 3 RX_PC5 correspond to the uart7m1_xfer pin group:

```plain
 uart7 {
                /omit-if-no-ref/
                uart7m0_xfer: uart7m0-xfer {
                        rockchip,pins =
                                /* uart7_rxm0 */
                                <2 RK_PA5 3 &pcfg_pull_up>,
                                /* uart7_txm0 */
                                <2 RK_PA6 3 &pcfg_pull_up>;
                };

                /omit-if-no-ref/
                uart7m0_ctsn: uart7m0-ctsn {
                        rockchip,pins =
                                /* uart7m0_ctsn */
                                <2 RK_PC2 3 &pcfg_pull_none>;
                };

                /omit-if-no-ref/
                uart7m0_rtsn: uart7m0-rtsn {
                        rockchip,pins =
                                /* uart7m0_rtsn */
                                <2 RK_PC1 3 &pcfg_pull_none>;
                };

                /omit-if-no-ref/
                uart7m1_xfer: uart7m1-xfer {
                        rockchip,pins =
                                /* uart7_rxm1 */
                                <3 RK_PC5 4 &pcfg_pull_up>,
                                /* uart7_txm1 */
                                <3 RK_PC4 4 &pcfg_pull_up>;
                };

                /omit-if-no-ref/
                uart7m2_xfer: uart7m2-xfer {
                        rockchip,pins =
                                /* uart7_rxm2 */
                                <4 RK_PA3 4 &pcfg_pull_up>,
                                /* uart7_txm2 */
                                <4 RK_PA2 4 &pcfg_pull_up>;
                };
        };

```

After locating it, edit OK3568-C-common.dtsi and add the &uart7 node:

```plain
&uart7 {
        status = "okay";
        pinctrl-names = "default";
        pinctrl-0 = <&uart7m1_xfer>;
};
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-linux-5-10-uart-interface-adaptation-en/1769997292813_a6d06e88_f63c_41ca_af10_5edaeed5abe0.png)

In addition, mask out other places that use this pin group:

```plain
&pwm14 {
        status = "disabled";
};
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-linux-5-10-uart-interface-adaptation-en/1769997333829_2b970dd2_d698_4429_aced_c1661b130984.png)

After making the changes, save the configuration, recompile the kernel, and flash the newly generated boot.img to the board.

For specific instructions, please refer to the two sections [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](about:blank). (Click on the blue text to go to the link)

### 1.1.3 Development Board Testing
After updating the boot.img image, run ls /dev/ttyS* at the command line; you will see the /dev/ttyS7 node:

```plain
root@OK3568-buildroot:~# ls /dev/ttyS*
/dev/ttyS4  /dev/ttyS5  /dev/ttyS7  /dev/ttyS8
```

For the UART transmit/receive test, refer to [4.2.6 Serial Port Test](https://forlinx-book.yuque.com/rh74yu/ok3568/wwcuai7ao1l4pvdc#PAzCT) in [04_OK3568 Command-Line Function Test](https://forlinx-book.yuque.com/rh74yu/ok3568/wwcuai7ao1l4pvdc). (Click the blue text to open the link.)

## 1.2 UART DMA Mode
### 1.2.1 Enabling DMA
Because DMA resources are limited, UARTs are configured in interrupt mode by default. To configure DMA mode, edit OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi and add the following under the corresponding &uart node:

```plain
&uart3 {
        status = "okay";
        pinctrl-names = "default";
        pinctrl-0 = <&uart3m1_xfer>;
        dma-names = "tx","rx";
};
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-linux-5-10-uart-interface-adaptation-en/1770000077624_2410d2fa_402c_4aee_b286_335562ad69f0.png)

### Kernel Modifications
According to Section 6.1.2 of the RK Docs UART guide, if data is occasionally lost in DMA mode, try increasing the buffer size.

[Rockchip_Developer_Guide_UART_FAQ_CN.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2026/pdf/22794272/1769998807354-324ca414-13b5-49eb-8f39-2e0c6243aceb.pdf)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-linux-5-10-uart-interface-adaptation-en/1769998876418_6b112a82_c986_4310_ac7d_bab76353edd2.png)

Edit kernel/drivers/tty/serial/8250/8250_dma.c and modify the following section:

```plain
#if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
        if (!dma->rx_size)
                dma->rx_size = PAGE_SIZE * 2;
#else
        if (!dma->rx_size)
                dma->rx_size = PAGE_SIZE;
#endif
```

You can adjust the size according to your needs.

# 2. USB-to-Serial Converter
### 2.1 Adapting the CH341
1. Add the kernel configuration

Enter the source path and run ./build.sh kernel-config to select the CH341 option:

> Device Drivers > USB support > USB Serial Converter support 

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-linux-5-10-uart-interface-adaptation-en/1770001112430_fb60d824_c05e_439f_b44f_53ba9f86c4cf.png)

Save the configuration, rebuild the kernel, and update it on the development board.

2. Testing

After the development board boots, run the following command to check whether the configuration has taken effect:

```plain
root@OK3568-buildroot:~# zcat /proc/config.gz | grep CONFIG_USB_SERIAL_CH341
CONFIG_USB_SERIAL_CH341=y
```

After plugging in the module, it is recognized and ttyUSB0 is created.

```plain
[   50.016598] usb 4-1: new full-speed USB device number 3 using ohci-platform
[   50.239020] usb 4-1: New USB device found, idVendor=1a86, idProduct=7523, bcdDevice= 2.64
[   50.239096] usb 4-1: New USB device strings: Mfr=0, Product=2, SerialNumber=0
[   50.239125] usb 4-1: Product: USB Serial
[   50.241668] ch341 4-1:1.0: ch341-uart converter detected
[   50.253394] usb 4-1: ch341-uart converter now attached to ttyUSB0
```
