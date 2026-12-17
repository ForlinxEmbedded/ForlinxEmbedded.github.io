# User's Hardware Manual_V1.0

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Intended Readers

This manual is intended for hardware development engineers and system integration engineers working with the OK3588-UP5 platform.

## Application Scope

This hardware manual applies to the Forlinx OK3588-UP5 development board and FET3588-UP5 V1.1 or later SoMs.

## Revision History

| **Date** | **Manual Version** | **SoM Version** | **Carrier Board Version** | **Revision History** |
| :--------: | :----------------: | :-------------: | :-----------------------: | :--------------: |
| 10/12/2026 | V1.0 | V1.1 | V1.2 and later | Initial release |

## Overview

This manual describes the hardware architecture, interface resources, carrier board circuit design, mechanical design, and power consumption of the OK3588-UP5 development board. For pin assignments, multiplexing, and hardware troubleshooting, refer to the UP5 Platform Pin Function and Multiplexing Reference Table provided by Forlinx. For interface testing and software configuration, refer to the corresponding OK3588-UP5 Linux User Manual.

This manual consists of four chapters:
- Chapter 1 introduces the RK3588 processor architecture, performance, and target applications.
- Chapter 2 describes the SoM interface resources, pin definitions, and hardware design guidelines.
- Chapter 3 details the development board interfaces, carrier board circuit design, and design requirements.
- Chapter 4 provides mechanical drawings, hardware design guidelines, and power consumption data.

Notes on symbols and formats used in this manual:

| **Format** | **Meaning** |
| :---: | --- |
| **Note** | Note or information that requires special attention, be sure to read carefully |
| 📚 | Relevant notes on the test chapters |
| 🛤️ | Indicates a relevant path |

## 1. RK3588 Processor Overview

The RK3588 is a general-purpose Arm-based SoC with a big.LITTLE CPU architecture comprising four Cortex-A76 and four Cortex-A55 cores. Its Mali-G610 MP4 GPU supports OpenGL ES 1.1, 2.0, and 3.2, OpenCL up to 2.2, and Vulkan 1.2. A dedicated 2D graphics engine with an MMU accelerates display operations. The 6 TOPS NPU supports on-device AI inference and video analytics. Hardware video processing supports H.265 and VP9 decoding at up to 8K @ 60 fps, H.264 decoding at up to 8K @ 30 fps, AV1 decoding at up to 4K @ 60 fps, and H.264/H.265 encoding at up to 8K @ 30 fps. The SoC also integrates a JPEG codec and dedicated image pre- and post-processing engines.

The RK3588 integrates a hardware image signal processor (ISP) supporting up to 48 megapixels, with accelerators for HDR, 3A, LSC, 3DNR, 2DNR, sharpening, dehazing, fisheye correction, and gamma correction. The Rockchip NPU supports mixed-precision INT4, INT8, INT16, and FP16 computation and model conversion from frameworks such as TensorFlow, MXNet, PyTorch, and Caffe. A four-channel external memory interface supports LPDDR4, LPDDR4X, and LPDDR5.

Target Applications:

- Digital signage terminals
- Intelligent cockpits
- Smart large-screen displays
- AR/VR
- Edge computing
- High-end industrial PCs (IPCs)
- Smart network video recorders (NVRs)
- High-end tablets
- Arm-based PCs

**RK3588 Application Processor Block Diagram**

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-0.png)

## 2. FET3588-UP5 SoM

### 2.1 FET3588-UP5 SoM Appearance

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-1.png)

**Front View**

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-2.png)

**Rear View**

### 2.2 FET3588-UP5 SoM Dimensions

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-3.png)

Unit: mm

Dimensions: 50 mm × 50 mm; tolerance: ±0.13 mm. For detailed dimensions, refer to the DXF mechanical drawing in the supplied documentation.

PCB construction: 1.6 mm thick, 10 layers, with an ENIG finish.

The SoM uses a 624-pin LGA package with a 1.25 mm pin pitch.

See the appendix for the connector dimension drawing.

### 2.3 Performance Parameters

#### 2.3.1 System Frequency

| **Parameter** | **Min.** | **Typ.** | **Max.** | **Unit** | **Description** |
| :---: | :---: | --- | --- | --- | :---: |
| Arm® Cortex®-A76 | - | - | 1600 | MHz | - |
| Arm® Cortex®-A55 | - | - | 1300 | MHz |  |
| Arm® Cortex®-M0 | - | - | - | - | - |

#### 2.3.2 Power Supply Parameters

| **Parameter** | **Pin Label** | **Min.** | **Typ.** | **Max.** | **Unit** | **Description** |
| :---: | :---: | :---: | --- | --- | --- | :---: |
| Main power supply voltage | 12 V | 5 | 12 | 13 | V | - |

#### 2.3.3 Operating Environment

| **Parameter** | **Condition** | **Min.** | **Typ.** | **Max.** | **Unit** | **Description** |
| :---: | --- | :---: | --- | --- | --- | :---: |
| Operating temperature | Operating environment | 0 | 25 | +80 | °C | Commercial grade |
| | Storage environment | -40 | 25 | +125 | °C |  |
| | Operating environment | -40 | 25 | +85 | °C | Industrial grade |
| | Storage environment | -40 | 25 | +125 | °C |  |
| Humidity | Operating environment | 10 | - | 90 | % RH | No condensation |
| | Storage environment | 5 | - | 95 | % RH |  |

#### 2.3.4 SoM Interface Data Rates

| **Parameter** | **Min.** | **Typ.** | **Max.** | **Unit** | **Description** |
| :---: | :---: | --- | --- | --- | :---: |
| UART data rate | - | 115200 | 4M | bps | - |
| SPI clock frequency | - | - | 50 | MHz | - |
| I2C data rate | - | 100 | 400 | kbps | - |
| USB 3.0 interface speed | - | - | 5 | Gbps | - |
| USB 2.0 interface speed | - | - | 480 | Mbps | - |
| CAN data rate | - | - | 1 | Mbps | - |
| PCIe 2.1 | - | - | 5 | Gbps | - |
| PCIe 3.0 | - | - | 8 | Gbps | - |

#### 2.3.5 ESD Characteristics

| **Parameter** | **Min.** | **Max.** | **Unit** | **Scope of Application** |
| :---: | :---: | --- | :---: | :---: |
| ESD HBM (ESDA/JEDEC JS-001-2017) | -2000 | 2000 | V | All exposed signals of the SoM |
| ESD CDM (ESDA/JEDEC JS-002-2018) | -250 | 250 | V | All exposed signals of the SoM |

**Note:**

- **Rockchip provides these ESD ratings.**

- **All exposed SoM signals are ESD-sensitive. Implement ESD protection on carrier board interfaces and observe ESD handling requirements during transport, assembly, and operation.**

### 2.4 Interface Resources

#### 2.4.1 FET3588x-UP5 SoM Interface Resources

| **Function** | **Quantity** | **Parameter** |
| :---: | :---: | --- |
| MIPI CSI DPHY | 4 | One 4-channel MIPI DPHY V1.2, up to 2.5 Gbps per lane<br>Three 2-channel MIPI DPHY V1.2, up to 2.5 Gbps per lane<br>Every two 2-lane DPHYs can be merged into one 4-lane DPHY for a parallel display interface,<br />supporting a maximum resolution of WUXGA (1920 x 1200 @ 60 fps, 165 MHz pixel clock) |
| HDMI RX | 1 | Supports 3.4–6 Gbps (HDMI 2.0)<br>Supports 250 Mbps–3.4 Gbps (HDMI 1.4)<br>Supports HDCP 2.3 and HDCP 1.4 |
| HDMI/eDP TX | 2 | Supports 2 HDMI/eDP TX combo interfaces (HDMI and eDP cannot work simultaneously), each supporting x1, x2 and x4 configurations<br>HDMI supports 7680x4320 @ 60 Hz resolution and 3, 6, 8, 10, 12 Gbps bandwidth, supporting HDCP 2.3<br>EDP supports 4K @ 60 Hz resolution and 1.62 Gbps, 2.7 Gbps and 5.4 Gbps bandwidth, supporting HDCP 1.3 |
| MIPI DSI | 2 | Supports 2 MIPI DPHY 2.0 or CPHY 1.1, with resolution up to 4K @ 60 Hz<br>Supports dual MIPI display in left/right mode and RGB/YUV formats (up to 10-bit) |
| I2S | 1 | I2S0 supports up to 8 transmit channels or 8 receive paths<br>Audio resolution from 16-bit to 32-bit<br>Sampling rate up to 192 kHz<br>Provides master and slave modes, software configurable<br>Supports 3 I2S formats (normal, left-justified, right-justified)<br>Supports 4 PCM formats (early, late1, late2, late3)<br>Supports serial audio data transmission in TDM normal mode, 1/2-cycle left-shift mode, <br />1-cycle left-shift mode, 2-cycle left-shift mode and right-shift mode<br>I2S, PCM and TDM modes cannot be used simultaneously |
| Ethernet | 2 | 2 GMACs, accessible via RGMII / RMII interfaces<br>Supports 10/100/1000 Mbps data rate |
| USB 3.1 Gen1 | 3 | USB 3.1 Gen1 data rate up to 5 Gbps<br>2 USB 3.1 OTGs shared with DP TX (USB3OTG_0 and USB3OTG_1)<br>USB3OTG_0 and USB3OTG_1 support USB Type-C and DP Alt<br>One USB 3.1 Host shared with PIPE PHY2 (USB3OTG_2) |
| PCIe 2.0 | 2 | PCIe 2.0 interface supports 1 lane, up to 5 Gbps data rate |
| PCIe 3.0 | 2 | Supports RC and EP, up to 8 Gbps data rate<br>Supports 4 combinations: 1x x4, 2x x2 |
| SDMMC | 1 | integrates one SDMMC controller and one SDIO controller, both supporting SDIO 3.0 protocol and MMC v4.51 protocol |
| SDIO | 1 |  |
| SPI | 2 | each controller supports two chip-select outputs<br>Supports serial master and serial slave modes, software configurable |
| I2C | 4 | Supports 7-bit and 10-bit address modes<br>Standard mode data rate up to 100 kbps, fast mode up to 400 kbps |
| UART | 4 | Two internal 64-bit FIFOs, which can be used for TX and RX respectively<br>Supports 5-bit, 6-bit, 7-bit and 8-bit serial data transmission/reception, baud rate up to 4 Mbps<br>2 UARTs support automatic flow control<br>Two support RS485 |
| PWM | 2 | Supports up to 2 on-chip PWMs with interrupt-based operation and capture mode |
| ADC | 7 | Supports 7-channel 12-bit single-ended input SAR-ADC, sampling rate up to 1 MS/s |

**Note: The functions of the UP5 RESERVE area vary by platform. Refer to the Pin Multiplexing Reference Table as needed.**

#### 2.4.2 FET3588x-UP5 CPU Interface Resources

| **Function** | **Quantity** | **Parameter** |
| :---: | :---: | --- |
| MIPI DC PHY   (DPHY/CPHY) <sup>*1</sup> | 2 | Supports DPHY or CPHY<br>4-channel MIPI DPHY V1.2, up to 2.5 Gbps per lane<br>3-channel MIPI CPHY V1.1, up to 2.5 Gbps per lane |
| MIPI CSI DPHY<sup>*1</sup> | 4 | 2-channel MIPI DPHY V1.2, up to 2.5 Gbps per lane<br>Every two 2-lane DPHYs can be merged into one 4-lane DPHY for a parallel display interface, <br />supporting a maximum resolution of WUXGA (1920 x 1200 @ 60 fps, 165 MHz pixel clock) |
| DVP | 1 | 8/10/12/16-bit standard DVP interface, up to 150 MHz data input<br>Supports BT.601/BT.656 and BT.1120 VI interfaces |
| HDMI RX | 1 | Supports 3.4–6 Gbps (HDMI 2.0)<br>Supports 250 Mbps–3.4 Gbps (HDMI 1.4b)<br>Supports HDCP 2.3 and HDCP 1.4 |
| HDMI/eDP TX | ≤2 | Supports 2 HDMI/eDP TX combo interfaces (HDMI and eDP cannot work simultaneously), each supporting x1, x2 and x4 configurations<br>HDMI supports 7680x4320 @ 60 Hz resolution and 3, 6, 8, 10, 12 Gbps bandwidth, supporting HDCP 2.3<br>EDP supports 4K @ 60 Hz resolution and 1.62 Gbps, 2.7 Gbps and 5.4 Gbps bandwidth, supporting HDCP 1.3 |
| DP TX | 2 | Supports 2 DP TX 1.4a interfaces, which can connect to USB 3.1 Gen1, supporting 1/2/4 lanes<br>Resolution up to 7680x4320 @ 30 Hz<br>Supports DP Alt mode over USB Type-C |
| MIPI DSI | 2 | Supports 2 MIPI DPHY 2.0 or CPHY 1.1, with resolution up to 4K @ 60 Hz<br>Supports dual MIPI display in left/right mode and RGB/YUV formats (up to 10-bit) |
| BT.1120 Output | 1 | Supports RGB format (up to 8-bit), data rate up to 150 MHz<br>Resolution up to 1920x1080 @ 60 Hz |
| I2S | ≤4 | I2S0 supports up to 8 transmit channels or 8 receive paths<br>Audio resolution from 16-bit to 32-bit<br>Sampling rate up to 192 kHz<br>Provides master and slave modes, software configurable<br>Supports 3 I2S formats (normal, left-justified, right-justified)<br>Supports 4 PCM formats (early, late1, late2, late3)<br>Supports serial audio data transmission in TDM normal mode, 1/2-cycle left-shift mode,<br />1-cycle left-shift mode, 2-cycle left-shift mode and right-shift mode<br>I2S, PCM and TDM modes cannot be used simultaneously |
| SPDIF | 2 | Supports 2x 16-bit audio data storage<br>Supports bi-phase stereo output |
| PDM | 2 | up to 8 channels, audio resolution from 16 to 24 bits, sampling rate up to 192 kHz<br>Supports PDM master receive mode |
| DSM PWM | 1 | converts audio PCM data through direct bitstream digital encoding into a 1-bit signal data stream<br>The output digital signal can be filtered to obtain the audio signal |
| Ethernet | 2 | 2 GMACs, accessible via RGMII / RMII interfaces<br>Supports 10/100/1000 Mbps data rate |
| USB 3.1 Gen1<sup>*2</sup> | 3 | USB 3.1 Gen1 data rate up to 5 Gbps<br>2 USB 3.1 OTGs shared with DP TX (USB3OTG_0 and USB3OTG_1)<br>USB3OTG_0 and USB3OTG_1 support USB Type-C and DP Alt<br>One USB 3.1 Host shared with PIPE PHY2 (USB3OTG_2) |
| USB 2.0 Host | 2 | Supports two USB 2.0 Hosts |
| PCIe 2.0<sup>*2</sup> | ≤3 | each PCIe 2.0 interface supports 1 lane, up to 5 Gbps data rate |
| PCIe 3.0<sup>*2</sup> | ≤4 | Supports RC and EP, up to 8 Gbps data rate<br>Supports 4 combinations: 1x x4, 2x x2, 4x x1, 1x x2 + 2x x1 |
| SDMMC | 1 | Integrates one SDMMC controller and one SDIO controller, both supporting SDIO 3.0 protocol and MMC v4.51 protocol |
| SDIO | 1 |  |
| SPI | ≤5 | Each controller supports two chip-select outputs<br>Supports serial master and serial slave modes, software configurable |
| I2C | ≤9 | Supports 7-bit and 10-bit address modes<br>Standard mode data rate up to 100 kbps, fast mode up to 400 kbps |
| UART | ≤10 | Two internal 64-bit FIFOs, which can be used for TX and RX respectively<br>Supports 5-bit, 6-bit, 7-bit and 8-bit serial data transmission/reception, baud rate up to 4 Mbps<br>All 10 UARTs support automatic flow control mode |
| SATA<sup>*2</sup> | ≤3 | integrates 3 SATA 3.0 controllers, sharing PIPE PHY0/1/2 with PCIe and the USB3_HOST2 controller<br>Supports eSATA, up to 6 Gbps data rate |
| PWM | ≤16 | Supports up to 16 on-chip PWMs with interrupt-based operation and capture mode |
| ADC | ≤8 | Supports 8-channel 12-bit single-ended input SAR-ADC, sampling rate up to 1 MS/s |

**Note:**

- **The listed interface counts represent hardware design limits or theoretical CPU maximums. Most pins are multiplexed. Refer to the pin multiplexing table for valid configurations.**
- **Supported MIPI camera configurations:**
  - **2 MIPI DCPHY + 4 × 2-lane MIPI CSI DPHY**
  - **2 MIPI DCPHY + 1 × 4-lane MIPI CSI DPHY**
  - **2 MIPI DCPHY + 2 × 4-lane MIPI CSI DPHY**
- **Some USB 3.1, PCIe 2.0, and SATA 3.0 interfaces share multiplexed resources. See Sections 3.5.16–3.5.18 for details.**

### 2.5 FET3588x-UP5 SoM Pin Definitions

#### 2.5.1 FET3588x-UP5 SoM Pin Layout

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-4.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-5.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-6.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-7.png)

#### 2.5.2 FET3588x-UP5 SoM Pin Function Descriptions

**Note:**

**Num — SoM connector pin number**

