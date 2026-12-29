# General Hardware Design Guide_V1.0

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Overview

- This is a general hardware design guide that consolidates design considerations common across platforms. It is intended for reference only and does not target any specific chip, solution, or product.
- The interfaces described here are not supported or required by every platform and product. Customers and project teams should refer only to the sections relevant to the interfaces and features they actually use.
- Different platforms may differ in pin definitions, electrical characteristics, timing requirements, power domains, protection circuits, layout and routing, and EMC/ESD requirements for the same interface. If this document conflicts with a platform datasheet, reference design, application note, or product specification, the official platform documentation and the actual project requirements take precedence.
- A general guide cannot cover every difference between platforms and projects. For a specific design, always prioritize the official documentation for the selected platform, chip, module, and product.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | :---: |
| 25/12/2026 | V1.0 | Initial release |

## 1. Schematic Design Guidelines

### 1.1 Basic Control and Debug Interfaces

#### 1.1.1 Reset Signal

1. nRESET is active low. **Do not add a pull-up resistor on the carrier board (an unpowered 3.3 V rail has relatively low impedance and may hold the reset line low, trapping the board in a boot loop); the high level is provided internally by the SoM.**
2. Add a reset button on the carrier board that pulls nRESET to ground when pressed. Add a TVS diode in parallel and reserve space for a filter capacitor:

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/general-hardware-design-guide-en/1795505381760_66e4bc24_fc94_4ed3_9a60_fb995ea5ed94.png)

3. Route the reset trace away from switching regulator inductors and high-speed clock signals to avoid false resets caused by interference.

#### 1.1.2 Power On/Off (PWRON)

1. The PWRON pin is active low.
2. Leave the pin floating when unused; **do not add pull-up or pull-down resistors**. On the carrier board, connect a button to pull PWRON to GND. ESD protection devices may be added, and a debounce capacitor is recommended.

#### 1.1.3 Debug Serial Port

- Bring out the UART debug serial port for boot log debugging. It uses 3.3 V TTL levels by default; do not connect it directly to RS232 levels.
- Heterogeneous multi-core SoCs (such as Allwinner T536 and NXP i.MX 8M) provide multiple debug UARTs. Bring out each independent debug UART as needed.
- Cross-connect TX and RX, and pay attention to the input/output direction of flow-control pins.
- Add reverse-leakage protection to the serial port.
- Reserve pull-up resistors (10 kΩ preferred) on the debug UART TX and RX lines to prevent spurious reception from affecting boot.

#### 1.1.4 JTAG Debug Interface

1. Heterogeneous multi-core SoCs provide multiple JTAG interfaces for debugging different cores.

### 1.2 General Interface Schematic Design

**Before designing any interface, consult the Pin Multiplexing Mapping Table.** Confirm the IO voltage domain (1.8 V / 2.8 V / 3.3 V). Level shifting is mandatory when crossing voltage domains; open-drain outputs require external pull-ups; reserve 0 Ω or series resistors on high-speed interfaces for debugging.

#### 1.2.1 I2C (TWI)

1. I2C uses open-drain (OD) outputs and **requires external pull-up resistors placed as close to the source as possible**. Only one pair of pull-ups is allowed per I2C bus; do not connect multiple pull-up pairs in parallel.
2. When multiple peripherals share a bus, their I2C device addresses must not conflict.
3. Some I2C interfaces operate at 1.8 V while peripherals are 3.3 V devices; add level shifting.
4. Some I2C buses are occupied by onboard peripherals on the SoM (see the Pin Multiplexing Table). Do not reuse those buses on the carrier board.

#### 1.2.2 SPI

1. Use the CS (chip select) signal to select among multiple devices on the bus.
2. On some platforms, SPI pins are in the 1.8 V domain; when connecting 3.3 V peripherals, add a level-shifter IC.
3. Some SPI channels are used by the onboard flash on the SoM and cannot be reused on the carrier board (see the Pin Multiplexing Table).
4. Each device on an SPI bus can be configured in its own SPI mode via its chip-select signal.
5. Place the series matching resistor on the CLK signal close to the source. Reserve 0 Ω resistors on signals to allow disconnection during debugging.

