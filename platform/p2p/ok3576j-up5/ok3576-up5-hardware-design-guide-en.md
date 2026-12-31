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

The reference designs provided in this document are intended for guidance purposes only. Customers should adapt their application designs to their specific use cases and operating conditions. For further assistance, please contact Forlinx Technical Support.

---

## 1. General Design Requirements

**1. I2C Design Requirements**

- Multiple slave devices may be connected to the same I2C bus. Ensure that each device has a unique I2C address to avoid address conflicts.
- Pull-up resistors must be provided on the I2C bus. However, multiple sets of pull-up resistors must not be installed on the same bus.
- Ensure proper logic-level compatibility between the I2C signals on the SoM and those of the connected slave devices.

**2. USB Design Requirements**

To meet USB eye diagram requirements, the PCB trace lengths for USB 3.0 TX and RX signals must not exceed 6 inches.

**3. Signal Pin Connections**

Unused signal pins on the SoM may be left unconnected (NC). However, all GND pins must be connected.

**4. Power-On Sequencing Requirements**

When designing the carrier board, it is strongly recommended to follow the development board design and use the CARRIER_BOARD_EN signal provided by the SoM as the power-on enable signal for the carrier board. The power-on sequence must be strictly controlled.

Failure to follow the recommended power-on sequence may result in the following issues:

- Excessive current consumption during power-on.
- Failure of the device to boot.
- In the worst case, irreversible damage to the processor.

**Note: For detailed hardware design information, refer to the *FET3576-UP5 Hardware Design Guide*.**

### 1.1 UP5 Platform Carrier Board Schematic Design Guidelines

All carrier board circuits must be designed according to the logic voltage levels specified in the UP5 Pin Definition Table. Pins with matching voltage levels may be connected directly unless otherwise specified in the following sections.

**1. Main Power Input (Pins 2, 3, 4, 623, and 624: VCC12V)**

The carrier board must supply power to the SoM through an always-on, unswitched 12 V power rail.

The 12 V main power supply must provide a minimum current capability of 3 A (36 W). Additional power capacity must be provided based on the carrier board's power consumption, with sufficient design margin.

The power supply must provide a power margin of at least 20% above the peak power consumption of the complete development board (SoM + carrier board).

The required power supply capacity must therefore satisfy the following formula:

**12 V Power Supply Capacity ≥ (SoM Peak Power + Carrier Board Peak Power) × 120%**

Before the 12 V power rail is connected to the SoM, filtering capacitors must be added to the carrier board.

The recommended capacitor values are:

- 100 nF
- 1 µF
- 10 µF
- 22 µF

*Refer to Figure 1 and Figure 2 for the recommended circuit designs.*

Figure 1

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822550_27c4d608_28fd_4660_bab4_95ed17e0e084.png)

Figure 2

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822631_1a63519e_b85b_4970_87da_3c930bef15e8.png)

**2. Pin 145, signal EXTP_EN — design requirements**

The EXTP_EN signal must be used to control the carrier board power-on sequence.

This pin is configured as a push-pull output on the SoM. A pull-down resistor must be added on the carrier board to ensure that all power rails controlled by this signal remain disabled by default. These power rails must only be enabled after the SoM asserts the EXTP_EN signal.

A soft-start circuit must be implemented for the controlled power rails to prevent voltage spikes during power-on.

**Recommended Design Approaches**

**Option 1: Power MOSFET Control**

Use the EXTP_EN signal to control an AO3416 MOSFET, which in turn controls the switching of the power MOSFET for the carrier board power rails.

An RC soft-start circuit must be added to ensure a gradual power-up. Pull-up and pull-down resistors must also be provided to ensure that both MOSFETs remain off by default.

Refer to Figure 1 for the recommended circuit.

**Option 2: DC-DC Converter Enable Control**

The EXTP_EN signal may be connected directly to the EN pin of a DC-DC converter with a built-in soft-start function.

A series resistor must be added between the EXTP_EN signal and the EN pin.

The default state of the EN pin must be verified to ensure that the DC-DC converter remains disabled by default. If necessary, additional circuitry must be implemented to ensure the required default state.

Refer to Figure 2 for the recommended circuit.