**Ball — CPU ball identifier**

**GPIO — CPU GPIO identifier**

**Vol — Pin signal voltage**

**Note:**

**Signal name — SoM connector net name**

**Pin description — Description of the SoM pin signal**

**SYSTEM**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| VCC12V1 | VCC12V | 2 | - | - | 12 V | Power input |
| VCC12V2 | VCC12V | 3 | - | - | 12 V | Power input |
| VCC12V3 | VCC12V | 4 | - | - | 12 V | Power input |
| VCC12V4 | VCC12V | 623 | - | - | 12 V | Power input |
| VCC12V5 | VCC12V | 624 | - | - | 12 V | Power input |
| LED | LED | 620 | - | - | 3.3 V | SoM heartbeat signal output |
| EXTP_EN | Carry_Board_PEN | 145 | - | - | 3.3 V | Carrier board power enable |
| STANDBY | STANDBY | 144 | T29 | GPIO0_C6_u | 3.3 V | Low-power function pin |
| nRESET | RESET_L | 140 | M31 | - | 1.8 V | SoM reset pin |
| WAKEUP | NC | - | - | - | - | - |
| PWRON | PWRON_L | 141 | - | - | - | Power on/off signal |
| BOOT0/BOOT1 | NC | - | - | - | - | - |
| FORCE_USBLOAD | BOOT_SARADC_IN0 | 139 | AM16 | - | - | USB download |
| POR_B | RESET_L | 143 | - | - | 1.8 V | JTAG reset |
| UART_DEBUG_A_TX | UART2_TX_M0_DEBUG | 80 | P29 | GPIO0_B5_d | 3.3 V | Debug UART transmit |
| UART_DEBUG_A_RX | UART2_RX_M0_DEBUG | 79 | R29 | GPIO0_B6_d | 3.3 V | Debug UART receive |
| DEBUG_M | NC | - | - | - | - | - |
| DEBUG_D | NC | - | - | - | - | - |
| JTAG | NC | - | - | - | - | - |

**I2C**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| I2C_A_SCL | I2C2_SCL_M0 | 147 | T28 | GPIO0_B7_d | 3.3 V | I2C2 serial clock signal |
| I2C_A_SDA | I2C2_SDA_M0 | 148 | T31 | GPIO0_C0_d | 3.3 V | I2C2 serial data signal |
| I2C_B_SCL | I2C4_SCL_M2 | 320 | P30 | GPIO0_C5_u | 3.3 V | I2C4 serial clock signal |
| I2C_B_SDA | I2C4_SDA_M2 | 321 | R30 | GPIO0_C4_d | 3.3 V | I2C4 serial data signal |
| I2C_C_SCL | I2C6_SCL_M0 | 76 | W31 | GPIO0_D0_d | 3.3 V | I2C6 serial clock signal |
| I2C_C_SDA | I2C6_SDA_M0 | 77 | V31 | GPIO0_C7_d | 3.3 V | I2C6 serial data signal |
| I2C_D_SCL | I2C3_SCL_M0 | 144 | G27 | GPIO1_C1_z | 3.3 V | I2C3 serial clock signal |
| I2C_D_SDA | I2C3_SDA_M0 | 115 | G29 | GPIO1_C0_z | 3.3 V | I2C3 serial data signal |

**ADC**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| LRADC | SARADC_VIN1 | 135 | AL16 | - | 1.8 V | General-purpose ADC |
| GPADC_A | SARADC_VIN2 | 132 | AK16 | - | 1.8 V | General-purpose ADC |
| GPADC_B | SARADC_VIN3 | 133 | AN17 | - | 1.8 V | General-purpose ADC |
| GPADC_C | SARADC_VIN4 | 134 | AM17 | - | 1.8 V | General-purpose ADC |

**AUDIO**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| I2S_MCLK | I2S0_MCLK | 108 | F30 | GPIO1_C2_d | 1.8 V | I2S master clock |
| I2S_DOUT | I2S0_SDO0 | 109 | E29 | GPIO1_C7_d | 1.8 V | I2S data output |
| I2S_DIN | I2S0_SDI0 | 110 | D28 | GPIO1_D4_d | 1.8 V | I2S data input |
| I2S_BCLK | I2S0_SCLK | 111 | E31 | GPIO1_C3_d | 1.8 V | I2S bit clock |
| I2S_LRCK | I2S0_LRCK | 112 | D30 | GPIO1_C5_d | 1.8 V | I2S transmit frame clock |
| Native HP | NC | - | - | - | - | - |
| Native MIC | NC | - | - | - | - | - |
| Native SPKOUT_L | NC | - | - | - | - | - |
| Native SPKOUT_R | NC | - | - | - | - | - |

**DISPLAY**

**HDMI_TX**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| HDMI_TX_HPD | HDMI_TX0_HPD_M0 | 163 | B26 | GPIO1_A5_d | 3.3 V | HDMI transmit link detection |
| HDMI_TX_CEC | HDMI_TX0_CEC_M0 | 164 | AK24 | GPIO4_C1_d | 3.3 V | HDMI CEC signal |
| HDMI_TX_ON_H | HDMI_TX_ON_H | 417 | AG26 | GPIO3_C6_u | 3.3 V | HDMI0_TX enable signal |
| HDMI_TX_I2C_SCL | HDMI_TX0_SCL_M0 | 533 | AJ28 | GPIO4_B7_u | 3.3 V | HDMI serial clock |
| HDMI_TX_I2C_SDA | HDMI_TX0_SDA_M0 | 532 | AJ25 | GPIO4_C0_u | 3.3 V | HDMI serial data |
| HDMI_TX_SBD_P | HDMI0_TX_SBDP | 295 | AG2 | - | - | HDMI SBD signal + |
| HDMI_TX_SBD_N | HDMI0_TX_SBDN | 294 | AG1 | - | - | HDMI SBD signal - |
| HDMI_TX_CLK_P | HDMI0_TX3P_PORT | 420 | AH3 | - | - | HDMI differential signal 3+ |
| HDMI_TX_CLK_N | HDMI0_TX3N_PORT | 419 | AH2 | - | - | HDMI differential signal 3- |
| HDMI_TX_D0_P | HDMI0_TX0P_PORT | 167 | AJ2 | - | - | HDMI differential signal 0+ |
| HDMI_TX_D0_N | HDMI0_TX0N_PORT | 166 | AJ1 | - | - | HDMI differential signal 0- |
| HDMI_TX_D1_P | HDMI0_TX1P_PORT | 536 | AK3 | - | - | HDMI differential signal 1+ |
| HDMI_TX_D1_N | HDMI0_TX1N_PORT | 535 | AK2 | - | - | HDMI differential signal 1- |
| HDMI_TX_D2_P | HDMI0_TX2P_PORT | 298 | AL2 | - | - | HDMI differential signal 2+ |
| HDMI_TX_D2_N | HDMI0_TX2N_PORT | 297 | AL1 | - | - | HDMI differential signal 2- |

**HDMI_RX**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| HDMI_RX_HPDOUT | HDMI_RX_HPDOUT_M2 | 422 | E26 | GPIO1_B6_u | 3.3 V | HDMI receive link detection |
| HDMI_RX_CEC | HDMI_RX_CEC_M2 | 423 | E27 | GPIO1_B7_u | 3.3 V | HDMI RX CEC signal |
| HDMI_RX_DET_L | GPIO1_D5 | 541 | G26 | GPIO1_D5_d | 1.8 V | HDMI RX insertion detection |
| HDMI_RX_I2C_SCL | HDMI_RX_SCL_M2 | 170 | F24 | GPIO1_D6_u | 3.3 V | HDMI serial clock |
| HDMI_RX_I2C_SDA | HDMI_RX_SDA_M2 | 169 | F25 | GPIO1_D7_u | 3.3 V | HDMI serial data |
| HDMI_RX_SBD_P | - | - | - | - | - | - |
| HDMI_RX_SBD_N | - | - | - | - | - | - |
| HDMI_RX_CLK_P | HDMI_RX_CLKP | 301 | AF6 | - | - | HDMI differential clock signal + |
| HDMI_RX_CLK_N | HDMI_RX_CLKN | 300 | AF5 | - | - | HDMI differential clock signal - |
| HDMI_RX_D0_P | HDMI_RX_D0P | 426 | AG5 | - | - | HDMI receive differential signal 0+ |
| HDMI_RX_D0_N | HDMI_RX_D0N | 425 | AG4 | - | - | HDMI receive differential signal 0- |
| HDMI_RX_D1_P | HDMI_RX_D1P | 173 | AH6 | - | - | HDMI receive differential signal 1+ |
| HDMI_RX_D1_N | HDMI_RX_D1N | 172 | AH5 | - | - | HDMI receive differential signal 1- |
| HDMI_RX_D2_P | HDMI_RX_D2P | 304 | AJ5 | - | - | HDMI receive differential signal 2+ |
| HDMI_RX_D2_N | HDMI_RX_D2N | 303 | AJ4 | - | - | HDMI receive differential signal 2- |

**MIPI_DSI_A**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| MIPI_DSI_TP_RST | GPIO0_B2_u-3V3 | 439 | K29 | GPIO0_B2_u | 3.3 V | MIPI_DSI reset |
| MIPI_DSI_A_TP_INT | GPIO0_D3_u | 440 | U33 | GPIO0_D3_u | 3.3 V | MIPI_DSI interrupt |
| MIPI_PWR_EN | GPIO0_B0_z-3V3 | 192 | L30 | GPIO0_B0_z | 3.3 V | MIPI_DSI enable signal |
| PWM_D | PWM3_IR_M1 | 193 | AE28 | GPIO3_B2_d | 3.3 V | PWM3 |
| MIPI_DSI_A_CLK_P | MIPI_DPHY0_TX_CLKP | 436 | AN26 | - | - | MIPI_DPHY 0 transmit clock + |
| MIPI_DSI_A_CLK_N | MIPI_DPHY0_TX_CLKN | 437 | AP26 | - | - | MIPI_DPHY 0 transmit clock - |
| MIPI_DSI_A_D0_P | MIPI_DPHY0_TX_D0P | 317 | AN24 | - | - | MIPI_DPHY 0 transmit data 0+ |
| MIPI_DSI_A_D0_N | MIPI_DPHY0_TX_D0N | 318 | AP24 | - | - | MIPI_DPHY 0 transmit data 0- |
| MIPI_DSI_A_D1_P | MIPI_DPHY0_TX_D1P | 189 | AN25 | - | - | MIPI_DPHY 0 transmit data 1+ |
| MIPI_DSI_A_D1_N | MIPI_DPHY0_TX_D1N | 190 | AP25 | - | - | MIPI_DPHY 0 transmit data 1- |
| MIPI_DSI_A_D2_P | MIPI_DPHY0_TX_D2P | 314 | AN27 | - | - | MIPI_DPHY 0 transmit data 2+ |
| MIPI_DSI_A_D2_N | MIPI_DPHY0_TX_D2N | 315 | AP27 | - | - | MIPI_DPHY 0 transmit data 2- |
| MIPI_DSI_A_D3_P | MIPI_DPHY0_TX_D3P | 186 | AN28 | - | - | MIPI_DPHY 0 transmit data 3+ |
| MIPI_DSI_A_D3_N | MIPI_DPHY0_TX_D3N | 187 | AP28 | - | - | MIPI_DPHY 0 transmit data 3- |

**MIPI_DSI_B**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| MIPI_DSI_TP_RST | GPIO0_B2_u-3V3 | 439 | K29 | GPIO0_B2_u | 3.3 V | MIPI_DSI reset |
| MIPI_PWR_EN | GPIO0_B0_z-3V3 | 192 | L30 | GPIO0_B0_z | 3.3 V | MIPI_DSI enable signal |
| PWM_D | PWM3_IR_M1 | 193 | AE28 | GPIO3_B2_d | 3.3 V | PWM3 |
| MIPI_DSI_B_TP_INT | GPIO1_A4_d | 181 | B25 | GPIO1_A4_d | 3.3 V | MIPI_DSI interrupt |
| MIPI_DSI_B_CLK_P | MIPI_DPHY1_TX_CLKP | 183 | AN20 | - | - | MIPI_DPHY 1 transmit clock + |
| MIPI_DSI_B_CLK_N | MIPI_DPHY1_TX_CLKN | 184 | AP20 | - | - | MIPI_DPHY 1 transmit clock - |
| MIPI_DSI_B_D0_P | MIPI_DPHY1_TX_D0P | 433 | AN18 | - | - | MIPI_DPHY 1 transmit data 0+ |
| MIPI_DSI_B_D0_N | MIPI_DPHY1_TX_D0N | 434 | AP18 | - | - | MIPI_DPHY 1 transmit data 0- |
| MIPI_DSI_B_D1_P | MIPI_DPHY1_TX_D1P | 311 | AN19 | - | - | MIPI_DPHY 1 transmit data 1+ |
| MIPI_DSI_B_D1_N | MIPI_DPHY1_TX_D1N | 312 | AP19 | - | - | MIPI_DPHY 1 transmit data 1- |
| MIPI_DSI_B_D2_P | MIPI_DPHY1_TX_D2P | 430 | AN21 | - | - | MIPI_DPHY 1 transmit data 2+ |
| MIPI_DSI_B_D2_N | MIPI_DPHY1_TX_D2N | 431 | AP21 | - | - | MIPI_DPHY 1 transmit data 2- |
| MIPI_DSI_B_D3_P | MIPI_DPHY1_TX_D3P | 308 | AN22 | - | - | MIPI_DPHY 1 transmit data 3+ |
| MIPI_DSI_B_D3_N | MIPI_DPHY1_TX_D3N | 309 | AP22 | - | - | MIPI_DPHY 1 transmit data 3- |

**eDP**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| EDP_HPD | GPIO2_C4_d-3V3 | 291 | AC30 | GPIO2_C4_d | 3.3 V | eDP plug detection |
| EDP_PWR_EN | GPIO3_B7_d | 292 | AA28 | GPIO3_B7_d | 3.3 V | eDP LED enable |
| PWM_C | PWM15_IR_M2-3V3 | 416 | D29 | GPIO1_C6_d | 3.3 V | PWM_C |
| EDP_TX_AUX_P | eDP1_TX_AUXP | 527 | AN2 | - | - | eDP auxiliary data + |
| EDP_TX_AUX_N | eDP1_TX_AUXN | 526 | AP2 | - | - | eDP auxiliary data - |
| EDP_TX_D0_P | eDP1_TX_D0P | 530 | AN4 | - | - | eDP differential signal 0+ |
| EDP_TX_D0_N | eDP1_TX_D0N | 529 | AP4 | - | - | eDP differential signal 0- |
| EDP_TX_D1_P | eDP1_TX_D1P | 161 | AM5 | - | - | eDP differential signal 1+ |
| EDP_TX_D1_N | eDP1_TX_D1N | 160 | AN5 | - | - | eDP differential signal 1- |
| EDP_TX_D2_P | eDP1_TX_D2P | 414 | AN6 | - | - | eDP differential signal 2+ |
| EDP_TX_D2_N | eDP1_TX_D2N | 413 | AP6 | - | - | eDP differential signal 2- |
| DP_TX_D3_P | eDP1_TX_D3P | 289 | AM3 | - | - | eDP differential signal 3+ |
| EDP_TX_D3_N | eDP1_TX_D3N | 288 | AN3 | - | - | eDP differential signal 3- |

**LCD/LVDS**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| LCD | NC | - | - | - | - | - |
| LVDS_A | NC | - | - | - | - | - |
| LVDS_B | NC | - | - | - | - | - |

**SPI**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| SPI_A_CLK | SPI0_CLK_M2 | 127 | D27 | GPIO1_B3_d | 3.3 V | SPI0 clock |
| SPI_A_MOSI | SPI0_MOSI_M2 | 128 | D26 | GPIO1_B2_d | 3.3 V | SPI0 data output |
| SPI_A_MISO | SPI0_MISO_M2 | 129 | D25 | GPIO1_B1_d | 3.3 V | SPI0 data input |
| SPI_A_CS | SPI0_CS0_M2 | 130 | E24 | GPIO1_B4_u | 3.3 V | SPI0 chip select |
| SPI_A_INT | GPIO1_B5_u | 373 | E25 | GPIO1_B5_u | 3.3 V | SPI0 interrupt |
| SPI_B_CLK | SPI1_CLK_M2 | 245 | F28 | GPIO1_D2_d | 1.8 V | SPI1 clock |
| SPI_B_MOSI | SPI1_MOSI_M2 | 246 | F27 | GPIO1_D1_d | 1.8 V | SPI1 data output |
| SPI_B_MISO | SPI1_MISO_M2 | 250 | F26 | GPIO1_D0_d | 1.8 V | SPI1 data input |
| SPI_B_CS | SPI1_CS0_M2 | 251 | E28 | GPIO1_D3_d | 1.8 V | SPI1 chip select |
| SPI_B_INT | GPIO1_C4 | 372 | E30 | GPIO1_C4_d | 1.8 V | SPI1 interrupt |

**ETHERNET**

**RGMII_A**

