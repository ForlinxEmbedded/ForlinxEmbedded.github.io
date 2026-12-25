# FET3576-C & FET3576-C2 Hardware Design Guide_V1.3

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2026.05.08 | V1.3 | 1. Added description of the FET3576-C2 SoM. |
| 2025.05.08 | V1.2 | 1. Updated PCIe 2.1 PCB trace impedance control requirements. |
| 2024.07.24 | V1.1 | 1. Updated the Boot startup sequence configuration table. |
| 2024.05.07 | V1.0 | Initial release. |

## Overview

This document applies to the FET3576-C/FET3576-C2 SoM. It describes the schematic design of the FET3576-C/FET3576-C2 peripheral circuits, PCB design, troubleshooting ideas for common interfaces, and functional interface design characteristics. It helps engineers quickly become familiar with the product for maintenance and development work.
The reference designs in this document are for reference only. Customers should design according to their actual scenarios and conditions. If you have any questions, please contact Forlinx technical support.
This hardware guide applies to Forlinx OK3576-C/OK3576-C21 development boards.
| **Date** | **Manual Version** | **Revision History** |
| 20260508 | V1.3 | 1. Added description of the FET3576-C2 SoM. |
| 20250508 | V1.2 | 1. Updated PCIe 2.1 PCB trace impedance control requirements. |
| 20240724 | V1.1 | 1. Updated the Boot startup sequence configuration table. |
| 20240507 | V1.0 | Initial release. |

## Application Scope

This hardware guide applies to Forlinx OK3576-C/OK3576-C21 development boards.

## 1. Schematic Design

### 1.1 Minimum System Design
The FET3576-C SoM integrates power and storage circuits on a compact module, requiring minimal external circuitry. To form a minimum system, only a 5–13 V power supply, a reset button, a flashing SD card, and boot configuration are needed to run, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1766456414580_650edf86_ec9b_4fc5_933d_f570fe09ee14.png)

In general, besides the minimum system, it is recommended to connect some external devices, such as a debug serial port for viewing print messages and a reserved OTG interface for outputting debug information. After that, add the functions required by the user based on the default interface definitions of the Forlinx SoM.

#### 1.1.1 SoM Power Supply
The power supply pins are listed in the table below:

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| :---: | :---: | :---: | :---: | :---: |
| Power | `VCC12V_DCIN` | Power Input | SoM power supply pin, 5–13 V | P3_91 |
|  |  |  |  | P3_93 |
|  |  |  |  | P3_95 |
|  |  |  |  | P3_97 |
|  |  |  |  | P3_99 |
|  |  |  |  | P3_98 |
|  |  |  |  | P3_100 |
| | `Carry_Board_PEN` | Power Enable | Used to enable power to carrier board peripherals | P3_87 |
| | `GND` | Ground | SoM power ground; all GND pins must be connected | — |


#### 1.1.2 Power-On Sequence
The main supply range of the FET3576-C/FET3576-C2 SoM is 5–13 V DC; a stable 5–13 V power supply is recommended. After power-on, the SoM outputs `CARRIER_BOARD_EN` at a high level (3.3 V). Use this signal as the enable for powering on the carrier board, and strictly control the sequence so that the SoM powers on before the carrier board. It is strongly recommended to refer to the development board design when designing a carrier board; otherwise, excessive inrush current at power-on, failure to boot, or even irreversible damage to the processor may occur.

#### 1.1.3 System Boot and Reset Design
**Reset Circuit Design**

The `RESET_L` pin of the SoM is the reset input, active low, with a reset pulse width ≥ 10 ms.

The `PWRON_L` pin of the SoM is the power-on/off signal input. For ease of debugging, it is recommended to connect both pins to buttons on the carrier board, with a 0.1 uF capacitor and a TVS diode in parallel with each button. Place the TVS close to the button and in series on the signal trace for proper debouncing and protection.
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1721197042186_16aed0ba_2c53_4cc5_9340_c0b235ac22d4.png)
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1721197048725_a650d794_ca7b_40dd_b13f_4dec4ad9907b.png)

**Note: The SoM powers on and boots by default. Contact Forlinx if button-based power on/off is required.**

**Boot Configuration**

The RK3576 supports multiple boot modes. After reset is released, the on-chip boot code can boot from the following interface devices. The specific boot sequence can be selected according to actual application requirements:

- Serial Flash (FSPI0, FSPI1_M0, FSPI1_M1)

·eMMC

·UFS

·SDMMC0 Card

If no boot code is found on the above devices, the system code can be downloaded to those devices through the USB 2.0 OTG0 interface (`USB2_OTG0_DP/DM`); firmware flashing is also supported through the USB 3.2 Gen1x1 OTG0 interface (`USB3_OTG0_SSRX1P/N` and `USB3_OTG0_SSTX1P/N`). Note that to support USB 3.0 firmware upgrade together with 2-Lane DP, the USB 3.2 Gen1x1 OTG0 + DP 2Lane (Swap ON) solution must be used.

