# User's Hardware Manual_V1.5

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.

Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.

The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## Application Scope
This manual applies to OKMX6ULL-S development boards with 512 MB RAM and 4 GB or 8 GB eMMC, or 256 MB RAM and 256 MB NAND flash.

## Revision History

| Date       | Manual Version | SoM Version | Carrier Board Version | Revision                                                     |
| :--------- | :------------: | :---------: | :-------------------: | ------------------------------------------------------------ |
| 25/05/2025 |      V1.0      |    V1.2     |         V1.2          | Initial release.                                             |
| 28/02/2023 |      V1.1      |    V1.2     |         V1.2          | Corrected the error concerning unavailable carrier board GPIO5. |
| 31/03/2023 |      V1.2      |    V1.2     |         V1.2          | Added carrier board footprint dimensional tolerances, overall SoM height, individual pad dimensions, and pad pitch. |
| 04/09/2023 |      V1.3      |    V1.3     |         V1.2          | Added LCD_DATA12 and LCD_DATA23 usage instructions; updated SoM images to V1.3. |
| 09/07/2025 |      V1.4      |    V1.3     |         V1.2          | Added CPU junction temperature information to the SoM overview. |
| 21/07/2025 |      V1.5      |    V1.3     |         V1.2          | Added PMIC_ON_REQ drive capability and VDD_COIN_3V pin design guidance. |

## Overview
This manual describes the OKMX6ULL-S development board hardware, including the processor, SoM, and embedded development platform.
## 1. Freescale i.MX 6ULL Processor Overview

The Freescale i.MX 6ULL extends the i.MX 6 series with a high-performance, power-efficient, low-cost processor family based on the Arm Cortex-A7 core, operating at up to 800 MHz. Its integrated power management module reduces external power supply complexity and simplifies power sequencing. Target applications include:

* Automotive telematics
* IoT gateways
* Human-machine interfaces (HMIs)
* Home energy management systems
* Smart energy data concentrators
* Intelligent industrial control systems
* Electronic point-of-sale (POS) terminals
* Portable medical devices
* Printers and 2D scanners

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1715775247179_966f29bc_dafb_4683_8312_427c91852a60.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1715775247453_6a772cc0_4ded_4bc7_aa51_84f9dcdd7986.png)

The FETMX6ULx-S SoM uses the MCIMX6Y2 processor.

The i.MX 6ULL family provides memory interfaces for 16-bit LPDDR2, DDR3, DDR3L, raw NAND flash, managed NAND flash, NOR flash, eMMC, and Quad SPI. Peripheral interfaces support WLAN, Bluetooth, GPS, displays, and camera sensors. Discrete power supply circuitry supports the processor family.

For more information about the i.MX 6ULL, visit the NXP (formerly Freescale) website:

[https://www.nxp.com/products/processors-and-microcontrollers/arm-processors/i.mx-applications-processors/i.mx-6-processors/i.mx-6ull-single-core-processor-with-arm-cortex-a7-core:i.MX6ULL](<https://www.nxp.com/products/processors-and-microcontrollers/arm-processors/i.mx-applications-processors/i.mx-6-processors/i.mx-6ull-single-core-processor-with-arm-cortex-a7-core:i.MX6ULL>)

## 2. SoM Overview

### 2.1 FETMX6ULx-S SoM Views

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1715775248189_1352d3fa_ffa5_4c22_b1b3_f28a01d58444.png)

**SoM Top View**

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1715775249059_29fe3a9c_b9c4_4a0a_8687_f01256b38a0a.png)

**SoM Bottom View**

### 2.2 FETMX6ULx-S SoM Dimensions

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1715775249441_c86a2ba3_124d_448d_9557_18e1ab3714c3.png)

Dimensions: 44 mm × 35 mm; IPC Class 2. Refer to the SoM DXF file for details.

PCB construction: 8-layer immersion-gold PCB, 1.2 mm bare-board thickness, and 2.6 mm overall height.

The SoM uses 146 castellated pads with a 1 mm center-to-center pitch.

Individual pad dimensions: 2 mm × 0.6 mm.

### 2.3 SoM Configuration

#### 2.3.1 SoM Naming Rules

ABC-D+EFGHIJK:LM

The following table defines the part number fields, including processor, frequency, temperature grade, and revision.

| Field | Description | Value | Meaning |
| --- | --- | --- | --- |
| A | Qualification grade | PC | Prototype sample |
| A | Qualification grade | Blank | Mass production |
| B | Product line | FET | Forlinx Embedded SoM |
| C | CPU name | MX6UL | i.MX6ULL |
| - | Separator | - | |
| D | Connection type | Sx | Castellated pads |
| + | Separator | + | Start of configuration fields |
| E | CPU frequency | 08 | 800 MHz |
| F | RAM capacity (bytes) | 256 | 256 MB |
| F | RAM capacity (bytes) | 512 | 512 MB |
| G | Single ROM type | SN | NAND flash |
| G | Single ROM type | SE | eMMC |
| H | Single ROM capacity (bytes) | 256 | 256 MB NAND flash |
| H | Single ROM capacity (bytes) | 8G | 8 GB eMMC |
| I | Operating temperature | C | −25 to +85 °C, extended commercial grade |
| I | Operating temperature | I | −40 to +85 °C, industrial grade |
| J | Configuration code | A–Z | Identical E–I fields share the same code; codes are assigned in ascending order of configuration release date. |
| K | PCB revision | 12 | V1.2 |
| K | PCB revision | xx | Vx.x |
| :LM | Manufacturer internal identifier | :XX | Internal use only; does not affect customer use. |

### 2.4 Performance Specifications

#### 2.4.1 System Clock 

| Parameter | Min. | Typ. | Max. | Unit | Notes |
| --- | --- | --- | --- | --- | --- |
| System clock frequency | — | — | 800 | MHz | — |
| System RTC clock | — | 32.768 | — | kHz | — |

#### 2.4.2 Power Supply Specifications

| Parameter | Pin | Min. | Typ. | Max. | Unit | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| Main supply voltage | VSYS | 4.5 | 5 | 5.5 | V | — |
| No-load current | — | 63.1 | — | 85 | mA | — |
| Heavy-load current | — | 113 | — | 160 | mA | Video playback |

#### 2.4.3 Environmental Specifications

| Parameter | Condition | Min. | Typ. | Max. | Unit | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| Temperature | Operating | 0 | 25 | +85 | °C | Commercial grade |
| Temperature | Storage | −40 | 25 | +125 | °C | |
| Temperature | Operating | −40 | 25 | +85 | °C | Industrial grade; CPU junction temperature limit increased during testing |
| Temperature | Storage | −40 | 25 | +125 | °C | |
| Humidity | Operating | 10 | — | 90 | % RH | Non-condensing |
| Humidity | Storage | 5 | — | 95 | % RH | |

During environmental qualification testing, Forlinx increased the CPU junction temperature limit to allow the tests to proceed. This adjustment applies only during testing.

In high-temperature applications, the CPU automatically reduces its clock frequency. Prolonged operation at elevated temperatures may shorten CPU service life. Evaluate the thermal conditions of the intended application.

Contact Forlinx field application engineering (FAE) for guidance on adjusting the junction temperature limit and thermal throttling thresholds and levels.

#### 2.4.4 SoM Interface Data Rates

| Parameter | Min. | Typ. | Max. | Unit | Notes |
| --- | --- | --- | --- | --- | --- |
| UART data rate | — | 115200 | — | bps | — |
| SPI data rate | — | — | 52 | Mbps | — |
| I2C data rate | — | 100 | 400 | kbps | — |
| CAN data rate | — | — | 1 | Mbps | — |
| SD/SDIO | — | — | 200 | Mbps | — |
| USB data rate | — | — | 480 | Mbps | — |
| ADC conversion time | 0.7 | — | 1.25 | µs | Fadc = 40 MHz |

### 2.5 SoM Interfaces