| **UP5 standard interface function** | **FET3588x-UP5 default exported function** | **Num** | **Ball** | **GPIO** | **Vol** | **Pin description** |
| --- | --- | --- | --- | --- | --- | --- |
| RGMII_A_RST | GPIO2_C3_d-3V3 | 55 | AD30 | GPIO2_C3_d | 3.3 V | GMAC0 reset |
| RGMII_A_CLKOUT | GMAC0_MCLKINOUT | 54 | AF34 | GPIO4_C3_d | 1.8 V | PHY 125 MHz synchronous clock input |
| RGMII_A_TXD3 | GMAC0_TXD3 | 50 | AC34 | GPIO2_B2_u | 1.8 V | GMAC0 data transmit 3 |
| RGMII_A_TXD2 | GMAC0_TXD2 | 49 | AC33 | GPIO2_B1_u | 1.8 V | GMAC0 data transmit 2 |
| RGMII_A_TXD1 | GMAC0_TXD1 | 48 | AD34 | GPIO2_B7_d | 1.8 V | GMAC0 data transmit 1 |
| RGMII_A_TXD0 | GMAC0_TXD0 | 47 | AD33 | GPIO2_B6_d | 1.8 V | GMAC0 data transmit 0 |
| RGMII_A_TXCTL | GMAC0_TXEN | 46 | AE34 | GPIO2_C0_d | 1.8 V | GMAC0 transmit control |
| RGMII_A_TXCK | GMAC0_TXCLK | 45 | AE33 | GPIO2_B3_d | 1.8 V | GMAC0 transmit clock |
| RGMII_A_RXD3 | GMAC0_RXD3 | 43 | AC31 | GPIO2_A7_u | 1.8 V | GMAC0 data receive 3 |
| RGMII_A_RXD2 | GMAC0_RXD2 | 42 | AC32 | GPIO2_A6_u | 1.8 V | GMAC0 data receive 2 |
| RGMII_A_RXD1 | GMAC0_RXD1 | 41 | AD31 | GPIO2_C2_d | 1.8 V | GMAC0 data receive 1 |
| RGMII_A_RXD0 | GMAC0_RXD0 | 40 | AD32 | GPIO2_C1_d | 1.8 V | GMAC0 data receive 0 |
| RGMII_A_RXCTL | GMAC0_RXDV_CRS | 39 | AE31 | GPIO4_C2_d | 1.8 V | GMAC0 receive control |
| RGMII_A_RXCK | GMAC0_RXCLK | 38 | AE32 | GPIO2_B0_u | 1.8 V | GMAC0 receive clock |
| RGMII_A_MDC | GMAC0_MDC | 53 | AB34 | GPIO4_C4_d | 1.8 V | GMAC0 serial management clock |
| RGMII_A_MDIO | GMAC0_MDIO | 52 | AB33 | GPIO4_C5_d | 1.8 V | GMAC0 serial management data |

**RGMII_B**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| RGMII_B_RST | GPIO3_A6_d | 74 | AH27 | GPIO3_A6_d | 3.3 V | GMAC1 reset |
| RGMII_B_CLKOUT | GMAC1_MCLKINOUT | 73 | AE29 | GPIO3_B6_d | 3.3 V | PHY 125 MHz synchronous clock input |
| RGMII_B_MDC | GMAC1_MDC | 72 | Y31 | GPIO3_C2_d | 3.3 V | GMAC1 serial management clock |
| RGMII_B_MDIO | GMAC1_MDIO | 71 | Y30 | GPIO3_C3_d | 3.3 V | GMAC1 serial management data |
| RGMII_B_TXD3 | GMAC1_TXD3 | 69 | AA30 | GPIO3_A1_u | 3.3 V | GMAC1 data transmit 3 |
| RGMII_B_TXD2 | GMAC1_TXD2 | 68 | AA29 | GPIO3_A0_u | 3.3 V | GMAC1 data transmit 2 |
| RGMII_B_TXD1 | GMAC1_TXD1 | 67 | AC29 | GPIO3_B4_u | 3.3 V | GMAC1 data transmit 1 |
| RGMII_B_TXD0 | GMAC1_TXD0 | 66 | AC28 | GPIO3_B3_u | 3.3 V | GMAC1 data transmit 0 |
| RGMII_B_TXCTL | GMAC1_TXEN | 65 | AD29 | GPIO3_B5_u | 3.3 V | GMAC1 transmit control |
| RGMII_B_TXCK | GMAC1_TXCLK | 64 | AD28 | GPIO3_A4_d | 3.3 V | GMAC1 transmit clock |
| RGMII_B_RXD3 | GMAC1_RXD3 | 62 | AE27 | GPIO3_A3_u | 3.3 V | GMAC1 data receive 3 |
| RGMII_B_RXD2 | GMAC1_RXD2 | 61 | AD27 | GPIO3_A2_u | 3.3 V | GMAC1 data transmit 2 |
| RGMII_B_RXD1 | GMAC1_RXD1 | 60 | AG28 | GPIO3_B0_u | 3.3 V | GMAC1 data receive 1 |
| RGMII_B_RXD0 | GMAC1_RXD0 | 59 | AG29 | GPIO3_A7_u | 3.3 V | GMAC1 data receive 0 |
| RGMII_B_RXCTL | GMAC1_RXDV_CRS | 58 | AH29 | GPIO3_B1_d | 3.3 V | GMAC1 receive control |
| RGMII_B_RXCK | GMAC1_RXCLK | 57 | AH30 | GPIO3_A5_d | 3.3 V | GMAC1 receive clock |

**CAMERA**

**MIPI_CSI_A**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| MIPI_CSI_A_CLK_P | MIPI_DPHY0_RX_CLKP | 469 | AN32 | - | - | MIPI_DPHY 0 receive clock + |
| MIPI_CSI_A_CLK_N | MIPI_DPHY0_RX_CLKN | 468 | AP31 | - | - | MIPI_DPHY 0 receive clock - |
| MIPI_CSI_A_D0_P | MIPI_DPHY0_RX_D0P | 350 | AN29 | - | - | MIPI_DPHY 0 receive data 0+ |
| MIPI_CSI_A_D0_N | MIPI_DPHY0_RX_D0N | 349 | AP29 | - | - | MIPI_DPHY 0 receive data 0 |
| MIPI_CSI_A_D1_P | MIPI_DPHY0_RX_D1P | 576 | AN30 | - | - | MIPI_DPHY 0 receive data 1+ |
| MIPI_CSI_A_D1_N | MIPI_DPHY0_RX_D1N | 575 | AP30 | - | - | MIPI_DPHY 0 receive data 1- |
| MIPI_CSI_A_D2_P | MIPI_DPHY0_RX_D2P | 225 | AN33 | - | - | MIPI_DPHY 0 receive data 2+ |
| MIPI_CSI_A_D2_N | MIPI_DPHY0_RX_D2N | 224 | AP32 | - | - | MIPI_DPHY 0 receive data 2- |
| MIPI_CSI_A_D3_P | MIPI_DPHY0_RX_D3P | 466 | AN34 | - | - | MIPI_DPHY 0 receive data 3+ |
| MIPI_CSI_A_D3_N | MIPI_DPHY0_RX_D3N | 465 | AP33 | - | - | MIPI_DPHY 0 receive data 3- |
| MIPI_CSI_A_MCLK | - | - | - | - | - | - |

**MIPI_CSI_B**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| MIPI_CSI_B_CLK_P | MIPI_CSI0_RX_CLK0P | 356 | AJ33 | - | - | CSI0 clock 0+ |
| MIPI_CSI_B_CLK_N | MIPI_CSI0_RX_CLK0N | 355 | AJ34 | - | - | CSI0 clock 0- |
| MIPI_CSI_B_D0_P | MIPI_CSI0_RX_D0P | 582 | AG33 | - | - | CSI0 data receive 0+ |
| MIPI_CSI_B_D0_N | MIPI_CSI0_RX_D0N | 581 | AG34 | - | - | CSI0 data receive 0- |
| MIPI_CSI_B_D1_P | MIPI_CSI0_RX_D1P | 231 | AH33 | - | - | CSI0 data receive 1+ |
| MIPI_CSI_B_D1_N | MIPI_CSI0_RX_D1N | 230 | AH34 | - | - | CSI0 data receive 1- |
| MIPI_CSI_B_MCLK | - | - | - | - | - | - |

**MIPI_CSI_C**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| MIPI_CSI_C_CLK_P | MIPI_CSI0_RX_CLK1P | 472 | AM33 | - | - | CSI0 clock 1+ |
| MIPI_CSI_C_CLK_N | MIPI_CSI0_RX_CLK1N | 471 | AM34 | - | - | CSI0 clock 1- |
| MIPI_CSI_C_D0_P | MIPI_CSI0_RX_D2P | 353 | AK33 | - | - | CSI0 data receive 2+ |
| MIPI_CSI_C_D0_N | MIPI_CSI0_RX_D2N | 352 | AK34 | - | - | CSI0 data receive 2- |
| MIPI_CSI_C_D1_P | MIPI_CSI0_RX_D3P | 579 | AL33 | - | - | CSI0 data receive 3+ |
| MIPI_CSI_C_D1_N | MIPI_CSI0_RX_D3N | 578 | AL34 | - | - | CSI0 data receive 3- |

**MIPI_CSI_D**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| MIPI_CSI_D_CLK_P | MIPI_CSI1_RX_CLK0P | 585 | AJ31 | - | - | CSI1 clock 0+ |
| MIPI_CSI_D_CLK_N | MIPI_CSI1_RX_CLK0N | 584 | AJ32 | - | - | CSI1 clock 0- |
| MIPI_CSI_D_D0_P | MIPI_CSI1_RX_D0P | 234 | AG31 | - | - | CSI1 data receive 0+ |
| MIPI_CSI_D_D0_N | MIPI_CSI1_RX_D0N | 233 | AG32 | - | - | CSI1 data receive 0- |
| MIPI_CSI_D_D1_P | MIPI_CSI1_RX_D1P | 475 | AH31 | - | - | CSI1 data receive 1+ |
| MIPI_CSI_D_D1_N | MIPI_CSI1_RX_D1N | 474 | AH32 | - | - | CSI1 data receive 1- |

**SDMMC**

**SD_A**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| SD_A_PWR | VCC_3V3_SD | 91 | - | - | 3.3 V/1.8 V | TF card power |
| SD_A_CMD | SDMMC_CMD | 92 | AE2 | GPIO4_D4_u | 3.3 V/1.8 V | SD/MMC interface command signal |
| SD_A_CLK | SDMMC_CLK | 90 | AE1 | GPIO4_D5_d | 3.3 V/1.8 V | SD/MMC interface clock signal |
| SD_A_D0 | SDMMC_D0 | 88 | AD2 | GPIO4_D0_u | 3.3 V/1.8 V | SD/MMC interface data signal 0 |
| SD_A_D1 | SDMMC_D1 | 87 | AD1 | GPIO4_D1_u | 3.3 V/1.8 V | SD/MMC interface data signal 1 |
| SD_A_D2 | SDMMC_D2 | 94 | AF2 | GPIO4_D2_u | 3.3 V/1.8 V | SD/MMC interface data signal 2 |
| SD_A_D3 | SDMMC_D3 | 93 | AF1 | GPIO4_D3_u | 3.3 V/1.8 V | SD/MMC interface data signal 3 |
| SD_A_CD | SDMMC_DET | 86 | P31 | GPIO0_A4_u | 3.3 V/1.8 V | SDMMC card detection signal |

**SDIO_B**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| SDIO_B | NC | - | - | - | - | - |

**CAN**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| CAN_A_TX | CAN1_TX_M1 | 122 | AM25 | GPIO4_B3_u | 3.3 V | CAN1 data transmit |
| CAN_A_RX | CAN1_RX_M1 | 123 | AK25 | GPIO4_B2_u | 3.3 V | CAN1 data receive |
| CAN_B | NC | - | - | - | - | - |
| CAN_C | NC | - | - | - | - | - |
| CAN_D | NC | - | - | - | - | - |

**UART**

**UART_A**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| UART_A_TX | UART6_TX_M1 | 104 | A25 | GPIO1_A1_d | 3.3 V | UART6 transmit data |
| UART_A_RX | UART6_RX_M1 | 105 | A24 | GPIO1_A0_d | 3.3 V | UART6 receive data |
| UART_A_RTS | UART6_RTSN_M1 | 103 | A26 | GPIO1_A2_d | 3.3 V | UART6 request to send |
| UART_A_CTS | UART6_CTSN_M1 | 106 | A27 | GPIO1_A3_d | 3.3 V | UART6 clear to send |

**UART_B**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| UART_B_TX | UART9_TX_M2 | 587 | AB28 | GPIO3_D5_d | 3.3 V | UART9 transmit data |
| UART_B_RX | UART9_RX_M2 | 588 | AA27 | GPIO3_D4_d | 3.3 V | UART9 receive data |
| UART_B_RTS | UART9_RTSN_M2 | 361 | AG25 | GPIO3_D2_d | 3.3 V | UART9 request to send |
| UART_B_CTS | UART9_CTSN_M2 | 362 | AG24 | GPIO3_D3_d | 3.3 V | UART9 clear to send |

**UART_C**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| UART_C_TX | UART5_TX_M1 | 117 | AH26 | GPIO3_C4_u | 3.3 V | UART5 transmit data |
| UART_C_RX | UART5_RX_M1 | 118 | AH25 | GPIO3_C5_u | 3.3 V | UART5 receive data |

**UART_D**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| UART_D_TX | UART7_TX_M0-3V3 | 119 | AB30 | GPIO2_B5_u | 3.3 V | UART7 transmit data |
| UART_D_RX | UART7_RX_M0-3V3 | 120 | AB31 | GPIO2_B4_u | 3.3 V | UART7 receive data |

**USB**

**USB_A**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| USB2_A_VBUS | TYPEC0_USB20_VBUSDET | 204 | AM14 | - | 5 V | TYPEC0_USB20 insertion detection |
| USB2_A_ID | TYPEC0_USB20_OTG_ID | 205 | AL14 | - | 1.8 V | - |
| USB2_A_D_P | TYPEC0_OTG_DP | 451 | AL12 | - | - | TYPEC0 data + |
| USB2_A_D_N | TYPEC0_OTG_DM | 452 | AM12 | - | - | TYPEC0 data - |
| TYPE-C_A_PWREN | GPIO2_C5_d-3V3 | 332 | AE30 | GPIO2_C5_d | 3.3 V | TYPEC0 enable |
| TYPE-C_A_INT | GPIO1_A7_u | 333 | C25 | GPIO1_A7_u | 3.3 V | TYPEC0 interrupt |
| TYPE-C_A_SBU1 | TYPEC0_SBU1 | 198 | AL15 | - | - | TYPEC0_SBU1 signal |
| TYPE-C_A_SBU2 | TYPEC0_SBU2 | 199 | AM15 | - | - | TYPEC0_SBU2 signal |
| TYPE-C_A_SBU1_DC | GPIO4_A0_d | 445 | AK30 | GPIO4_A0_d | 3.3 V | TYPEC0_SBU1 signal |
| TYPE-C_A_SBU2_DC | GPIO4_B1_u | 446 | AL24 | GPIO4_B1_u | 3.3 V | TYPEC0_SBU2 signal |
| TYPE-C_A_SSTX1_P | TYPEC0_SSTX1P | 448 | AP14 | - | - | TYPEC0 transmit differential signal 1+ |
| TYPE-C_A_SSTX1_N | TYPEC0_SSTX1N | 449 | AN14 | - | - | TYPEC0 transmit differential signal 1- |
| TYPE-C_A_SSRX1_N | TYPEC0_SSRX1N | 326 | AP13 | - | - | TYPEC0 receive differential signal 1- |
| TYPE-C_A_SSRX1_P | TYPEC0_SSRX1P | 327 | AN13 | - | - | TYPEC0 receive differential signal 1+ |
| TYPE-C_A_SSTX2_P | TYPEC0_SSTX2P | 329 | AP16 | - | - | TYPEC0 transmit differential signal 2+ |
| TYPE-C_A_SSTX2_N | TYPEC0_SSTX2N | 330 | AN16 | - | - | TYPEC0 transmit differential signal 2- |
| TYPE-C_A_SSRX2_N | TYPEC0_SSRX2N | 201 | AP15 | - | - | TYPEC0 receive differential signal 2- |
| TYPE-C_A_SSRX2_P | TYPEC0_SSRX2P | 202 | AN15 | - | - | TYPEC0 receive differential signal 2+ |

**USB_B**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| USB2_B_D_P | USB20_HOST0_DP | 335 | AK6 | - | - | USB20_HOST0 data + |
| USB2_B_D_N | USB20_HOST0_DM | 336 | AL6 | - | - | USB20_HOST0 data - |
| USB3_B_TX_P | USB30_2_SSTXP | 454 | H30 | - | - | USB30_2 transmit differential + |
| USB3_B_TX_N | USB30_2_SSTXN | 455 | H29 | - | - | USB30_2 transmit differential - |
| USB3_B_RX_P | USB30_2_SSRXP | 207 | J31 | - | - | USB30_2 receive differential + |
| USB3_B_RX_N | USB30_2_SSRXN | 208 | J30 | - | - | USB30_2 receive differential - |

