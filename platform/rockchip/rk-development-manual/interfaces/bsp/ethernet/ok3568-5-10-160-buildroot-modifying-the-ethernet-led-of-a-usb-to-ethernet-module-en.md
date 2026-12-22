# OK3568 5.10.160 Buildroot Modifying the Ethernet LED of a USB-to-Ethernet Module

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/08/2026 | V1.0 | Initial release |

## Overview

This article describes the method for changing the LED indicator of the USB-to-Ethernet module, with the corresponding Ethernet driver being r8152.

1. Introduction
The USB-to-Ethernet module's Gigabit Ethernet port uses USB 3.0 by default. The Ethernet port indicator lights are typically set with the link light (green) on the left and the act light (yellow) on the right.

The standard configuration of the network port light is as follows:

1. No network connection; the yellow and green lights are off.
2. With network connection, the yellow light is on and the green light is off for both 10M and 100M.
3. With network connection, the yellow light flashes and the green light turns off for 10M and 100M data streams.
4. With network, greater than 100M, yellow light and green light are on
5. With network, greater than 100M. The yellow light flashes and the green light is on when there is data flow.

If the current flashing status of the module's network port LED does not meet the above requirements, and you wish to change it to the aforementioned flashing status, you can follow this method to make the modification. You can also configure the appropriate flashing status based on the approach provided in this method, in conjunction with the register parameters.

Driver path: /kernel/drivers/net/usb/r8152.c

# 2. Modification Method
## 2.1 Confirm the driver version
```shell
root@OK3568-buildroot:~# ethtool -i eth2 //The module network port here is eth2
driver: r8152
version: v1.11.11
......
root@OK3568-buildroot:~# dmesg | grep r8152 //View driver log
```

![Image](https://cdn.nlark.com/yuque/0/2026/png/67652719/1786601743483-f12f04f3-feaa-41c6-a9cd-42f358afa169.png)

`<font style="color:rgb(15, 17, 21);background-color:rgb(235, 238, 242);">rtl_nic/rtl8153b-2.fw</font>`<font style="color:rgb(15, 17, 21);"> not found, so the chip version should be </font>**<font style="color:rgb(15, 17, 21);">RTL_VER_09</font>**<font style="color:rgb(15, 17, 21);"> (i.e., RTL8153B) </font>

## 2.2 Source-Driven Changes
Driver path: /kernel/drivers/net/usb/r8152.c

```shell
// Locate the r8153b_init function and add the following code
static void r8153b_init(struct r8152 *tp)
{
  .........
ocp_write_byte(tp, MCU_TYPE_PLA, PLA_CRWECR, CRWECR_CONFIG);  // Unlock
ocp_write_word(tp, MCU_TYPE_PLA, PLA_LEDSEL, 0x1F74); // Change OCP register
ocp_write_byte(tp, MCU_TYPE_PLA, PLA_CRWECR, CRWECR_NORAML);  // Lock
}

```

Recompile the image and flash it. You will see the green light stay on.

![Image](https://cdn.nlark.com/yuque/0/2026/png/67652719/1786604555033-c9b414c5-c9e6-4a5f-9318-98bea69ebe01.png)

## 2.3 Customize the Network Port Indicator
Refer to Section 6.2 of the RTL8153B Chip Manual

![Image](https://cdn.nlark.com/yuque/0/2026/png/67652719/1786602682620-a4982449-6763-4b43-aac1-a43d6d4596d8.png)

The Ethernet port LED is controlled by the OCP register, with offset addresses DD90h~DD91h corresponding to the driver file macro PLA_LEDSEL.

![Image](https://cdn.nlark.com/yuque/0/2026/png/67652719/1786602945259-af8d62ce-b784-4ffb-8c7a-a370ca2d48de.png)

Modify DD90h~DD91h with reference to the table below

![Image](https://cdn.nlark.com/yuque/0/2026/png/67652719/1786602611384-078c0e75-e741-4763-afab-c88d703beafb.png)

![Image](https://cdn.nlark.com/yuque/0/2026/png/67652719/1786603050463-e401bfcd-90cc-4985-8482-51fc390c6d69.png)

![Image](https://cdn.nlark.com/yuque/0/2026/png/67652719/1786603066391-99ec6130-9f67-4c2b-9c3f-113ad6e28c0e.png)

![Image](https://cdn.nlark.com/yuque/0/2026/png/67652719/1786603082204-1937ba70-5978-429a-9f64-9b85ac85673a.png)

Take 0x1F74 (0001 1111 0111 0100) in 2.2 as an example (data bits high~low)

LED0 level is active high, LED1 level is active low, LED2 level is active low, and Option1 mode is used.

LED2 is solid when connected to the network, and LED2 flashes during data transmission.

LED1 is constantly lit when connected to the network.

LED0 is constantly on when the network speed is >100M.

Register configuration requires reference to the hardware schematic diagram

![Image](https://cdn.nlark.com/yuque/0/2026/png/67652719/1786604057273-706f26bc-eab8-47ad-adce-062ed3919bf4.png)

# 3. Verification Method
Change the driver, recompile the image, load the module driver after reflashing the image, and check the status of the network port.

```shell
ethtool eth2
```

When connecting the network port, observe whether the network port indicator light is as expected.