| Interface | Quantity | Specifications |
| --- | --- | --- |
| LCD | 1 | Up to 24-bit RGB888; WXGA (1366 × 768) |
| Camera | 1 | 8-bit parallel DVP; up to 5 megapixels |
| SD/MMC/SDIO | ≤2 | 1-bit or 4-bit SD and SDIO transfers; up to 50 MHz |
| USB | 2 | USB 2.0 (up to 480 Mbps), integrated high-speed USB PHY |
| SAI | ≤3 | Up to three I2S audio interfaces |
| SPDIF | 1 | Sony/Philips Digital Interface |
| UART | ≤8 | Up to 5.0 Mbps per interface |
| eCSPI | ≤4 | Full-duplex enhanced synchronous serial interface; up to 52 Mbps; master/slave modes; four chip selects |
| I2C | ≤4 | |
| Ethernet | ≤2 | 10/100 Mbps auto-negotiation |
| PWM | ≤8 | 16-bit |
| JTAG | Supported | |
| Keypad Port | Supported | 8 × 8 |
| CAN | ≤2 | CAN 2.0B |
| ADC | ≤10 | Two 12-bit ADCs with up to 10 input channels |
| eSAI | 1 | |

**Note: The values in this table are based on the hardware design or theoretical processor specifications.**

### 2.6 FETMX6ULx-S SoM Pin Definitions

#### 2.6.1 FETMX6ULx-S SoM Pin Schematic

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1715775249763_f86d6060_2ec4_4071_913f_f8a1af046732.png)

#### 2.6.2 FETMX6ULx-S SoM Pin Functions

**Note 1: Column Definitions**

**Num:** SoM connector pin number.

**Ball:** CPU ball designation.

**GPIO:** CPU general-purpose I/O designation.

**Vol:** Pin signal voltage.

**Note 2: Signal Definitions**

**Signal Name:** SoM connector net name.

**Pin Description:** Description of the SoM pin signal.

**Default Function:** Pin functions are configured as specified in the table. Do not modify them, as this may conflict with factory drivers.

Contact Forlinx sales or technical support for assistance.

**Note 3:** Pins marked “Do not use on the carrier board” are reserved for the SoM and must not be used in carrier board designs.

**Table 1. SoM Castellated Pad Definitions**