Figure 1

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822699_386a87e2_1faa_4379_9c8f_0554cb8ac554.png)

Figure 2

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822765_dd61b22e_7ce0_4705_94e3_136618395fa1.png)

**3. Standby Control (Pin 144: STANDBY)**

The STANDBY pin can be used to control the power supply of selected circuits on the carrier board to implement low-power operation in specific application scenarios.

This pin remains powered during system suspend and can be configured to control the power supply or enable state of selected functions during suspend.

**4. System Reset (Pin 143: nRESET)**

No pull-up resistor must be connected to this pin on the carrier board. The high-level signal is provided by the SoM.

A push-button switch connected between this pin and GND must be provided on the carrier board to trigger a reset by pulling the signal low.

A debouncing capacitor and a TVS diode may also be reserved, depending on the application requirements.

*Refer to the recommended circuit diagram.*



![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822827_7ba6e6f2_9dd0_4db3_a617_54020f4e3f28.png)



**5. Wake-Up Control (Pin 142: WAKEUP)**

No pull-up resistor must be connected to this pin on the carrier board. The high-level signal is provided by the SoM.
A push-button switch connected between this pin and GND must be provided on the carrier board to trigger a wake-up event by pulling the signal low.
A debouncing capacitor and a TVS diode may also be reserved, depending on the application requirements.
Refer to the recommended circuit diagram.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822897_940a2a70_ebda_49e3_92f5_d71e1b79c61e.png)

**6. Power-On Control (Pin 141: PWRON)**

No pull-up resistor must be connected to this pin on the carrier board. The high-level signal is provided by the SoM.

A push-button switch connected between this pin and GND must be provided on the carrier board to trigger the power-on function by pulling the signal low.

A debouncing capacitor and a TVS diode may also be reserved, depending on the application requirements.

Refer to the recommended circuit diagram.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864822993_1bcfa418_c0db_4b2c_ba78_12fe9cce4082.png)

**7. Boot Mode Configuration (Pins 137 and 138: BOOT0 and BOOT1)**

The BOOT0 and BOOT1 pins must be connected to GND through 1 kΩ pull-down resistors and controlled by a two-position DIP switch.

Pull-up resistors and any additional circuitry must not be connected to these pins.

The boot modes are selected according to the following DIP switch settings:

| **BOOT MODE** | **BOOT1** | **BOOT0** |
| :-----------: | :-------: | :-------: |
| eMMC | OFF | OFF |
| TF | OFF | ON |
| NOR | ON | OFF |
| NAND | ON | ON |

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823101_17123bdd_2ab6_4258_8101_dc759ff60fe1.png)

**8. Force USB Download Mode (Pin 139: FORCE_USBLOAD)**

No pull-up resistor must be connected to this pin on the carrier board. The high-level signal is provided by the SoM.

A push-button switch connected between this pin and GND must be provided on the carrier board to trigger the USB download mode by pulling the signal low.

A debouncing capacitor and a TVS diode may also be reserved, depending on the application requirements.

*Refer to the recommended circuit diagram.*

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823167_f417f557_c01f_4b38_87d1_78f61f4d47eb.png)

**9. Power-On Reset (Pin 140: POR_B)**

This pin is used to reset the CPU and must only be used for CPU debugging in conjunction with the JTAG interface.

**10. I2C Interface Design Requirements (Pins 147, 148, 320, 321, 76, 77, 114, and 115: I2C)**

Pull-up resistors must be added to the corresponding I2C buses on the carrier board.

A 0 Ω resistor must be placed on each I2C signal line before it connects to the corresponding device to facilitate debugging and troubleshooting.

If an I2C bus is shared with devices on the SoM, the corresponding I2C interface on the carrier board should be used as little as possible or avoided whenever feasible.

When sharing an I2C bus, ensure that the device addresses do not conflict with those of devices connected to the SoM.

The hardware manual for this platform must document the following information for all devices connected to the I2C buses on the SoM:

- Device I2C addresses.
- Pull-up resistor values.
- I2C pins that are dedicated to I2C functionality and must not be multiplexed for other functions.

**11. Display Interface Design Requirements (LCD, LVDS, MIPI DSI, HDMI, and eDP)**