Boot sequence selection:

The RK3576 boot sequence is configured through the `SARADC_VIN0_BOOT` pin (P1_28). Different pull-up/pull-down resistor values select the peripheral boot order from different interfaces, providing 11 modes (Config1–Config11) as listed in the hardware table below. Configure according to your actual application requirements.

Table 1.1.3.1 Boot Sequence Configuration

| **Item** | **Rup** | **Rdown** | **ADC** | **BOOT MODE** |
| :---: | :---: | :---: | :---: | --- |
| Config1 | DNP | 10K | 0 | USB (Maskrom mode) |
| Config2 | 10K | 1.13K | 416 | FSPI0→USB |
| Confi 3 | 10K | 2.49K | 816 | FSPI1_M0→EMMC→USB |
| Config4 | 10K | 4.3K | 1231 | FSPI1_M1→EMMC→USB |
| Config5 | 10K | 6.8K | 1658 | FSPI0→UFS→USB |
| Config6 | 10K | 10K | 2048 | FSPI1_M0→UFS→USB |
| Config7 | 10K | 14.7K | 2437 | UFS→USB |
| Config8 | 10K | 23.2K | 2862 | UFS→SDMMC0→USB |
| Config9 | 10K | 40.2K | 3279 | RFU |
| Config10 | 10K | 88.7K | 3680 | EMMC→SDMMC0→USB |
| Config11 | 10K | DNP | 4095 | EMMC→USB |


`SARADC_VIN0_BOOT` on the SoM is configured with a 10 kΩ pull-up, so the SoM boots from eMMC by default. A pull-down resistor can be added on the carrier board to implement other boot sequences. Following Config1 above, OK3576-C connects `SARADC_VIN0_BOOT` to GND through a tactile button to enter Maskrom mode.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1721197065152_85e66a37_5b02_4f0c_b8b6_110c4b9ab9a0.png)

`SARADC_VIN1` is shorted to ground to enter Recovery mode; the SoM pulls it up to 1.8 V through a 10 kΩ resistor. On OK3576-C, the key array uses a parallel configuration; key values can be adjusted by adding/removing keys and changing the divider resistor ratio to support multiple keys. In the design, it is recommended that the key value difference between any two keys be greater than ±35, i.e., the center voltage difference must be greater than 123 mV, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1751880024639_ef44c1ca_aaca_4233_ad95_019afca3faed.png)

**Note:**

**1. For key acquisition, ESD protection must be placed close to the keys, and the 0-key path must include a 100 Ω resistor in series to improve resistance to electrostatic surges (if there is only one key, the order must be ESD → 100 Ω resistor → 1 nF → chip pin).**

#### 1.1.4 Debug Serial Port
The UART Debug of FET3576 defaults to `UART0_TX_M0_DEBUG` (P2_7) / `UART0_RX_M0_DEBUG` (P2_9). If the UART Debug signals are routed out through a connector, a 100 Ω series resistor is required, and a TVS diode should be added close to the connector.

For convenient debugging, the OK3576-C/OK3576-C21 development board uses a USB-to-UART chip to convert the UART Debug signal to USB and brings it out through a Type-C receptacle. Users connect P16 of OK3576-C/OK3576-C21 to a PC with a USB Type-A to USB Type-C cable and install the CP2102 driver. The schematic is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1721197101825_3e261dc0_996b_490c_bcd6_1a313cade809.png)![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1721197105717_c8585744_69f0_4528_b69c_7a7f01cc504a.png)![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1721197110589_ddaada5a_31dd_4acb_b3d7_bb316a3f81bd.png)

**Note:**

**1. To facilitate later debugging, please bring out this debug serial port when designing your own carrier board.**

**2. It is recommended to keep Q1 and Q2, which effectively prevent current from U6 flowing back into the CPU through UART0_TX/RX when the SoM is not powered, affecting boot or even causing damage.**

**3. Note that the USB interface of the debug serial port uses an independent external 5 V power supply.**

#### 1.1.5 Flashing
The FET3576-C/FET3576-C2 SoM supports external flashing via USB or TF card.

**USB Flashing:**

System code can be downloaded through the USB 2.0 OTG0 interface (`TYPEC0_OTG_DM` / `TYPEC0_OTG_DP`). Therefore, the USB 2.0 OTG0 interface must be brought out on the carrier board for flashing; refer to the OK3576-C circuit design for details.

**TF Card Flashing:**

The TF card interface supports system boot and flashing; refer to the OK3576-C development board circuit design for details.

#### 1.1.6 TF Card
The RK3576 supports two SDIO interfaces.

SDIO v3.0, 4-bit data bus width.

