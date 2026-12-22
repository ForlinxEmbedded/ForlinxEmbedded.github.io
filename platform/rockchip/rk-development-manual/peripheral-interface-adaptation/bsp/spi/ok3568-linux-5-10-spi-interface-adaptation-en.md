# OK3568 Linux 5.10 SPI Interface Adaptation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 02/02/2026 | V1.0 | Initial release |

## Overview

This article introduces how to use the GPIO on the OK3568 series development board. Users can refer to the document for operation. Intended Use This article is mainly applicable to the Linux 5.10 operating system on the Forlinx OK3568 series platform. Other platforms can also refer to it, but there may be differences between different versions of different platforms, and customers need to modify them on their own to suit their own use.

# 1. Using the SPI Interface
## 2.2 Add a New GPIO
### 1.1.1 View the Pin Multiplexing Table
You can learn how to view the contents of the table by referring to [Detailed Guide to the Pin Multiplexing Reference Table](https://forlinx-book.yuque.com/rh74yu/rock/el58gkruiqaobnk6). (Click on the blue text to jump)

This section uses the OK3568-C development board as an example. First, you need to check /Hardware Information/1-Manual/1-FET3568-C Pin Multiplexing Reference Table 20250331.xlsx and select the SPI pins you want to use. Here, we use adding i2c5 as an example.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-linux-5-10-spi-interface-adaptation-en/1770004579764_57d23d7b_fd5b_4178_b9ec_674561940ed4.png)

According to the pin multiplexing table, the device tree pin names corresponding to the selected spi1 pin group are 3 RK_PA1, 3 RK_PC1, 3 RK_PC2, and 3 RK_PC3. Their default functions are UART and GPIO. To change this pin group to the SPI function, modify the device tree file.

### 1.1.2 Modifying the Device Tree
Device tree file path corresponding to OK3568-C:

**OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/rk3568-pinctrl.dtsi**

**OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi **

In rk3568-pinctrl.dtsi, find the spi1 pin definition, which is divided into two parts: spi3 and spi1-hs, where spi1-hs stands for high speed.

```plain
spi1 {
                /omit-if-no-ref/
                spi1m0_pins: spi1m0-pins {
                        rockchip,pins =
                                /* spi1_clkm0 */
                                <2 RK_PB5 3 &pcfg_pull_none>,
                                /* spi1_misom0 */
                                <2 RK_PB6 3 &pcfg_pull_none>,
                                /* spi1_mosim0 */
                                <2 RK_PB7 4 &pcfg_pull_none>;
                };

                /omit-if-no-ref/
                spi1m0_cs0: spi1m0-cs0 {
                        rockchip,pins =
                                /* spi1_cs0m0 */
                                <2 RK_PC0 4 &pcfg_pull_none>;
                };

                /omit-if-no-ref/
                spi1m0_cs1: spi1m0-cs1 {
                        rockchip,pins =
                                /* spi1_cs1m0 */
                                <2 RK_PC6 3 &pcfg_pull_none>;
                };

                /omit-if-no-ref/
                spi1m1_pins: spi1m1-pins {
                        rockchip,pins =
                                /* spi1_clkm1 */
                                <3 RK_PC3 3 &pcfg_pull_none>,
                                /* spi1_misom1 */
                                <3 RK_PC2 3 &pcfg_pull_none>,
                                /* spi1_mosim1 */
                                <3 RK_PC1 3 &pcfg_pull_none>;
                };

                /omit-if-no-ref/
                spi1m1_cs0: spi1m1-cs0 {
                        rockchip,pins =
                                /* spi1_cs0m1 */
                                <3 RK_PA1 3 &pcfg_pull_none>;
                };
        };

```