**1. Display Enable and PWM Signals**

The following pins must be connected to their corresponding display interfaces according to the signal assignments:

| Pin Number | Signal Name |
| ---------- | ----------- |
| 428        | LCD_PWR_EN  |
| 306        | PWM_A       |
| 402        | LVDS_PWR_EN |
| 401        | PWM_B       |
| 292        | EDP_PWR_EN  |
| 416        | PWM_C       |
| 192        | MIPI_PWR_EN |
| 193        | PWM_D       |

Pull-down resistors must be added to the above pins to ensure that they remain at a low logic level by default during power-on. The SoM controls these signals by driving them high when required. This prevents unintended screen flickering during power-on.

If an enable signal is unavailable, a pull-up resistor must be added directly to the corresponding display interface. PWM signals must still have pull-down resistors to prevent unintended screen flickering during power-on.

**2. eDP Signal Design**

The following eDP signal pins must be connected to the eDP connector through AC-coupling capacitors on the carrier board:

| Pin Number              | Signal Name                                                  |
| ----------------------- | ------------------------------------------------------------ |
| 527                     | EDP_TX_AUX                                                   |
| 526                     | EDP_TX_D0                                                    |
| 530                     | EDP_TX_D1                                                    |
| 529                     | EDP_TX_D2                                                    |
| 161                     | EDP_TX_D3                                                    |
| 160, 404, 413, 289, 288 | Refer to the UP5 Pin Definition Table for the corresponding signal assignments. |

For the EDP_TX_AUX differential pair, provision must also be made for a pull-down resistor on the P line and a pull-up resistor on the N line.

**12. Ethernet Interface Design Requirements (RGMII/RMII)**

**1. PHY Reset Signals (Pins 55 and 74: RGMII_A_RST and RGMII_B_RST)**

Series resistors must be added between these signals and the corresponding PHY reset pins.

An RC reset circuit must also be reserved to ensure that the PHY can be properly reset when the corresponding reset signal is unavailable from the SoM.

**2. MDIO and MDC Signals (Pins 53, 52, 72, and 71)**

The corresponding signals are:

- RGMII_A_MDIO
- RGMII_A_MDC
- RGMII_B_MDIO
- RGMII_B_MDC

Series resistors and pull-up resistors must be added to these signals.

The pull-up resistor on each MDC clock line may be left unpopulated.

**3. Other PHY Interface Signals**

Series resistors must be added to all signal lines connected to the PHY to provide flexibility for subsequent debugging and troubleshooting.

**13. SD Card Interface Design Requirements**

Series resistors must be added to all signal lines connected to the SD card or TF card connector. These resistors should be placed close to the SoM castellated pads to facilitate debugging.

The SD card power supply must be provided by the SoM through Pin 91 (SD_A_PWR).

Filtering capacitors must be added near the card connector.

The SD card must not be powered by the carrier board power supply.

**14. SDIO Interface Design Requirements**

Series resistors must be added to all signal lines connected to the Wi-Fi module to provide flexibility for subsequent debugging and troubleshooting.

The BT_HOST_WAKE_B and WIFI_HOST_WAKE_B signals must be connected to dedicated SoM pins to ensure proper sleep and wake-up functionality.

Other control signals may be connected to general-purpose GPIOs.

**15. PCIe Interface Design Requirements**

All TX signal lines must be connected to the PCIe connector through AC-coupling capacitors on the carrier board.

All RX signal lines must be connected to the PCIe connector through series resistors on the carrier board.

For Group A, the clock signals may be provided by either the carrier board or the SoM to support both Root Complex (RC) and Endpoint (EP) modes.

For Group B, series resistors must be added to the clock signal lines on the carrier board before connecting them to the PCIe connector.

**16. USB Interface Design Requirements**

**USB VBUS Signals (Pins 204 and 210: USB2_A_VBUS and USB2_C_VBUS)**

During carrier board design, the 5 V power supply must be connected to these pins.

- In Host mode, the 5 V supply must be provided by the carrier board.
- In Device mode, the 5 V supply must be provided by the USB connector.

A power source switching circuit must be implemented to support both modes.