#### 1.2.3 USB (2.0 / 3.0 / 3.1 DRD)

1. USB 2.0 uses differential DP/DM pairs.
2. USB OTG supports both Host and Device modes.
3. A USB hub can expand Host ports, but **cannot expand Device functionality**.
4. USB 3.0 uses differential TX/RX pairs.
5. For USB 2.0 TVS diodes, junction capacitance must be ≤ 3 pF; for USB 3.0 high-speed differential TVS diodes, ≤ 0.4 pF.
6. Add AC coupling capacitors on the USB 3.0 TX differential pair.
7. VBUS_DET: power-supply detection signal; its level follows the IO domain.
8. USB_ID: OTG Host/Device identification pin; reserve it if role detection is required.
9. Add reverse-current (backfeed) protection on VBUS for Type-C/OTG.

#### 1.2.4 SDIO (SD / eMMC)

1. eMMC typically occupies one SDIO controller; do not reuse it on the carrier board.
2. SDIO bus voltage varies with speed. **Do not add pull-ups without authorization;** follow the SoM hardware manual.
3. Add ESD protection devices to hot-pluggable interfaces.

#### 1.2.5 Display Interfaces (LVDS, RGB-LCD, MIPI-DSI, HDMI, eDP)

1. LVDS / MIPI-DSI / eDP: differential signals.
2. RGB LCD: single-ended signals.
3. Add TVS protection to all signals of the HDMI connector, placed as close to the connector as possible. For TMDS differential pairs, the maximum TVS junction capacitance must not exceed 0.4 pF.
4. For DDC_SCL/SDA/CEC signals, the maximum TVS junction capacitance must not exceed 1 pF.
5. eDP is a high-speed differential interface. Reserve pull-up/pull-down resistors on the AUX channel and add DC-blocking capacitors on the differential lines.

#### 1.2.6 Ethernet (RGMII / RMII / SGMII / QSGMII)

1. **Add pull-up resistors on the MDC and MDIO management bus.**
2. Multiple PHYs can share one MDIO bus; ensure their PHY addresses do not conflict.
3. For RGMII/RMII, check the IO voltage domain (1.8 V / 3.3 V) and match the signal voltage domain to the PHY.
4. Some SoMs provide an internal 125 MHz clock; others require an external PHY to supply the reference clock RGMII_CLKIN.
5. Make PHY reset GPIO-controllable and reserve an RC power-on reset circuit.
6. Reserve series resistors on all MDIO/RGMII signals for debugging.

#### 1.2.7 UART, RS485, RS232

1. Some UARTs are in a 1.8 V power domain; match voltage levels with external devices.
2. Add reverse-leakage protection to TTL serial peripherals using the circuit shown below: a powered external device can feed current backward through TX/RX into the SoM, causing the PMIC leakage detection to block power-on.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/general-hardware-design-guide-en/1791595149450_fd4e9720_fd0c_4eeb_947e_f972eeb0104b.png)

3. RS485 is half-duplex and requires DE/RE transmit/receive control pins. Reserve a 120 Ω termination resistor on the bus (compatible with a 0 Ω pad plus jumper cap). Add pull-up/pull-down resistors on the A/B lines to keep the idle differential voltage > 200 mV. Common ground between nodes is recommended to reduce common-mode interference.
4. UARTs can be 3-wire, 4-wire, 5-wire, or 8-wire. Follow the pin definition table when designing hardware, and bring out flow-control pins CTS/RTS as needed.

#### 1.2.8 CSI Camera (MIPI-CSI / DVP Parallel CSI)

1. MIPI-CSI uses a differential bus.
2. For multiple cameras, ensure I2C addresses do not conflict; assign a separate I2C bus when addresses are the same.
3. For DVP parallel cameras, check the IO voltage domain: changing the IO domain voltage changes the level of the entire pin group. Software and hardware levels must match, or the IO will be damaged.
4. For the camera MCLK clock, reserve series and voltage-divider resistors. If no internal MCLK output is available, use an external active oscillator.

#### 1.2.9 Audio (I2S/PCM, OWA, DMIC)