On the OK3576-C/OK3576-C21 carrier board, SDMMC0 is connected to the TF card and SDMMC1 to the Wi-Fi module.

The development board is designed with a TF Card interface supporting SD 3.0 mode. In SDR104 mode, the signal level changes to 1.8 V with a maximum frequency of 208 MHz and a maximum transfer speed of 104 MB/s.
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1721197122408_179f5ef5_61c2_40f3_bffc_8297426d87ff.png)
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1721197130235_fe9ba271_59c5_477b_88bc_c2d26a22846f.png)

**Note:**

**1. The TF card supply voltage is 3.3 V; the signal level changes from 3.3 V to 1.8 V depending on the TF card speed. Refer to the development board circuit.**

**2. The TF card power supply must be controlled; refer to the development board circuit.**

**2. The TF card is a hot-pluggable device; provide ESD protection.**

**3. The CD pin is the card detection pin; a 100 nF capacitor in parallel is recommended to eliminate waveform glitches.**

**4. SD signals must be length-matched; impedance requirement: single-ended 50 Ω.**

### 1.2 Interface Design
**The interface counts stated below are maximum values; interfaces are multiplexed. For specific designs, refer to the provided *Pin Multiplexing Reference Table*.**

#### 1.2.1 I2C
The FET3576-C/FET3576-C2 SoM supports up to 9 I2C interfaces:

1. Supports 7-bit and 10-bit address modes;
2. Standard mode data rate 100 kbit/s, Fast mode 400 kbit/s;
3. I2C is an open-drain (OD) interface and requires pull-up resistors;
4. Ensure no I2C address conflicts among devices on the same bus.

#### 1.2.2 SPI
1. The FET3576-C/FET3576-C2 SoM supports up to 5 SPI interfaces;
2. Supports two chip-selects in each interface;
3. Supports serial-master and serial-slave modes.

#### 1.2.3 USB (2.0/3.0/4G/5G)
1. The FET3576-C/FET3576-C2 SoM supports up to 1 USB 3.0 Host and 1 USB 3.0 OTG interface (multiplexable with DP display);
2. Supports SS (5 Gbit/s), HS (480 Mbit/s), FS (12 Mbit/s), and LS (1.5 Mbit/s);
3. The OK3576-C/OK3576-C21 development board uses a USB hub chip to convert one USB 3.0 HSOT pair into 4 USB 3.0 Host ports, three of which connect to TYPE-A receptacles (each providing up to 1 A with current-limit switch protection), while the remaining port is provided for the 4G/5G module;
4. The other USB 3.0 OTG interface on OK3576-C/OK3576-C21 is designed as a full-featured Type-C OTG USB 3.0 interface supporting DP display.

#### 1.2.4 SD (SDIO)
1. The FET3576-C/FET3576-C2 SoM supports two SDIO interfaces (SDIO0 and SDIO1). SDIO0 is designed as the SD (TF) card interface by default, 4-bit, with a 3.3 V TF card supply; the signal level changes from 3.3 V to 1.8 V depending on TF card speed. Refer to the development board circuit;
2. SDIO1 is connected to the Wi-Fi module on the OK3576-C development board and can be adjusted by users as needed;
3. SDIO signal levels cannot be changed using a level-shifter chip.

#### 1.2.5 DSI, CSI, HDMI/eDP, DP
1. The DSI of the FET3576-C/FET3576-C2 SoM supports 1 clock lane plus up to 4 data lanes (1 CLK + 2 Data or 1 CLK + 4 Data), up to 2560 x 1600@60Hz;
2. The CSI interface of the FET3576-C/FET3576-C2 SoM is configured by default on the OK3576-C development board as 5 camera interfaces: `MIPI_DPHY_CSI0_RX` 4-Lane, `MIPI_DPHY_CSI1_RX` 2-Lane, `MIPI_DPHY_CSI2_RX` 2-Lane, `MIPI_DPHY_CSI3_RX` 2-Lane, and `MIPI_DPHY_CSI4_RX` 2-Lane;
3. The FET3576-C/FET3576-C2 SoM supports up to 1 HDMI/eDP TX interface.

HDMI interface: HDMI v2.1, up to 4K@120Hz; supports RGB/YUV444/YUV422/YUV420 8/10-bit, CEC and ARC, HDCP v2.3 and HDCP v1.4.

eDP interface: eDP v1.3, main link with 4 physical lanes, up to 4K@60Hz, HDCP v1.3.

4. The FET3576-C/FET3576-C2 SoM supports one 4-Lane DP interface, multiplexed on pins with USB 3.0 OTG. On the OK3576-C development board it is designed as a full-featured Type-C OTG USB 3.0 interface supporting DP display.

DisplayPort TX interface: DisplayPort v1.4, supports 1/2/4 lanes with lane speeds of 1.62, 2.7, 5.4, and 8.1 Gbps, up to 4K@120Hz.