**USB_C/D**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| TYPE-C_C_PWREN | GPIO4_C6_d-3V3 | 459 | AF33 | GPIO4_C6_d | 3.3 V | TYPEC1 enable |
| TYPE-C_C_INT | GPIO1_A6_d | 460 | C24 | GPIO1_A6_d | 3.3 V | TYPEC1 interrupt |
| TYPE-C_C_SBU1 | TYPEC1_SBU1 | 340 | AL10 | - | - | TYPEC1_SBU1 signal |
| TYPE-C_C_SBU2 | TYPEC1_SBU2 | 341 | AM10 | - | - | TYPEC1_SBU2 signal |
| TYPE-C_C_SBU1_DC | GPIO4_A1_d | 215 | AL30 | GPIO4_A1_d | 3.3 V | TYPEC1_SBU1 signal |
| USB2_C_VBUS | TYPEC1_USB20_VBUSDET | 210 | AL8 | - | - | TYPEC1_USB20 insertion detection |
| USB2_C_ID | TYPEC1_USB20_OTG_ID | 211 | AK8 | - | - | - |
| USB2_C_D_P | TYPEC1_OTG_DP | 343 | AK9 | - | - | TYPEC1 data + |
| USB2_C_D_N | TYPEC1_OTG_DM | 344 | AL9 | - | - | TYPEC1 data - |
| USB3_C_TX_P | TYPEC1_SSTX1P | 218 | AP9 | - | - | TYPEC1 transmit differential signal 1+ |
| USB3_C_TX_N | TYPEC1_SSTX1N | 219 | AN9 | - | - | TYPEC1 transmit differential signal 1- |
| USB3_C_RX_P | TYPEC1_SSRX1P | 569 | AN8 | - | - | TYPEC1 receive differential signal 1+ |
| USB3_C_RX_N | TYPEC1_SSRX1N | 570 | AP8 | - | - | TYPEC1 receive differential signal 1- |
| USB2_D_D_P | USB20_HOST1_DP | 572 | AL7 | - | - | USB20_HOST1 data + |
| USB2_D_D_N | USB20_HOST1_DM | 573 | AM7 | - | - | USB20_HOST1 data - |
| USB3_D_TX_P | TYPEC1_SSTX2P | 462 | AP11 | - | - | TYPEC1 transmit differential signal 2+ |
| USB3_D_TX_N | TYPEC1_SSTX2N | 463 | AN11 | - | - | TYPEC1 transmit differential signal 2- |
| USB3_D_RX_P | TYPEC1_SSRX2P | 221 | AN10 | - | - | TYPEC1 receive differential signal 2+ |
| USB3_D_RX_N | TYPEC1_SSRX2N | 222 | AP10 | - | - | TYPEC1 receive differential signal 2- |

**PCIE**

**PCIE_A**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| PCIE_A_CLKREQn | PCIE30X1_0_CLKREQN_M1 | 259 | AL29 | GPIO4_A3_d | 3.3 V | PCIE30_CLKREQn signal |
| PCIE_A_PERSTn | PCIE30X1_0_PERSTN_M1 | 260 | AK27 | GPIO4_A5_d | 3.3 V | PCIE30 reset |
| PCIE_A_WAKEn | PCIE30X1_0_WAKEN_M1 | 495 | AL28 | GPIO4_A4_d | 3.3 V | PCIE30 link insertion detection |
| PCIE_A_CLK_P | PCIE30_PORT0_REFCLKP_IN | 501 | E33 | - | - | PCIE3.0 clock input + |
| PCIE_A_CLK_N | PCIE30_PORT0_REFCLKN_IN | 500 | E34 | - | - | PCIE3.0 clock input - |
| PCIE_A_TX0_P | PCIE30_PORT0_TX0P | 385 | D32 | - | - | PCIE3.0 data transmit 0+ |
| PCIE_A_TX0_N | PCIE30_PORT0_TX0N | 384 | D33 | - | - | PCIE3.0 data transmit 0- |
| PCIE_A_RX0_P | PCIE30_PORT0_RX0P | 263 | G33 | - | - | PCIE3.0 data receive 0+ |
| PCIE_A_RX0_N | PCIE30_PORT0_RX0N | 262 | G34 | - | - | PCIE3.0 data receive 0- |
| PCIE_A_TX1_P | PCIE30_PORT0_TX1P | 498 | C33 | - | - | PCIE3.0 data transmit 1+ |
| PCIE_A_TX1_N | PCIE30_PORT0_TX1N | 497 | C34 | - | - | PCIE3.0 data transmit 1- |
| PCIE_A_RX1_P | PCIE30_PORT0_RX1P | 382 | F32 | - | - | PCIE3.0 data receive 1+ |
| PCIE_A_RX1_N | PCIE30_PORT0_RX1N | 381 | F33 | - | - | PCIE3.0 data receive 1- |

**PCIE_B**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| PCIE_B_CLKREQn | PCIE30X2_CLKREQN_M1 | 376 | AL27 | GPIO4_A6_d | 3.3 V | PCIE30_CLKREQn signal |
| PCIE_B_PERSTn | PCIE30X2_PERSTN_M1 | 494 | AK26 | GPIO4_B0_d | 3.3 V | PCIE30 reset |
| PCIE_B_WAKEn | PCIE30X2_WAKEN_M1 | 378 | AM27 | GPIO4_A7_d | 3.3 V | PCIE30 link insertion detection |
| PCIE_B_CLK_P | PCIE30_PORT1_REFCLKP_IN | 257 | A28 | - | - | PCIE3.0 clock input + |
| PCIE_B_CLK_N | PCIE30_PORT1_REFCLKN_IN | 256 | B28 | - | - | PCIE3.0 clock input - |
| PCIE_B_TX0_P | PCIE30_PORT1_TX2P | 492 | B30 | - | - | PCIE3.0 data transmit 2+ |
| PCIE_B_TX0_N | PCIE30_PORT1_TX2N | 491 | A30 | - | - | PCIE3.0 data transmit 2- |
| PCIE_B_RX0_P | PCIE30_PORT1_RX2P | 376 | B32 | - | - | PCIE3.0 data receive 2+ |
| PCIE_B_RX0_N | PCIE30_PORT1_RX2N | 375 | A32 | - | - | PCIE3.0 data receive 2- |
| PCIE_B_TX1_P | PCIE30_PORT1_TX3P | 254 | C29 | - | - | PCIE3.0 data transmit 3+ |
| PCIE_B_TX1_N | PCIE30_PORT1_TX3N | 253 | B29 | - | - | PCIE3.0 data transmit 3- |
| PCIE_B_RX1_P | PCIE30_PORT1_RX3P | 489 | C31 | - | - | PCIE3.0 data receive 3+ |
| PCIE_B_RX1_N | PCIE30_PORT1_RX3N | 488 | B31 | - | - | PCIE3.0 data receive 3- |

**PCIE_C**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| PCIE_C_CLKREQn | PCIE30X4_CLKREQN_M1 | 393 | AL26 | GPIO4_B4_u | 3.3 V | PCIE30_CLKREQn signal |
| PCIE_C_PERSTn | PCIE30X4_PERSTN_M1 | 394 | AJ27 | GPIO4_B6_d | 3.3 V | PCIE30 reset |
| PCIE_C_WAKEn | PCIE30X4_WAKEN_M1 | 272 | AJ26 | GPIO4_B5_d | 3.3 V | PCIE30 link insertion detection |
| PCIE_C_CLK_P | PCIE20_0_REFCLKP | 278 | L32 | - | - | PCIE2.0 clock input + |
| PCIE_C_CLK_N | PCIE20_0_REFCLKN | 277 | L33 | - | - | PCIE2.0 clock input - |
| PCIE_C_TX0_P | PCIE_C_TX0_P | 513 | M34 | - | - | PCIE2.0 data transmit + |
| PCIE_C_TX0_N | PCIE20_0_TXN | 512 | M33 | - | - | PCIE2.0 data transmit - |
| PCIE_C_RX0_P | PCIE20_0_RXP | 397 | N33 | - | - | PCIE2.0 data receive + |
| PCIE_C_RX0_N | PCIE20_0_RXN | 396 | N34 | - | - | PCIE2.0 data receive - |
| PCIE_C_TX1_P | - | - | - | - | - | - |
| PCIE_C_TX1_N | - | - | - | - | - | - |
| PCIE_C_RX1_P | - | - | - | - | - | - |
| PCIE_C_RX1_N | - | - | - | - | - | - |

**PCIE_D**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| PCIE_D_CLKREQn | PCIE20X1_2_CLKREQN_M0 | 507 | AJ24 | GPIO3_C7_u | 3.3 V | PCIE20_CLKREQn signal |
| PCIE_D_PERSTn | PCIE20X1_2_PERSTN_M0 | 271 | AG23 | GPIO3_D1_d | 3.3 V | PCIE20 reset |
| PCIE_D_WAKEn | PCIE20X1_2_WAKEN_M0 | 506 | AH24 | GPIO3_D0_u | 3.3 V | PCIE20 link active signal |
| PCIE_D_CLK_P | PCIE20_1_REFCLKP | 391 | H32 | - | - | PCIE2.0 clock input + |
| PCIE_D_CLK_N | PCIE20_1_REFCLKN | 390 | H33 | - | - | PCIE2.0 clock input - |
| PCIE_D_TX0_P | PCIE20_1_TXP | 269 | K33 | - | - | PCIE2.0 data transmit + |
| PCIE_D_TX0_N | PCIE20_1_TXN | 268 | K34 | - | - | PCIE2.0 data transmit - |
| PCIE_D_RX0_P | PCIE20_1_RXP | 504 | J33 | - | - | PCIE2.0 data receive + |
| PCIE_D_RX0_N | PCIE20_1_RXN | 503 | J34 | - | - | PCIE2.0 data receive - |
| PCIE_D_TX1_P | - | - | - | - | - | - |
| PCIE_D_TX1_N | - | - | - | - | - | - |
| PCIE_D_RX1_P | - | - | - | - | - | - |
| PCIE_D_RX1_N | - | - | - | - | - | - |

**SERDES**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| SERDES | NC | - | - | - | - | - |

**GPIO**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| --- | --- | --- | --- | --- | --- | --- |
| IO_EXT_RST | GPIO3_C0_d | 346 | Y29 | GPIO3_C0_d | 3.3 V | IO expansion reset |
| IO_EXT_INT | GPIO3_C1_d | 347 | Y27 | GPIO3_C1_d | 3.3 V | IO expansion interrupt |
| USER_GPIO0-14 | NC | - | - | - | - | - |

**RESERVE**

| UP5 standard interface function | FET3588x-UP5 default exported function | Num | Ball | GPIO | Vol | Pin description |
| :---: | :---: | --- | --- | --- | --- | --- |
| RES0 | PMIC_VDC | 543 | - | - | 4 V | Power-on control |
| RES1 | SARADC_VIN5 | 544 | AK15 | - | - | General-purpose ADC |
| RES2 | SARADC_VIN6 | 546 | AL17 | - | - | General-purpose ADC |
| RES3 | SARADC_VIN7 | 547 | AK17 | - | - | General-purpose ADC |
| RES4 | MIPI_DPHY1_RX_CLKP | 549 | AK20 | - | - | MIPI_DPHY 1 receive clock + |
| RES5 | MIPI_DPHY1_RX_CLKN | 550 | AL20 | - | - | MIPI_DPHY 1 receive clock - |
| RES6 | MIPI_DPHY1_RX_D0P | 552 | AK18 | - | - | MIPI_DPHY 1 receive data 0+ |
| RES7 | MIPI_DPHY1_RX_D0N | 553 | AL18 | - | - | MIPI_DPHY 1 receive data 0- |
| RES8 | MIPI_DPHY1_RX_D1P | 555 | AK19 | - | - | MIPI_DPHY 1 receive data 1+ |
| RES9 | MIPI_DPHY1_RX_D1N | 556 | AL19 | - | - | MIPI_DPHY 1 receive data 1- |
| RES10 | MIPI_DPHY1_RX_D2P | 558 | AK21 | - | - | MIPI_DPHY 1 receive data 2+ |
| RES11 | MIPI_DPHY1_RX_D2N | 559 | AL21 | - | - | MIPI_DPHY 1 receive data 2- |
| RES12 | MIPI_DPHY1_RX_D3P | 561 | AK22 | - | - | MIPI_DPHY 1 receive data 3+ |
| RES13 | MIPI_DPHY1_RX_D3N | 562 | AL22 | - | - | MIPI_DPHY 1 receive data 3- |
| RES14 | MIPI_CSI1_RX_CLK1P | 564 | AM31 | - | - | CSI1 clock 1+ |
| RES15 | MIPI_CSI1_RX_CLK1N | 565 | AM32 | - | - | CSI1 clock 1- |
| RES16 | MIPI_CSI1_RX_D2P | 595 | AK31 | - | - | CSI1 data receive 2+ |
| RES17 | MIPI_CSI1_RX_D2N | 596 | AK32 | - | - | CSI1 data receive 2- |
| RES18 | MIPI_CSI1_RX_D3P | 598 | AL31 | - | - | CSI1 data receive 3+ |
| RES19 | MIPI_CSI1_RX_D3N | 599 | AL32 | - | - | CSI1 data receive 3- |
| RES20 | PCIE20_2_REFCLKP | 601 | G31 | - | - | PCIE2.0 clock input + |
| RES21 | PCIE20_2_REFCLKN | 602 | G30 | - | - | PCIE2.0 clock input - |
| RES22 | NC | - | - | - | - | - |
| RES23 | NC | - | - | - | - | - |
| RES24 | NC | - | - | - | - | - |
| RES25 | NC | - | - | - | - | - |
| RES26 | NC | - | - | - | - | - |
| RES27 | NC | - | - | - | - | - |
| RES28 | NC | - | - | - | - | - |
| RES29 | NC | - | - | - | - | - |
| RES30 | NC | - | - | - | - | - |
| RES31 | NC | - | - | - | - | - |

### 2.6 SoM Hardware Design Guidelines

#### 2.6.1 SoM Circuit Design

**Power Pins**

| **Function** | **Signal name** | **I/O** | **Default function** | **Pin number** |
| :---: | :---: | :---: | --- | :---: |
| power | VCC_12V | Power input | SoM power supply pin 12 V | 2\3\4\623\624 |
|  | VCC3V3_SD | Power output | Only used to power the carrier board SD card, with a maximum output current capability of 500 mA | 91 |
|  | GND | Ground | SoM power ground and signal ground; all GND pins must be connected |  |

**Function Control Pins**

| **Function** | **Signal name** | **I/O** | **Default function** | **Pin number** |
| :---: | :---: | :---: | --- | :---: |
| CPU reset | RESETn | I | SoM power reset, active low; do not add extra capacitive load to this pin, so as not to affect normal startup of the SoM | 143 |
| Power enable | EXTP_EN | O | Enable signal controlling the external power of the carrier board, output by the SoM, at 3.3 V level | 145 |
| Power On/Off | PWRON | I | Active low; long press to power off, short press to power on | 141 |
| Debug UART | UART_DEBUG_A_TX   UART_DEBUG_A_RX | I/O | Debug UART; users are advised to retain this port function | 80   79 |

The FET3588x-UP5 SoM integrates power supply, reset monitoring, and storage circuitry. A minimal system requires only a 12 V power supply, as shown in the schematic below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-8.png)

The minimal-system schematic is referenced in Appendix 4. For startup verification and debugging, it is recommended to provide a debug UART and firmware flashing port. Add other peripherals as required, following the default SoM interface definitions.

See Section 3.5, “OK3588x-UP5 Carrier Board Description,” for peripheral circuit designs.

#### 2.6.2 SoM Vibration Resistance

For applications subject to vibration, secure the carrier board heatsink at the mounting holes using M2 screws resistant to loosening. Apply a tightening torque of 0.15 N·m. 

See the assembly drawing below.

  ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-9.png)

This design passed vibration testing specified in GB-T2423.10-2019 under the following conditions:

- Frequency range: 10–500 Hz

- Test axes: X, Y, and Z

- Displacement amplitude: 0.7 mm

- Acceleration amplitude: 2 g

The performance data in this manual were obtained under standard laboratory conditions and apply to general industrial equipment. Actual performance may vary with installation and combined stresses.

## 3. OK3588-UP5 Development Board Description

### 3.1 Development Board Interfaces

The OK3588-UP5 development board consists of the FET3588-UP5 SoM and OK-x-UP5 carrier board, connected by a board-to-board connector.

The main interfaces are shown in the following figures:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-10.png)

**Front View**

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-11.png)

**Bottom View**

### 3.2 OK3588-UP5 Development Board Dimensions

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-12.png)

PCB dimensions: 190 mm × 130 mm.

Mounting holes: 180 mm × 120 mm spacing; diameter: 3.2 mm.

PCB construction: 1.6 mm thick, 4 layers.
Power supply: 12 V DC.

The OK3588-UP5 carrier board provides two heatsink mounting holes, each 3.2 mm in diameter. Install a heatsink as required by the operating conditions, with an electrically insulating thermal silicone pad between the heatsink and the SoM. The Forlinx heatsink measures 39 mm × 39 mm × 23 mm; see the drawing below for details:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528-13.png)

### 3.3 Carrier Board Naming Convention

A - B - C + D E F : G - H