**USB ID Signals (Pins 205 and 211: USB2_A_ID and USB2_C_ID)**

Only pull-down functionality should be implemented on the carrier board.

Pull-up resistors must not be added, as the high-level signal is provided by the SoM.

**USB Signal Routing**

For USB 2.0 signals, provision must be made for series resistors between the signal lines and the USB connector.

For USB 3.0 signals:

- TX signal lines must be connected to the USB connector through AC-coupling capacitors.
- RX signal lines must have provisions for series resistors before connecting to the USB connector.

**17. JTAG Interface Design Requirements**

Pull-up resistors must be reserved for all JTAG data signals.

The pull-up voltage must be consistent with the JTAG interface VREF voltage.

### 1.2 UP5 Platform-Compatible Carrier Board Schematic Design Guidelines

The UP5 platform currently supports two processor platforms: RK3588 and RK3576.

The interface configurations differ between the two platforms. Therefore, additional design provisions must be incorporated into the carrier board schematic to ensure compatibility and allow switching between the two platforms.

**1. Display Interface Design Provisions**

The UP5 platform supports five display interfaces:

- LVDS
- LCD
- MIPI DSI
- HDMI
- eDP

For display interface enable signals, RC circuits or series resistors must be reserved to ensure proper display enablement, particularly on platforms with limited available GPIO resources.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823287_3dd1b6d2_ef69_44b4_96ba_e0cfab1f7f65.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823355_e6a10b7a_bbad_435f_bf06_ba6a251616c6.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823426_ca64732b_83a3_4e8c_9e28_568c9f3b8060.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823521_2b1994b9_1261_41f0_9edf_e5797771ff11.png)

For the HDMI I2C and CEC signals, provision must be made for 3.3 V or 5 V logic-level compatibility to support different platform requirements.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823588_ef006310_6c6e_4101_847b_8c7f5d016a8b.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823662_ba6fa549_6b3c_4bb5_b97c_5e1ae3fbf925.png)

**2. Camera Interface Design**

If the MCLK signal is provided by the SoM, series resistors and voltage-divider resistors must be reserved in the design to ensure that the clock signal voltage level meets the camera module's requirements.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864823958_79c1e72e_e635_4ee8_b315_cf79580a4c48.png)

For four-channel analog camera modules, a 27 MHz active clock source must be reserved to provide the required clock signal when the SoM does not provide an available MCLK output.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864824228_b360f708_3af7_4c2b_8c84_a4e838940eff.png)

**3. Wi-Fi Module Design**

The design must accommodate different I/O voltage levels. Therefore, provisions must be made for both 3.3 V and 1.8 V I/O power supplies for the module.

The crystal oscillator circuit must also support both 3.3 V and 1.8 V power supplies.

The active crystal oscillator must be selected according to the required voltage level. In addition, voltage-divider resistors must be reserved for the control signals to ensure proper logic-level compatibility.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864824380_5ca77991_1f94_4de5_9437_273906591686.png)

**4. Gigabit Ethernet Interface Design**

The design must accommodate both 3.3 V and 1.8 V I/O voltage levels.

Provisions must be made for:

- Selectable I/O voltage levels.
- Selectable pull-up voltage levels.
- Selectable Ethernet port status LED configurations.

If RMII interface compatibility is required, an RMII-compatible Ethernet PHY must be incorporated into the design.

The signal connections must support resistor-based configuration to select the appropriate interface.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864824465_7abcb971_4b01_4538_a07c_ff1734fe8cc4.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864824567_cb035005_2838_4a49_8101_572b843e35e0.png)

**5. Audio Codec Design**

The design must support both 1.8 V and 3.3 V I/O voltage levels.

Provisions must be made for both 1.8 V and 3.3 V I/O power supplies.

The signal pins must also support both voltage-level configurations, with series resistors reserved to enable selection between the two configurations.

A 24 MHz active clock source must be reserved for the codec's MCLK input to ensure compatibility with platforms that do not provide an available MCLK output.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864824642_e7c807e0_ff92_4c76_a567_4e889494150b.png)

**6. USB Interface Design**

The USB connector configuration must support both dual-port and single-port USB connectors through PCB footprint compatibility.

