# OK3568 4.19.193 Adapting the E22-400T30S LoRa Module

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/12/2025 | V1.0 | Initial release |

## Overview

This article mainly introduces how to adapt the E22-400T30S LoRa module on the OK3568 4.19.193 platform.

## 1. Schematic Diagram

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/peripheral-interface-adaptation/bsp/4g5g/ok3568-4-19-193-adapting-the-e22-400t30s-lora-module-en/4441fb71_cd6d_48fc_a487_e83f75648013.png)

```text
M0--Input (very weak pull-up)--Works with M1 to determine the module's 4 operating modes (cannot be left floating; if not used, it can be grounded)
M1--Input (very weak pull-up)--Works with M0 to determine the module's 4 operating modes (cannot be left floating; if not used, it can be grounded)
TXD--Output--TTL serial output, connected to the external RXD input pin;
RXD--Input--TTL serial port input, connected to the external TXD output pin;
AUX--Output--Used to indicate the operating status of the module; the user wakes up the external MCU, and a low level is output during power-on self-test initialization; (can be left floating)
VCC--VCC Power Supply--Direct Connection to 5V
GND--GND Supply--Directly Connected to GND
```

## 2. DTS

As shown in the schematic diagram, we only need to configure two GPIOs (M0, M1) and one UART10.

```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
index aad9d6151..22c41663a 100644
--- a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
@@ -58,6 +58,10 @@ abcd: abcd_switch_control {
                        abcd,usbhub-gpio = <&gpio2 RK_PB5 GPIO_ACTIVE_HIGH>;
                        //4greset:77
                        abcd,4greset-gpio = <&gpio3 RK_PD6 GPIO_ACTIVE_HIGH>;
+                       //loram0:18
+                       abcd,loram0-gpio = <&gpio0 RK_PC2 GPIO_ACTIVE_HIGH>;
+                       //loram1:23
+                       abcd,loram1-gpio = <&gpio0 RK_PC7 GPIO_ACTIVE_HIGH>;
                        //GPIO0_B1:9
                        abcd,di1-gpio = <&gpio0 RK_PB1 GPIO_ACTIVE_HIGH>;
                        //GPIO0_B0:8
@@ -1128,13 +1143,20 @@ &uart1 {
        pinctrl-0 = <&uart1m0_xfer>;
 };

+//lora
+&uart10 {
+       status = "okay";
+       pinctrl-names = "default";
+       pinctrl-0 = <&uart10m2_xfer>;
+};
+
```

Just flash the single-compiled kernel.

## 3. Testing

### 3.1 Transceiver Testing Between Two Boards

![E22-400T30S Operating Modes](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/peripheral-interface-adaptation/bsp/4g5g/ok3568-4-19-193-adapting-the-e22-400t30s-lora-module-en/e22_400t30s_operating_modes_en.png)

According to the datasheet, you only need to set both M0 and M1 to output low levels to enable transparent transmission. Since we are testing two boards, I can simply write a receive function and a send function.

```shell
#A, B plates
echo 23 > /sys/class/gpio/export #M1
echo out > /sys/class/gpio/gpio23/direction # Configure io as output
echo 18 > /sys/class/gpio/export #M0
echo out > /sys/class/gpio/gpio18/direction;echo out > /sys/class/gpio/gpio23/direction
#Enter transparent transmission mode
echo 1 > /sys/class/gpio/gpio23/value;echo 0 > /sys/class/gpio/gpio18/value

#fltest_loraw, fltest_lorar test procedures are in the attachment
#A Plate
fltest_loraw /dev/ttyS10 0x31 0x32 0x33
#B Board blocks reception, and conversely, it can verify both reception and transmission.
fltest_lorar /dev/ttyS10
```

### 3.2 Read and Write of Single-Board Test Registers

Write parameters to the E22 module. (Default parameter: 000000620017. For specific meanings, see "E22-400T30S_UserManual_CN_v2.2.pdf" 7.2 Register Description)

```shell
echo 23 > /sys/class/gpio/export     #M1
echo out > /sys/class/gpio/gpio23/direction   # Configure io as output
echo 18 > /sys/class/gpio/export     #M0
echo out > /sys/class/gpio/gpio18/direction
# Enter configuration mode
echo 1 > /sys/class/gpio/gpio23/value  #M1 is hi
echo 0 > /sys/class/gpio/gpio18/value  #M0 is lo

fltest_lorar  /dev/ttyS10 &
sleep 1
fltest_loraw /dev/ttyS10 0xc0 0x00 0x03 0x00 0x00 0x00
sleep 1
killall fltest_lorar

fltest_lorar  /dev/ttyS10 &
sleep 1
fltest_loraw /dev/ttyS10 0xc0 0x00 0x06 0x00 0x00 0x00 0x62 0x00 0x17
sleep 1
killall fltest_lorar
```

Parameter Parsing

```text
0xc0 0x00 0x06 0x00 0x00 0x00 0x62 0x00 0x17

Instruction Structure Analysis:
Section 7.1 describes the format of C0 + Start Address + Length + Parameters

0xc0: Set register instruction.

0x00: Start address. Indicates writing starting from register address 00H.

0x06: Length. Indicates that the next 6 bytes of data will be written.

7.2 and 7.3 describe the register write parameters

The next 6 bytes correspond to the values of registers 00H to 05H, respectively:
Bytes 1 and 2: 0x00 0x00 (corresponding to registers 00H, 01H)
Meaning: Module address (ADDH, ADDL).
Interpretation: Set the module address to 0x0000 (typically used for broadcast or default point-to-point communication).

Byte 3: 0x00 (corresponding to register 02H)
Meaning: Network ID (NETID).
Interpretation: Set the network ID to 0. Only modules with the same network ID can communicate with each other.

Byte 4: 0x62 (corresponding to register 03H - REG0)
This is the most critical parameter, which controls the rate. The binary representation of 0x62 is 0110 0010. Based on the table in Screenshot 7.2, the breakdown is as follows:
Bits 7, 6, 5 (011): Serial port baud rate (UART Rate).
The table shows that 011 corresponds to 9600 bps.
Bits 4, 3 (00): Serial port parity.
The table shows that 00 corresponds to 8N1 (8 data bits, no parity, 1 stop bit).
Bits 2, 1, 0 (010): Air Data Rate.
The table shows that 010 corresponds to 2.4 kbps.

Byte 5: 0x00 (corresponding to register 04H - REG1)
The binary representation of 0x00 is 0000 0000.
Bits 7, 6 (00): Subpacket length.
Corresponds to 240 bytes.
Bit 5 (0): RSSI noise monitoring.
Correspondingly closed.
Bit 1, 0 (00): Transmit Power (see top of Screenshot 7.3).
Corresponds to 30 dBm (i.e., 1W, maximum power).

Byte 6: 0x17 (corresponding to register 05H - REG2/Channel)
Meaning: Channel Control (CH).
Calculation: 0x17 converts to 23 in decimal.
Frequency formula: 410.125 MHz + CH * 1 MHz.
Result: 410.125 + 23 = 433.125 MHz.
```

## 4. Annex

Includes datasheet and test tools

[lora_test.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45447432/1765441274846-8be520f6-0d33-4bdd-adc4-893c69939a23.zip)