| Num | Ball | Signal Name | GPIO | Vol | Pin Description | Default Function |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | - | GND | - | 0 V | Ground | GND |
| 2 | - | VDD_COIN_3 V | - | - | RTC battery input | VDD_COIN_3 V |
| 3 | - | VSYS | - | 5 V | System power supply | VSYS |
| 4 | - | VSYS | - | 5 V | System power supply | VSYS |
| 5 | - | GND | - | 0 V | Ground | GND |
| 6 | - | GND | - | 0 V | Ground | GND |
| 7 | F5 | CSI_MCLK | GPIO4.IO[17] | 2.8 V | Digital camera master clock input | CSI_MCLK |
| 8 | F3 | CSI_HSYNC | GPIO4.IO[20] | 2.8 V | Digital camera horizontal sync input | CSI_HSYNC |
| 9 | F2 | CSI_VSYNC | GPIO4.IO[19] | 2.8 V | Digital camera vertical sync input | CSI_VSYNC |
| 10 | E5 | CSI_PIXCLK | GPIO4.IO[18] | 2.8 V | Digital camera pixel clock input | CSI_PIXCLK |
| 11 | - | NVCC_CSI_IN | - | 2.8 V | CPU camera interface supply | NVCC_CSI_IN |
| 12 | - | GND | - | 0 V | Ground | GND |
| 13 | D4 | CSI_DATA4 | GPIO4.IO[25] | 2.8 V | 8-bit digital camera data input 4 | CSI_DATA4 |
| 14 | E4 | CSI_DATA0 | GPIO4.IO[21] | 2.8 V | 8-bit digital camera data input 0 | CSI_DATA0 |
| 15 | D3 | CSI_DATA5 | GPIO4.IO[26] | 2.8 V | 8-bit digital camera data input 5 | CSI_DATA5 |
| 16 | D2 | CSI_DATA6 | GPIO4.IO[27] | 2.8 V | 8-bit digital camera data input 6 | CSI_DATA6 |
| 17 | E3 | CSI_DATA1 | GPIO4.IO[22] | 2.8 V | 8-bit digital camera data input 1 | CSI_DATA1 |
| 18 | D1 | CSI_DATA7 | GPIO4.IO[28] | 2.8 V | 8-bit digital camera data input 7 | CSI_DATA7 |
| 19 | E2 | CSI_DATA2 | GPIO4.IO[23] | 2.8 V | 8-bit digital camera data input 2 | CSI_DATA2 |
| 20 | E1 | CSI_DATA3 | GPIO4.IO[24] | 2.8 V | 8-bit digital camera data input 3 | CSI_DATA3 |
| 21 | - | GND | - | 0 | Ground | GND |
| 22 | P9 | SNVS_TAMPER4 | GPIO5.IO[4] | 3.3 V | SNVS tamper input 4 | AUD_INT |
| 23 | T9 | PMIC_ON_REQ | - | - | Carrier board GEN_5 V and GEN_3.3 V output enable, active high | PMIC_ON_REQ |
| 24 | P8 | POR_B | - | - | i.MX6UL power-on reset; leave unconnected if unused | POR_B |
| 25 | P10 | SNVS_TAMPER3 | GPIO5.IO[3] | 3.3 V | SNVS tamper input 3 for dynamic VDD_SOC_IN adjustment (do not use on carrier board) | SNVS_TAMPER3 |
| 26 | - | GND | - | 0 | Ground | GND |
| 27 | K16 | UART1_RXD | GPIO1.IO[17] | 3.3 V | UART1 (debug) receive | UART1_RXD |
| 28 | K14 | UART1_TXD | GPIO1.IO[16] | 3.3 V | UART1 (debug) transmit | UART1_TXD |
| 29 | J14 | UART1_RTS | GPIO1.IO[19] | 3.3 V | UART1 (debug) request to send | SD1_CD |
| 30 | K15 | UART1_CTS | GPIO1.IO[18] | 3.3 V | UART1 (debug) clear to send | SD1_WP |
| 31 | - | GND | - | 0 | Ground | GND |
| 32 | - | MX6_POR_B | - | - | SoM power reset, active low | MX6_POR_B |
| 33 | R10 | SNVS_TAMPER0 | GPIO5.IO[0] | 3.3 V | SNVS tamper input 0 | ACC_INT |
| 34 | P11 | SNVS_TAMPER2 | GPIO5.IO[2] | 3.3 V | SNVS tamper input 2 | NVCC_CSI_EN |
| 35 | N11 | SNVS_TAMPER6 | GPIO5.IO[6] | 3.3 V | SNVS tamper input 6 | ENET2_NINT |
| 36 | R9 | SNVS_TAMPER1 | GPIO5.IO[1] | 3.3 V | SNVS tamper input 1 | TP_INT |
| 37 | N9 | SNVS_TAMPER8 | GPIO5.IO[8] | 3.3 V | SNVS tamper input 8 | SHIFT_NOE |
| 38 | N10 | SNVS_TAMPER7 | GPIO5.IO[7] | 3.3 V | SNVS tamper input 7 | SHIFT_STCP |
| 39 | - | GND | - | 0 | Ground | GND |
| 40 | N8 | SNVS_TAMPER5 | GPIO5.IO[5] | 3.3 V | SNVS tamper input 5 for SoM heartbeat LED (do not use on carrier board) | ENET1_NINT |
| 41 | R8 | ONOFF | - | - | Power button; leave unconnected if unused | ONOFF |
| 42 | T10 | MODE0 | GPIO5.IO[10] | 3.3 V | Boot mode selection pin 1 | SHIFT_SDI |
| 43 | R6 | SNVS_TAMPER9 | GPIO5.IO[9] | 3.3 V | SNVS tamper input 9 | LED2 |
| 44 | U10 | MODE1 | GPIO5.IO[11] | 3.3 V | Boot mode selection pin 1 | SHIFT_SHCP |
| 45 | U9 | PMIC_STBY_REQ | - | - | PMIC standby signal for dynamic VDD_SOC_IN adjustment (do not use on carrier board) | PMIC_STBY_REQ |
| 46 | - | GND | - | 0 | Ground | GND |
| 47 | U12 | USB_OTG2_VBUS | - | - | USB host power | USB_OTG2_VBUS |
| 48 | T13 | USB_OTG2_N | - | - | USB host data− | USB_OTG2_N |
| 49 | U13 | USB_OTG2_P | - | - | USB host data+ | USB_OTG2_P |
| 50 | U16 | USB_OTG1_CHD | - | - | USB charging control | USB_OTG1_CHD |
| 51 | - | GND | - | 0 | Ground | GND |
| 52 | T12 | USB_OTG1_VBUS | - | - | USB OTG power | USB_OTG1_VBUS |
| 53 | T15 | USB_OTG1_N | - | - | USB OTG data− | USB_OTG1_N |
| 54 | U15 | USB_OTG1_P | - | - | USB OTG data+ | USB_OTG1_P |
| 55 | - | GND | - | 0 | Ground | GND |
| 56 | N14 | JTAG_nTRST | GPIO1.IO[15] | 3.3 V | JTAG test reset | SAI2_TXD |
| 57 | P14 | JTAG_TMS | GPIO1.IO[11] | 3.3 V | JTAG test mode select | SAI2_MCLK |
| 58 | N15 | JTAG_TDO | GPIO1.IO[12] | 3.3 V | JTAG test data output | SAI2_SYNC |
| 59 | N16 | JTAG_TDI | GPIO1.IO[13] | 3.3 V | JTAG test data input | SAI2_BCLK |
| 60 | P15 | JTAG_MOD | GPIO1.IO[10] | 3.3 V | JTAG mode select | JTAG_MOD |
| 61 | M14 | JTAG_TCK | GPIO1.IO[14] | 3.3 V | JTAG test clock | SAI2_RXD |
| 62 | - | GND | - | 0 | Ground | GND |
| 63 | N17 | GPIO_8 | GPIO1.IO[8] | 3.3 V | General-purpose I/O | BLT_PWM |
| 64 | K13 | GPIO_0 | GPIO1.IO[0] | 3.3 V | General-purpose I/O | USB_OTG1_ID |
| 65 | M15 | GPIO_9 | GPIO1.IO[9] | 3.3 V | General-purpose I/O | LED1 |
| 66 | M16 | GPIO_4 | GPIO1.IO[4] | 3.3 V | General-purpose I/O | GPIO_4 |
| 67 | L17 | GPIO_3 | GPIO1.IO[3] | 3.3 V | General-purpose I/O | GPIO_3 |
| 68 | L14 | GPIO_2 | GPIO1.IO[2] | 3.3 V | General-purpose I/O | GPIO_2 |
| 69 | L15 | GPIO_1 | GPIO1.IO[1] | 3.3 V | General-purpose I/O | GPIO_1 |
| 70 | - | GND | - | 0 | Ground | GND |
| 71 | M17 | GPIO_5 | GPIO1.IO[5] | 3.3 V | General-purpose I/O | GPIO_5 |
| 72 | J16 | UART2_RXD | GPIO1.IO[21] | 3.3 V | UART2 receive | UART2_RXD |
| 73 | J17 | UART2_TXD | GPIO1.IO[20] | 3.3 V | UART2 transmit | UART2_TXD |
| 74 | H14 | UART2_RTS | GPIO1.IO[23] | 3.3 V | UART2 request to send | CAN2_RX |
| 75 | J15 | UART2_CTS | GPIO1.IO[22] | 3.3 V | UART2 clear to send | CAN2_TX |
| 76 | - | GND | - | 0 | Ground | GND |
| 77 | H16 | UART3_RXD | GPIO1.IO[25] | 3.3 V | UART3 receive | UART3_RXD |
| 78 | H17 | UART3_TXD | GPIO1.IO[24] | 3.3 V | UART3 transmit | UART3_TXD |
| 79 | G14 | UART3_RTS | GPIO1.IO[27] | 3.3 V | UART3 request to send | CAN1_RX |
| 80 | H15 | UART3_CTS | GPIO1.IO[26] | 3.3 V | UART3 clear to send | CAN1_TX |
| 81 | - | GND | - | 0 | Ground | GND |
| 82 | G17 | UART4_TXD | GPIO1.IO[28] | 3.3 V | UART4 transmit | I2C1_SCL |
| 83 | G16 | UART4_RXD | GPIO1.IO[29] | 3.3 V | UART4 receive | I2C1_SDA |
| 84 | F17 | UART5_TXD | GPIO1.IO[30] | 3.3 V | UART5 transmit | I2C2_SCL |
| 85 | G13 | UART5_RXD | GPIO1.IO[31] | 3.3 V | UART5 receive | I2C2_SDA |
| 86 | - | GND | - | 0 | Ground | GND |
| 87 | E14 | ENET1_TXD1 | GPIO2.IO[4] | 3.3 V | ENET1 RMII transmit data 1 | ENET1_TXD1 |
| 88 | F14 | ENET1_TX_CLK | GPIO2.IO[6] | 3.3 V | ENET1 RMII reference clock | ENET1_TX_CLK |
| 89 | F15 | ENET1_TXEN | GPIO2.IO[5] | 3.3 V | ENET1 RMII transmit enable | ENET1_TXEN |
| 90 | F16 | ENET1_RXD0 | GPIO2.IO[0] | 3.3 V | ENET1 RMII receive data 0 | ENET1_RXD0 |
| 91 | E16 | ENET1_CRS_DV | GPIO2.IO[2] | 3.3 V | ENET1 RMII RX_EN/CRS signal | ENET1_CRS_DV |
| 92 | E15 | ENET1_TXD0 | GPIO2.IO[3] | 3.3 V | ENET1 RMII transmit data 0 | ENET1_TXD0 |
| 93 | E17 | ENET1_RXD1 | GPIO2.IO[1] | 3.3 V | ENET1 RMII receive data 1 | ENET1_RXD1 |
| 94 | D15 | ENET1_RXER | GPIO2.IO[7] | 3.3 V | ENET1 RMII frame error | ENET1_RXER |
| 95 | - | GND | - | 0 | Ground | GND |
| 96 | L16 | GPIO_7 | GPIO1.IO[7] | 3.3 V | General-purpose I/O | ENET_MDC |
| 97 | K17 | GPIO_6 | GPIO1.IO[6] | 3.3 V | General-purpose I/O | ENET_MDIO |
| 98 | - | GND | - | 0 | Ground | GND |
| 99 | A15 | ENET2_TXD0 | GPIO2.IO[11] | 3.3 V | ENET2 RMII transmit data 0 | ENET2_TXD0 |
| 100 | B17 | ENET2_CRS_DV | GPIO2.IO[10] | 3.3 V | ENET2 RMII RX_EN/CRS signal | ENET2_CRS_DV |
| 101 | C17 | ENET2_RXD0 | GPIO2.IO[8] | 3.3 V | ENET2 RMII receive data 0 | ENET2_RXD0 |
| 102 | C16 | ENET2_RXD1 | GPIO2.IO[9] | 3.3 V | ENET2 RMII receive data 1 | ENET2_RXD1 |
| 103 | D17 | ENET2_TX_CLK | GPIO2.IO[14] | 3.3 V | ENET2 RMII reference clock | ENET2_TX_CLK |
| 104 | A16 | ENET2_TXD1 | GPIO2.IO[12] | 3.3 V | ENET2 RMII transmit data 1 | ENET2_TXD1 |
| 105 | D16 | ENET2_RXER | GPIO2.IO[15] | 3.3 V | ENET2 RMII frame error | ENET2_RXER |
| 106 | B15 | ENET2_TXEN | GPIO2.IO[13] | 3.3 V | ENET2 RMII transmit enable | ENET2_TXEN |
| 107 | - | GND | - | 0 | Ground | GND |
| 108 | B16 | LCD_DATA23 | GPIO3.IO[28] | 3.3 V | Red data bit 7 (MSB) | LCD_DATA23 |
| 109 | A14 | LCD_DATA22 | GPIO3.IO[27] | 3.3 V | Red data bit 6 | LCD_DATA22 |
| 110 | B14 | LCD_DATA21 | GPIO3.IO[26] | 3.3 V | Red data bit 5 | LCD_DATA21 |
| 111 | C14 | LCD_DATA20 | GPIO3.IO[25] | 3.3 V | Red data bit 4 | LCD_DATA20 |
| 112 | D14 | LCD_DATA19 | GPIO3.IO[24] | 3.3 V | Red data bit 3 | LCD_DATA19 |
| 113 | A13 | LCD_DATA18 | GPIO3.IO[23] | 3.3 V | Red data bit 2 | LCD_DATA18 |
| 114 | B13 | LCD_DATA17 | GPIO3.IO[22] | 3.3 V | Red data bit 1 | LCD_DATA17 |
| 115 | C13 | LCD_DATA16 | GPIO3.IO[21] | 3.3 V | Red data bit 0 (LSB) | LCD_DATA16 |
| 116 | - | GND | - | 0 | Ground | GND |
| 117 | D13 | LCD_DATA15 | GPIO3.IO[20] | 3.3 V | Green data bit 7 (MSB) | LCD_DATA15 |
| 118 | A12 | LCD_DATA14 | GPIO3.IO[19] | 3.3 V | Green data bit 6 | LCD_DATA14 |
| 119 | B12 | LCD_DATA13 | GPIO3.IO[18] | 3.3 V | Green data bit 5 | LCD_DATA13 |
| 120 | C12 | LCD_DATA12 | GPIO3.IO[17] | 3.3 V | Green data bit 4 | LCD_DATA12 |
| 121 | D12 | LCD_DATA11 | GPIO3.IO[16] | 3.3 V | Green data bit 3 | LCD_DATA11 |
| 122 | E12 | LCD_DATA10 | GPIO3.IO[15] | 3.3 V | Green data bit 2 | LCD_DATA10 |
| 123 | A11 | LCD_DATA9 | GPIO3.IO[14] | 3.3 V | Green data bit 1 | LCD_DATA9 |
| 124 | B11 | LCD_DATA8 | GPIO3.IO[13] | 3.3 V | Green data bit 0 (LSB) | LCD_DATA8 |
| 125 | - | GND | - | 0 | Ground | GND |
| 126 | D11 | LCD_DATA7 | GPIO3.IO[12] | 3.3 V | Blue data bit 7 (MSB) | LCD_DATA7 |
| 127 | A10 | LCD_DATA6 | GPIO3.IO[11] | 3.3 V | Blue data bit 6 | LCD_DATA6 |
| 128 | B10 | LCD_DATA5 | GPIO3.IO[10] | 3.3 V | Blue data bit 5 | LCD_DATA5 |
| 129 | C10 | LCD_DATA4 | GPIO3.IO[9] | 3.3 V | Blue data bit 4 | LCD_DATA4 |
| 130 | D10 | LCD_DATA3 | GPIO3.IO[8] | 3.3 V | Blue data bit 3 | LCD_DATA3 |
| 131 | E10 | LCD_DATA2 | GPIO3.IO[7] | 3.3 V | Blue data bit 2 | LCD_DATA2 |
| 132 | A9 | LCD_DATA1 | GPIO3.IO[6] | 3.3 V | Blue data bit 1 | LCD_DATA1 |
| 133 | B9 | LCD_DATA0 | GPIO3.IO[5] | 3.3 V | Blue data bit 0 (LSB) | LCD_DATA0 |
| 134 | - | GND | - | 0 | Ground | GND |
| 135 | A8 | LCD_PCLK | GPIO3.IO[0] | 3.3 V | RGB pixel clock signal | LCD_PCLK |
| 136 | B8 | LCD_DE | GPIO3.IO[1] | 3.3 V | RGB data enable signal | LCD_DE |
| 137 | C9 | LCD_VSYNC | GPIO3.IO[3] | 3.3 V | RGB vertical sync signal | LCD_VSYNC |
| 138 | D9 | LCD_HSYNC | GPIO3.IO[2] | 3.3 V | RGB horizontal sync signal | LCD_HSYNC |
| 139 | E9 | LCD_RST | GPIO3.IO[4] | 3.3 V | RGB reset signal (unavailable by default) | LCD_RST |
| 140 | - | GND | - | 0 | Ground | GND |
| 141 | A2 | SD1_DATA3 | GPIO2.IO[21] | 3.3 V | SD/MMC1 data signal 3 | SD1_DATA3 |
| 142 | B1 | SD1_DATA2 | GPIO2.IO[20] | 3.3 V | SD/MMC1 data signal 2 | SD1_DATA2 |
| 143 | B2 | SD1_DATA1 | GPIO2.IO[19] | 3.3 V | SD/MMC1 data signal 1 | SD1_DATA1 |
| 144 | B3 | SD1_DATA0 | GPIO2.IO[18] | 3.3 V | SD/MMC1 data signal 0 | SD1_DATA0 |
| 145 | C2 | SD1_CMD | GPIO2.IO[16] | 3.3 V | SD/MMC1 command signal | SD1_CMD |
| 146 | C1 | SD1_CLK | GPIO2.IO[17] | 3.3 V | SD/MMC1 clock signal | SD1_CLK |

