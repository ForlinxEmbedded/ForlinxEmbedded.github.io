# OK3568 Linux 5.10 I2C Interface Adaptation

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

This article introduces how to use the I2C on the OK3568 series development board. Users can refer to the document for operation. Intended Use This article is mainly applicable to the Linux 5.10 operating system on the Forlinx OK3568 series platform. Other platforms can also refer to it, but there may be differences between different versions of different platforms, and customers need to modify them on their own to suit their own use.

# 1. Use of I2C
## 1.1 Add a new I2C
### 1.1.1 View the Pin Multiplexing Table
You can learn how to view the contents of the table by referring to [Detailed Guide to the Pin Multiplexing Reference Table](https://forlinx-book.yuque.com/rh74yu/rock/el58gkruiqaobnk6). (Click on the blue text to jump)

This section uses the OK3568-C development board as an example. First, you need to check /Hardware Information/1-Manual/1-FET3568-C Pin Multiplexing Reference Table 20250331.xlsx and select the SPI pins you want to use. Here, we use adding i2c5 as an example.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/i2c/ok3568-linux-5-10-i2c-interface-adaptation-en/1770019934865_57f0032e_e22d_4166_bb52_bb9f8387c4ce.png)

From the pin multiplexing table, it can be seen that the device tree pin names corresponding to the selected group of pins i2c5 are 3 RK_PB3 and 3 RK_PB4, and the default function on the development board is GPIO. To change it to i2c5, the device tree needs to be modified.

### 1.1.2 Modifying the Device Tree
Device tree file path corresponding to OK3568-C:

**OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/rk3568-pinctrl.dtsi**

**OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi  **

The pin definition for i2c5 can be found in rk3568-pinctrl.dtsi:

```plain
        i2c5 {
                /omit-if-no-ref/
                i2c5m0_xfer: i2c5m0-xfer {
                        rockchip,pins =
                                /* i2c5_sclm0 */
                                <3 RK_PB3 4 &pcfg_pull_none_smt>,
                                /* i2c5_sdam0 */
                                <3 RK_PB4 4 &pcfg_pull_none_smt>;
                };

                /omit-if-no-ref/
                i2c5m1_xfer: i2c5m1-xfer {
                        rockchip,pins =
                                /* i2c5_sclm1 */
                                <4 RK_PC7 2 &pcfg_pull_none_smt>,
                                /* i2c5_sdam1 */
                                <4 RK_PD0 2 &pcfg_pull_none_smt>;
                };
        };

```

Modify the OK3568-C-common.dtsi device tree to add the &i2c5 node:

```plain
&i2c5 {
        status = "okay";
        pinctrl-names = "default";
        pinctrl-0 = <&i2c5m0_xfer>;
};
```

After making the changes, save the configuration, recompile the kernel, and flash the newly generated boot.img to the board.

For specific instructions, please refer to the two sections [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](about:blank). (Click on the blue text to go to the link)

### 1.2.3 Testing
After updating the image, run ls /dev/i2c* to check, and you will find that the /dev/i2c-5 node has been generated.

```plain
root@OK3568-buildroot:~# ls /dev/i2c*
/dev/i2c-0  /dev/i2c-2  /dev/i2c-3  /dev/i2c-5  /dev/i2c-6
```

# 2. Use of i2ctools
## 2.1 i2cdetect
1. Check the I2C bus

```plain
root@OK3568-buildroot:~# i2cdetect -l
i2c-0   i2c             rk3x-i2c                                I2C adapter
i2c-2   i2c             rk3x-i2c                                I2C adapter
i2c-3   i2c             rk3x-i2c                                I2C adapter
i2c-5   i2c             rk3x-i2c                                I2C adapter
i2c-6   i2c             DesignWare HDMI                         I2C adapter
```

2. Check the devices connected to the I2C bus

```plain
root@OK3568-buildroot:~# i2cdetect -y 0
     0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f
00:                         -- -- -- -- -- -- -- --
10: -- -- -- -- -- -- -- -- -- -- -- -- UU -- -- --
20: UU -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
30: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
40: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
50: -- 51 -- -- -- -- -- -- -- 59 -- -- -- -- -- --
60: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
70: -- -- -- -- -- -- -- --
```

The 0 in the command represents i2c-0. Similarly, if you want to scan i2c-2, the command is i2cdetect -y 2.

After executing the command, you can see the mounting address of the I2C device. "UU" indicates that the device driver at this address has been loaded normally. If "51" is displayed as shown above, it means that a device at address 0x51 has been detected, but the driver has not been loaded normally.

## 2.2 i2cdump
Print the values of all registers of the i2c device

```plain
root@OK3568-buildroot:~# i2cdump -y 3 0x51
No size specified (using byte-data access)
     0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f    0123456789abcdef
00: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
10: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
20: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
30: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
40: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
50: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
60: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
70: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
80: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
90: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
a0: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
b0: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
c0: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
d0: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
e0: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
f0: 00 c1 d0 d2 c1 c3 d2 42 26 81 84 a1 a1 d0 53 20    .??????B&?????S
```

Indicates viewing the register value of the slave device with address 0x51 on the i2c-3 bus.

## 2.3 i2cget
Read the value of a certain register of the i2c device

```plain
root@OK3568-buildroot:~# i2cget -y 3 0x51 0x0f
0x20
```

Read the value of register 0f of slave device 0x51 on the i2c-3 bus.

## 2.4 i2cset
Write the value to a register of the i2c device

```plain
root@OK3568-buildroot:~# i2cset -y 3 0x51 0x0f 0x00
root@OK3568-buildroot:~# i2cget -y 3 0x51 0x0f
0x00
```

Set the value of register 0f of i2c-3 bus slave device 0x51 to 0x00. The register value setting was read successfully.

## 2.5 i2ctransfer
i2ctransfer can read and write multi-byte register addresses, and i2ctransfer can replace i2cset and i2cget.

```plain
root@OK3568-buildroot:~# i2ctransfer -y 3 w1@0x51 0x0f r1
0x00
/* Where: 3 represents i2c-3, w1 represents writing one byte, 0x51 represents the device address, 0x0f represents the register address, and r1 represents reading one byte */
root@OK3568-buildroot:~# i2ctransfer -y 3 w2@0x51 0x0f 0x20
/*Where: 3 represents i2c-3, w2 represents writing two bytes, 0x51 represents the device address, 0x0f represents the register address, and 0x20 represents the value written to the register*/
root@OK3568-buildroot:~# i2ctransfer -y 3 w1@0x51 0x0f r1
0x20
```