| **Field** | **Field description** | **Value** | **Description** |
| --- | --- | --- | --- |
| A | Product line identifier | OK | Forlinx embedded carrier board |
| - | Separator | - | The separator "-" between the product line identifier and the CPU name is omitted |
| B | CPU name | 3588 | RK3588 |
| - | Segment marker | - | Parameter segment separator |
| C | Connection method | UP5 | Universal Package; 5 represents 50*50 |
| + | Segment marker | + | Configuration parameters follow this marker |
| D | Type identifier | M | Carrier board (note: carrier board identifier M is omitted by default) |
| E | Operating temperature | I | -40°C to 85°C industrial grade |
| F | PCB version number | 12 | V1.2 |
|  |  | xx | Vx.x |
| : | Separator | : | Manufacturer internal identifier follows this symbol |
| G | Connector origin | N | Not applicable / no connector |
| - | Connector | - | Grade identifier connector |
| H | Grade identifier | Blank | Mass production |

### 3.4 Carrier Board Interface Resources

| **Function** | **Quantity** | **Parameter** |
| :---: | :---: | --- |
| MIPI CSI | 4 | One MIPI DPHY V1.2 4-lane interface, up to 2.5 Gbps per lane;accessible via one 26-pin FPC connector, with an OV13850 camera connected by default<br>Three MIPI DPHY V1.2 2-lane interfaces, up to 2.5 Gbps per lane;accessible via three 26-pin FPC connectors, with OV5645 cameras connected by default<br>|
| MIPI DSI | 2 | each MIPI interface supports 4-lane output with resolution up to 4K @ 60 fps<br>Compatible with the Forlinx 7-inch MIPI display at 1024x600 @ 30 fps<br>Supports independent display and touch |
| HDMI RX | 1 | accessible via a standard HDMI socket<br>Up to 4K @ 60 Hz |
| HDMI TX | 1 | accessible via a standard HDMI socket<br>Up to 7680x4320 @ 60 Hz |
| eDP TX | 1 | compatible with 1080p@60 Hz displays<br>Up to 4K @ 60 Hz |
| USB 3.1 Gen1 | 2 | accessible via a Type-C interface<br>Used together with DP TX, at rates up to 5 Gbps |
| USB3.0Host | 1 | accessible via a Type-A USB interface<br>Rate up to 5 Gbps |
| USB 2.0 Host | 1 | accessible via a Type-A USB interface<br>Supports High-Speed (480 Mbps), Full-Speed (12 Mbps) and Low-Speed (1.5 Mbps) modes |
| PCIe 3.0 | 2 | 2x2-lane PCIe signals accessible via two PCIe x4 slots<br>Supports 2.5 Gbps (PCIe 1.1), 5 Gbps (PCIe 2.1) and 8 Gbps (PCIe 3.0) |
| PCIe 2.0 | 2 | accessible via two M.2 M-key slots<br>Supports 5 Gbps |
| Ethernet | 2 | accessible via one dual-stack RJ45 connector<br>Supports 10/100/1000 Mbps data rate |
| TF card | 1 | A TF card can be inserted, supporting SDR104 mode at clock frequencies up to 150 MHz |
| Audio | 1 | onboard Codec chip supporting headphone output, MIC input and speaker output |
| RS485 | 2 | 2 RS485 buses accessible via RS485 transceivers |
| CAN | 1 | One CAN bus accessible via a CANFD transceiver |
| UART | 1 | accessible via 2.54 mm pitch<br>Baud rate up to 4 Mbps |
| 4G/5G | 1 | Supports M.2-package 4G/5G modules |
| ADC | 3 | accessible via a PH2.0 socket<br>12-bit resolution and sampling rate up to 1 MS/s |
| RTC | 1 | onboard RTC chip and battery socket |
| SPI | 2 | accessible via 2.54 mm pitch |
| FAN | 1 | onboard fan interface |

**Note: **

- **“TBD” indicates a function not yet developed;**
- **The listed parameters are hardware design values or theoretical CPU limits.**

### 3.5 OK3588x-UP5 Carrier Board Description

**Note: The schematic illustrations are provided for reference and may differ from the actual schematic. The schematic source files take precedence.**
**Component designators ending in “_DNP” identify components that are not populated by default.**

#### 3.5.1 Carrier Board Power Supply

The development board is powered by a 12 V adapter connected to the DC050 socket. Slide switch S2 controls the board power; follow the direction indicated on the carrier board silkscreen. A TVS diode downstream of S2 provides ESD protection, F10 provides overcurrent protection, and D3 and F10 provide reverse-polarity protection. VCC12V_DCIN supplies the FET3588 SoM and the carrier board peripherals.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_14.png)

DC-DC converter U62 steps VCC12V_DCIN down to VCC_5V for the carrier board peripherals.

**Note: Select a 12 V-to-5 V converter with sufficient output capacity for the downstream circuits. An output current of at least 6 A is recommended.**

After the SoM starts from the 12 V supply, EXTP_EN goes high to enable U62, which supplies VCC_5V to the development board peripherals.

**Note: EXTP_EN is a 3.3 V signal with a 1 kΩ pull-up. If the connected enable input requires greater drive capability, add a buffer or logic gate to ensure proper power-on sequencing.**

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_15.png)

U39 generates VCC_5V_USB, the dedicated supply for the USB interfaces and hub.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_16.png)

DC-DC converter U40 generates VCC_3V3 from VCC_5V to power the corresponding development board devices.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_17.png)

LDO regulators U41, U65, and U66 generate VCC_1V8 from VCC_3V3 for the corresponding development board devices.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_18.png)

DC-DC converter U42 generates VCC5V_S from VCC12V_DCIN to power the display interface.

After the SoM starts from the 12 V supply, STANDBY goes high to enable U42, which supplies VCC5V_S to the development board peripherals.

**Note: STANDBY is a 3.3 V signal that remains active during sleep, allowing the carrier board display interface to remain powered.**

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_19.png)

**Note:**

- **Maintain the required power-on sequence when designing a custom carrier board.**

- **Follow the converter datasheet for buck/boost component selection and layout to ensure an appropriate power loop.**

#### 3.5.2 Reset and Power-On/Off Signals

The nRESET signal is the SoM reset input. A push button is provided for debugging.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_20.png)

The PWRON_L signal is the SoM power control input. A push button is provided for debugging.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_21.png)

#### 3.5.3 Boot Configuration

The RK3588 supports booting from the following devices. The boot order is configurable:

- Serial flash (FSPI)

- eMMC

- SDMMC card

If these devices contain no boot code, firmware can be downloaded via the TYPEC0_OTG_DM and TYPEC0_OTG_DP signals of the USB 2.0 OTG0 interface.

**Boot Sequence Selection**

The RK3588 uses BOOT_SARADC_IN0 (pin 139) to select the boot sequence. Different pull-up and pull-down resistor values define seven boot levels (LEVEL1–LEVEL7), as listed below.

**Table 3.5.3.1 Boot Sequence Configuration**

| **Item** | **Rup** | **Rdown** | **ADC** | **VOL** | **BOOT MODE** |
| :---: | :---: | :---: | :---: | :---: | --- |
| LEVEL1 | DNP | 10K | 0 | 0 V | USB (Maskrom mode) |
| LEVEL2 | 10K | 2K | 682 | 0.3 V | SD Card-USB |
| LEVEL3 | 10K | 5.1K | 1365 | 0.6 V | EMMC-USB |
| LEVEL4 | 10K | 10K | 2047 | 0.9 V | FSPI M0-USB |
| LEVEL5 | 10K | 20K | 2730 | 1.2 V | FSPI M1-USB |
| LEVEL6 | 10K | 50K | 3412 | 1.5 V | FSPI M2-USB |
| LEVEL7 | 10K | DNP | 4095 | 1.8 V | FSPI M2-FSPI M1-FSPI M0-EMMC-SD Card-USB |

BOOT_SARADC_IN0 has a 10 kΩ pull-up on the SoM, so eMMC is the default boot device. Add a pull-down resistor on the carrier board to select an alternative boot sequence. With the LEVEL1 configuration, the OK3588-UP5 enters Maskrom mode when the tactile button connects FORCE_USBLOAD to GND.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_22.png)

Pull LRADC to ground to enter Recovery mode. The SoM has a 10 kΩ pull-up to 1.8 V. On the OK3576-UP5, the key array is connected in parallel; adjust the number of keys and the voltage divider ratios to support multiple key inputs. The recommended difference between any two key values is greater than ±35, corresponding to a center voltage difference greater than 123 mV. See the following figure:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_23.png)

**Note:**

- **When used for key detection, ESD protection must be provided near the keys, and the 0-key-value circuit must have a 100 Ω series resistor to improve ESD and surge immunity (if there is only one key, the ESD device must be near the key, in the order ESD → 100 Ω resistor → 1 nF → chip pin).**

- **To support normal USB firmware flashing, provide two buttons on the carrier board for use with the USB OTG interface.**

#### 3.5.4 System Initialization Signals

The following FET3588 signal determines the boot-time pin configuration and must remain stable before power-on:

GPIO0_A4 (pin 86, default function: SDMMC_DET) selects the SDMMC or JTAG functions of pins 88, 87, 94, and 93.

The RK3588 multiplexes Arm JTAG and SDMMC functions using SDMMC_DET. Configure this pin before power-on; otherwise, the required JTAG or SDMMC signals may be unavailable during debugging or boot.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_24.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_25.png)

- High level: The corresponding I/O pins operate in Arm JTAG mode.

- Low level: The corresponding I/O pins operate in SDMMC mode. Inserting an SD card normally pulls this pin low; additional handling is required otherwise.

- After boot, IOMUX can be controlled through registers and the pin can be released.

The following table summarizes the pin states and corresponding functions:

**Table 3.5.4.1 FET3588 System Initialization Configuration Signal Description**

| **Signal name** | **Internal pull-up/pull-down** | **Description** |
| :---: | :---: | --- |
| GPIO0_A4 | pull-up | SDMMC/ARM JTAG pin multiplexing selection control signal:   <br />0: detected as SD card inserted,SDMMC/ARM JTAGpins multiplexed as SDMMC function;   <br />1: not detected as SD card inserted,SDMMC/ARM JTAGpins multiplexed as ARM JTAG function（Default） |

#### 3.5.5 JTAG and UART Debug Circuit

The RK3588 Arm JTAG interface complies with IEEE 1149.1. A DSTREAM emulator connected to a PC can debug the Arm core in two-wire SWD mode.

The ARM JTAG interface is described in the table below:

**Table 3.5.5.1 RK3588 JTAG Debug Interface Signals**

| **Signal name** | **Description** |
| :---: | :---: |
| JTAG_TCK_M0/M1 | SWD mode clock input |
| JTAG_TMS_M0/M1 | SWD mode data input/output |

The JTAG connection method and standard connector pin definition are shown below:
![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_26.png)

By default, the FET3588 uses UART2_TX_M0_DEBUG (pin 80) and UART2_RX_M0_DEBUG (pin 79) for debug UART. If these signals are routed through a connector, add a 100 Ω series resistor and a TVS diode near the connector.

The OK3588 development board provides a USB-to-UART bridge with a USB Type-C connector for debugging. Connect P10 of the OK3588-C to a PC using a USB Type-A to USB Type-C cable and install the XR21V1414 driver. The following schematic illustrates the circuit:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_27.png)

**Note:**

- **Retain the debug UART on custom carrier boards for subsequent debugging.**

- **Retain U1 to prevent current from U2 from flowing back into the unpowered CPU through DEBUG_TX/RX, which could disrupt startup or cause damage.**

#### 3.5.6 I2C I/O Expansion

I2C I/O expander U3 provides additional enable and reset signals on the carrier board, as shown in the schematic below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_28.png)

#### 3.5.7 SARADC Interface

The OK3588-UP5 exposes SARADC_VIN4/VIN5/VIN6 via P2. R13 is a variable resistor. Connect SARADC_VIN4/VIN5/VIN6 to pins 3, 5, and 6 of P2 to read the voltage change through the ADC when variable resistor R371 is adjusted. See the schematic below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_29.png)

#### 3.5.8 Fan Interface

The OK3588-UP5 provides a fan power connector, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_30.png)

#### 3.5.9 TF Card Interface

P5 is the carrier board TF (microSD) card interface. It supports system boot and image flashing. The SoM supplies power to the TF card.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_31.png)

**Note:**

**SDIO routing requirements: 50 Ω single-ended impedance and signal length matching within 50 mil.**

#### 3.5.10 RTC Circuit

The OK3588-UP5 includes an external RTC on the carrier board for accurate timekeeping and reduced power consumption.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_32.png)

#### 3.5.11 Ethernet Circuit

The carrier board provides two 10/100/1000 Mbps Ethernet interfaces via RJ45.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_33.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_34.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_35.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_36.png)

**Note:**

- **In RGMII mode, the RK3588 provides adjustable delay lines in the TX/RX clock paths. In the reference design, the MAC controls TXCLK-to-data timing and the PHY controls RXCLK-to-data timing. For example, the RTL8211F/FI enables a 2 ns RXCLK delay by default; verify the configuration for other PHYs.**

- **GMAC0 and GMAC1 both default to 3.3 V. Verify that the PHY RGMII power-domain voltage matches the corresponding GMAC interface voltage.**

- **Control the Ethernet PHY reset with a GPIO at the PHY I/O voltage. Place a 100 nF capacitor near the PHY reset pin to improve ESD immunity. The RTL8211F/FI reset pin supports only 3.3 V.**

- **Provide series 0 Ω resistors on TXD0–TXD3, TXCLK, and TXEN at the FET3576 end for signal quality optimization, if required.**

- **RXD0-RXD3, RXCLK and RXDV require series 22 Ω resistors at the PHY end to improve signal quality.**

- **When the PHY uses an external crystal, select the crystal capacitors according to the load capacitance of the actual crystal, keeping frequency deviation within ±20 ppm.**

- **The external resistor on the RSET pin of RTL8211F/FI is 2.49 kΩ with 1% accuracy and must not be changed without verification.**

- **MDIO must have an external pull-up resistor, 1.5-1.8 kΩ recommended; the pull-up supply must be consistent with the I/O supply.**

- **PCB layout must ensure a complete reference plane for RGMII signals and a complete power reference plane around the PHY chip.**

- **Match RGMII receive and transmit trace lengths separately, with a maximum mismatch of 12.4 mil in each group.**

- **Impedance requirement: single-ended 50 Ω.**

#### 3.5.12 RS-485 Interface

The OK3588-UP5 supports two RS485 interfaces.

The RS485 transceiver chips U27/U28 are TDH341S485H, with isolation withstand voltage up to 5000 VDC, bus ESD protection up to 15 kV (HBM) and >25 kV/µs transient immunity. The OK3576-UP5 carrier board is also compatible with a higher-level multi-stage surge and burst protection circuit, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_37.png)

#### 3.5.13 CAN Interface

The RK3588 provides three CAN controllers with the following capabilities:

- CAN 2.0B protocol
- Data rate up to 1 Mbps

The three CAN controllers are multiplexed across several power domains. The suffixes _M0 and _M1 identify alternative pin groups. Select only one pin group per controller; for example, CAN_M0 and CAN_M1 are mutually exclusive.

RK3588 CAN interface distribution:

| **CAN No.** | **Multiplexing** | **Multiplexed power domain** |
| :---: | :---: | :---: |
| CAN0 | M0,M1 | M0:PMUIO2;M1:VCCIO2 |
| CAN1 | M0,M1 | M0:VCCIO5;M1:VCCIO6 |
| CAN2 | M0,M1 | M0:VCCIO5;M1:VCCIO2 |

Match the corresponding power-domain voltage to the I/O voltage of the CAN peripheral.

The recommended pull-up/pull-down and matching design of the CAN interface is shown below:

| **Signal** | **Connection method** | **Description (chip side)** |
| :---: | :---: | :---: |
| CANx_RX | direct connection | CAN data input |
| CANx_TX | direct connection | CAN data output |

For board-to-board connections, consider adding series resistors (22–100 Ω, subject to signal integrity testing) and a footprint for a TVS device.

The OK3588-UP5 development board supports one CAN interface using an isolated CAN transceiver, with isolation withstand voltage up to 5000 VDC, bus ESD protection up to 15 kV (HBM) and >25 kV/µs transient immunity. The OK3588-UP5 carrier board is also compatible with a higher-level multi-stage surge and burst protection circuit, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_38.png)

#### 3.5.14 Audio Circuit

The OK3588 integrates I2S audio codec U43, which supports microphone input, headphone output, and a 1 W, 8 Ω speaker output.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_39.png)

#### 3.5.15 4G and 5G Interface

The OK3588-UP5 integrates an M.2 Key-B interface compatible with 4G and 5G modules. Since 4G and 5G modules have different supply voltages, toggle S2 to select the corresponding supply voltage.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_40.png)

#### 3.5.16 USB 2.0 and USB 3.0 Circuits

The RK3588 integrates two USB 3.0 OTG controllers (each with an embedded USB 2.0 OTG controller, shown in green below), one USB 3.0 host controller, and two USB 2.0 host controllers.

The internal multiplexing diagram of these controllers and PHYs is shown below:
![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_41.png)

The USB 3.0 OTG0 controller supports SuperSpeed, High-Speed, Full-Speed, and Low-Speed operation. Its embedded USB 2.0 signals use the USB 2.0 OTG PHY, as highlighted in the figure.

**Note: Only TYPEC0_OTG_DM and TYPEC0_OTG_DP support firmware download on the RK3588. Retain this interface and connect TYPEC0_USB20_VBUSDET.**

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_42.png)

