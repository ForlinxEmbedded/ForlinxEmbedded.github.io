# FCU1501 Installation and User Manual_V1.1

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer

All content contained in this manual, including but not limited to text, images, programs, documents, test results, technical solutions, and support recommendations, is provided for customer reference during development only. Customers may choose to use, modify, or ignore the above content according to their own requirements. The company makes no express or implied warranty as to its completeness, accuracy, reliability, or suitability.

The company shall not be liable for any direct, indirect, incidental, or consequential losses arising from the use of this manual or any information contained herein, including but not limited to loss of profit, business interruption, or data loss.

## Application Scope

This manual applies to the Forlinx FCU1501 Embedded Computer (Standard version and Expansion version). It describes installation methods, hardware specifications, interface diagrams, power supply, mechanical dimensions, complete-unit power consumption, precautions, maintenance, and technical support.

## Revision History

| **Date** | **Manual Version** | **User Document Version** | **Revision History** |
| :------: | :----------------: | :-----------------------: | :------------------: |
| 30/09/2026 | V1.0 | - | Initial release of the Installation and User Manual |
| 19/11/2026 | V1.1 | - | Added complete-unit power consumption test data |

## Overview

The FCU1501 is an industrial embedded computer available in Standard and Expansion versions. The two versions share the same top-panel interfaces, while the Expansion version provides additional front-panel DI, DO, CAN, and RS485 interfaces. This manual helps users complete mechanical installation, wiring, and basic hardware verification.

---

## 1. Product Introduction

### 1.1 Installation Methods

**DIN-rail mounting:** Use two M3×6 countersunk screws to secure the DIN-rail bracket.

![](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_installation_and_user_manual-en/1787716438397_bc7dabac_b056_452a_9600_71b3fdfa120f.png)

**Side-ear mounting:** Use four M3×4 countersunk screws to secure the two mounting ears.

![](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_installation_and_user_manual-en/1787716438493_c3db0b5e_5802_4557_bc2f_96ab7edd5726.png)

**Top-ear (upright) mounting:** Use four M3×4 countersunk screws to secure the two mounting ears.

![](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_installation_and_user_manual-en/1787716438573_93315db4_8093_4309_b536_cd73f6401c1f.png)

**Note:** Plugging in the terminal blocks may interfere with securing the mounting ears. Fix the mounting ears before connecting the terminal blocks.

## 2. Hardware Specifications

| Type | Description |
| --- | --- |
| CPU | 3 × Cortex-A7, 1.5 GHz |
| RAM | 512 MB / 256 MB |
| ROM | 8 GB eMMC / 256 MB NAND |
| 4G (optional) | 4G Cat1; optional EC800K Cat1 module or EG800KEU Cat1 module. EC800K: China-wide 4G Cat1; EG800KEU: global 4G Cat1. Uses a Nano SIM card. |
| DO | Standard version: 2 channels, relay isolation. Expansion version: 8 channels, relay isolation. Contact rating: 5 A 30 VDC / 250 VAC. Connector: 3.81 mm pitch green terminal block. |
| DI | Standard version: 2 channels, optocoupler isolation, 3.81 mm pitch green terminal block. Expansion version: 8 channels, optocoupler isolation, 3.81 mm pitch green terminal block. |
| RS232 | 2 channels, multiplexed with 2 RS485 channels, 115200 bps |
| RS485 | Standard version: 4 channels, 2 of which are multiplexed with RS232, 115200 bps. Expansion version: 8 channels, 2 of which are multiplexed with RS232, 115200 bps. |
| USB | 1 standard USB Type-A receptacle for firmware programming |
| CAN-FD | 2 channels: CAN1, CAN-FD, 1 Mbps, 1.5 kV isolation, Level 3 ESD protection; CAN2, CAN-FD, 1 Mbps, 1.5 kV isolation, Level 3 ESD protection |
| DEBUG | Type-C interface for USB-to-serial debugging |
| Ethernet | 2 × 10/100 Mbps |
| Bluetooth and Wi-Fi | Wi-Fi: 2.4 GHz and 5 GHz, IEEE 802.11b/g/n, 150 Mbps WLAN; Bluetooth: 2.1/4.2/5.2 |
| Onboard Clock | Dedicated RTC chip with onboard CR2032 battery |
| Buzzer | Built-in buzzer, user-configurable |
| RESET Button | 1 button for one-touch restoration of network parameters, user-configurable |
| Indicator Group 1 | 4 LEDs: 1 × PWR, 1 × RUN, 1 × ERR, 1 × user-defined D1 |
| Indicator Group 2 | 4 LEDs: 3 LEDs indicating 4G signal strength, 1 × user-defined D2 |
| Power and Consumption | Rated voltage: 12 V; supports 9–36 V wide-range input with reverse-polarity protection |
| Dimensions (with DIN rail) | 187 mm × 151.84 mm × 45 mm (L × W × H) |
| Mounting | 8 × Φ3 mm screws |
| Operating Environment | Humidity: 5%–95%, non-condensing; operating temperature: -40 °C to +85 °C; storage temperature: -40 °C to +85 °C |

