# Hardware Design Guide_V1.0

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Intended Readers

This guide is intended for hardware design engineers and system integration engineers who design carrier boards based on the OK3576-UP5 platform.

## Application Scope

This hardware design guide applies to the UP5 SoM and describes the schematic design and PCB layout of carrier boards built around it.

## Revision History

| **Date** | **Manual Version** | **Revision History** |
| :------: | :----------------: | :------------------: |
| 28/12/2026 | V1.0 | Initial release |

## Overview

This document applies to the UP5 SoM. It describes the schematic design, PCB design, common interface troubleshooting, and functional interface design characteristics of the UP5 peripheral circuits. It helps engineers become familiar with the product quickly so they can carry out maintenance and development work.

The reference designs in this document are for reference only. During application design, customers should design according to their actual scenarios and conditions. If you have any questions, contact Forlinx technical support.

---

## 1. Carrier Board Schematic Design Guidelines

**1. I2C requirements**

Multiple slave devices can be connected to a single I2C bus; ensure their addresses do not conflict.

Add pull-up resistors on the I2C bus, but do not use multiple sets of pull-ups.

Match the I2C voltage levels between the SoM and the slave devices.

**2. USB design**

To meet USB eye-diagram requirements, keep the PCB trace length of USB 3.0 TX/RX to at most 6 inches.

**3. Unused signal pins on the SoM may be left floating, but all GND pins must be connected.**

**4. Power-on sequence**

When designing the carrier board, Forlinx strongly recommends following the development board design and using the CARRIER_BOARD_EN output from the SoM as the carrier board enable signal to strictly control the power-on sequence. Otherwise, the following issues may occur:

- Excessive current during power-up;
- Failure to boot;
- In the worst case, irreversible damage to the processor.

**Note: For detailed hardware design information, refer to the FET3576-UP5 Hardware Design Guide.**

### 1.1 UP5 Carrier Board Schematic Design Guidelines

All pins must be matched to the carrier board circuitry according to the voltage levels in the UP5 pin definition table. Provided the voltage levels are consistent, pins without special requirements in the following list can be connected directly.

**1. Pins 2, 3, 4, 623 and 624, signal VCC12V — design requirements**

The carrier board must supply the SoM's main power pins from an unswitched 12 V source on the carrier board. This 12 V main supply must be capable of delivering 3 A (36 W). Add the carrier board's own power consumption on top of the 3 A baseline according to the actual board load, and include sufficient design margin. The margin must be greater than 20% of the peak power of the complete development board (SoM plus carrier board), meaning the 12 V supply rating must be at least (peak power of SoM plus carrier board) × 120%. Before the 12 V signal enters the SoM, the carrier board must add filter capacitors. Recommended capacitance values are 100 nF, 1 µF, 10 µF and 22 µF.

Figure 1

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822550_27c4d608_28fd_4660_bab4_95ed17e0e084.png)

Figure 2

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822631_1a63519e_b85b_4970_87da_3c930bef15e8.png)

**2. Pin 145, signal EXTP_EN — design requirements**

Use this pin in the carrier board design to control the carrier board power-up sequence. This pin is a push-pull output on the SoM. The carrier board needs a pull-down resistor to establish the default state, so that controlled power rails on the carrier board stay off by default and only power up after the SoM asserts this signal. The controlled power rails require soft-start to avoid voltage spikes during power-up.

Reference designs:

1. To control a power MOSFET that enables a controlled carrier board power rail, add an RC soft-start circuit and use this pin to drive an AO3416, which in turn turns on the power MOSFET. Pull-up and pull-down resistors must be added to keep both MOSFETs off by default. See Figure 1.
2. To directly control a DC-DC enable pin, a DC-DC circuit with built-in soft-start can connect this pin directly to the EN signal of the circuit. A series resistor must be added, and you must confirm whether the pin's default state is low or whether the DC-DC circuit is disabled by default. See Figure 2.

Figure 1

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822699_386a87e2_1faa_4379_9c8f_0554cb8ac554.png)

Figure 2

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822765_dd61b22e_7ce0_4705_94e3_136618395fa1.png)

**3. Pin 144, signal STANDBY — design requirements**