#### 1.2.6 Ethernet
1. The FET3576-C/FET3576-C2 SoM supports up to 2 RGMII 1000/100/10M GMAC interfaces;
2. The OK3576-C/OK3576-C21 development board supports dual 1000/100/10M Ethernet ports through RJ45; referring to this design is recommended;
3. Check that the PHY chip RGMII signal power domain voltage matches the GMACx interface level;
4. Add pull-up resistors on the MDC and MDIO signals.

#### 1.2.7 CAN
1. The FET3576-C/FET3576-C2 SoM supports up to 2 CAN interfaces;
2. Complies with CAN and CAN FD specifications, supports standard and extended CAN frames, and an 8192-bit receive FIFO;
3. The OK3576-C development board supports two CAN interfaces using isolated CAN transceivers.

#### 1.2.8 UART, 485
1. The FET3576-C/FET3576-C2 SoM supports up to 12 UARTs with a maximum baud rate of 4 Mbps;
2. On the OK3576-C/OK3576-C21 development board, 5 serial ports are assigned by default: UART0 as the SoM debug serial port, UART4 connected to the Wi-Fi/BT module, UART5 and UART6 as RS485 interfaces, and UART8 as a reserved external interface;
3. To reduce common-mode interference, the ground signals of different 485 devices may be connected together.

#### 1.2.9 AUDIO
1. The FET3576-C/FET3576-C2 SoM uses the I2S interface to connect to the codec chip by default.

#### 1.2.10 PCIe
1. The FET3576-C/FET3576-C2 SoM supports up to 2 PCIe 2.0 x1 interfaces and 2 PCIe 2.0 controllers;
2. On the OK3576-C/OK3576-C21 development board, PCIe0 is connected to a PCIe x1 slot supporting PCIe 2.0 x1 Lane mode, while PCIe1 is multiplexed to a USB 3.0 function through the combo interface;
3. Refer to the OK3576-C/OK3576-C21 development board for PCIe circuit design.

#### 1.2.11 GPIO
1. Note the GPIO pin voltage level when in use; refer to the Hardware Manual.

#### 1.2.12 Other Functions
1. The FET3576-C/FET3576-C2 SoM supports up to 16 on-chip PWM channels with interrupt-based operation and capture mode.


## 2. PCB Design

### 2.1 General Design Rules
1. Route single-ended signal lines without special requirements at 50 Ω ± 10%.
2. Route clock and high-speed signals at least 250 mil from the board edge and at least 500 mil from switching power inductors and MOSFETs.
3. Route clocks adjacent to a solid ground plane and guard them with ground traces when necessary.
4. Do not route other signal lines near or underneath crystals.
5. Keep reset signals away from clock lines and switching power circuits.
6. Follow the 3W rule between different buses and between interfering and sensitive signals wherever possible.
7. Keep differential signal bends symmetrical (left and right turns consistent) and make entries/exits to pads and vias symmetrical, as shown below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597532989_52bef7d2_710e_4911_ab19_c0c9a4a1c987.png)

8. When adding serpentine tuning, keep the corner segment width at least equal to the trace width; if unavoidable, ensure the trace width and spacing at corners still meet design rules, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597533359_fe0b0a94_4b7d_4140_ab0d_03d2c72ff9e1.png)

9. Place decoupling/filter capacitors close to IC power input pins.
10. Trace length includes vias and package lengths.
11. Intra-pair skew is the delay difference between the two traces of a differential pair; inter-pair skew is the delay difference between different differential pairs. Signal spacing refers to physical clearance.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597533647_57dac78b_12d0_4e8a_87cb_d830715c9188.png)![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597533842_196c454f_7f4d_4083_a386_d49b347d0e9f.png)

12. Traces should have a complete, continuous reference plane; avoid splitting the reference plane.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597534053_d19bca47_6e0d_4683_89cd_f5dae9db38ae.png)![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597534402_d8f78591_de96_4538_8783_bceffdd2fde0.png)

13. SMD pads cause impedance reduction. To minimize impedance discontinuities, it is recommended to remove a layer of the reference plane directly underneath SMD pads matching the pad size. Common SMD components include capacitors, ESD devices, common-mode chokes, and connectors.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597534657_f5c11339_ffa8_4117_b28a_c2d6e160488c.png)

14. Keep traces at least 4 times the trace width away from ground copper of the same layer.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597535054_9a5a5485_c9ce_45a1_95b3_5571b29e7801.png)

15. Avoid routing high-speed signals across plane splits; keep high-speed traces at least 40 mil from the edge of the reference plane.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597535312_fa340f73_a664_479f_971d_2b612ec8d635.png)