## 3. Interface Diagrams

### 3.1 Top Panel Interfaces

![](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_installation_and_user_manual-en/1795155650612_be532fae_2c41_468e_8f05_f94c488a6ebf.png)

**Note:** The Standard version and the Expansion version have identical interfaces on this side.

Wide-range 9–36 V power input; the default input is DC 12 V, and a protective earth (PE) terminal is included.

Terminal block pinout:

| Pin | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Signal | DC+ | DC- | PE |

Wide-range 9–36 V power output; the output voltage equals the input voltage, and the default output is DC 12 V.

Terminal block pinout:

| Pin | 1 | 2 |
| --- | --- | --- |
| Signal | OUT+ | OUT- |

Bluetooth antenna connector: rod antenna, dual-band 2.4 GHz and 5 GHz, 5 dBi gain, SMA connector, 19.5 cm length.

SIM card slot labeled SIM: uses a Nano SIM card.

Wi-Fi antenna connector: compact suction-cup antenna, 3 m cable, 22.3 cm antenna height.

RESET button: restores network parameters with one press (user-configurable).

4G Cat1 antenna connector: compact suction-cup antenna, 3 m cable, 22 cm antenna height.

2-channel DO interface, 3.81 mm pitch.

Terminal block pinout:

| Pin | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Signal | DO1+ | DO1- | DO2+ | DO2- |

2-channel DI interface, 3.81 mm pitch.

Terminal block pinout:

| Pin | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Signal | DI1 | DI2 | COM |

### 3.2 Front Panel Interfaces

FCU1501 Standard version:

![](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_installation_and_user_manual-en/1795155673903_a6de4a60_6e60_49fa_b7de_9566187746a2.png)

FCU1501 Expansion version:

![](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_installation_and_user_manual-en/1795155694659_e068ef10_3a31_4d5c_bc36_75d6cacf36e5.png)

**Note:** The Standard version does not have the upper row of interfaces found on the Expansion version, so the Expansion version is used as the example in this document.

6-channel DI interface, 3.8 mm pitch.

Terminal block pinout:

| Pin | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Signal | DI3 | DI4 | DI5 | DI6 | DI7 | DI8 | COM | COM |

3-channel DO interface, 3.81 mm pitch.

Terminal block pinout:

| Pin | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Signal | DO3+ | DO3- | DO4+ | DO4- | DO5+ | DO5- |

3-channel DO interface, 3.81 mm pitch.

Terminal block pinout:

| Pin | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Signal | DO6+ | DO6- | DO7+ | DO7- | DO8+ | DO8- |

1-channel CAN interface, 3.81 mm pitch.

Terminal block pinout:

| Pin | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Signal | L2 | H2 | CG |

2-channel RS485 interface, 3.81 mm pitch.

Terminal block pinout:

| Pin | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Signal | A5 | B5 | G | A6 | B6 | G |

2-channel RS485 interface, 3.81 mm pitch.

Terminal block pinout:

| Pin | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Signal | A7 | B7 | G | A8 | B8 | G |

LED indicator definitions:

| Left | Right |
| --- | --- |
| PWR, power indicator, red | 4G signal strength indicator 1, green |
| RUN, running indicator, green | 4G signal strength indicator 2, green |
| ERR, user-defined, red | 4G signal strength indicator 3, green |
| D1, user-defined, green | D2, user-defined, green |

1-channel CAN interface, 3.81 mm pitch.

Terminal block pinout:

| Pin | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Signal | L1 | H1 | CG |

1-channel multiplexed RS485/RS232 interface, 3.81 mm pitch.

Terminal block pinout:

| Pin | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Signal | R1 | T1 | G1 | A1 | B1 |

1-channel multiplexed RS485/RS232 interface, 3.81 mm pitch.

Terminal block pinout:

| Pin | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Signal | R2 | T2 | G2 | A2 | B2 |

2-channel RS485 interface, 3.81 mm pitch.

Terminal block pinout:

| Pin | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Signal | A3 | B3 | G3 | A4 | B4 |

Type-C interface for DEBUG debugging.

Standard Type-A USB receptacle for firmware programming.

2 × 10/100 Mbps auto-negotiation Ethernet ports: ETH0 and ETH1.