This pin can be used to control power to part of the carrier board circuitry, thereby implementing low-power modes in specific scenarios. This pin is not powered down during sleep, and its state during sleep can be configured to control the power supply or enable signal of certain functions.

**4. Pin 143, signal nRESET — design requirements**

In the carrier board design, no pull-up resistor may be connected to this pin. The high level is provided by the SoM. The carrier board connects a momentary switch to ground to implement active-low triggering. Reserve space for a debounce capacitor and a TVS diode as appropriate.

Figure:

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822827_7ba6e6f2_9dd0_4db3_a617_54020f4e3f28.png)

**5. Pin 142, signal WAKEUP — design requirements**

In the carrier board design, no pull-up resistor may be connected to this pin. The high level is provided by the SoM. The carrier board connects a momentary switch to ground to implement active-low triggering. Reserve space for a debounce capacitor and a TVS diode as appropriate.

Figure:

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822897_940a2a70_ebda_49e3_92f5_d71e1b79c61e.png)

**6. Pin 141, signal PWRON — design requirements**

In the carrier board design, no pull-up resistor may be connected to this pin. The high level is provided by the SoM. The carrier board connects a momentary switch to ground to implement active-low triggering. Reserve space for a debounce capacitor and a TVS diode as appropriate.

Figure:

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822993_1bcfa418_c0db_4b2c_ba78_12fe9cce4082.png)

**7. Pins 137 and 138, signals BOOT0 and BOOT1 — design requirements**

In the carrier board design, both BOOT pins must be pulled down to ground through 1 kΩ resistors using a two-position DIP switch. Pull-up resistors and other circuits are not permitted. The switch states are as follows:

| **BOOT MODE** | **BOOT1** | **BOOT0** |
| :-----------: | :-------: | :-------: |
| eMMC | OFF | OFF |
| TF | OFF | ON |
| NOR | ON | OFF |
| NAND | ON | ON |

Figure:

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823101_17123bdd_2ab6_4258_8101_dc759ff60fe1.png)

**8. Pin 139, signal FORCE_USBLOAD — design requirements**

In the carrier board design, no pull-up resistor may be connected to this pin. The high level is provided by the SoM. The carrier board connects a momentary switch to ground to implement active-low triggering. Reserve space for a debounce capacitor and a TVS diode as appropriate.

Figure:

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823167_f417f557_c01f_4b38_87d1_78f61f4d47eb.png)

**9. Pin 140, signal POR_B — design requirements**

This pin is used to reset the CPU and must only be used together with the JTAG interface for CPU debugging.

**10. Pins 147, 148, 320, 321, 76, 77, 114 and 115, signal I2C — design requirements**

When designing with these pins, add pull-ups on the carrier board and place a 0 Ω resistor before each connected chip to facilitate debugging. If this I2C group is multiplexed with the SoM, minimize or avoid using it in the carrier board design. When in use, ensure its addresses do not conflict with addresses on the SoM. The platform hardware manual describes the addresses of devices connected on the SoM, the pull-up resistor values, and which functions cannot be multiplexed.

**11. Display interfaces: LCD, LVDS, MIPI-DSI, HDMI and eDP — design requirements**

Pins 428, 306, 402, 401, 292, 416, 192 and 193 carry the signals LCD_PWR_EN, PWM_A, LVDS_PWR_EN, PWM_B, EDP_PWR_EN, PWM_C, MIPI_PWR_EN and PWM_D. The carrier board must route these to the corresponding display interface according to their classification. All of these pins require pull-down resistors so they default to a low level at power-on and are driven high by the SoM, avoiding screen flicker at power-on. If a display interface has no enable signal, perform a direct pull-up on that interface; the PWM signals must still have pull-down resistors to avoid screen flicker at power-on.

Pins 527, 526, 530, 529, 161, 160, 404, 413, 289 and 288 carry the signals EDP_TX_AUX and EDP_TX_D0 through EDP_TX_D3. The carrier board must add DC-blocking capacitors. For the AUX pair, also reserve a pull-down resistor on P and a pull-up resistor on N.

*Translator's note: the source lists ten pin numbers but five signal names for the eDP interface. Check the pin definition table before layout.*