1. I2S digital audio uses single-ended signals. Confirm the master/slave mode of the CODEC and CPU.
2. Reserve filter capacitors on I2S clocks; add an LC filter to Class-D amplifier outputs.
3. For analog audio LINEOUT/MIC, isolate analog ground from digital ground and route analog signals away from high-speed digital lines. Use differential input for the MIC where possible.
4. Add ESD protection on headphone and speaker interfaces.

#### 1.2.10 PCIe

1. Add DC-blocking coupling capacitors on TX signals and reserve series resistors on RX.
2. Design M.2 device power strictly in accordance with the specification.

#### 1.2.11 CAN / CAN-FD

1. CAN/CAN-FD uses a differential bus; mind the bit rate.
2. Add an external CAN transceiver on the carrier board; isolated transceivers are recommended for industrial applications.
3. Reserve a 120 Ω termination resistor on the bus interface (compatible with a 0 Ω pad plus jumper cap).
4. In CAN-FD high-speed mode, connect the MCU directly to the transceiver with minimal delay.

#### 1.2.12 ADC (GPADC / LRADC / KEYADC / TPADC Touch ADC)

1. GPADC: check pin multiplexing, as some channels share pins with GPIO. Leakage current increases with temperature and affects accuracy.
2. The ADC input voltage must not exceed the maximum pin rating; use a resistor divider if necessary. Do not feed high-voltage surge ports directly into the ADC.

#### 1.2.13 PWM, GPIO, CIR Infrared

1. GPIO: confirm the IO voltage domain and input/output configuration, the default pull-up/pull-down state at power-on, and interrupt support.
2. PWM: multiple PWM channels can be used for backlight dimming.
3. CIR infrared transceiver: pay attention to the driver circuit.

#### 1.2.14 Wi-Fi & BT, 4G/5G Modules

1. Confirm module IO levels, power-up sequence, and crystal load capacitance; reserve a π-type matching network in the antenna path.
2. Power 4G/5G modules from a dedicated DC-DC converter to handle transient high currents; make RST GPIO-controllable.
3. Add TVS protection (junction capacitance ≤ 15 pF) to all SIM card signals.
4. Keep RF traces as short as possible and minimize connectors and jumper wires.

#### 1.2.15 Clock and Crystal Design

1. Use dedicated external crystals for peripherals wherever possible instead of relying on CPU internal PLL clock outputs.
2. Prefer 4-pin crystals with both GND pins well grounded to improve ESD immunity.

#### 1.2.16 SATA

1. SATA 3.0 signals require TVS protection with maximum junction capacitance ≤ 0.4 pF.
2. Place AC coupling capacitors in series on the SATA TXP/N and RXP/N differential pairs; 0201 package is recommended.
3. Design the 12 V power rail of the HDD connector for at least 2 A and the 5 V rail for at least 2 A.

#### 1.2.17 VGA & CVBS

1. VGA_R/G/B require 75 Ω pull-down resistors with 1% tolerance.
2. Add TVS protection to all signals of the VGA connector, placed as close to the connector as possible.
3. Use 0805 package for the 75 Ω resistor on the CVBS port.
4. Add TVS protection at connector ports, with junction capacitance ≤ 10 pF.

## 2. PCB Design Guidelines

### 2.1 General PCB Fundamentals

Single-ended signal impedance: 50 Ω ± 10%. Differential impedance requirements are listed below.

| **Interface Type** | **Differential Impedance Requirement** |
| :--- | :--- |
| USB 2.0 | 90 Ω ± 10% differential |
| USB 3.0 | 90 Ω ± 10% differential |
| LVDS / MIPI-DSI / CSI / HDMI | 100 Ω ± 10% differential |
| Ethernet MDI | 100 Ω ± 10% differential |
| PCIe clock lines | 100 Ω ± 10% differential |
| PCIe 3.0 signal lines | 85 Ω ± 10% differential |
| SATA | 100 Ω differential |
| DP | 100 Ω differential; 95 Ω differential when multiplexed with USB 3.0 |
| SDIO | 50 Ω single-ended |
| LCD | 50 Ω single-ended |
| Antenna | 50 Ω single-ended |
| All MII signals | 50 Ω single-ended |
| VGA | 75 Ω single-ended |