### 2.7 FETMX6ULx-S SoM Pins by Function

**Note:** 

- **Pin functions are configured as specified in the Default Function column. Do not modify them, as this may conflict with factory drivers. Contact Forlinx sales or technical support for assistance.**
- **For additional interface functions, refer to the FETMX6ULx-S SoM Pin Function Assignment Table. Consult the relevant documentation, processor datasheet, and reference manual for further details.**
- **Pins marked “Do not use on the carrier board” are reserved for the SoM and must not be used in carrier board designs.**

- **The Signal Name column lists SoM pin names by default. Red text identifies carrier board signal names.**

#### 2.7.1 Power Supply Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| Power | GND | — | Power ground | 1 |
|  | VDD_COIN_3 V | — | CPU RTC supply, 3 V | 2 |
|  | VSYS(VDD_5 V) | Power input | Main SoM supply, 5 V | 3 |
|  | GND | — | Power ground | 4 |
|  | VSYS(VDD_5 V) | Power input | Main SoM supply, 5 V | 5 |
|  | GND | — | Power ground | 6 |
|  | NVCC_CSI_IN | — | CPU camera interface supply, 2.8 V | 11 |
|  | GND | — | Power ground | 12 |

#### 2.7.2 Reset Control Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| CPU reset | POR_B | I | i.MX6UL CPU power-on reset; leave unconnected if unused | 24 |
| SoM reset | MX6_POR_B | I | SoM power reset, active low | 32 |

#### 2.7.3 Boot Control Pins

**Note: For boot pin configuration, see Section 3.5.3, Boot Configuration.**

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| Boot | MODE1(SHIFT_SHCP) | I | Boot type selection pin | 44 |
| | MODE0(SHIFT_SDI) | I | Boot type selection pin | 42 |
|  | LCD_DATA11 | I | Boot device selection pin | 121 |
| | LCD_DATA7 | I | Boot device selection pin | 126 |
| | LCD_DATA6 | I | Boot device selection pin | 127 |
| | LCD_DATA5 | I | Boot device selection pin | 128 |
| | LCD_DATA4 | I | Boot device selection pin | 129 |
| | LCD_DATA3 | I | Boot device selection pin | 130 |

#### 2.7.4 Function Control Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| Function control | ONOFF | I | Power button; leave unconnected if unused | 41 |
|  | PMIC_STBY_REQ | O | PMIC standby signal for dynamic VDD_SOC_IN adjustment (do not use on carrier board) | 45 |
|  | SNVS_TAMPER3(VDD_SOC_IN) | O | GPIO_DVFS signal for dynamic VDD_SOC_IN adjustment (do not use on carrier board) | 25 |
|  | SNVS_TAMPER2(NVCC_CSI_EN) | O | Enables NVCC_CSI_IN from carrier board GEN_3V3, active low | 34 |
|  | PMIC_ON_REQ | O | Carrier board GEN_5 V and GEN_3V3 output enable, active high | 23 |