**12. Ethernet interfaces: RGMII and RMII — design requirements**

Pins 55 and 74, RGMII_A_RST and RGMII_B_RST, require a series resistor to the PHY reset pin. Also reserve an RC circuit so the PHY can be reset normally when the SoM does not provide this signal.

Pins 53, 52, 72 and 71, RGMII_A_MDIO, RGMII_A_MDC, RGMII_B_MDIO and RGMII_B_MDC, require series resistors and pull-up resistors. The pull-up on the clock line may be left unpopulated.

All signal pins require series resistors to the PHY, reserved for later debugging.

**13. SD card interface — design requirements**

When routing all signals to an SD card or TF card socket, add series resistors placed close to the castellated pads, reserved for debugging. Power must be supplied from SoM pin 91, SD_A_PWR, with a filter capacitor placed close to the socket. Using carrier board power is not permitted.

**14. SDIO interface — design requirements**

All signal pins require series resistors to the Wi-Fi module, reserved for later debugging. The two signals BT_HOST_WAKE_B and WIFI_HOST_WAKE_B use dedicated SoM pins to guarantee the sleep-wake function. Other control signals can use ordinary GPIOs.

**15. PCIe interface — design requirements**

On the carrier board, add series capacitors to all TX signal pins routed to the PCIe socket, and series resistors to all RX signal pins routed to the PCIe socket. The group A clock signal can be supplied by either the carrier board or the SoM so that both RC and EP modes are supported. The group B clock signal pins require series resistors on the carrier board to the PCIe socket.

**16. USB interface — design requirements**

Pins 204 and 210, USB2_A_VBUS and USB2_C_VBUS: in the carrier board design, connect the 5 V supply to these pins. In host mode the supply comes from the carrier board, and in device mode it comes from the socket. A power switching control circuit is required.

Pins 205 and 211, USB2_A_ID and USB2_C_ID: in the carrier board design, keep only the pull-down function and do not add a pull-up. The high level is provided by the SoM.

For signal pins, reserve series resistors on USB 2.0 signals to the socket. For USB 3.0, add series capacitors on TX to the socket and reserve series resistors on RX to the socket.

**17. JTAG interface — design requirements**

Reserve pull-up resistors on all data pins. The pull-up voltage must match the VREF of the JTAG interface.

### 1.2 UP5 Carrier Board Schematic Compatibility Design Guidelines

The UP5 platform is currently compatible with two platforms, namely RK3588 and RK3576. The interfaces differ between platforms, so compatibility designs require redundant provisions to support switching between them.

**1. Reserved provisions for display interfaces**

The UP5 definition supports five display interfaces: LVDS, LCD, MIPI-DSI, HDMI and eDP. For the enable pins of the display interfaces, reserve an RC circuit or a series resistor so the screen can be enabled normally even when a platform has no spare IO.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823287_3dd1b6d2_ef69_44b4_96ba_e0cfab1f7f65.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823355_e6a10b7a_bbad_435f_bf06_ba6a251616c6.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823426_ca64732b_83a3_4e8c_9e28_568c9f3b8060.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823521_2b1994b9_1261_41f0_9edf_e5797771ff11.png)

For the HDMI I2C and CEC signals, reserve compatibility with both 3.3 V and 5 V levels.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823588_ef006310_6c6e_4101_847b_8c7f5d016a8b.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823662_ba6fa549_6b3c_4bb5_b97c_5e1ae3fbf925.png)

**2. Camera section design**

If the MCLK clock output from the SoM is required, reserve series resistors and voltage divider resistors in the design so the clock level meets the camera requirements.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823958_79c1e72e_e635_4ee8_b315_cf79580a4c48.png)

For the four-channel analog camera module, reserve a 27 MHz active clock to provide a clock source for the module when the SoM has no MCLK resource.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864824228_b360f708_3af7_4c2b_8c84_a4e838940eff.png)

**3. Wi-Fi module design**

To be compatible with different IO levels, reserve both 3.3 V and 1.8 V IO supplies for the module. Reserve both 3.3 V and 1.8 V supplies for the crystal circuit and replace the active oscillator according to the level used. Control signals also need reserved voltage divider resistors for level matching.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864824380_5ca77991_1f94_4de5_9437_273906591686.png)