1. Route high-speed signals and clock traces ≥ 250 mil from the board edge, and ≥ 500 mil away from switching regulator inductors and MOSFETs.
2. Reference clock traces to a solid ground plane; use guard traces where necessary, with a ground via every 200 mil.
3. Do not route any other signal traces underneath the crystal body. Place matching capacitors right next to the crystal pins.
4. Keep reset signals away from clocks and switching power supplies.
5. Follow the **3W rule** between interfering and sensitive signals. Make turns within a differential pair symmetric, and keep via and pad transitions symmetric. Avoid right-angle and acute-angle turns; prefer 45° bends or arcs.
6. Add filter capacitors at IC power inputs, placed close to the pins.
7. When a high-speed trace changes layers across a plane split, place a bridging capacitor (in the nF range) close to the via.
8. Left and right turns of a differential pair must be consistent, and transitions into and out of pads and vias must be symmetric, as shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/general-hardware-design-guide-en/1791595149794_db162091_e724_4759_aa4c_88fcdca4e106.png)

9. When serpentine tuning is needed, keep the width of the corner segment at least equal to the trace width. If this is unavoidable, make sure the trace width and clearance at the corners still meet the design rules, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/general-hardware-design-guide-en/1791595150176_8a40e8c6_4dd7_40b0_87f5_0ef0ec2509f4.png)

10. Run a DRC check after routing is complete.

### 2.2 Interface-Specific PCB Routing Guidelines

#### 2.2.1 I2C

1. Place pull-up resistors as close to the signal source as possible.
2. If an I2C device is sensitive to edge triggers and can be falsely triggered by small glitches, so that plugging in another device on the same bus prevents the sensitive device from working, add an RC filter at the I2C device with a pF-range capacitor. Keep the bus runs to that device short, and guard the clock line with ground traces where possible.

#### 2.2.2 USB

1. USB 2.0 intra-pair length mismatch ≤ 20 mil; total trace length < 6 inch.
2. USB 3.0 intra-pair mismatch ≤ 12 mil.
3. Place the USB connector close to the chip in the overall layout and keep traces as short as possible.
4. Place USB 3.0 AC coupling capacitors symmetrically close to the connector.
5. Cut out the reference planes underneath the connector and coupling capacitors to maintain impedance continuity.
6. Do not route differential traces across plane splits; if crossing is unavoidable, guard the entire run with ground traces. Keep differential-to-other-signal spacing ≥ 4 times the trace width.

#### 2.2.3 SDIO

1. For 50 MHz operation, trace length < 4 inch; for ≤ 50 MHz, < 6 inch.
2. Guard the entire SD_CLK trace with ground traces, with a ground via every 300 mil.
3. Place the SD_CLK series matching resistor close to the CPU end.
4. Place TVS diodes close to the card socket so ESD passes through the TVS before reaching the chip. Do not route traces or pour copper underneath the socket, and ground the shell solidly.

#### 2.2.4 Display Interfaces (LVDS / MIPI-DSI / eDP / HDMI)

1. Strictly length-match each differential pair for LVDS/MIPI/eDP; intra-pair skew ≤ 20 mil for MIPI/LVDS.
2. Keep spacing between differential pairs ≥ 3 times the trace width; where space permits, isolate them with a ground trace.
3. Length-match signals within each group for RGB-LCD single-ended signals.
4. For HDMI TMDS, intra-pair skew ≤ 12 mil; inter-pair length skew ≤ 480 mil, with impedance continuity taking priority.

#### 2.2.5 Ethernet (RGMII / RMII / SGMII)

1. Route MDIO to multiple PHYs in a daisy chain; no branching is allowed.
2. Place RGMII TX series resistors close to the CPU end and RX series resistors close to the PHY end.
3. Length-match signals within the RGMII TX and RX groups; trace length ≤ 5 inch and intra-group length mismatch ≤ 120 mil.
4. MDI intra-pair mismatch ≤ ±5 mil.
5. Guard clock traces with ground traces and maintain 3W spacing from other signals.
6. Use a 4-layer or higher board for Gigabit Ethernet.