## 4. Power Supply

### 4.1 Power Input

Rated DC 12 V input; supports 9–36 V wide-range input with reverse-polarity protection.

| Top Terminal | Description | |
| --- | --- | --- |
| ![](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_installation_and_user_manual-en/1787723690010_2147cb65_9da3_420b_a684_1b8ac7e74c2a.png) | Pin No. | Pin Description |
| 1 | Power positive, DC+ | |
| 2 | Power negative, DC- | |
| 3 | Protective earth, PE | |

### 4.2 External Power Output

Wide-range 9–36 V power output; the output voltage equals the input voltage, and the default output is DC 12 V.

| Top Terminal | Description | |
| --- | --- | --- |
| ![](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_installation_and_user_manual-en/1787716440462_28a02078_cf6b_4727_a75c_8132008c7416.png) | Pin No. | Pin Description |
| 1 | Power positive, DC+ | |
| 2 | Power negative, DC- | |

## 5. Mechanical Dimensions

### 5.1 Mechanical Dimensions

```plain
Overall dimensions
```

![](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_installation_and_user_manual-en/1787716440565_52b47cca_20db_4de0_8f3a_e4d956a477e4.png)

![](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_installation_and_user_manual-en/1787716440770_057688a7_3afe_4661_b3b9_aab037dae1f9.png)

![](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_installation_and_user_manual-en/1787716440961_cb363f71_0e6a_4c14_91d4_7c568a213bfb.png)

## 6. Complete-Unit Power Consumption

| No. | Test Item | Device Power (W) |
| --- | --- | --- |
| 1 | Peak power at power-on with no load | 3.7 |
| 2 | Standby with no load | 2.5 |
| 3 | CPU utilization at 100% | 3.7 |
| 4 | Memory utilization at 100% | 3.8 |
| 5 | All-interface test program running | 6.2 |

## 7. Precautions and Maintenance

![](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_installation_and_user_manual-en/1787716441097_b8469cb0_206c_4019_a9b3_cd44e4e40b5f.png)

**1. Precautions**

Do not hot-plug the core board or peripheral modules.

Follow all warnings and instructions marked on the product.

Keep the product dry. If it is splashed or soaked with any liquid, disconnect power immediately and allow it to dry thoroughly.

Ensure adequate ventilation and heat dissipation during use to avoid component damage caused by overheating.

Do not use or store the product in dusty or dirty environments.

Do not use the product in environments subject to alternating hot and cold conditions, to avoid condensation damage to components.

Handle the product with care. Dropping, striking, or violent shaking may damage circuits and components.

Do not clean the product with organic solvents or corrosive liquids.

Do not repair or disassemble the product yourself. If a fault occurs, contact the company for repair promptly.

Unauthorized modification or use of unapproved accessories may damage the product, and any resulting damage will not be covered by warranty.

**2. After-Sales Repair**

If a hardware fault occurs during product use, the product can be repaired in accordance with the after-sales service policy.

Service policy: Refer to the after-sales service description on the official website at [www.forlinx.com](https://www.forlinx.com).

Address: After-Sales Repair Department, 5th Floor, New Building, Forlinx Embedded Technology Co., Ltd., No. 2699 Xiangyang North Street, High-Tech Zone, Baoding, Hebei Province, China

Contact: After-Sales Repair Department

Telephone: 0312-3102650-952, 953    Postal code: 071000

Shipping note: SF Express, YTO Express, or Yunda Express is recommended. Freight-collect packages are not accepted.

## 8. Technical Support and Custom Development

**1. Technical Support Channels**

1.1 Telephone: 0312-3119192

1.2 Forum: bbs.witech.com.cn

1.3 Email:

| Linux Technical Support | linux@forlinx.com |
| --- | --- |
| Android Technical Support | android@forlinx.com |
| Hardware Technical Support | hardware@forlinx.com |

1.4 Knowledge Base: bbs.witech.com.cn/kb

**2. Technical Support Hours**

Monday to Friday: 09:00–11:30 AM, 13:30–17:00 PM.

The company observes national statutory holidays, during which technical support is unavailable. Please send questions by email or to the forum technical support section, and we will respond as soon as possible on the next working day.

**3. Custom Development Services**

We provide paid custom development services for embedded operating system low-level drivers and hardware boards to shorten your product development cycle.

Learn about the customization process: [http://www.forlinx.com/OEM.htm](http://www.forlinx.com/OEM.htm)

Fill in the requirement document: [http://www.forlinx.com/docs/PR.docx](http://www.forlinx.com/docs/PR.docx)

Send it to the project email: project@forlinx.com