The USB 3.0 SS signals (5 Gbps) are multiplexed with DP 1.4 using a USB/DP Combo PHY; the signals are shown in the red box in the figure below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_43.png)

Because the USB 3.0 and USB 2.0 OTG interfaces share a controller, both must operate in the same mode (host or device). Mixed modes are not supported.

The USB 3.0 and DP 1.4 controllers share a combo PHY to implement a USB Type-C port with DisplayPort Alternate Mode. Lane 0 and Lane 2 are shared: they serve as TX lanes in DP mode and RX lanes in USB mode.

The USB 3.0/DP 1.4 combo PHY supports lane swapping (SWAP) and the following five USB Type-C configurations:

- Configuration 1: Type-C, 4 lanes (with DP function)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_44.png)

- Configuration 2: USB 2.0 OTG + DP, 4 lanes (Swap OFF)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_45.png)

- Configuration 3: USB 2.0 OTG + DP, 4 lanes (Swap ON)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_46.png)

- Configuration 4: USB 3.0 OTG0 + DP, 2 lanes (Swap OFF)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_47.png)

- Configuration 5: USB 3.0 OTG + DP, 2 lanes (Swap ON)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_48.png)

By default, the OK3588-UP5 provides two 4-lane USB Type-C interfaces with DP functionality, as shown in the schematic below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_49.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_50.png)

The USB 3.0 host controller has no embedded USB 2.0 host controller. Combine it with USB 2.0 host controller 1 (Configuration 1) or controller 0 (Configuration 2) to implement a standard USB 3.0 host interface.

- Configuration 1: USB 3.0 HOST2 + USB 2.0 HOST1

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_51.png)

- Configuration 2: USB 3.0 HOST2 + USB 2.0 HOST0

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_52.png)

The USB 2.0 host controller uses the USB 2.0 HOST0 PHY. The corresponding signals are highlighted below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_53.png)

**Note:**

- **Retain USB2_A_D_P and USB2_A_D_N for firmware flashing during development and production, even if the application does not use this interface.**

- **USB2_A_D_ID has an internal pull-up of about 200 kΩ to 1.8 V.**

- **USB2_A_D_VBUS detects OTG and device modes. It is active high, with a range of 2.7–3.3 V (typical: 3.0 V). A 100 nF capacitor at the pin is recommended.**

- **USB OTG supports three operating modes:**

    - **OTG mode: The ID pin selects device mode (high) or host mode (low). In device mode, DP is pulled high and enumeration begins only when VBUSDET exceeds 2.3 V.**
    - **Device mode: The ID pin is not required. DP is pulled high and enumeration begins only when VBUSDET exceeds 2.3 V.**
    - **Host mode: The ID and VBUSDET states do not affect host operation. For firmware flashing and ADB debugging via USB2_A_D_P/USB2_A_D_N, switch to device mode and ensure USB2_A_D_VBUS is connected.**

    **For a USB Type-C interface, pull the signal high through a 4.7 kΩ resistor.**

- **To enhance ESD and surge immunity, ESD devices must be reserved on the signals; the ESD parasitic capacitance of USB 2.0 signals must not exceed 3 pF; in addition, 2.2 Ω resistors are connected in series on USB 2.0 DP/DM to enhance ESD and surge immunity.**

- **To suppress electromagnetic radiation, a common-mode choke may be reserved on the signal lines; during debugging, choose to use a resistor or a common-mode choke as appropriate.**

- **If the ID signal is used, to improve ESD and surge immunity, an ESD device must be reserved on the signal and a 100 Ω resistor connected in series; neither may be removed.**

- **In host mode, use a current-limiting switch on the 5 V supply, controlled by a 3.3 V GPIO. Set the current limit for the application. Use 22 µF and >100 nF filter capacitors; for a portable hard drive, increase filter capacitance to >100 µF.**

- **The Type-C protocol requires adding 100 nF AC coupling capacitors on the SSTXP/N lines; 0201 package is recommended for AC coupling capacitors for lower ESR and ESL and reduced trace impedance variation.**

- **ESD devices must be added to all signals of the Type-C connector, placed near the USB connector during layout. For SSTXP/N and SSRXP/N signals, the ESD parasitic capacitance must not exceed 0.3 pF.**

- **USB 2.0 differential impedance: 90 Ω ±10%; maximum intra-pair delay mismatch: <10 mil.**

- **USB 3.0 differential impedance: 90 Ω ±10%; maximum intra-pair delay mismatch: <3 mil.**

#### 3.5.17 SATA 3.0 Circuit

The RK3588 integrates three SATA 3.0 controllers that share PIPE PHY0/1/2 with PCIe and USB3_HOST2. The signal paths are illustrated below.

- SATA port multiplier (PM), with up to 5 devices per port
- SATA transfer rates of 1.5, 3.0, and 6.0 Gb/s
- eSATA support

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_54.png)

The SATA0 controller uses PIPE_PHY0 (shared with the PCIe3.0x1_2 controller).

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_55.png)

The SATA1 controller uses PIPE_PHY1 (shared with the PCIe3.0x1_0 controller).

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_56.png)

The SATA2 controller uses PIPE_PHY2 (shared with the PCIe3.0x1_1 controller and the USB30 HOST2 controller).

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_57.png)

The SATA0/1/2 controllers provide the following control signals:

- SATA0_ACT_LED: LED blinking control output when data is being transferred on the SATA0 interface;
- SATA1_ACT_LED: LED blinking control output when data is being transferred on the SATA1 interface;
- SATA2_ACT_LED: LED blinking control output when data is being transferred on the SATA2 interface;
- SATA_CP_DET: insertion/removal detection input for SATA hot-plug devices;
- SATA_MP_SWITCH: switch detection input for SATA hot-plug devices;
- SATA_CP_POD: power switch control output for SATA hot-plug devices;

SATA_CP_DET, SATA_MP_SWITCH, and SATA_CP_POD are shared by SATA0/1/2 and can be assigned to SATA0, SATA1, or SATA2 through register configuration.
Refer to the pin multiplexing table for the available SATA0_ACT_LED, SATA1_ACT_LED, and SATA2_ACT_LED pin assignments.

**Note:**

- **When designing the slot, the peripheral circuit and power supply must meet the specification requirements.**

- **A 10 nF AC coupling capacitor is connected in series on the TXP/N and RXP/N differential signals of the SATA interface; 0201 package is recommended for AC coupling capacitors for lower ESR and ESL and reduced trace impedance variation.**

- **ESD devices must be added to all signals of the eSATA connector, placed near the connector during layout; the ESD parasitic capacitance must not exceed 0.4 pF.**

#### 3.5.18 PCIe 2.0 and PCIe 3.0 Circuits

The RK3588 provides five PCIe 3.0 controllers (DM: Dual Mode; RC: Root Complex):

1. Controller 0 (4L): PCIe 3.0 ×4, dual mode (DM).
2. Controller 1 (2L): PCIe 3.0 ×2, RC only.
3. Controller 2 (1L0): PCIe 3.0 ×1_0, RC only.
4. Controller 3 (1L1): PCIe 3.0 ×1_1, RC only.
5. Controller 4 (1L2): PCIe 3.0 ×1_2, RC only.

The RK3588 integrates two PCIe 3.0 PHYs (PHY0 and PHY1), with two lanes each.

It also integrates three single-lane PCIe 2.0 combo PHYs: PCIe 2.0/SATA 3.0 PHY0, PCIe 2.0/SATA 3.0 PHY1, and PCIe 2.0/SATA 3.0/USB 3.0 host PHY2.

The following diagram shows the controller-to-PHY mapping:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_58.png)

- Controller 0(4L) Lane0 can only be combined with PCIe 3.0 PHY0 Lane0;
- Controller 1(2L) Lane0 can only be combined with PCIe 3.0 PHY1 Lane0;
- Controller 0(4L) + PCIe 3.0 PHY0 + PCIe 3.0 PHY1 form a 4-lane PCIe 3.0 x4 RC or EP mode, compatible with PCIe 3.0 x2 RC/EP and x1 RC/EP modes;

| FET3588 PCIe Signal |  | PCIe 3.0 x 4Lane RC or EP | PCIe 3.0 x 2Lane RC or EP | PCIe 3.0 x 1Lane RC or EP |
| --- | --- | :---: | :---: | :---: |
| Port0 | PCIE30_PORT0_TX0P/N | ✔ | ✔ | ✔ |
|  | PCIE30_PORT0_RX0P/N | ✔ | ✔ | ✔ |
|  | PCIE30_PORT0_TX1P/N | ✔ | ✔ | ✘ |
|  | PCIE30_PORT0_RX1P/N | ✔ | ✔ | ✘ |
|  | PCIE30_PORT0_REFCLKP/N_IN | ✔ | ✔ | ✔ |
| Port1 | PCIE30_PORT1_TX0P/N | ✔ | ✘ | ✘ |
|  | PCIE30_PORT1_RX0P/N | ✔ | ✘ | ✘ |
|  | PCIE30_PORT1_TX1P/N | ✔ | ✘ | ✘ |
|  | PCIE30_PORT1_RX1P/N | ✔ | ✘ | ✘ |
|  | PCIE30_PORT1_REFCLKP/N_IN | ✔ | ✘ | ✘ |

- Controller 1(2L) + PCIe 3.0 PHY1 form a 2-lane PCIe 3.0 x2 RC mode, compatible with PCIe 3.0 x1 RC mode;

| FET3588 PCIe Signal |  | PCIe 3.0 x 2Lane RC | PCIe 3.0 x 1Lane RC |
| --- | --- | :---: | :---: |
| Port1 | PCIE30_PORT1_TX0P/N | ✔ | ✔ |
|  | PCIE30_PORT1_RX0P/N | ✔ | ✔ |
|  | PCIE30_PORT1_TX1P/N | ✔ | ✘ |
|  | PCIE30_PORT1_RX1P/N | ✔ | ✘ |
|  | PCIE30_PORT1_REFCLKP/N_IN | ✔ | ✔ |

- Controller 2 (1L0) supports PCIe 3.0 x1 RC through lane 1 of PCIe 3.0 PHY0, or PCIe 2.0 x1 RC through PCIe 2.0/SATA 3.0 combo PHY1. These modes are mutually exclusive.

- PCIe 3.0 x1 RC mode signals:

| FET3588 PCIe Signal |  | PCIe 3.0 x 1Lane RC |
| --- | --- | :---: |
| Port0 | PCIE30_PORT0_TX1P/N | ✔ |
|  | PCIE30_PORT0_RX1P/N | ✔ |
|  | PCIE30_PORT0_REFCLKP/N_IN | ✔ |

- PCIe 2.0 x1 RC mode signals:

| FET3588 PCIe Signal |  | PCIe 3.0 x 1Lane RC |
| --- | --- | :---: |
| PCIe 2.0/SATA 3.0 Combo PHY1 | PCIE20_1_TXP/N | ✔ |
|  | PCIE20_1_RXP/N | ✔ |
|  | PCIE20_1_REFCLKP/N | ✔ |

- Controller 3 (1L1) supports PCIe 3.0 x1 RC through lane 1 of PCIe 3.0 PHY1, or PCIe 2.0 x1 RC through PCIe 2.0/SATA 3.0/USB 3.0 host combo PHY2. These modes are mutually exclusive.

- PCIe 3.0 x1 RC mode signals:

| FET3588 PCIe Signal |  | PCIe 3.0 x 1Lane RC |
| --- | --- | :---: |
| Port1 | PCIE30_PORT1_TX1P/N | ✔ |
|  | PCIE30_PORT1_RX1P/N | ✔ |
|  | PCIE30_PORT1_REFCLKP/N_IN | ✔ |

- PCIe 2.0 x1 RC mode signals:

| FET3588 PCIe Signal |  | PCIe 3.0 x 1Lane RC |
| --- | --- | :---: |
| PCIe 2.0/SATA 3.0/USB HOST Combo PHY2 | PCIE20_2_TXP/N | ✔ |
|  | PCIE20_2_RXP/N | ✔ |
|  | PCIE20_2_REFCLKP/N | ✔ |

- Controller 4 (1L2) supports PCIe 2.0 x1 RC through PCIe 2.0/SATA 3.0 combo PHY0.

- The signals corresponding to this mode are:

| FET3588 PCIe Signal |  | PCIe 3.0 x 1Lane RC |
| --- | --- | :---: |
| PCIe 2.0/SATA 3.0 Combo PHY0 | PCIE20_0_TXP/N | ✔ |
|  | PCIE20_0_RXP/N | ✔ |
|  | PCIE20_0_REFCLKP/N | ✔ |

The RK3588 supports combinations of PCIe modes, with up to five modes active simultaneously.

The figure below shows the various PCIe combination modes of the RK3588:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_59.png)

PCIE20_REFCLKP/N supports both input and output modes. By default, it supplies the reference clock to the EP device.
![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_60.png)

PCIE30_REF_CLKP/N supports only input:

- An HCSL-level clock input must be provided
- The clock must meet PCIe 3.0 or higher requirements
- RK3588 PCIe 3.0 x4 RC mode, compatible with PCIe 3.0 x2 RC and x1 RC modes. The reference clock path is shown below:
![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_61.png)
- When two RK3588 devices are cascaded, the EP is another RK3588. Use the same reference clock path and cross-connect TX and RX data lanes.
![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_62.png)
- RK3588 PCIe 3.0 x4-lane EP mode, compatible with PCIe 3.0 x2 EP and x1 EP modes. The reference clock path is shown below:
![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_63.png)

**Default OK3588-UP5 Development Board Configuration**

PCIe 3.0 PHY0 ×2 lanes + PCIe 3.0 PHY1 ×2 lanes; PCIe 2.0/SATA 3.0 PHY0 ×1 lane + PCIe 2.0/SATA 3.0 PHY1 ×1 lane

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_64.png)

**Note: CLK0_CON_P/N, CLK1_CON_P/N, PCIE_A_CLK_P/N, and PCIE_B_CLK_P/N are generated by clock chip U22, as shown below.**

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_65.png)

PCIe 2.0/SATA 3.0 PHY0 x1Lane + PCIe 2.0/SATA 3.0 PHY1 x1Lane

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_66.png)

PCIe 2.0/SATA 3.0/USB 3.0 PHY2 x1Lane

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_67.png)

**Note:**

- **When designing the slot, the peripheral circuit and power supply must meet the specification requirements.**

- **A 100 nF AC coupling capacitor is connected in series on the TXP/N differential signals of the PCIe 2.0 interface; 0201 package is recommended for AC coupling capacitors for lower ESR and ESL and reduced trace impedance variation.**

- **PCIE2.0_CLKREQn and PCIE20_WAKEn must use function pins and cannot be replaced by GPIO; note that when selecting, both must be _M0, _M1 or _M2, not one _M0 and one _M1.**

- **PCIE20_PERSTn can use a function pin or be replaced by GPIO; when using a function pin, it must be in the same _Mx group as PCIE20_CLKREQn and PCIE20_WAKEn.**

- **Standard PCIe slot: PCIE20_CLKREQn, PCIE20_WAKEn and PCIE20_PERSTn are at 3.3 V levels.**

- **PCIE20_PRSNT is the add-in card insertion detection pin and can use GPIO.**

- **When the PCIE20 function is used, the multiplexed SATA/USB30 functions cannot be used; see the description of the corresponding SATA/USB30 function modules.**

- **If the PCIe 2.0 function module is not used, simply leave the data lines PCIE20_TXP/TXN, PCIE20_RXP/RXN and reference clock lines PCIE20_REFCLKP/REFCLKN floating.**

- **The recommended matching design of the PCIe 2.0 interface is shown in the table below:**

    | **Signal** | **Connection method** | **Description** |
    | --- | --- | --- |
    | PCIE20_0/1/2_TXP/TXN | series 100 nF capacitor (0201 package recommended) | PCIe data output |
    | PCIE20_0/1/2_RXP/RXN | direct connection | PCIe data input |
    | PCIE20_0/1/2_REFCLKP/CLKN | direct connection | PCIe reference clock |
    | PCIE20_CLKREQn | series 0 Ω resistor | PCIe reference clock request input (RC mode) |
    | PCIE20_WAKEn | series 0 Ω resistor | PCIe wake input (RC mode) |
    | PCIE20_PERSTn | series 0 Ω resistor | PCIe global reset output (RC mode) |
    | PCIE20_PRSNT | series 0 Ω resistor | add-in card insertion detection input (RC mode) |

- **Differential data trace impedance: 85 Ω ±10%.**

- **Differential clock trace impedance: 100 Ω ±10%.**

- **Maximum intra-pair delay mismatch: <3 mil.**

- **Recommended differential-pair spacing: ≥4 times the PCIe trace width.**

**Note:**

- **When designing the slot, the peripheral circuit and power supply must meet the specification requirements.**

- **A 220 nF AC coupling capacitor is connected in series on the TX0P/N and TX1P/N differential signals of the PCIe 3.0 interface; 0201 package is recommended for AC coupling capacitors for lower ESR and ESL and reduced trace impedance variation.**

- **The correspondence between the PCIE30_CLKREQn, PCIE30_WAKEn, PCIE30_PERSTn and PCIE30X4_BUTTON_RSTN control signals and the controllers is shown below:**

    ![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_68.png)

- **PCIE30_CLKREQn and PCIE30_WAKEn must use function pins and cannot be replaced by GPIO; note: when selecting, they must all be _M0, _M1 or _M2, not one _M0 and one _M1.**