16. Avoid placing test points on high-speed signals.
17. Minimize corners in routing; use 135° bends instead of 90°; avoid 90° and acute-angle traces.
18. Place AC-coupling capacitors as close as possible to connectors and devices.
19. Add stitching vias around high-speed IC signals to shorten the return current path.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597535556_c24a84cc_52c5_406f_813c_93b6389909ab.png)

20. Avoid routing near clock devices (crystals, oscillators, clock generators, clock buffers), switching power supplies, magnetic components, and through-hole via arrays.
21. Remove all non-functional pads.
22. Add one ground via for each ground pin of every ESD device, placed as close to the pad as possible.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597535802_57a8bfd4_6140_49b1_bb2d_369a61234875.jpeg)

23. Differential pairs must be length-matched within the pair (P/N skew as small as possible). When P/N skew occurs, compensate locally with serpentine tuning. Pay attention to the tuning geometry shown below to reduce impedance discontinuities.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597536126_1b0351c2_d792_4559_b478_ffec5ff0b6de.png)

24. Compensate intra-pair length mismatch (within 300 mil) as early as possible.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597536493_156f6742_42ba_464d_ad6f_99fd45cc3a89.png)

25. When a trace changes layer and the reference planes before and after the change are ground planes, place a return via next to the signal via to maintain return path continuity.

For differential signals, place signal vias and return vias symmetrically; for single-ended signals, place a return via next to the signal via to reduce crosstalk between vias.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597536800_4093eabc_24b6_4bf5_9691_220d9cb5f627.png)![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597537038_2c3da14c_974e_44e4_87cb_3ab001c695ba.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597537260_8509f585_6b50_4a89_aa33_ad629b5e7826.png)

26. Route differential traces symmetrically.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597537565_b4b382f6_fea9_4743_b69f_d57ccb38836a.png)

27. Add at least one ground via at each ground pad of high-speed connectors, as close to the pad as possible.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597537773_9393ac43_2e55_41f0_8f27_83acb7265a16.jpeg)

28. When pouring copper around connectors, ensure the ground copper does not extend beyond the ground pads.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597538023_f25335b3_e715_4040_84b1_a96665e5a956.png)

29. Keep the ground copper of connectors at least 3 times the trace width away from signal pads.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597538812_c6d44a1e_c052_4add_ae44_6cd919eae774.png)

30. Recommended ground-guarding method:

`L` is the spacing between ground vias on the guard trace;

`D` is the spacing between the guard trace and the signal trace, recommended ≥ 4*W.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597539242_d60cf7de_d2d7_4e43_a927_a80897f5c907.png)

31. Ground-guard important high-speed single-ended signals such as clocks and resets (for example `emmc_clk`, `emmc_datastrobe`, `RGMII_CLK`, etc.). Place at least one ground via every 500 mil on the guard trace.


![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597539696_ff8d3de3_40c2_43a4_af3b_c77e586acbf8.png)

32. Use serpentine routing as shown below to reduce crosstalk caused by tuning.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597540051_5c94fb23_6527_429c_a3ba_0020230e3dae.png)

33. Minimize stub length; ideally the stub length should be zero.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597540251_db342d00_9fd4_4e69_900b_8ae9968f7a31.png)

34. When traces cross regions, add a stitching capacitor between the two reference planes nearby; when a reference plane is split, add a stitching capacitor near the split to provide a complete return path.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597540470_fb02fc44_26e8_44d9_a567_fd48f298b891.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597540673_0367a4f0_f5a4_4382_9ddc_61961e4504f1.png)

**Avoid Fiberglass Weave Effect**

The fiberglass weave effect refers to the dielectric constant difference between the glass fiber and epoxy resin that make up the PCB substrate.

When the D+ trace of a differential pair runs over resin-filled area while D- runs over glass fiber, the characteristic impedances of the two traces differ, resulting in different propagation delays and intra-pair skew, which degrades eye diagram quality.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597540947_ec990dee_9348_4987_954c_a35a96b54477.png)

When an interface signal rate reaches Gbps and the trace length exceeds 1.5 inch, the fiberglass weave effect must be handled carefully. Use one of the following

methods to avoid the impact of the fiberglass weave effect:

Method 1: Change the routing angle (for example 10°–35°), or rotate the PCB panel material by 10° during fabrication so that no trace runs parallel to the glass fibers.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597541267_4086f076_8676_4c5e_91fd_3783d092b452.png)

Method 2: Use zigzag routing as shown below. `W` must be at least 3 times the fiberglass weave pitch. Recommended values: W = 60 mil, θ = 10°, L = 340 mil:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597541491_93ad7851_8413_428a_b69f_299629929c52.png)

### 2.2 Crystal / Clock / Reset Circuits
In the PCB design of clock circuits, note the following:

1. Prioritize crystal circuit placement. Place crystals on the same layer as the IC and as close as possible to avoid vias. Keep crystal traces as short as possible, away from interference sources and board edges.
2. Ground-guard the crystal and clock signals along the entire route, adding a GND via every 200–300 mil, and ensure the adjacent ground reference plane is continuous.
3. If the crystal circuit must be placed on a different layer from the IC, ground-guard the entire crystal trace to avoid interference.
4. No routing is allowed on `Xin` and `Xout` clock traces or in the projection area beneath the crystal, to avoid noise coupling into the clock circuit.
5. A ground ring may be placed around the top layer beneath the crystal and connected to the adjacent ground plane through vias to isolate noise.
6. Keep the second layer beneath the crystal as a complete ground reference plane without any splitting traces, to isolate noise and maintain stable crystal output.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597541692_a372a0aa_90f3_4b3e_b30a_05a6ce3063a3.png)

7. In the PCB design of the Reset circuit, note the following:
8. During placement, keep the `RESETn` reset signal away from board edges and metal connectors to prevent ESD-induced abnormalities that could hang the reset module.
9. Place the `RESETn` filter capacitor as close as possible to the IC pin; the signal must pass through the capacitor before entering the IC. Place at least one ground via (preferably two or more if space permits) near the capacitor's ground pad for a better ground connection.
10. Keep `RESETn` away from strong interference signals such as DC-DC converters and RF. If the trace is long, ground-guard it and add a GND via every 400 mil.
11. Place the TVS protection diode for the `RESETn` button as close as possible to the button. Signal topology: Button ---> TVS ---> 100 Ω --->
Capacitor (close to CPU & PMIC) ---> CPU & PMIC. Under ESD events, the ESD current must be attenuated by the TVS device first.

### 2.3 I2C
1. Bus topology is shown below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597541896_03d18dac_9006_486a_adf6_dd010f1bd3a0.png)

2. Place I2C pull-up resistors as close as possible to the source end.
3. If an I2C device is sensitive to I2C edges and can be falsely triggered by small glitches, or if plugging in another device on the same bus causes a sensitive device to fail, add an RC filter at the I2C device end with a pF-level capacitor. Avoid long routing on the bus to that device, and ground-guard the clock line where possible.

### 2.4 SDIO/TF Card
TF Card Routing Rules Reference

1. The power trace width of the TF card slot must be at least 20 mil (0.5 oz copper thickness).
2. Ground-guard both sides of the CLK signal trace, with guard-to-CLK spacing of at least 3 times the trace width. Add vias on the guard traces to connect them to the ground reference plane, with adjacent via spacing ≤ 20 mil.
3. Place series resistors reserved for impedance matching close to the SoM, at a distance ≤ 400 mil.
4. To ensure signal quality, a series resistor may be added on the CLK signal, placed close to the SoM.
5. Control SDIO single-ended signal impedance to 50 Ω ± 10%.
6. Control SDIO signal length matching within 50 mil.

### 2.5 GMAC/Ethernet
GMAC Routing Rules Reference

1. PCB layout must ensure a complete reference plane for RGMII signals and a complete power reference plane around the PHY chip.
2. Keep total trace length as short as possible, preferably within 3000 mil.
3. Ground-guard `GMAC_TXDC` and `GMAC_RXC` traces and add ground vias evenly to the ground reference plane. If this is not possible, maintain "5W" spacing to adjacent signal traces.
4. Length matching: RGMII receive and transmit signals can be grouped and length-matched to ≤ 12.5 mil; impedance requirement: single-ended 50 Ω ± 10%.
5. Control the 4 differential pairs routed between the PHY and RJ45 to 100 Ω ± 10% impedance, with intra-pair length matching ≤ 10 mil.
6. Keep the parallel run of differential pair P/N within < 400 mil and total trace length < 4 inches.
7. Ground-guard differential signals, place as many ground vias as possible, and avoid or minimize layer changes, using the ground plane as reference to keep the reference plane intact.

### 2.6 DVP
DVP Routing Rules Reference

1. Ground-guard the PCLK signal trace with vias; if not possible, keep "5W" spacing to other signal traces.
2. In multilayer board designs, maintain a complete signal reference plane.
3. For length matching, control `DVP_D[0:11]`, HSYNC, and VSYNC relative to PCLK within ±100 mil.
4. For impedance control, control single-ended impedance of `DVP_D[0:11]`, HSYNC, VSYNC, and PCLK to 50 Ω ± 10%.

### 2.7 LCD
LCD Routing Rules Reference

3. For length matching, control `LCD_D[0:23]`, HSYNC, and VSYNC relative to PCLK within ±100 mil.
4. For impedance control, control single-ended impedance of `LCD_D[0:23]`, HSYNC, VSYNC, and PCLK to 50 Ω ± 10%.
MIPI CSI Routing Rules Reference
4. For impedance control, control single-ended impedance of `LCD_D[0:23]`, HSYNC, VSYNC, and PCLK to 50 Ω ± 10%.