#### 2.7.5 LCD Control Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| LCD | LCD_HSYNC | O | RGB horizontal sync signal | 138 |
|  | LCD_VSYNC | O | RGB vertical sync signal | 137 |
|  | LCD_DE | O | RGB data enable signal | 136 |
|  | LCD_PCLK | O | RGB pixel clock signal | 135 |
|  | LCD_RST | O | RGB reset signal (unavailable by default) | 139 |
|  | LCD_DATA23 | O | Red data bit 7 (MSB) | 108 |
|  | LCD_DATA22 | O | Red data bit 6 | 109 |
|  | LCD_DATA21 | O | Red data bit 5 | 110 |
|  | LCD_DATA20 | O | Red data bit 4 | 111 |
|  | LCD_DATA19 | O | Red data bit 3 | 112 |
|  | LCD_DATA18 | O | Red data bit 2 | 113 |
|  | LCD_DATA17 | O | Red data bit 1 | 114 |
|  | LCD_DATA16 | O | Red data bit 0 (LSB) | 115 |
|  | LCD_DATA15 | O | Green data bit 7 (MSB) | 117 |
|  | LCD_DATA14 | O | Green data bit 6 | 118 |
|  | LCD_DATA13 | O | Green data bit 5 | 119 |
|  | LCD_DATA12 | O | Green data bit 4 | 120 |
|  | LCD_DATA11 | O | Green data bit 3 | 121 |
|  | LCD_DATA10 | O | Green data bit 2 | 122 |
|  | LCD_DATA9 | O | Green data bit 1 | 123 |
|  | LCD_DATA8 | O | Green data bit 0 (LSB) | 124 |
|  | LCD_DATA7 | O | Blue data bit 7 (MSB) | 126 |
|  | LCD_DATA6 | O | Blue data bit 6 | 127 |
|  | LCD_DATA5 | O | Blue data bit 5 | 128 |
|  | LCD_DATA4 | O | Blue data bit 4 | 129 |
|  | LCD_DATA3 | O | Blue data bit 3 | 130 |
|  | LCD_DATA2 | O | Blue data bit 2 | 131 |
|  | LCD_DATA1 | O | Blue data bit 1 | 132 |
|  | LCD_DATA0 | O | Blue data bit 0 (LSB) | 133 |
| Backlight control | GPIO_8(BLT_PWM) | O | Backlight control signal | 63 |
| 3-axis acceleration | SNVS_TAMPER0 ( ACC_INT) | I | 3-axis accelerometer interrupt | 33 |

#### 2.7.6 Touchscreen Control Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| Touchscreen control | GPIO_4 | I | 4-wire resistive touchscreen X+ | 66 |
|  | GPIO_3 | I | 4-wire resistive touchscreen X- | 67 |
|  | GPIO_2 | I | 4-wire resistive touchscreen Y+ | 68 |
|  | GPIO_1 | I | 4-wire resistive touchscreen Y- | 69 |
|  | SNVS_TAMPER1 (TP_INT) | I | Capacitive touchscreen interrupt | 36 |

#### 2.7.7 LED Control Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| LED2 | SNVS_TAMPER9(LED2) | O | LED 2 | 43 |
| LED1 | GPIO_9(LED1) | O | LED 1 | 65 |

#### 2.7.8 UART Interface Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| UART1 | UART1_CTS | I | UART1 (debug) clear to send | 30 |
|  | UART1_RXD | I | UART1 (debug) receive | 27 |
|  | UART1_TXD | O | UART1 (debug) transmit | 28 |
|  | UART1_RTS | O | UART1 (debug) request to send | 29 |
| UART2 | UART2_RXD | I | UART2 receive | 72 |
|  | UART2_TXD | O | UART2 transmit | 73 |
| UART3 | UART3_RXD | I | UART3 receive | 77 |
|  | UART3_TXD | O | UART3 transmit | 78 |

#### 2.7.9 CAN Interface Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| CAN1 | UART3_CTS(CAN1_TX) | O | CAN1 transmit data | 80 |
|  | UART3_RTS(CAN1_RX) | I | CAN1 receive data | 79 |
| CAN2 | UART2_CTS(CAN2_TX) | O | CAN2 transmit data | 75 |
|  | UART2_RTS (CAN2_RX) | I | CAN2 receive data | 74 |

#### 2.7.10 I2C Interface Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| IIC1 | UART4_RXD(IIC1_SDA) | I/O | I2C1 data signal | 83 |
|  | UART4_TXD(IIC1_SCL) | O | I2C1 clock signal | 82 |
| IIC2 | UART5_RXD (IIC2_SDA) | I/O | I2C2 data signal | 85 |
|  | UART5_TXD (IIC2_SCL) | O | I2C2 clock signal | 84 |

#### 2.7.11 JTAG Interface Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| JTAG | JTAG_MOD | I | JTAG mode select** (not used on the development board)** | 60 |
|  | JTAG_nTRST | O | JTAG test reset | 56 |
|  | JTAG_TCK | O | JTAG test clock | 61 |
|  | JTAG_TMS | O | JTAG test mode select | 57 |
|  | JTAG_TDI | O | JTAG test data input | 59 |
|  | JTAG_TDO | I | JTAG test data output | 58 |

#### 2.7.12 Ethernet Interface Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| ENET2 | ENET2_RXER | I/O | ENET2 RMII frame error | 105 |
|  | ENET2_TX_CLK | O | ENET2 RMII reference clock | 103 |
|  | ENET2_TXEN | O | ENET2 RMII transmit enable | 106 |
|  | ENET2_RXD1 | I/O | ENET2 RMII receive data 1 | 102 |
|  | ENET2_RXD0 | I/O | ENET2 RMII receive data 0 | 101 |
|  | ENET2_CRS_DV | I/O | ENET2 RMII receive data enable | 100 |
|  | ENET2_TXD1 | O | ENET2 RMII transmit data 1 | 104 |
|  | ENET2_TXD0 | O | ENET2 RMII transmit data 0 | 99 |
|  | SNVS_TAMPER6 (ENET2_NINT) | I/O | ENET2 RMII interrupt | 35 |
| ENET1 | SNVS_TAMPER5 (ENET1_NINT) | I/O | ENET1 RMII interrupt | 40 |
|  | ENET1_RXER | I/O | ENET1 RMII frame error | 94 |
|  | ENET1_TX_CLK | O | ENET1 RMII reference clock | 88 |
|  | ENET1_TXEN | O | ENET1 RMII transmit enable | 89 |
|  | ENET1_TXD1 | O | ENET1 RMII transmit data 1 | 87 |
|  | ENET1_TXD0 | O | ENET1 RMII transmit data 0 | 92 |
|  | ENET1_CRS_DV | I/O | ENET1 RMII RX_EN/CRS signal | 91 |
|  | ENET1_RXD1 | I/O | ENET1 RMII receive data 1 | 93 |
|  | ENET1_RXD0 | I/O | ENET1 RMII receive data 0 | 90 |
|  | GPIO_7(ENET_MDC) | O | Ethernet management clock output | 96 |
|  | GPIO_6(ENET_MDIO) | I/O | Ethernet management data | 97 |

#### 2.7.13 USB Interface Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| USB1 | nUSB_OTG1_CHD | I | USB charging control | 50 |
|  | USB_OTG1_D+ | I/O | USB OTG1 data+ | 54 |
|  | USB_OTG1_D- | I/O | USB OTG1 data- | 53 |
|  | USB_OTG1_ID (GPIO_0) | I | USB OTG1 role detection | 64 |
| USB2 | USB_OTG2_D- | I/O | USB2 host data- | 48 |
|  | USB_OTG2_D+ | I/O | USB2 host data+ | 49 |
| USB power | VBUS_EN | O | USB 5 V supply enable | 138 |
|  | USB_OTG1_VBUS | I | USB OTG1 power | 52 |
|  | USB_OTG2_VBUS | I | USB2 host power | 47 |

#### 2.7.14 CSI Interface Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| CSI | CSI_PIXCLK | I | Digital camera pixel clock input | 10 |
|  | CSI_HSYNC | I | Digital camera horizontal sync input | 8 |
|  | CSI_MCLK | O | Digital camera master clock input | 7 |
|  | CSI_VSYNC | I | Digital camera vertical sync input | 9 |
|  | CSI_DAT0 | I | 8-bit digital camera data input 0 | 14 |
|  | CSI_DAT1 | I | 8-bit digital camera data input 1 | 17 |
|  | CSI_DAT2 | I | 8-bit digital camera data input 2 | 19 |
|  | CSI_DAT3 | I | 8-bit digital camera data input 3 | 20 |
|  | CSI_DAT4 | I | 8-bit digital camera data input 4 | 13 |
|  | CSI_DAT5 | I | 8-bit digital camera data input 5 | 15 |
|  | CSI_DAT6 | I | 8-bit digital camera data input 6 | 16 |
|  | CSI_DAT7 | I | 8-bit digital camera data input 7 | 18 |