- **PCIE30_PERSTn can use a function pin or be replaced by GPIO; when using a function pin, it must be in the same _Mx group as PCIE30_CLKREQn and PCIE30_WAKEn.**

- **Standard PCIe slot: PCIE30X2_CLKREQn, PCIE30X1_WAKEn and PCIE30_PERSTn are at 3.3 V levels.**

- **PCIE30_PRSNT is the add-in card insertion detection pin and can use GPIO.**

- **PCIE30_BUTTON_RSTN is the external hardware reset; reserve it but do not use it for now.**

- **Two RK3588 devices are cascaded via PCIe with data lines cross-connected, i.e. TX->RX and RX->TX. The control signals PCIE30_CLKREQn and PCIE30_PERSTn are connected one-to-one (e.g. Num1 and Num2 represent the two RK3588 devices,Num1_PCIE30_CLKREQn connects to Num2_PCIE30_CLKREQn, and Num1_PCIE30_PERSTn connects to Num2_PCIE30_PERSTN). The three signals PCIE30_WAKEn, PCIE30_PRSNT and PCIE30_BUTTON_RSTN may be left unconnected/floating.**

- **If the PCIe30 function module is not used, leave the data lines PCIE30_TXP/TXN and PCIE30_RXP/RXN floating, and tie the reference clock lines PCIE30_REFCLKP/REFCLKN to ground or leave them floating.**

- **The REFCLKP/N of the PCIe30 PHY and the slot/peripheral must meet the same-source clock requirement; for example, in the reference design, PHY0/PHY1 and the three slot REFCLKP/N are output from the same clock generator.**

- **The recommended matching design of the PCIe 3.0 interface is shown in the table below:**

    | **Signal** | **Connection method** | **Description** |
    | --- | --- | --- |
    | PCIE30_TX0P/TX0N | series 220 nF capacitor (0201 package recommended) | PCIe data output |
    | PCIE30_RX0P/RX0N | direct connection | PCIe data input |
    | PCIE30_TX1P/TX1N | series 220 nF capacitor (0201 package recommended) | PCIe data output |
    | PCIE30_RX1P/RX1N | direct connection | PCIe data input |
    | PCIE30_REFCLKP/N_IN | direct connection | PCIe reference clock input |
    | PCIE30_CLKREQn | series 0 Ω resistor | PCIe reference clock request input (RC mode)   PCIe reference clock request output (EP mode) |
    | PCIE30_WAKEn | series 0 Ω resistor | PCIe wake input (RC mode)   PCIe wake output (EP mode) |
    | PCIE30_PERSTn | series 0 Ω resistor | PCIe global reset output (RC mode)   PCIe global reset input (EP mode) |
    | PCIE30_PRSNT | series 0 Ω resistor | add-in card insertion detection input (RC mode) |
    | PCIE30_BUTTON_RSTN | series 0 Ω resistor | PCIe external hardware reset output (RC mode)   PCIe external hardware reset input (EP mode) |

- **Differential data trace impedance: 85 Ω ±10%.**

- **Differential clock trace impedance: 100 Ω ±10%.**

- **Maximum intra-pair delay mismatch: <3 mil.**

- **Recommended differential-pair spacing: ≥5 times the PCIe trace width.**

#### 3.5.19 Video Input Interface

The RK3588 provides three types of video input interfaces: MIPI RX, CIF, and HDMI. The MIPI RX interfaces comprise MIPI D-PHY CSI RX and MIPI D-PHY/C-PHY RX.

##### 3.5.19.1 MIPI D-PHY CSI RX Interface

The RK3588 provides two MIPI D-PHY CSI RX interfaces compliant with MIPI v1.2, with a maximum data rate of 2.5 Gbps per lane. The FET3588-UP5 pin distribution is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_69.png)

**MIPI D-PHY CSI0 RX Operating Modes**

- Four-lane mode: MIPI_CSI0_D[3:0] uses MIPI_CSI0_CLK0 as the reference clock.
- Two independent 2-lane interfaces:

- MIPI0_CSI_D[1:0] data references MIPI_CSI0_CLK0;

- MIPI0_CSI_D[3:2] data references MIPI_CSI0_CLK1.

The table below lists the two supported modes:

| Option1 | Sensor1    x4Lane | MIPI_CSI_RX_D0-3   MIPI_CSI_RX_CLK0 |
| :---: | :---: | :---: |
| Option2 | Sensor1    x2Lane   +   Sensor2    x2Lane | MIPI_CSI_RX_D0-1   MIPI_CSI_RX_CLK0 |
|  |  | MIPI_CSI_RX_D2-3   MIPI_CSI_RX_CLK1 |

**MIPI D-PHY CSI1 RX Operating Modes**

- Four-lane mode: MIPI_CSI1_D[3:0] uses MIPI_CSI1_CLK0 as the reference clock.
- Two independent 2-lane interfaces:

- MIPI1_CSI_D[1:0] data references MIPI_CSI1_CLK0;

- MIPI1_CSI_D[3:2] data references MIPI_CSI1_CLK1.

| Option1 | Sensor1    x4Lane | MIPI_CSI_RX_D0-3   MIPI_CSI_RX_CLK0 |
| :---: | :---: | :---: |
| Option2 | Sensor1    x2Lane   +   Sensor2    x2Lane | MIPI_CSI_RX_D0-1   MIPI_CSI_RX_CLK0 |
|  |  | MIPI_CSI_RX_D2-3   MIPI_CSI_RX_CLK1 |

##### 3.5.19.2 MIPI D-PHY/C-PHY RX Interface

The RK3588 has two MIPI D-PHY/C-PHY CSI RX Combo PHYs.

- D-PHY v1.2: lanes 0/1/2/3, maximum data rate of 2.5 Gbps.

- C-PHY v1.1: trios 0/1/2, each comprising three lines (A/B/C), with a maximum data rate of 5.7 Gbps per trio (2.5 Gsps).

The OK3588 is configured for D-PHY by default; the signal pins are shown below. If C-PHY configuration is needed, see the pin multiplexing table for available pin assignments.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_70.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_71.png)

**D-PHY and C-PHY Configuration**

Both RK3588 D-PHY/C-PHY combo PHYs support RX and TX. The CPU pin assignments are shown below:
![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_72.png)  
![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_73.png)

- Combo PHY0: Configure both TX and RX as DPHY0 or both as CPHY0. Mixed D-PHY/C-PHY operation is not supported.
- Combo PHY1: Configure both TX and RX as DPHY1 or both as CPHY1. Mixed D-PHY/C-PHY operation is not supported.

**MIPI D/C-PHY0: D-PHY Operating Mode**

- Four-lane mode: MIPI_DPHY0_RX_D[3:0] uses MIPI_DPHY0_RX_CLK as the reference clock.
- Splitting into two 2-lane interfaces is not supported.

**MIPI D/C-PHY0: C-PHY Operating Mode**

- Supports 0/1/2 Trio, each trio having 3 lines A/B/C,MIPI_CPHY0_RX_TRIO[2:0]_A, MIPI_CPHY0_RX_TRIO[2:0]_B, MIPI_CPHY0_RX_TRIO[2:0]_C.

**MIPI D/C-PHY1: D-PHY Operating Mode**

- Four-lane mode: MIPI_DPHY1_RX_D[3:0] uses MIPI_DPHY1_RX_CLK as the reference clock.
- Splitting into two 2-lane interfaces is not supported.

**MIPI D/C-PHY1: C-PHY Operating Mode**

- Supports 0/1/2 Trio, each trio having 3 lines A/B/C,MIPI_CPHY1_RX_TRIO[2:0]_A, MIPI_CPHY1_RX_TRIO[2:0]_B, MIPI_CPHY1_RX_TRIO[2:0]_C.

By default, the OK3588-UP5 provides four camera interfaces: MIPI_DPHY0_RX (4 lanes), MIPI CSI0 (2 + 2 lanes), and MIPI CSI1 (2 lanes). The schematic is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_74.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_75.png)

**Note:**

- **Differential trace impedance: 100 Ω ±10%.**

- **Single-ended trace impedance: 50 Ω ±10%.**

- **Maximum intra-pair delay mismatch: <3 mil.**

- **Clock-to-data length matching <6 mil.**

- **Recommended differential-pair spacing: >4 times the MIPI trace width, at least 3 times the MIPI trace width.**

- **Recommended spacing between MIPI and other signals: >4 times the MIPI trace width, at least 3 times the MIPI trace width.**

- **When configured as CPHY, the intra-group (TRIO_A\TRIO_B\TRIO_C) maximum delay difference is <3 mil.**

- **Inter-group (TRIO0\TRIO1\TRIO2) length matching requirement <50 mil.**

##### 3.5.19.3 CIF Interface

See the pin multiplexing table for CIF pin assignments. The CIF interface operates at 3.3 V; match its voltage to the camera I/O supply.

The CIF interface supports the following formats:

- Supports BT601 YCbCr 422 8-bit input;

- Supports BT656 YCbCr 422 8-bit input;

- Supports RAW 8/10/12-bit input;

- Supports BT1120 YCbCr 422 8/16-bit input, single/dual-edge sampling;

- Supports 2/4 mixed BT656/BT1120 YCbCr 422 8/16-bit input;

- Supports YUYV sequence configuration.

The 8/10/12/16-bit data mapping of CIF[15:0] is shown in the table below, using MSB alignment.

| **Mode** | **16bit** | **12bit** | **10bit** | **8bit** |
| :---: | :---: | :---: | :---: | :---: |
| CIF_D0 | D0 | -- | -- | -- |
| CIF_D1 | D1 | -- | -- | -- |
| CIF_D2 | D2 | -- | -- | -- |
| CIF_D3 | D3 | -- | -- | -- |
| CIF_D4 | D4 | D0 | -- | -- |
| CIF_D5 | D5 | D1 | -- | -- |
| CIF_D6 | D6 | D2 | D0 | -- |
| CIF_D7 | D7 | D3 | D1 | -- |
| CIF_D8 | D8 | D4 | D2 | D0 |
| CIF_D9 | D9 | D5 | D3 | D1 |
| CIF_D10 | D10 | D6 | D4 | D2 |
| CIF_D11 | D11 | D7 | D5 | D3 |
| CIF_D12 | D12 | D8 | D6 | D4 |
| CIF_D13 | D13 | D9 | D7 | D5 |
| CIF_D14 | D14 | D10 | D8 | D6 |
| CIF_D15 | D15 | D11 | D9 | D7 |

The data mapping of BT1120 16-bit mode is shown below; YC Swap is supported.

| **Pin Name** | **Default mode** | **** | **Swap on** |
| :---: | :---: | --- | :---: |
|  | Pixel #0 | Pixel #1 | Pixel #0 |
| CIF_D0 | Y0[0] | Y1[0] | Cb0[0] |
| CIF_D1 | Y0[1] | Y1[1] | Cb0[1] |
| CIF_D2 | Y0[2] | Y1[2] | Cb0[2] |
| CIF_D3 | Y0[3] | Y1[3] | Cb0[3] |
| CIF_D4 | Y0[4] | Y1[4] | Cb0[4] |
| CIF_D5 | Y0[5] | Y1[5] | Cb0[5] |
| CIF_D6 | Y0[6] | Y1[6] | Cb0[6] |
| CIF_D7 | Y0[7] | Y1[7] | Cb0[7] |
| CIF_D8 | Cb0[0] | Cr0[0] | Y0[0] |
| CIF_D9 | Cb0[1] | Cr0[1] | Y0[1] |
| CIF_D10 | Cb0[2] | Cr0[2] | Y0[2] |
| CIF_D11 | Cb0[3] | Cr0[3] | Y0[3] |
| CIF_D12 | Cb0[4] | Cr0[4] | Y0[4] |
| CIF_D13 | Cb0[5] | Cr0[5] | Y0[5] |
| CIF_D14 | Cb0[6] | Cr0[6] | Y0[6] |
| CIF_D15 | Cb0[7] | Cr0[7] | Y0[7] |

The recommended pull-up/pull-down and matching design of the CIF interface is shown in the table below:

| **Signal** | **Internal pull-up/pull-down** | **Connection method** | **Description (chip side)** |
| :---: | :---: | --- | --- |
| CIF_D[15:0] | pull-down | direct connection; it is recommended to reserve a series resistor near the device end | CIF data input |
| CIF_HREF | pull-down | direct connection; it is recommended to reserve a series resistor near the device end | CIF horizontal sync input |
| CIF_VSYNC | pull-down | direct connection; it is recommended to reserve a series resistor near the device end | CIF vertical sync input |
| CIF_CLKIN | pull-down | series 22 Ω resistor, near the device end | CIF clock input |
| CIF_CLKOUT | pull-down | series 22 Ω resistor, near the chip end | CIF clock output, can be provided to the device as MCLK |

**Note:**

- **Select the DVDD voltage (for example, 1.2 V, 1.5 V, or 1.8 V) according to the camera datasheet. The reference circuit uses 1.2 V by default.**

- **For cameras with high DVDD current requirements, a DC-DC supply rated above 100 mA is recommended.**

- **Follow the power-on sequence specified in the camera datasheet. The reference sequence is 1.8 V → 1.2 V → 2.8 V.**

- **The CIF interface defaults to 3.3 V. Ensure voltage-level compatibility with the camera.**

- **For cameras with autofocus (AF), supply VCC2V8_AF separately or share AVCC2V8_DVP with ferrite bead isolation.**

- **Retain all camera supply decoupling capacitors and place them close to the connector.**

- **The camera PWDN signal must be controlled by GPIO, and the GPIO level must match the camera I/O level.**

- **The camera Reset signal should be controlled by GPIO, with the GPIO level matching the camera I/O level; the 100 nF capacitor on the Reset signal must not be removed and should be placed near the connector to enhance ESD immunity.**

- **The camera MCLK can be obtained from the following:**

    - **CIF_CLKOUT**

    - **MIPI_CAMERA0_CLK**

    - **MIPI_CAMERA1_CLK**

    - **MIPI_CAMERA2_CLK**

    - **MIPI_CAMERA3_CLK**

    - **MIPI_CAMERA4_CLK**

    **The clock level must match the camera I/O level; if not, level shifting or resistor division must be used to match levels**

- **If two cameras are of the same model, check whether their I2C addresses are the same; if they are, two I2C buses are required.**

##### 3.5.19.4 HDMI 2.0 RX Interface

The RK3588 supports HDMI 2.0 RX and is backward compatible with HDMI 1.4b. Supported formats include RGB, YUV444, YUV422, and YUV420, with an input resolution of up to 4K @ 60 Hz.

The HDMI RX TMDS signals are shown below. Retain the 2.2 Ω resistor near the HDMI RX connector to improve ESD and surge immunity.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_76.png)

HDMI_RX_HPDOUT is the HDMI RX controller function multiplexed onto a general-purpose GPIO; its level follows the voltage of its power domain. For the specific pins and levels that can be multiplexed, see the pin multiplexing table.

The HDMI RX controller does not support hardware detection of source insertion or removal. Detection is implemented in software using the following circuit:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_77.png)

When HDMI_RX_DET_L goes low, HDMI_RX_HPDOUT goes high and Q6 turns on. VCC5V_HDMIRX_PORT then supplies 5 V to HDMI_RX_HPD_PORT to complete the handshake with the source.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_78.png)

HDMI_RX_CEC is the HDMI controller CEC function multiplexed onto a general-purpose GPIO. For available pin assignments, see the pin multiplexing table. Its level follows the voltage of its power domain; if the power domain supply voltage changes, the supply of the pull-up resistor in the peripheral circuit must be adjusted accordingly.

The OK3588-UP5 selects HDMI_RX_CEC_M2 as the CEC signal; this pin is at 3.3 V. To prevent reverse current injection, an isolation circuit must be added. Q7 is 2SK3018 by default; if another model is used, its junction capacitance must be equivalent. Excessive junction capacitance will not only affect operation but also fail certification. The reference schematic is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_79.png)

HDMI_RX DDC_SCL/DDC_SDA are the I2C/DDC bus of the HDMI RX controller multiplexed onto general-purpose GPIOs. For available I/O pin assignments, see the pin multiplexing table. Their level follows the voltage of the power domain; if the power domain supply voltage changes, the supply of the pull-up resistors in the peripheral circuit must be adjusted accordingly.

DDC_SCL/DDC_SDA require 5 V signal levels, which the RK3588 I/O does not support. Retain the level-shifting circuit. The reference design uses a 2SK3018 MOS transistor. If an alternative device is used, its junction capacitance must be equivalent; excessive capacitance can impair operation and cause certification failure.

Use the default pull-up resistor values unless a change has been verified.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_80.png)

**Note:**

- **A 0.1 µF decoupling capacitor should be placed on Pin18 of the HDMI connector, close to the connector pin during layout. To enhance ESD immunity, ESD devices must be reserved on the signals; the ESD parasitic capacitance of HDMI 2.0 signals must not exceed 0.4 pF, and that of other signals should not exceed 1 pF.**

- **Differential trace impedance: 100 Ω ±10%.**

- **Maximum intra-pair delay mismatch: <3 mil.**

- **Clock-to-data length matching requirement <200 mil.**

- **Recommended differential-pair spacing: ≥5 times the HDMI trace width.**

- **Recommended spacing between HDMI and other signals: ≥5 times the HDMI trace width.**