### 2.8 MIPI CSI
MIPI CSI Routing Rules Reference

1. Differential trace impedance requirement: 100 Ω ± 10%.
2. Single-ended trace impedance requirement: 50 Ω ± 10%.
3. Maximum intra-pair differential skew < 5 mil.
4. Length matching between clock and data < 10 mil.
5. Trace length less than 5000 mil.
6. Spacing between differential pairs recommended > 4 times the MIPI trace width, at least 3 times the MIPI trace width.
7. Spacing between MIPI and other signals recommended > 4 times the MIPI trace width, at least 3 times the MIPI trace width.
8. Use fewer than two vias for differential P/N traces, minimize the number of corners, and use curved arcs at corners.
9. Differential P/N traces should not cross different power/ground planes and should not run parallel to other signals on the same or adjacent layers, to reduce crosstalk.

### 2.9 MIPI DSI
MIPI DSI Routing Rules Reference

1. Differential trace impedance requirement: 100 Ω ± 10%.
2. Single-ended trace impedance requirement: 50 Ω ± 10%.
3. Intra-pair differential length matching < 5 mil.
4. Length matching between clock and data < 10 mil.
5. Trace length less than 5000 mil.
6. Spacing between differential pairs recommended > 4 times the MIPI trace width, at least 3 times the MIPI trace width.
7. Spacing between MIPI and other signals recommended > 4 times the MIPI trace width, at least 3 times the MIPI trace width.
8. Use fewer than two vias for differential P/N traces, minimize the number of corners, and use curved arcs at corners.
9. Differential P/N traces should not cross different power/ground planes and should not run parallel to other signals on the same or adjacent layers, to reduce crosstalk.

### 2.10 AUDIO
1. The connection between the SoM and codec uses digital signals in single-ended mode.
2. Reserve filter capacitors on the I2S clock signals.
3. Audio signals are analog and must be isolated from digital signals; ground-guard them when necessary to ensure a complete ground reference.

### 2.11 HDMI
HDMI Routing Rules Reference

1. Differential trace impedance requirement: 100 Ω ± 10%.
2. Single-ended trace impedance requirement: 50 Ω ± 10%.
3. Maximum intra-pair differential skew < 5 mil.
4. Inter-pair length matching < 80 mil.
5. Trace length < 2000 mil.
6. Adjacent signal spacing must be at least twice the trace width (differential signals depend on differential impedance requirements).
7. Use fewer than two vias for differential P/N traces, minimize corners, and use curved arcs at corners.
8. Differential P/N traces should not cross different power/ground planes and should not run parallel to other signals on the same or adjacent layers, to reduce crosstalk.
9. Keep clock signals more than 50 mil away from other signals.

### 2.12 USB 2.0 & USB 3.0
USB Routing Rules Reference

1. Recommended trace length < 2000 mil.
2. USB 2.0 intra-pair length matching within 5 mil, USB 3.0 within 3 mil; differential impedance 90 Ω ± 10%.
3. Keep adjacent signals at least twice the trace width away from differential signal traces.
4. Minimize corners on differential traces and use fewer than two vias per trace.
5. Use curved arcs at corners.
6. Differential traces must not cross different power/ground planes.
7. Route coupled differential traces together; do not run parallel to other signals or orthogonal signals on adjacent layers, to reduce crosstalk.
8. Do not route beneath crystals, oscillators, clocks, magnetic devices, or ICs.
9. USB traces should be at least 90 mil from plane edges.

### 2.13 PCIe
PCIe Routing Rules Reference

1. In slot design, peripheral circuits and power must meet the specification; check trace impedance and avoid trace discontinuities and crosstalk.
2. `PCIE1_TX_P/N` uses 100 nF or standard AC-coupling capacitors (0201 package recommended); lower ESR and ESL also reduce impedance variations along the line.
3. Route TXP/TXN and RXP/RXN on different signal layers to avoid near-end crosstalk between TXP/TXN and RXP/RXN channels. If routed on the same layer, provide sufficient spacing between them. Differential pair spacing recommended ≥ 4 times the PCIe trace width.
4. Data trace impedance: differential 85 Ω ± 10%.
5. Clock trace impedance: differential 100 Ω ± 10%.
6. Single-ended signal trace impedance: 50 Ω ± 10%.
7. Intra-pair length matching < 2 mil.

### 2.14 DC-DC Power Device Placement Recommendations
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/FET3576-C_FET3576-C2_Hardware_Design_Guide/1720597542211_72cd6969_4fe1_4727_a5cc_ac9794242450.png)

1. Place input capacitor `Cin` and output capacitor `Cout` close to the Vin and Vout pins.
2. Ensure the shortest, unobstructed return path from the input capacitor ground pad to the IC ground pad and from the output capacitor ground pad to the IC ground pad, so ripple noise returns to ground through a shorter path instead of radiating outward.
3. Keep the ground copper clear in the middle layer beneath the power inductor on the same layer.
4. When the feedback resistor connects to Vout, connect it after the output capacitor filter for a more stable Vout.
5. Keep the reference ground plane below as complete as possible.