#### 2.7.15 SD/MMC Interface Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| SD card | SD1_DATA0 | I/O | SD/MMC1 data signal 0 | 144 |
|  | SD1_DATA1 | I/O | SD/MMC1 data signal 1 | 143 |
|  | SD1_CLK | O | SD/MMC1 clock signal | 146 |
|  | SD1_CMD | I/O | SD/MMC1 command signal | 145 |
|  | SD1_DATA3 | I/O | SD/MMC1 data signal 3 | 141 |
|  | SD1_DATA2 | I/O | SD/MMC1 data signal 2 | 142 |

#### 2.7.16 Audio Interface Pins

| **Function** | **Signal Name** | **I/O** | **Default Function** | **Pin No.** |
| --- | --- | --- | --- | --- |
| Audio | AUD_IN(SNVS_TAMPER4) | O | Headphone detection, active low | 22 |
|  | SAI2_MCL(JTAG_TMS) | O | SAI2 audio interface master clock | 57 |
|  | SAI2_BCL(JTAG_TDI) | I/O | SAI2 audio interface bit clock | 59 |
|  | SAI2_SYN(JTAG_TDO) | I/O | SAI2 audio interface sync clock | 58 |
|  | SAI2_TX(JTAG_nTRST) | O | SAI2 transmit signal | 56 |
|  | SAI2_RXD(JTAG_TCK) | I | SAI2 receive signal | 61 |

### 2.8 SoM Hardware Design

The FETMX6ULx-S SoM integrates power supply, reset supervision, and memory circuitry into a compact module. A minimal system requires only a 5 V supply, a reset button, and boot configuration circuitry.

Refer to Chapter 7 for the minimal system schematic. Additional peripherals, such as a debug UART, are recommended to verify system startup. Add application-specific functions using the default SoM interface definitions provided by Forlinx.

For peripheral circuit design, see Section *3.5. OKMX6ULx-S Carrier Board Design*.

## 3. Forlinx Development Platform Overview

### 3.1 OKMX6ULx-S Development Board Interface Layout

The OKMX6ULx-S development platform connects the SoM to the carrier board using castellated pads. The main interfaces are shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1715775250363_fad200dc_61a5_4c40_ae6a_2dcd59548518.jpeg)

### 3.2 OKMX6ULx-S Development Board Dimensions

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1715775250756_3da74ffa_f849_4606_820e_74de3c675b77.png)

PCB dimensions: 190 mm × 130 mm.

Mounting holes: 180 mm × 120 mm spacing, 3 mm diameter.

PCB construction: 2-layer PCB, 1.6 mm thickness.

Supply voltage: 5 V DC.

### 3.3 Carrier Board Part Number Convention

ABC-D+IK:M

| Field | Description | Value | Meaning |
| --- | --- | --- | --- |
| A | Qualification grade | PC | Prototype sample |
| A | Qualification grade | Blank | Mass production |
| B | Product line | OK | Forlinx Embedded development board |
| C | CPU name | MX6ULL | i.MX6ULL |
| - | Separator | - | |
| D | Connection type | Cx | Board-to-board connector |
| + | Separator | + | Start of configuration fields |
| I | Operating temperature | C | 0 to 70 °C, commercial grade |
| K | PCB revision | 12 | V1.2 |
| K | PCB revision | xx | Vx.x |
| :M | Manufacturer internal identifier | :X | Internal use only; does not affect customer use. |

### 3.4 Carrier Board Interfaces

| Interface | Quantity | Specifications |
| --- | --- | --- |
| LCD | 1 | 24-bit RGB888; up to WXGA (1366 × 768) at 60 Hz |
| Camera | 1 | 8-bit parallel DVP; up to 5 megapixels; supports OV9650 |
| Audio | 1 | 1 microphone, 1 headphone, 2 speaker connections |
| USB Host | 3 | Expanded through a hub; USB 2.0 (up to 480 Mbps) |
| USB OTG | 1 | Standard Micro USB connector; USB 2.0 OTG (up to 480 Mbps) |
| Ethernet | 2 | 10/100 Mbps auto-negotiation; RJ45 |
| Wi-Fi | 1 | RL-UM02WBS-8723BU-V1.2; IEEE 802.11b/g/n, Bluetooth V2.1/V3.0/V4.0 |
| Bluetooth | 1 | |
| SD Card | 1 | SD, SDHC, and SDXC (UHS-I) |
| SDIO | 1 | 20-pin, 2 mm pitch connector; shared with the SD card interface |
| LED | 2 | |
| PWM | 1 | LCD backlight control |
| ADC | 4 | Resistive touchscreen |
| I2C | 2 | |
| CAN | 2 | CAN 2.0B; DG128-2P green terminal blocks |
| UART | 2 | Five-wire, 3.3 V; up to 5.0 Mbps each |
| Debug UART | 1 | RS-232; DB9 |
| JTAG Debug | 1 | |

**Note: The values in this table are based on the hardware design or theoretical processor specifications.**

### 3.5 OKMX6ULx-S Carrier Board Design

**Note: Components with the suffix `_NC` in their reference designators are not populated by default.**

#### 3.5.1 Carrier Board Power Supply

The carrier board receives 5 V DC through the DC-005 connector (CON10). The input passes through a resettable fuse, reverse-polarity protection diode, and overvoltage protection circuit to supply VDD_5V to the SoM. After the SoM powers on, PMIC_ON_REQ controls the MOSFET that switches VDD_5V to GEN_5V. The AMS1117-3.3 regulates VDD_5V to VDD_3V3.

When PMIC_ON_REQ is high, the MOSFET conducts, enabling GEN_5V and GEN_3V3 from VDD_5V and VDD_3V3, respectively.

When NVCC_CSI_EN is low, the MOSFET conducts and the XC6219 generates NVCC_CSI_IN from GEN_3V3 to power the processor camera circuitry.

This circuit ensures that the SoM powers on before the carrier board, preventing latch-up that could damage the CPU.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894746088_c4374931_0b06_4620_8136_7d7bd87dc212.png)

**Note:**

- **The OVP circuit may be omitted in custom designs if the power supply is stable.**

- **The carrier board supplies the SoM camera interface voltage (NVCC_CSI). Select the voltage according to the peripheral I/O level. For a 2.8 V camera, use the XC6219B282MR to supply 2.8 V to NVCC_CSI. For 3.3 V peripherals, supply NVCC_CSI directly from GEN_3V3 without the XC6219B282MR.**

- **The boot configuration DIP switch circuit is powered by GEN_3V3.**

#### 3.5.2 Power and Reset Buttons

K1, located at the upper-left corner of the carrier board, is the power button. Press and hold it to power on the board; press and hold it again to power off.

**Note: Leave ONOFF unconnected if unused.**

Pressing K2, the tactile switch at the upper-left corner of the development board, disables all SoM power supplies to perform a full-board power reset.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894752694_70afe2cc_c40c_48f5_a29b_0b1fceec2003.png)

#### 3.5.3 Boot Configuration

The i.MX6UL supports multiple programming and boot modes. At power-on or reset, it selects the mode according to the boot configuration pin states. The development board uses BOOT_MODE0, BOOT_MODE1, LCD_DATA3 through LCD_DATA7, and LCD_DATA11 for boot configuration.

BOOT_MODE0 and BOOT_MODE1 select the boot type.

| **BOOT_MODE[1：0]** | **BOOT  TYPE**              |
| ------------------- | --------------------------- |
| 00                  | Boot  From  Fuses           |
| 01                  | Serial  Downloader          |
| 10                  | Internal  Boot(Development) |
| 11                  | Reserved                    |

LCD_DATA3 through LCD_DATA7 and LCD_DATA11 select the boot device.

| **Boot Device** | **LCD_D7** | **LCD_D6** | **LCD_D5** | **LCD_D4** | **LCD_D3** | **LCD_D11**    |
| --------------- | ---------- | :--------- | ---------- | ---------- | ---------- | -------------- |
| Serial-ROM      | 0          | 0          | 1          | 1          | x          | x              |
| SD/eSD          | 0          | 1          | 0          | x          | x          | 0-SDHC11-SDHC2 |
| MMC/eMMC        | 0          | 1          | 1          | x          | x          |                |
| NAND            | 1          | 0          | x          | x          | x          | x              |