The appropriate connector type can be selected during BOM configuration by populating the corresponding connector.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864824724_2c21c5b5_fef2_4148_a4d3_94590d03d809.png)

---

## 2. PCB Design

### 2.1 UP5 Carrier Board PCB Layout Design Guidelines

These guidelines apply to carrier board designs intended to support multiple processor platforms. For carrier boards designed for a single platform, the PCB layout may be further optimized based on these guidelines.

**1. PCB Stack-Up Configuration**

The following stack-up configurations are recommended:

**4-Layer PCB**

Recommended stack-up: S1 – POWER – GND – S2

The corresponding impedance requirements are shown in the following figure.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826419_77069ea3_6799_44e7_8174_ec89e2f5e89b.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826548_aa0a2bc3_49f3_4db7_aa7a_a8fcc69bcb70.png)

**6-Layer PCB**

**6-Layer PCB**

Recommended stack-up: S1 – GND – S2 – S3 – POWER – S4

The corresponding impedance requirements are shown in the following figure.

The actual stack-up configuration may be adjusted according to the specific design requirements.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826617_4d9b162d_edbd_4a40_ba86_a4b66c850b62.png)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826678_eb22adb8_d2e7_4192_be0b_27f24bd38b05.png)

The actual stack-up can be adjusted according to real conditions.

**2. Via configuration**

The preferred via dimensions are as follows:

| **Via drill**    | 24 mil | 20 mil | 16 mil | 12 mil | 8 mil  |
| ---------------- | :----: | :----: | :----: | :----: | :----: |
| **Pad diameter** | 40 mil | 35 mil | 28 mil | 25 mil | 20 mil |

For the LGA fanout area, a 12/20 mil via configuration is recommended.

**3. Signal Routing Guidelines**

The SoM features a high-density LGA interface, through which all differential signals and most high-speed signals are routed.

To maintain signal integrity, all LGA signals should be fanned out first, with subsequent routing performed on the bottom layer.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826768_76b78f0c_7912_4835_a307_68b7ad47661e.png)

The recommended LGA breakout routing method is shown in the following figure.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826842_c76ee1ac_3588_4cd6_af20_548e753559ae.png)

**LGA Differential Pair Routing**

The recommended breakout routing method for LGA differential pairs is shown in the following figure.

A minimum spacing of 3W must be maintained between adjacent differential pairs to minimize crosstalk. Ground shielding may also be implemented between differential pairs where space permits.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826924_792f5bd6_fc5c_4ef0_98e0_bd9be42e4ac7.png)

**Reference Plane Clearance for LGA Differential Pairs**

At the LGA differential pair breakout area on the carrier board, copper must be removed from the corresponding reference plane areas on the first two PCB layers to maintain impedance continuity.

The recommended copper clearance areas are shown in the following figure.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864826985_a39d9169_00c6_4831_8d85_9900afae04af.jpg)

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/ok3576-up5-hardware-design-guide-en/1798185458992_72310f48_a704_4612_94e5_1cf3f33fa787.png)

**Single-Ended Signal Routing**

A minimum spacing of 2.5W must be maintained between adjacent 50 Ω single-ended signal traces to minimize crosstalk.

The overall signal breakout and routing layout is shown in the following figure.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864827065_3836f33d_437f_49f2_85cb_91e3af190468.png)

**4. Stencil and Component Placement Requirements**

Unfilled through-holes are not allowed within the LGA pad area on the carrier board.

If through-holes are required within this area, via filling and copper capping (VIPPO) must be implemented.

The solder paste stencil for the carrier board LGA footprint has been specially designed.

The stencil layer design must not be modified.

The recommended stencil design is shown in the following figure.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864827127_818fb1ed_b2a8_4cfb_86c9_3a81bfa834fe.png)

No components may be placed within a 5 mm perimeter extending outward from the carrier board boundary.

As shown in the following figure, component placement is prohibited within the outer yellow boundary. This area must be reserved for the dedicated solder paste stencil used during SoM assembly.

The keep-out area may be adjusted according to the actual design requirements.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-design-guide-en/1796864827249_b41a6029_018c_4417_a6b7_4eec8920c5a4.png)