```plain
spi1-hs {
                /omit-if-no-ref/
                spi1m0_pins_hs: spi1m0-pins {
                        rockchip,pins =
                                /* spi1_clkm0 */
                                <2 RK_PB5 3 &pcfg_pull_up_drv_level_1>,
                                /* spi1_misom0 */
                                <2 RK_PB6 3 &pcfg_pull_up_drv_level_1>,
                                /* spi1_mosim0 */
                                <2 RK_PB7 4 &pcfg_pull_up_drv_level_1>;
                };

                /omit-if-no-ref/
                spi1m0_cs0_hs: spi1m0-cs0 {
                        rockchip,pins =
                                /* spi1_cs0m0 */
                                <2 RK_PC0 4 &pcfg_pull_up_drv_level_1>;
                };

                /omit-if-no-ref/
                spi1m0_cs1_hs: spi1m0-cs1 {
                        rockchip,pins =
                                /* spi1_cs1m0 */
                                <2 RK_PC6 3 &pcfg_pull_up_drv_level_1>;
                };

                /omit-if-no-ref/
                spi1m1_pins_hs: spi1m1-pins {
                        rockchip,pins =
                                /* spi1_clkm1 */
                                <3 RK_PC3 3 &pcfg_pull_up_drv_level_1>,
                                /* spi1_misom1 */
                                <3 RK_PC2 3 &pcfg_pull_up_drv_level_1>,
                                /* spi1_mosim1 */
                                <3 RK_PC1 3 &pcfg_pull_up_drv_level_1>;
                };

                /omit-if-no-ref/
                spi1m1_cs0_hs: spi1m1-cs0 {
                        rockchip,pins =
                                /* spi1_cs0m1 */
                                <3 RK_PA1 3 &pcfg_pull_up_drv_level_1>;
                };
        };

```

After locating it, edit the device tree file OK3568-C-common.dtsi and add the &spi1 node:

```plain
&spi1 {
        pinctrl-names = "default", "high_speed";
        pinctrl-0 = <&spi1m1_cs0 &spi1m1_pins>;
        pinctrl-1 = <&spi1m1_cs0 &spi1m1_pins_hs>;
        status = "okay";

        spi@0 {
                compatible = "rockchip,spidev";
                reg = <0>;
                spi-max-frequency = <50000000>;
        };
};
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-linux-5-10-spi-interface-adaptation-en/1770010929248_3badff0b_bf95_45b5_aa36_e38757b6aa2b.png)

In addition, disable any other places that use these pins:

```plain
&uart5 {
        status = "disabled";
        pinctrl-names = "default";
        pinctrl-0 = <&uart5m1_xfer>;
};
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-linux-5-10-spi-interface-adaptation-en/1770011022417_54dc0177_4f46_4b97_a069_725a41d0b530.png)

After making the changes, save the configuration, recompile the kernel, and flash the newly generated boot.img to the board.

For specific instructions, please refer to the two sections [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](about:blank). (Click on the blue text to go to the link)

### 1.1.3 Development Board Testing
After updating the image and rebooting the board, run ls /dev/spidev*; you will find that the /dev/spidev1.0 node has been created:

```plain
root@OK3568-buildroot:~# ls /dev/spidev*
/dev/spidev1.0  /dev/spidev2.0  /dev/spidev2.1
```

Short SPI1_MOSI and SPI1_MISO pins together for a loopback test.

You can refer to [4.2.7 SPI Test](https://forlinx-book.yuque.com/rh74yu/ok3568/wwcuai7ao1l4pvdc#AIn5X) in 04_OK3568 Command-Line Function Test (click the blue text to open the link).

## 1.2 SPI Slave Mode
### 1.2.1 Kernel Configuration
Enter the source path and run ./build.sh kernel-config to select the SPI slave mode option:

> Device Drivers > SPI support 

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-linux-5-10-spi-interface-adaptation-en/1770014390737_f42db289_b938_4145_8195_1d810843270c.png)

Save the configuration.

### 2.2.2 Modifying the Device Tree
Modify the spi node in the device tree file kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi as follows:

```plain
&spi1 {
        pinctrl-names = "default", "high_speed";
        pinctrl-0 = <&spi1m1_cs0 &spi1m1_pins>;
        pinctrl-1 = <&spi1m1_cs0 &spi1m1_pins_hs>;
        status = "okay";
        spi-slave;

        slave@0 {
                compatible = "rockchip,spidev";
                reg = <0>;
                spi-max-frequency = <50000000>;
        };
};
```

The method for modifying the &spi1 pins has already been described in Section 1.1 and will not be repeated here.

Save the device tree changes, rebuild the kernel, and update the newly built boot.img on the development board.

For specific instructions, please refer to the two sections [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](about:blank). (Click on the blue text to go to the link)

### 1.1.3 Development Board Testing
1. Hardware Connection

Connect the spi1 and spi2 pins. The SPI pins used in this section are all available on the P7 header of the development board, with the following mapping:

<font style="color:rgb(51, 51, 51);">Pin 19 (GPIO3_A1) (SPI1_CS0)      -----    Pin 14 (SPI2_CS0)</font>

<font style="color:rgb(51, 51, 51);">Pin 40 (GPIO3_C1) (SPI1_MOSI)   -----    Pin 15 (SPI2_MOSI)</font>

<font style="color:rgb(51, 51, 51);">Pin 41 (UART5_TX) (SPI1_MISO)   -----    Pin 16 (SPI2_MISO)</font>

<font style="color:rgb(51, 51, 51);">Pin 42 (UART5_RX) (SPI1_CLK)    -----    Pin 43 (SPI2_CLK)</font>

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-linux-5-10-spi-interface-adaptation-en/1770015166044_dd5dde30_e5b0_4203_8fb3_3bee2ab22918.png)

<font style="color:rgb(51, 51, 51);">2. Build the Test Program</font>

<font style="color:rgb(51, 51, 51);">The test program source and executable are shown below:</font>

[spi.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/22794272/1770016622975-09754be4-9a63-40ef-be79-68f6fc81daa7.zip)

To build the application, refer to [4.5 Application Compilation and Running](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0#TFrZm) in 04_Related Code Compilation (click the blue text to open the link).

3. Testing

<font style="color:rgb(51, 51, 51);">First run the SPI slave device command on the development board; the device blocks waiting to receive:</font>

```plain
root@OK3568-buildroot:~# ./spidev-test -D /dev/spidev1.0 -p slave-hello-to-master
spi mode: 0x0
bits per word: 8
max speed: 500000 Hz (500 KHz)
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-linux-5-10-spi-interface-adaptation-en/1770015839480_fd86851a_a8ef_442f_ba79_5dbdcb84c14b.png)

Then run the SPI master device command:

```plain
root@OK3568-buildroot:~# ./spidev-test -D /dev/spidev2.0 -v -p master-hello-to-slave
spi mode: 0x0
bits per word: 8
max speed: 500000 Hz (500 KHz)
TX | 6D 61 73 74 65 72 2D 68 65 6C 6C 6F 2D 74 6F 2D 73 6C 61 76 65 __ __ __ __ __ __ __ __ __ __ __  | master-hello-to-slave
RX | 73 6C 61 76 65 2D 68 65 6C 6C 6F 2D 74 6F 2D 6D 61 73 74 65 72 __ __ __ __ __ __ __ __ __ __ __  | slave-hello-to-master
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-linux-5-10-spi-interface-adaptation-en/1770015872214_81bc4747_39bb_4707_ac9e_05aa7c3fe2c1.png)

At this point, the slave side also receives the data:

```plain
RX | 6D 61 73 74 65 72 2D 68 65 6C 6C 6F 2D 74 6F 2D 73 6C 61 76 65 __ __ __ __ __ __ __ __ __ __ __  | master-hello-to-slave
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-linux-5-10-spi-interface-adaptation-en/1770015886601_9a01ef96_4465_46ae_9ff8_0e530cecdf6a.png)