The carrier board SD card uses SDHC1, and the SoM eMMC uses SDHC2.

S1 is the boot configuration DIP switch. The upper position is ON; the lower position is OFF. The following settings select the programming or boot mode:

- **SD Card Programming:** Switches 3, 5, and 8 ON; switches 1, 2, 4, 6, and 7 OFF.

- **USB OTG Programming:** Switches 1 and 2 ON; all other positions are unrestricted.

- **eMMC Boot:** Switch 3 ON; switches 1, 2, 4, 5, 6, 7, and 8 OFF.

- **NAND Boot:** Switches 4, 5, and 8 ON; switches 1, 2, 3, 6, and 7 OFF.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894760489_13b343e9_1d75_4155_8457_ad329b7285ac.png)

**Note:**

- **LCD_DATA3, LCD_DATA4, LCD_DATA5, LCD_DATA6, LCD_DATA7, and LCD_DATA11 on the FETMX6ULL-S SoM are boot configuration pins. Do not use these pins as GPIOs even when LCD functionality is unused. Avoid using other LCD pins as GPIOs when sufficient GPIOs are available.**

- **Some LCD panels do not present high-impedance outputs at power-on and may affect boot pin levels. Install a buffer between the LCD and CPU, such as the SN74AVC16245. Refer to the LCD Interface section for the circuit design.**

- **LCD_DATA12 and LCD_DATA23 must not be high at power-on, as this prevents normal SoM startup. On NAND variants, LCD_DATA1 must not be pulled low at power-on.**

#### 3.5.4 Debug UART

The debug port is a three-wire RS-232 interface with a right-angle male DB9 connector for connection to a PC. Use a USB-to-serial adapter if the PC has no RS-232 port.

UART1 is a three-wire, 3.3 V debug UART exposed at P23. The MAX3232 (U7) converts the signals to RS-232 levels at the P13 DB9 connector.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894822454_5a8a3ad1_56b3_444d_a599_6d916f79d1df.png)

**Notes:**

- **Expose the debug UART in custom carrier board designs to facilitate debugging.**
- **UART1 is also exposed directly through the 20-pin, 2 mm pitch connector (P23). Its use as a general-purpose UART is not recommended. This requires removing U7 to eliminate its influence and modifying the software to configure UART1 as a general-purpose serial port.**

#### 3.5.5 General-Purpose UARTs

UART2 and UART3 are five-wire, 3.3 V serial interfaces exposed at P21 and P24, respectively. Forlinx adapter modules can convert these signals to RS-232 or RS-485 levels.

#### 3.5.6 CAN Interfaces

The carrier board provides two CAN interfaces through green DC128-5.0 terminal blocks P11 and P14. The circuit supports the TJA1040T, MC34901WEF, and MCP2551 CAN transceivers.

The TJA1040T is populated by default. Its 5 V RX output may affect the SoM 3.3 V supply. Resistor dividers R86/R90 and R73/R77 reduce the output to 3.3 V before it reaches CPU CAN1_RX and CAN2_RX, respectively. For either alternative transceiver, consult its datasheet and modify the circuit accordingly.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894827578_c25f091a_d078_4d06_8b52_ec14b8cb51c3.png)

#### 3.5.7 SD Card Slot

P1 is the SD card slot connected to CPU SDHC1. The DIP switch enables programming from an SD card. The interface supports SD, SDHC, and SDXC (UHS-I) cards. UHS-II and faster SDXC cards operate in UHS-I mode because UHS-II introduces additional data contacts.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894831917_1a1195ca_ddc2_434c_b94c_47d37060f31a.png)

#### 3.5.8 SDIO Interface

The SDIO interface shares SDHC1 with the SD card slot. It supports the Forlinx RTL8189ES SDIO Wi-Fi module and is exposed through the 20-pin, 2 mm pitch connector (P7).

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894834748_a76efd44_275a_4940_90a6_00b5f79e3254.png)

#### 3.5.9 RTC

The development board supports both the integrated CPU RTC and an external RTC chip. The external RTC is used by default because the integrated RTC consumes more power. Replace the factory CR2032 battery with the same type when depleted. VDD_COIN_3V supplies the CPU VDD_SNVS_IN power domain. Low battery charge or interference may destabilize this domain and compromise CPU stability. Evaluate the requirements and operating conditions of the application.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1732608826065_e950fdc9_d88a_4f93_9995_11f9d6c6a532.png)

#### 3.5.10 Wi-Fi and Bluetooth

The combined Wi-Fi and Bluetooth module is RTL8723DU1. Supported standards: IEEE 802.11b/g/n and Bluetooth V2.1/V4.2.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1732001429125_d98db2eb_68e7_47df_8bdd_9ec9bb423d02.png)

WIFI_EN controls the module power supply and is active low.

The antenna connector is located at the upper-right corner of the PCB top side. P3 is the antenna connector. The TVS diode DT1 is GESD1005H150CR10GPT.

#### 3.5.11 Digital Camera Interface

The CPU supports an 8-bit parallel DVP interface for cameras up to 5 megapixels. The carrier board exposes the interface through a 20-pin, 2.0 mm pitch connector (P12), supporting the Forlinx OV9650 camera module.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894849741_bdbcff81_8893_4d12_98d5_384099db170a.png)

#### 3.5.12 User LEDs

The development board provides two user LEDs, LED1 and LED2. Configure the corresponding pins as GPIOs. The LEDs are active low: a low output turns the LED on, and a high output turns it off.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894855199_01de4fac_7d2d_4780_94e3_04a34ff6c88f.png)

#### 3.5.13 Audio Interfaces

The development board provides an onboard microphone (U13) and a standard 3.5 mm stereo audio connector (P29). The onboard microphone is used by default. Inserting an external microphone into P29 automatically disconnects U13 and selects the external microphone for recording.

The integrated Class-D amplifier in the NAU88C22YG audio codec drives two 8 Ω speakers through white XH2.54-2P connectors P25 and P26, with a maximum output power of 1 W. To connect a higher-power external amplifier, take the signal from the headphone jack, not the speaker outputs.

**Note: The speaker outputs are driven by a Class-D amplifier, not a conventional analog amplifier.**

Connect one speaker to each connector. Do not share speaker wires or connect either speaker terminal to ground.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1732607878778_1dd054b9_894a_413f_8781_4f38015ffc7f.png)

#### 3.5.14 Dual Fast Ethernet Interfaces

The CPU supports up to two Fast Ethernet ports. Both carrier board interfaces connect to YT8512H PHYs over RMII and are exposed through RJ45 connectors P27 and P28. The FC62115BNL connectors include isolation transformers.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1732608124681_f03d180a_f02f_4e7e_8e9a_627b4c320482.png)

**Note: Provide a continuous ground plane for the PHY in the PCB layout.**

#### 3.5.15 USB Host Interfaces

The CPU supports two USB 2.0 interfaces. The development board expands USB_OTG2 into four ports using the FE1.1s-BQFN24BT USB hub. Three ports connect to USB 2.0 host connectors P17, P18, and P19 for peripherals such as mice, 4G modules, and Wi-Fi devices. The fourth connects to the onboard Wi-Fi and Bluetooth module.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1732608318650_001d270f_0dec_4978_a462_502a69fec093.png)

#### 3.5.16 JTAG Debug Interface

The JTAG connector (P8) supports debugging of the i.MX6UL using a debug probe.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894875598_2ec83143_a71b_4739_906a_2e7735f9a3ae.png)

**Note: The JTAG and I2S audio interfaces share pins. Remove R48, R49, R51, R52, and R53 before using JTAG.**

#### 3.5.17 LCD Interface

The CPU supports a 24-bit parallel RGB888 LCD interface with resolutions up to WXGA (1366 × 768) at 60 Hz. The development board provides a general-purpose display interface through a 54-pin, 0.5 mm pitch FPC connector (P16), compatible with Forlinx resistive and capacitive touchscreen displays of various sizes. The interface uses 24-bit RGB888 wiring.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894883379_e78a39ec_d3e7_4711_ae54_2d80fbba5f33.png)