**4. Gigabit Ethernet design**

Take both 3.3 V and 1.8 V IO levels into account. Reserve options for level selection, pull-up level selection and Ethernet status LED selection. To support the RMII interface, design in an RMII chip and select which signal lines to populate by resistor.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864824465_7abcb971_4b01_4538_a07c_ff1734fe8cc4.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864824567_cb035005_2838_4a49_8101_572b843e35e0.png)

**5. Audio chip design**

Be compatible with both 1.8 V and 3.3 V IO levels. Reserve 3.3 V and 1.8 V IO supplies and reserve both IO level states on the signal pins, selected by series resistors. Reserve a 24 MHz active clock for the chip's MCLK signal to cover platforms that have no MCLK output.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864824642_e7c807e0_ff92_4c76_a567_4e889494150b.png)

**6. USB interface design**

In the carrier board BOM, use footprint compatibility to select whether to populate a dual-deck USB socket or a single-deck USB socket.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864824724_2c21c5b5_fef2_4148_a4d3_94590d03d809.png)

---

## 2. Carrier Board PCB Layout Design Guidelines

### 2.1 UP5 Carrier Board PCB Layout Design Guidelines

This specification applies to designs compatible with different platforms. For layouts targeting a single platform, this design can be used as a reference and optimized accordingly.

**1. Stack-up**

The recommended four-layer stack-up is S1-POWER-GND-S2, with impedance as shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826419_77069ea3_6799_44e7_8174_ec89e2f5e89b.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826548_aa0a2bc3_49f3_4db7_aa7a_a8fcc69bcb70.png)

The recommended six-layer stack-up is S1-GND-S2-S3-POWER-S4, with impedance as shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826617_4d9b162d_edbd_4a40_ba86_a4b66c850b62.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826678_eb22adb8_d2e7_4192_be0b_27f24bd38b05.png)

The actual stack-up can be adjusted according to real conditions.

**2. Via configuration**

The preferred via dimensions are as follows:

| **Via drill** | 24 mil | 20 mil | 16 mil | 12 mil | 8 mil |
| --- | :---: | :---: | :---: | :---: | :---: |
| **Pad diameter** | 40 mil | 35 mil | 28 mil | 25 mil | 20 mil |

For the LGA fanout area, a 12/20 mil via configuration is recommended.

**3. Routing**

Because the SoM has many LGA pins and all differential signals plus most high-speed signals are located in the LGA area, fan out the LGA signals as a group and route them on the bottom layer to ensure signal integrity. See the figure below.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826768_76b78f0c_7912_4835_a307_68b7ad47661e.png)

The LGA differential pair fanout is shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826842_c76ee1ac_3588_4cd6_af20_548e753559ae.png)

Maintain at least 3 W clearance between differential pairs to avoid crosstalk. Where space permits, use guard traces for isolation, as shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826924_792f5bd6_fc5c_4ef0_98e0_bd9be42e4ac7.png)

At the LGA differential pad locations on the carrier board, cut out the reference planes in the first two layers to maintain impedance continuity. Refer to the figure below for the cutout area.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826985_a39d9169_00c6_4831_8d85_9900afae04af.jpg)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-hardware-design-guide-en/1798185458992_72310f48_a704_4612_94e5_1cf3f33fa787.png)

Single-ended 50 Ω impedance traces need at least 2.5 W clearance to avoid crosstalk.

The overall routing result is shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864827065_3836f33d_437f_49f2_85cb_91e3af190468.png)

**4. Stencil and placement requirements**

**Within the carrier board LGA pad area, through-holes without via plugging are not allowed. If a through-hole is required, it must be plugged and plated.**

The stencil in the carrier board footprint is specially designed. Do not modify the stencil layer design. The stencil is shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864827127_818fb1ed_b2a8_4cfb_86c9_3a81bfa834fe.png)

Do not place components within 5 mm outside the carrier board outline. As shown below, no components are allowed inside the outer yellow frame. This area is reserved for the stencil used when soldering the SoM separately. The keep-out area can be modified according to actual conditions.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864827249_b41a6029_018c_4417_a6b7_4eec8920c5a4.png)