#### 2.2.6 RS485 / CAN

1. Use differential routing.
2. Reserve 120 Ω termination resistor pads, and reserve a protective ground pin on the interface connector.
3. Route CANH/CANL and 485A/B closely and symmetrically. Keep on-board differential trace length ≤ 10 cm, and avoid long parallel runs with other signals.

#### 2.2.7 CSI Camera (MIPI-CSI)

Length-match each MIPI-CSI differential pair. Keep traces away from antennas and other high-power radiating devices. Place power decoupling capacitors for the camera connector right next to the connector.

#### 2.2.8 Audio

1. Length-match I2S signals and reserve series resistors for fine-tuning timing. Reserve filter capacitors on clocks.
2. SPKP and SPKN can drive the speaker independently as single-ended signals, or jointly in differential mode. For differential drive, route SPKP/SPKN according to differential signal rules with the whole group guarded by ground traces; a trace width of 20 mil is recommended, and traces should be as short as possible.
3. Guard left and right channels HP_L and HP_R separately; do not combine them into a differential pair.
4. For single-ended MIC connections, route each separately with its own guard traces. For differential MIC connections, route as a differential pair and guard the whole group with ground traces.
5. Keep all analog audio traces away from high-speed digital signals and inductors, and reference the analog area to a solid ground plane.

#### 2.2.9 PCIe

1. PCIe 2.1 impedance requirements vary by platform: RK3588, RK3576, RK3572, RK3568 and RK3562 require 85 Ω, while RK3399 and T536 require 100 Ω.
2. Intra-pair length mismatch ≤ 5 mil; total trace length < 6 inch.
3. Keep spacing between differential pairs and between differential pairs and other signals ≥ 4 times the trace width; add ground isolation where possible. Guard the entire REFCLK differential pair with ground traces.
4. Place AC coupling capacitors symmetrically close to the PCIe slot. Cut out the reference planes underneath the slot pads to maintain impedance.

#### 2.2.10 Wi-Fi / BT RF

1. Keep antenna traces as short as possible.
2. Do not route any other signals or power on any layer underneath the module antenna and antenna trace area.
3. RF traces should be short and wide with controlled impedance, so reference them to a solid ground plane on the adjacent layer.
4. Place the antenna matching circuit close to the antenna connector. No other traces or power are allowed on any layer in the antenna trace area, and isolate the area with a ground via wall.

#### 2.2.11 SATA

1. Place the SATA connector close to the SoM in the overall layout and keep traces as short as possible.
2. Differential pair trace length must be < 6 inch.
3. Keep spacing between TXP/N and RXP/N ≥ 4 times the trace width, and between TXP/N or RXP/N and other signals ≥ 4 times the trace width; add ground isolation between them where possible.
4. Place AC coupling capacitors symmetrically close to the SATA connector.

#### 2.2.12 DVP

1. Signal trace length must be < 5 inch.
2. Keep skew between CLK and DATA, HREF and VSYNC within 180 mil.
3. Keep spacing between DVP signals ≥ 2 times the trace width, and between DVP and other signals ≥ 3 times the trace width; add ground isolation where possible.
4. Place the CLK series matching resistor close to the CPU end (source end).

#### 2.2.13 CVBS

1. Signal trace length must be < 5 inch.
2. Place the 75 Ω termination resistor and filter circuit for CVBS output close to the connector.
3. Match CVBS signal traces to 37.5 Ω impedance.
4. Reference CVBS signals to a solid ground plane.

#### 2.2.14 4G/5G & SIM

1. Place the DC-DC converter powering the module close to the module.
2. Place the SIM socket close to the module. Keep SIM signal trace lengths ≤ 200 mm where possible, and route SIM signals away from RF traces and VBAT power.
3. To prevent crosstalk between USIM_CLK and USIM_DATA, do not route them too close together; add ground shielding between the two traces.
4. Place SIM card peripheral components as close to the SIM socket as possible.
5. Do not pour copper or route traces in the metal contact area of the SIM socket.