**Notes:**

- **When resistive touch is unused, the four resistive touch pins can serve as GPIOs. They are exposed at the I2C, UART1, UART2, and UART3 connectors, respectively.**

- **When used as ADC inputs, these pins support a 0–3.3 V sampling range and a maximum sampling rate of 1 MS/s.**

- **Install a buffer between the LCD and CPU to prevent non-high-impedance LCD pin states at power-on from interfering with board startup. The recommended device is SN74AVC16245.**

- **LCD_DATA23 and LCD_DATA12 must not be high at power-on, as this prevents normal SoM startup.**

#### 3.5.18 USB OTG Interface

USB On-The-Go (OTG) allows a device such as the i.MX6 to operate in either host or device mode. When connected to a PC, the i.MX6 operates as a USB device and does not supply power to the OTG port. When connected to a USB flash drive, it operates as a host and supplies power to the peripheral.

In the schematic, P22 is the Micro USB connector. Its ID pin (pin 4) determines the USB role. Two P-channel MOSFETs form a switch that supplies GEN_5V to the connector. VBUS_EN controls the switch and shares the LCD horizontal synchronization signal. Because most LCD panels operate in DE mode without horizontal or vertical synchronization signals, the horizontal synchronization pin is configured as the OTG power enable. A high VBUS_EN enables the switch; a low level disables it.

When a host such as a PC is connected, the ID pin in the Micro USB plug is floating. R26 pulls USB_OTG1_ID up to GEN_3.3V, which the CPU detects as high. The PC supplies 5 V to pin 1 and USB_OTG1_VBUS, and the i.MX6UL operates in device mode. The CPU drives VBUS_EN low, turning off both P-channel MOSFETs and isolating the host 5 V supply from GEN_5V to prevent contention.

When a peripheral such as a USB flash drive is connected, the ID pin in the Micro USB plug is grounded. The CPU detects USB_OTG1_ID as low, configures the i.MX6UL for host mode, and drives VBUS_EN high. Both P-channel MOSFETs conduct, supplying the peripheral from GEN_5V.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894890614_83f489f9_6ab9_40b4_8d6f_399c7cf54d5b.png)

For host-only operation, the circuit can be simplified as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894894080_2c60a34d_86cf_48b4_b3c4_6147e9a8d5b8.png)

For device-only operation, the circuit can be simplified as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894896675_344172ae_017a_42e5_b9b7_43ed8e43e372.png)

#### 3.5.19 Serial-to-Parallel Conversion Circuit

To expand the limited number of GPIOs exposed by the SoM, the development board uses an SN74HC595 serial-in, parallel-out shift register.

The circuit uses four pins to provide eight GPIO outputs for functions including Ethernet PHY reset, Wi-Fi power control, camera power control, and LCD backlight control.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721894900517_0853ea73_2bf3_40a0_87a1_0872e07b196a.png)

## 4. Connector Dimensions

Refer to the supplied DXF files for detailed dimensions.

The following figure identifies the pin numbers of the carrier board castellated pad footprint.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1777080775025_cbcd321f_afb9_4c58_b82d_0c9b26f5506d.png)

The following figure shows the dimensions of the carrier board castellated pad footprint.

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1777080802510_9929a476_75a7_4d1b_895b_f911053013d5.png)

## 5. Hardware Design Guidelines

### 5.1 Boot Configuration

The i.MX6ULL supports multiple programming and boot modes selected by the boot configuration pin states at power-on or reset.

Include boot configuration circuitry in custom carrier board designs. Refer to the carrier board schematic and the Boot Configuration section. If both SD card programming and eMMC boot are required, provide control of LCD_DATA11. Otherwise, LCD_DATA11 may be tied to a fixed logic level as required.

### 5.2 PMIC_ON_REQ Drive Capability

The carrier board GEN_5V and GEN_3.3V supplies are controlled by PMIC_ON_REQ. Its limited current drive capability requires a voltage-controlled switching device. The development board uses an AO3416 N-channel MOSFET. A gate pull-down resistor is required to ensure turn-off. On the i.MX6ULL SoM, PMIC_ON_REQ drives a DC-DC converter enable input (logic high: 1.2 V minimum; logic low: 0.4 V maximum). The CPU provides an internal 100 kΩ pull-up on PMIC_ON_REQ. Select suitable divider resistors according to the switching device datasheet to ensure the required turn-on voltage.

### 5.3 I2C Bus Pull-Up Resistors

Provide pull-up resistors on the I2C bus in custom carrier board designs to ensure proper device operation. Both I2C buses on the carrier board are pulled up to 3.3 V through 1.5 kΩ resistors.

### 5.4 USB1-1 Error

Connect USB_OTG1_VBUS and USB_OTG2_VBUS to 5 V when using the USB interfaces to prevent errors. On the carrier board, both pins are connected to GEN_5V through 0 Ω resistors.

### 5.5 CAN Transceiver RX Output Level

The default TJA1040T CAN transceiver has a 5 V RX output, whereas the CPU input operates at 3.3 V. Use a resistor divider between the RX output and ground before connecting it to the CPU to avoid affecting the internal 3.3 V supply.

### 5.6 SDIO Interface Design

Place a series resistor on the SD card clock line for impedance matching. Apply controlled-impedance and length-matched routing to the SD card signals to ensure card detection. Provide pull-up resistors to prevent the bus from floating.

### 5.7 USB Backfeed Prevention

Refer to the USB OTG Interface section for circuitry that prevents a PC from powering an unpowered development board through the Micro USB cable.

### 5.8 Unused Pins
Leave unused pins unconnected.
### 5.9 LCD Synchronization Signal Configuration

If the LCD requires horizontal and vertical synchronization signals, populate R174 and R175 with 0603 0 Ω resistors and remove R131.

After this modification, the USB OTG interface supports device mode only.

### 5.10 VDD_COIN_3V Pin Design

Forlinx does not recommend powering VDD_COIN_3V from a battery. Battery operation may prevent the SoM from powering on, leaving the power indicator off and the system unable to boot. VDD_COIN_3V supplies the CPU VDD_SNVS_IN power domain. Low battery charge or interference may destabilize this domain, causing the CPU to enter the OFF state and preventing startup. To recover, remove the RTC battery, allow the power supplies to discharge fully, and power on again. Alternatively, briefly ground ONOFF before powering on again to determine whether this is the cause without removing the battery.
### 5.11 SoM High-Temperature Operation
The current CPU thermal limits are 85 °C junction temperature for throttling and 105 °C junction temperature for restart or shutdown. Passing the Forlinx 85 °C ambient temperature test requires modifying the CPU thermal limits, but prolonged operation under these conditions reduces CPU service life. For high-ambient-temperature applications, Forlinx strongly recommends improved hardware thermal design or software adjustments to the junction temperature limits, subject to the user's own risk assessment. Otherwise, when the CPU reaches 105 °C and enters POWERDOWN, recovery requires an extended power-off period or manual operation of the power button. This may present significant risks and inconvenience in unattended installations.

## 6. Measured Development Board Current Consumption Under Linux

| No. | Test Condition | Supply Voltage (V) | Peak Current (mA) | Steady-State Current (mA) |
| --- | --- | --- | --- | --- |
| 1 | No display; idle | 5±5% | - | 258 |
| 2 | 4.3-inch display; idle | 5±5% | - | 287 |
| 3 | 7-inch display; idle | 5±5% | - | 327 |
| 4 | 4.3-inch display; video playback; 100% CPU utilization | 5±5% | 495 | 440 |
| 5 | 7-inch display; video playback; 100% CPU utilization | 5±5% | 735 | 690 |

**Notes:**

- **Peak current: Maximum current during startup.**
- **Steady-state current: Current measured at the startup screen after boot.**

## 7. Minimal System Schematic

![Image](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-hardware-manual-en/1721895351620_2ba716ef_17c7_4b93_af23_fb36d6bfb1f3.png)

**Note:**

- **Include the debug serial interface in custom carrier board designs.**
- **Include the DIP switch circuit for system programming.**
- **Observe the power-on sequence to prevent CPU damage caused by latch-up. See Section 3.5.1, Carrier Board Power Supply.**