## 3. Troubleshooting Common Interface Issues

### 3.1 General Troubleshooting Approach
1. If you follow the Forlinx carrier board design, first ensure the components used are consistent with the schematic. If a functional IC differs, its driver may need to be ported.
2. If the schematic components match but functional verification fails, check the power, reset, and clock of the functional IC in turn.
3. Perform cross-testing to determine whether the issue lies on the SoM or on the carrier board.
4. Check whether pin voltage levels match and whether data signals are output.
5. Check soldering issues, such as cold joints, solder bridges, missing solder, or wrong placement of resistors and capacitors.
6. Measure whether the idle state of signals is normal.
7. Confirm whether pin multiplexing is configured correctly.

### 3.2 Failure to Boot
1. In addition to power and reset, check whether the power-on signal is normal.
2. Confirm whether pull-up/pull-down resistors were applied to boot-related pins in the carrier board design.

### 3.3 I2C
1. I2C is an open-drain output; first confirm whether pull-up resistors are present.
2. Confirm that device addresses on the same I2C bus do not conflict.
3. Measure the signal waveform to check whether the idle state is high and whether the waveform during data transfer is normal.
4. If the rising edge is too slow, decrease the pull-up resistor value; if the low level is too high, increase the pull-up resistor value.
5. Use the `i2cdetect` tool to check which devices are attached to the bus:

       i2cdetect -l   //Check how many I2C buses are available on the system

       i2cdetect -r -y 2   //Check devices attached to I2C bus 2

### 3.4 SPI
1. SPI MISO and MOSI must be connected straight through (MISO to MISO, MOSI to MOSI).
2. Confirm whether the chip-select signal is connected.
3. Confirm that the modes of the two communicating devices match.
4. Measure whether the clock and data outputs are normal.

### 3.5 USB (2.0/3.0/4G/5G)
1. USB D+ and D- signals must not be crossed; confirm the USB signal connection is correct.
2. Confirm whether AC-coupling capacitors are placed in series on the USB 3.0 transmit signals.
3. Generally, USB 3.0 device-side transmit signals already include AC-coupling capacitors, so the receiving end does not need to add them again.

### 3.6 SDIO
1. SDIO pin voltage depends on transfer speed: 3.3 V by default and 1.8 V in high-speed mode.
2. SDIO signal levels cannot be changed with a level-shifter chip.
3. If the speed does not meet requirements, besides pin voltage, also check whether SDIO signals are length-matched.
4. For SDIO buses, first check whether the clock output is normal.

### 3.7 Ethernet
1. Confirm whether the communication interface between the PHY chip and MAC matches and whether length matching is applied.
2. Check whether the MDIO bus is pulled up and whether its waveform is normal; do not branch the MDIO routing.
3. Confirm whether the precision resistors meet the requirements.
4. If the speed does not meet requirements, check each power rail and whether the reference ground is intact.
5. Check whether the center tap of the network transformer is connected correctly.
6. Check whether addresses of different PHY chips on the same bus conflict and match the software configuration.
7. Check whether MDI data lines are length-matched and whether impedance meets requirements.

### 3.8 CAN
1. When multiple devices are on the CAN bus, confirm that both ends have 120 Ω termination resistors.
2. If CAN devices cannot communicate, try connecting the reference ground of the CAN devices to reduce common-mode interference.

### 3.9 UART
1. UART TX and RX signals must be cross-connected.
2. Confirm whether the serial tool configuration (such as baud rate) is correct.
3. Measure whether data output is normal.

### 3.10 485
1. When multiple devices are on the 485 bus, confirm that both ends have 120 Ω termination resistors.
2. If 485 devices cannot communicate, try connecting the reference ground of the devices to reduce common-mode interference.
3. Since 485 is half-duplex, some 485 transceivers require a transmit/receive control signal; confirm that the corresponding driver has been added.

### 3.11 AUDIO
1. If the system does not detect the audio chip, check whether I2C bus communication is normal.
2. If the chip is detected but there is no audio output, first check whether the I2S data waveform is output normally, then check the audio output.

### 3.12 PCIe
1. Confirm whether the PCIe device and the CPU share the same clock source and whether the frequency is correct.
2. Check whether AC-coupling capacitors are present on the PCIe transmit signals.
3. Generally, PCIe device-side transmit signals already include AC-coupling capacitors, so the receiving end does not need to add them again.

### 3.13 GPIO
1. When selecting a GPIO, confirm whether the signal is a boot configuration pin. If so, do not add pull-up/pull-down circuitry at power-on, or add a buffer chip.