#### 3.5.20 Video Output Interface

The RK3588 VOP controller provides four output ports for DP0/DP1/HDMI0/eDP0/HDMI1/eDP1/MIPI DSI0/MIPI DSI1/BT656/BT1120.

The controller supports up to four independent displays (for example, 4K + 4K + 4K + 2K). In 8K mode, only 8K + 4K + 2K is supported; the 8K output combines Post Process0 and Post Process1.

**VOP and Video Output Interface Routing**
![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_81.png)

##### 3.5.20.1 HDMI 2.1/eDP TX Interface

The RK3588 integrates two HDMI/eDP TX Combo PHYs.

The HDMI/eDP TX Combo PHY supports the following two modes:

- HDMI TX mode: Up to 8K @ 60 Hz; RGB, YUV444, and YUV420 (up to 10-bit).

- eDP TX mode: Up to 4K @ 60 Hz; RGB and YUV422 (up to 10-bit).

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_82.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_83.png)

- **HDMI 2.1 TX Mode**

The RK3588 supports HDMI 2.1 and is backward compatible with HDMI 2.0 and HDMI 1.4. HDMI 2.1 uses FRL mode; HDMI 2.0 and earlier modes use TMDS because the PHY uses an AC-coupled voltage-mode driver.

Use 220 nF AC coupling capacitors as shown below. Do not change the capacitance without verification. The 0201 package is recommended to reduce ESR, ESL, and trace impedance variation.

The following circuit uses HDMI TX0 as an example. HDMI TX1 uses the same design.

- HDMI 2.1 mode: HDMI0_TX_ON_H is low, and Q17, Q18, Q19, and Q20 are off.
- HDMI 2.0 or earlier: HDMI0_TX_ON_H is high, and Q17, Q18, Q19, and Q20 are on. The 499 Ω resistor to ground and 50 Ω pull-up at the sink establish a DC bias of approximately 3 V.

**Note:**

**Retain Q17, Q18, Q19, and Q20 even if only HDMI 2.0 and earlier modes are required. These transistors must remain off when the device is unpowered. HDMI CTS Test ID 7-3 (TMDS Voff) requires the unpowered DUT Voff voltage to remain within AVcc ±10 mV.**

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_84.png)

FRL mode embeds the clock in the data lanes and recovers it at the sink, whereas traditional TMDS uses a dedicated clock lane.

The table below shows the relationship between FRL rate and number of lanes:

| **Lane rate** | **Number of lanes** |
| :---: | :---: |
| 3 Gbps | 3 |
| 6 Gbps | 3 |
| 6 Gbps | 4 |
| 8 Gbps | 4 |
| 10 Gbps | 4 |
| 12 Gbps | 4 |

ARC/eARC is supported; audio data is decoded internally in the RK3588 through the HDMI_TX_SBD_P/HDMI_TX_SBD_N signals.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_85.png)

HDMI_TX0_HPD is the HDMI TX controller multiplexed onto a general-purpose GPIO; its level follows the voltage of its power domain. If the power domain supply voltage changes, the supply of the pull-up resistor in the peripheral circuit must be adjusted accordingly.

HDMI_TX0_CEC is the HDMI controller CEC function multiplexed onto a general-purpose GPIO; its level follows the voltage of its power domain. If the power domain supply voltage changes, the supply of the pull-up resistor in the peripheral circuit must be adjusted accordingly.

CEC uses a 3.3 V signal level. When 3.3 V is applied to the CEC pin through a 27 kΩ resistor, the leakage current must not exceed 1.8 µA.
![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_86.png)

Voltage applied to an unpowered RK3588 I/O domain can cause leakage current. For example, a connected and powered HDMI sink (TV or monitor) may drive CEC current into an unpowered RK3588, exceeding 1.8 µA. Add an external isolation circuit, retain the 27 kΩ value of R158, and use the reference 2SK3018 transistor (Q15) or an equivalent device with matching junction capacitance. Excessive capacitance can impair operation and cause certification failure.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_87.png)

HDMI_TX0/1 DDC_SCL/DDC_SDA are the I2C/DDC bus of the HDMI TX0/1 controller multiplexed onto general-purpose GPIOs; their level follows the voltage of the power domain. If the power domain supply voltage changes, the supply of the pull-up resistors in the peripheral circuit must be adjusted accordingly.

DDC_SCL/DDC_SDA require 5 V signal levels, which the RK3588 I/O does not support. Retain the level-shifting circuit using the reference 2SK3018 MOS transistor or an equivalent device with matching junction capacitance. Excessive capacitance can impair operation and cause certification failure.

Use the default pull-up resistor values unless a change has been verified.

The D11 diode must not be removed; it prevents leakage from the sink to VCC_5V0.

Retain the 1 kΩ series resistor between the SDA level-shifting MOS transistor gate and the supply, and the 100 pF capacitor between its gate and source. These components improve timing.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_88.png)

Maintain the voltage at pin 18 of the HDMI connector within 4.8–5.3 V. Retain the 1 µF decoupling capacitor and place it close to the connector pin.

Provide ESD protection on the signal lines. The ESD device parasitic capacitance must not exceed 0.2 pF for HDMI 2.1 signals;

for other signals, the recommended maximum is 1 pF.

**Note:**

- **The Coss of the control MOS transistor must not be too large, otherwise signal quality will be affected; use the model in the reference design or an equivalent Coss value.**

- **Differential trace impedance: 100 Ω ±10%.**

- **Maximum intra-pair delay mismatch: <3 mil.**

- **Inter-pair length matching requirement <200 mil.**

- **Recommended differential-pair spacing: ≥7 times the HDMI trace width.**

- **Recommended spacing between HDMI and other signals: ≥7 times the HDMI trace width.**

- **Avoid using vias where possible.**

- **I/O capacitance to ground must not exceed 0.2 pF.**

- **eDP TX Mode**

eDP v1.3 supports four lanes and an output resolution of up to 4K @ 60 Hz.

- Each lane supports 1.62/2.7/5.4 Gbps;

- Supports 1-lane, 2-lane or 4-lane mode;

- Supports an AUX channel at rates up to 1 Mbps.

eDP TX0 is shown as an example; eDP TX1 is the same as eDP TX0.

A 100 nF AC coupling capacitor must be connected in series on each of eDP_TX0_D0P/D0N, eDP_TX0_D1P/D1N, eDP_TX0_D2P/D2N and eDP_TX0_D3P/D3N. 0201 package is recommended for AC coupling capacitors for lower ESR and ESL and reduced trace impedance variation; during layout, place them close to the FET3588-UP5 pins.

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_89.png)

**Note:**

1. **Differential trace impedance: 85 Ω ±10%.**

2. **Maximum intra-pair delay mismatch: <3 mil.**

3. **Recommended differential-pair spacing: ≥4 times the eDP trace width.**

4. **Recommended spacing between eDP and other signals: ≥4 times the eDP trace width.**

5. **Use no more than two vias per signal.**

##### 3.5.20.2 MIPI D-PHY/C-PHY TX Interface

The RK3588 has two MIPI D-PHY/C-PHY Combo PHY TXs:

- D-PHY v1.2: lanes 0/1/2/3, maximum data rate of 2.5 Gbps.
- C-PHY v1.1: trios 0/1/2, each comprising three lines (A/B/C), with a maximum data rate of 5.7 Gbps per trio (2.5 Gsps).

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_90.png)

**D-PHY and C-PHY Configuration**

- Combo PHY0: Configure both TX and RX as DPHY0 or both as CPHY0. Mixed D-PHY/C-PHY operation is not supported.
- Combo PHY1: Configure both TX and RX as DPHY1 or both as CPHY1. Mixed D-PHY/C-PHY operation is not supported.

**MIPI D/C-PHY0: D-PHY Operating Mode**

- Four-lane mode: MIPI_DPHY0_TX_D[3:0] uses MIPI_DPHY0_TX_CLK as the reference clock.

**MIPI D/C-PHY0: C-PHY Operating Mode**

- Supports 0/1/2 Trio, each trio having 3 lines A/B/C,MIPI_CPHY0_TX_TRIO[2:0]_A, MIPI_CPHY0_TX_TRIO[2:0]_B, MIPI_CPHY0_TX_TRIO[2:0]_C.

**MIPI D/C-PHY1: D-PHY Operating Mode**

- Four-lane mode: MIPI_DPHY1_TX_D[3:0] uses MIPI_DPHY1_TX_CLK as the reference clock.

**MIPI D/C-PHY1: C-PHY Operating Mode**

- Supports 0/1/2 Trio, each trio having 3 lines A/B/C,MIPI_CPHY1_TX_TRIO[2:0]_A, MIPI_CPHY1_TX_TRIO[2:0]_B, MIPI_CPHY1_TX_TRIO[2:0]_C.

The OK3588-UP5 is configured by default with 2 MIPI_DSI interfaces: MIPI_DPHY0_TX_D[3:0] x4Lane and MIPI_DPHY1_TX_D[3:0] x4Lane. The following schematic illustrates the circuit:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_91.png)

**Note:**

- **Differential trace impedance: 100 Ω ±10%.**

- **Maximum intra-pair delay mismatch: <3 mil.**

- **Clock-to-data length matching <6 mil.**

- **Recommended differential-pair spacing: ≥4 times the MIPI trace width, at least 3 times the MIPI trace width.**

- **Recommended spacing between MIPI and other signals: ≥4 times the MIPI trace width, at least 3 times the MIPI trace width.**

- **When configured as CPHY, single-ended trace impedance controlled at 50 Ω ±10%.**

- **Intra-group (TRIO_A\TRIO_B\TRIO_C) maximum delay difference <3 mil.**

- **Inter-group (TRIO0\TRIO1\TRIO2) length matching requirement <50 mil.**

- **Use no more than two vias per signal.**

- **Recommended inter-pair spacing ≥4 times the MIPI trace width.**

- **Recommended spacing between MIPI and other signals: ≥4 times the MIPI trace width.**

##### 3.5.20.3 DP TX Interface

The RK3588 supports two DP 1.4 TX PHYs (combined with USB 3.0), with a maximum output resolution of 8K @ 30 Hz.

- Per-lane data rates: 1.62, 2.7, 5.4, and 8.1 Gbps
- Supports 1-lane, 2-lane or 4-lane mode
- Supports RGB/YUV (up to 10-bit) formats
- Supports Single Stream Transport (SST)

For the multiplexing relationship with USB pins, see Section 3.5.16.

**Note:**

- **Connect 100 nF AC coupling capacitors in series with DP0_TX_D0P/DON, DP0_TX_D1P/D1N, DP0_TX_D2P/D2N, DP0_TX_D3P/D3N, DP1_TX_D0P/D0N, DP1_TX_D1P/D1N, DP1_TX_D2P/D2N, and DP1_TX_D3P/D3N. Use 0201 packages to reduce ESR, ESL, and trace impedance variation. Place the capacitors close to the FET3588-UP5 pins.**

- **Trace impedance controlled differential 100 Ω ±10% (DP-only, no multiplexing), differential 95 Ω ±10% (USB 3.0/DP 1.4 shared).**

- **Intra-pair delay difference <3 mil.**

- **Inter-pair length matching requirement <500 mil.**

- **Recommended differential-pair spacing: ≥6 times the DP trace width.**

- **Recommended spacing between DP and other signals: ≥6 times the DP trace width.**

- **Use no more than two vias per signal.**

- **I/O capacitance to ground must not exceed 0.2 pF.**

##### 3.5.20.4 BT1120 TX Interface

The RK3588 provides a 16-bit BT1120 output interface with a maximum resolution of 1920 × 1080 @ 60 Hz. It is compatible with 8-bit BT656 and supports PAL and NTSC.

The OK3588 multiplexes these pins with GPIO and other functions. Refer to the pin multiplexing table for BT1120 TX pin assignments.

The BT1120 and BT656 multiplexing relationship is shown in the table below:

| **Pin name** | **BT656（8bit）** | **BT1120（16bit）** |
| :---: | :---: | :---: |
| BT1120_CLKOUT | CLKOUT | CLKOUT |
| BT1120_D15 | -- | D15 |
| BT1120_D14 | -- | D14 |
| BT1120_D13 | -- | D13 |
| BT1120_D12 | -- | D12 |
| BT1120_D11 | -- | D11 |
| BT1120_D10 | -- | D10 |
| BT1120_D9 | -- | D9 |
| BT1120_D8 | -- | D8 |
| BT1120_D7 | D7 | D7 |
| BT1120_D6 | D6 | D6 |
| BT1120_D5 | D5 | D5 |
| BT1120_D4 | D4 | D4 |
| BT1120_D3 | D3 | D3 |
| BT1120_D2 | D2 | D2 |
| BT1120_D1 | D1 | D1 |
| BT1120_D0 | D0 | D0 |

The data mapping of the BT1120 output interface is shown below; YC Swap is supported.

| **Pin Name** | **Default mode** | **** | **Swap on** |
| :---: | :---: | --- | :---: |
|  | Pixel #0 | Pixel #1 | Pixel #0 |
| BT1120_D0 | Y0[0] | Y1[0] | Cb0[0] |
| BT1120_D1 | Y0[1] | Y1[1] | Cb0[1] |
| BT1120_D2 | Y0[2] | Y1[2] | Cb0[2] |
| BT1120_D3 | Y0[3] | Y1[3] | Cb0[3] |
| BT1120_D4 | Y0[4] | Y1[4] | Cb0[4] |
| BT1120_D5 | Y0[5] | Y1[5] | Cb0[5] |
| BT1120_D6 | Y0[6] | Y1[6] | Cb0[6] |
| BT1120_D7 | Y0[7] | Y1[7] | Cb0[7] |
| BT1120_D8 | Cb0[0] | Cr0[0] | Y0[0] |
| BT1120_D9 | Cb0[1] | Cr0[1] | Y0[1] |
| BT1120_D10 | Cb0[2] | Cr0[2] | Y0[2] |
| BT1120_D11 | Cb0[3] | Cr0[3] | Y0[3] |
| BT1120_D12 | Cb0[4] | Cr0[4] | Y0[4] |
| BT1120_D13 | Cb0[5] | Cr0[5] | Y0[5] |
| BT1120_D14 | Cb0[6] | Cr0[6] | Y0[6] |
| BT1120_D15 | Cb0[7] | Cr0[7] | Y0[7] |

**Note:**

- **BT1120 output pins default to 3.3 V. Match the I/O voltage to the peripheral supply. Contact Forlinx if 1.8 V is required.**

- **The recommended pull-up/pull-down and matching design of the BT1120 output interface is shown in the table below:**

    | **Signal** | **Internal pull-up/pull-down** | **Connection method** | **Description (chip side)** |
    | :---: | :---: | --- | --- |
    | BT1120_D[15:0] | pull-down | direct connection; if possible, it is recommended to reserve a series resistor near the FET3588-C end | BT1120 data output |
    | BT1120_CLK | pull-down | series 22 Ω resistor, near the device end | BT1120 clock output |

- **For board-to-board connections, consider adding series resistors (22–100 Ω, subject to signal integrity testing) and a footprint for a TVS device.**

## 4. Mechanical Design and Power Consumption

### 4.1 SoM Pin Layout

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_92.png)

### 4.2 Package Design

The SoM uses an LGA package; units are in mm. For the package design, refer to the figure below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_93.png)

### 4.3 Stencil Design

![Image](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3588j-up5/ok3588j-up5-hardware-manual-en/1797407063528_94.png)

**Note: This product requires a stepped solder paste stencil. To ensure soldering yield, follow the "UP5 Series Core Board Mass Production Operation Guide".**

### 4.4 Hardware Design Requirements

#### 4.4.1 I2C Requirements

Multiple target devices may share an I2C bus, provided their addresses do not conflict.

Use a single appropriate set of pull-up resistors on the I2C bus.

Ensure voltage-level compatibility between the SoM I2C interface and the target devices.

#### 4.4.2 USB Design Requirements

To meet the USB eye diagram requirements, the PCB trace length of USB 3.0 TX/RX should not exceed 6 inches.

#### 4.4.3 Unused Signal Pins

Unused SoM signal pins may be left floating; all GND pins must be connected.

#### 4.4.4 Power-On Sequence

Follow the development board reference design when designing a carrier board. Use the CARRIER_BOARD_EN output from the SoM as the carrier board power enable signal to maintain the required power-on sequence. Failure to do so may cause:

- Excessive startup current

- Boot failure

- Irreversible processor damage in the worst case

**Note: For further hardware design information, refer to the "FET3588-UP5_Hardware Design Guide".**

### 4.5 Power Consumption

**Table 4.5.1 Linux System Power Consumption**

| **No.** | **Test item** | **SoM power (W)** | **Development board power (W)** |
| :---: | :---: | :---: | :---: |
| 1 | Peak startup power consumption with no load | 7.77 | 9.78 |
| 2 | Sleep mode power consumption | 0.34 | 0.36 |
| 3 | Standby power consumption with no load | 2.46 | 3.66 |
| 4 | Power consumption under CPU stress + memory stress + eMMC read/write stress test | 7.79 | 8.18 |

**Note:**

- **Peak current: Maximum current during startup.**

- **Steady-state current: Current measured while the system remains at the boot screen after startup.**

- **Test conditions: SoM with 8 GB RAM and 64 GB eMMC; both the SoM and carrier board are powered by 12 V.**
