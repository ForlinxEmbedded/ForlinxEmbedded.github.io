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

- The nRESET signal is active-low. Do not add a pull-up resistor on the carrier board. When the 3.3 V supply is not powered, its impedance may be relatively low, potentially holding the reset signal low and preventing the system from starting.

- The high level is provided internally by the SoM.

- Add a reset button to the carrier board. When pressed, the button must pull the reset signal to GND.

- Connect a TVS protection device in parallel with the reset signal, and reserve a footprint for a filter capacitor.

  ![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/general-hardware-design-guide-en/1795505381760_66e4bc24_fc94_4ed3_9a60_fb995ea5ed94.png)

- Route the reset signal away from switching power supply inductors and high-speed clock signals to prevent interference-induced false resets.

#### 1.1.2 Power-On/Power-Off Control (PWRON)

- The PWRON control pin is active-low.
- If the pin is not used, leave it floating. Do not add pull-up or pull-down resistors.
- If a button is used on the carrier board, it must pull the PWRON signal to GND when pressed.
- ESD protection may be added. A debounce capacitor footprint is recommended.

#### 1.1.3 Debug UART

- The debug UART must be routed out for boot log monitoring and startup debugging.
- The default signal level is 3.3 V TTL. Do not connect the UART directly to an RS-232 interface.
- Heterogeneous multi-core platforms, such as Allwinner T536 and NXP i.MX8M, may provide multiple debug UART interfaces for different cores. Each debug UART should be independently accessible as required.
- Connect UART TX and RX signals in a cross-connected configuration. Pay attention to the input and output directions of hardware flow-control signals.
- The UART interface must be designed to prevent back-powering.
- Reserve pull-up resistors for the debug UART TX and RX signals. A resistance of 10 kΩ is preferred. These resistors help prevent unintended UART reception from interfering with system startup.

#### 1.1.4 JTAG Debug Interface

- Heterogeneous multi-core SoCs may provide multiple JTAG interfaces for debugging different processor cores.

### 1.2 General Interface Schematic Design Guidelines

Before designing any interface, consult the *Pin Multiplexing Reference Table* and verify the following:

- Confirm the IO voltage domain (1.8 V, 2.8 V, or 3.3 V).
- Level shifters must be used when signals cross voltage domains.
- Open-drain outputs must have external pull-up resistors.
- Reserve 0 Ω resistors or series resistors on high-speed interfaces for debugging and signal tuning.

#### 1.2.1 I2C (TWI)

- I2C uses open-drain (OD) outputs and requires external pull-up resistors. Place the pull-up resistors as close to the signal source as possible.
- Only one pair of pull-up resistors is allowed on each I2C bus. Do not connect multiple pairs of pull-up resistors in parallel.
- When multiple devices share the same I2C bus, their device addresses must not conflict.
- Some I2C interfaces operate at 1.8 V, while external peripherals may use 3.3 V. A level shifter must be added when the voltage levels are incompatible.
- Some I2C buses are occupied by on-board peripherals on the SoM. Check the Pin Multiplexing Reference Table. Do not reuse these buses on the carrier board.

#### 1.2.2 SPI

- Multiple devices can share an SPI bus and be selected through individual chip-select (CS) signals.
- Some platforms use a 1.8 V IO domain for SPI signals. A level-shifting IC must be added when connecting 3.3 V peripherals.
- Some SPI channels are occupied by the on-board Flash on the SoM and must not be reused on the carrier board. Check the Pin Multiplexing Reference Table.
- Multiple devices can share an SPI bus through individual chip-select signals. Each device can be configured with its own SPI mode.
- Place the series termination resistor on the CLK signal close to the signal source.
- Reserve a 0 Ω resistor in the signal path to facilitate disconnection during debugging.

#### 1.2.3 USB (2.0/3.0/3.1 DRD)

- **USB 2.0:** Uses the differential DP/DM signal pair.
- **USB OTG:** Supports both Host and Device modes.
- USB Host ports can be expanded using a USB hub. A hub cannot expand USB Device functionality.
- **USB 3.0:** Uses differential TX/RX signal pairs.
- The junction capacitance of USB 2.0 TVS devices must be no greater than 3 pF. For USB 3.0 high-speed differential signals, the junction capacitance of TVS devices must be no greater than 0.4 pF.
- AC-coupling capacitors must be added to the USB 3.0 TX differential pairs.
- **VBUS-DET:** Power supply detection signal. Its voltage level follows the IO voltage domain.
- **USB-ID:** OTG Host/Device identification pin. Reserve this pin if Host/Device identification is required.
- The VBUS path on Type-C/OTG interfaces must include reverse-current protection to prevent backfeeding.

#### 1.2.4 SDIO (SD/eMMC)

- eMMC generally occupies one SDIO controller. Do not reuse the corresponding controller on the carrier board.
- The SDIO bus voltage may vary with the operating speed. Do not add pull-up resistors without consulting the SoM Hardware User Manual.
- Hot-plug interfaces must include ESD protection devices.

#### 1.2.5 Display Interfaces (LVDS, RGB-LCD, MIPI-DSI, HDMI, and eDP)

- **LVDS/MIPI-DSI/eDP:** Use differential signaling.
- **RGB-LCD:** Uses single-ended signaling.
- All signals on the HDMI connector must be protected by TVS devices. Place the TVS devices as close to the HDMI connector as possible.
- For TMDS differential pairs, the maximum TVS junction capacitance must not exceed 0.4 pF.
- For DDC_SCL, DDC_SDA, and CEC signals, the maximum TVS junction capacitance must not exceed 1 pF.
- **eDP:** Uses high-speed differential signaling. Reserve pull-up and pull-down resistor footprints for the AUX channel, and add AC-coupling capacitors to the differential signal lines.

#### 1.2.6 Ethernet (RGMII/RMII/SGMII/QSGMII)

- Add pull-up resistors to the MDC and MDIO management bus signals.
- Multiple PHY devices can be connected to a single MDIO bus. Ensure that each PHY device on the bus has a unique address.
- For RGMII/RMII interfaces, check the IO voltage domain (1.8 V or 3.3 V) and ensure that the signal voltage levels are compatible with those of the PHY.
- Some SoMs can provide a 125 MHz clock internally. Other SoMs require the external PHY to provide the reference clock through RGMII_CLKIN.
- The PHY reset signal should be controlled by a GPIO. Reserve an RC power-on reset circuit.
- Reserve series resistors on all

#### 1.2.7 UART, RS-485, and RS-232

- Some UART interfaces operate in a 1.8 V power domain. Check the voltage compatibility when connecting external devices.
- TTL UART interfaces must include back-power protection. Use a circuit similar to the one shown in the reference design. When an external device is powered on, current may flow back into the SoM through the TX/RX signals. This may trigger the PMIC leakage-current detection mechanism and prevent the system from powering on.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/general-hardware-design-guide-en/1791595149450_fd4e9720_fd0c_4eeb_947e_f972eeb0104b.png)

- RS-485 is a half-duplex interface and requires DE/RE control signals for transmission and reception.
- Reserve a 120 Ω termination resistor on the RS-485 bus. A 0 Ω resistor footprint and jumper should be provided for configuration flexibility.
- Add pull-up and pull-down resistors to the RS-485 A/B lines to ensure that the idle differential voltage is greater than 200 mV.
- For different bus nodes, a common ground connection is recommended to reduce common-mode interference.
- UART interfaces may use 3-wire, 4-wire, 5-wire, or 8-wire configurations. Follow the pin definitions in the hardware documentation. Route CTS/RTS flow-control signals as required.

#### 1.2.8 CSI Camera Interfaces (MIPI-CSI/DVP Parallel CSI)

- MIPI-CSI uses differential signaling.
- For multiple cameras, ensure that the I2C addresses on each bus do not conflict. If two cameras have the same I2C address, assign them to separate I2C buses.
- For DVP parallel camera interfaces, check the IO voltage domain. Changing the IO voltage domain affects the signal levels of the entire pin group.
- The software and hardware IO voltage configurations must match. Otherwise, the IO pins may be damaged.
- **MCLK:** Reserve series resistor and voltage-divider resistor footprints for the camera clock signal.
- If no internal MCLK output is available, an external active crystal oscillator may be used to provide the clock.

#### 1.2.9 Audio (I2S/PCM, OWA, and DMIC)

- I2S uses single-ended digital audio signals. Confirm the master/slave configuration between the audio CODEC and the CPU.
- Reserve filter capacitors on I2S clock signals.
- Add an LC filter to the output of Class-D power amplifiers.
- For analog audio interfaces such as LINEOUT and MIC:
  - Isolate analog ground from digital ground.
  - Route analog signals away from high-speed digital signal lines.
  - Differential input is preferred for MIC signals.
- Add ESD protection to headphone and speaker interfaces.

#### 1.2.10 PCIe

- Add AC-coupling capacitors to TX signals.
- Reserve series resistor footprints on RX signals.
- The power supply for M.2 devices must be designed in strict accordance with the applicable specifications.

#### 1.2.11 CAN/CAN-FD

- CAN/CAN-FD uses differential signaling. Select the appropriate design according to the required bus speed.
- Add an external CAN transceiver to the carrier board. An isolated transceiver is recommended for industrial applications.
- Reserve a 120 Ω termination resistor footprint on the bus interface. Provide a 0 Ω resistor footprint and jumper for configuration flexibility.
- In high-speed CAN-FD mode, connect the MCU directly to the transceiver wherever possible to minimize signal delay.

#### 1.2.12 ADC (GPADC/LRADC/KEYADC/TPADC Touch ADC)

- **GPADC:** Check the pin multiplexing configuration. Some ADC channels share pins with GPIOs. Leakage current may increase at higher temperatures and affect measurement accuracy.
- The ADC input voltage must not exceed the maximum allowable pin voltage. Use a resistor divider if the input voltage is too high.
- High-voltage or surge-prone signals should not be connected directly to ADC inputs.

#### 1.2.13 PWM, GPIO, and CIR Infrared

- **GPIO:**
  - Confirm the IO voltage domain and configure the pins as inputs or outputs as required.
  - Check the default pull-up/pull-down state of each GPIO during power-on.
  - Confirm whether the GPIO supports interrupt functionality.
- **PWM:** Multiple PWM channels may be available and can be used for functions such as backlight brightness control.
- **CIR:** For infrared transmission and reception, pay attention to the required driver circuit.

#### 1.2.14 Wi-Fi/BT and 4G/5G Modules

- Confirm the module IO voltage levels, power-on sequence, and crystal load capacitance.
- Reserve a pi-type matching network in the antenna path.
- Use a dedicated DC-DC converter to power 4G/5G modules to support high transient current demands.
- The module RST signal should be controllable through a GPIO.
- Add TVS protection to all SIM card signals. The junction capacitance must not exceed 15 pF.
- Keep RF traces as short as possible and minimize the use of connectors and jumper cables.

#### 1.2.15 Clock and Crystal Design

- Use dedicated crystals for peripheral devices wherever possible. Avoid relying on clock signals generated by the CPU's internal PLL.
- A 4-pin crystal is preferred. Connect both GND pins to ground with sufficient copper to improve ESD immunity.

#### 1.2.16 SATA

- Add TVS protection to SATA 3.0 signals. The maximum TVS junction capacitance must not exceed 0.4 pF.
- Add AC-coupling capacitors in series with the SATA TXP/N and RXP/N differential signals. 0201-package capacitors are recommended.
- The power supply for mechanical hard drives must support at least 2 A on the 12 V rail and at least 2 A on the 5 V rail.

#### 1.2.17 VGA and CVBS

- Add 75 Ω pull-down resistors to VGA_R/G/B signals. The resistor tolerance must be 1%.
- All signals on the VGA connector must be protected by TVS devices. Place the TVS devices as close to the VGA connector as possible.
- Use an 0805-package resistor for the 75 Ω CVBS termination.
- Add TVS protection at the connector. The TVS junction capacitance must not exceed 10 pF.

## 2. PCB Design Guidelines

### 2.1 General PCB Design Requirements

#### 2.1.1 Impedance Control

- The target impedance for single-ended signals is 50 Ω ±10%.
- Differential impedance requirements are listed in the following table.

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

- Keep high-speed signal and clock traces at least 250 mil from the PCB edge.
- Keep high-speed signal and clock traces at least 500 mil away from switching power supply inductors and MOSFETs.
- Clock signals must reference a continuous ground plane. Add ground shielding where necessary.
- For ground shielding traces, add ground stitching vias at intervals of 200 mil.
- Do not route other signal traces beneath the projected footprint of a crystal.
- Place crystal matching capacitors as close as possible to the crystal pins.
- Keep reset signals away from clock signals and switching power supply circuits.
- Maintain a minimum 3W spacing between noise-sensitive signals and noise-generating signals.
- Maintain symmetry when routing differential pairs around bends. Ensure symmetrical via and pad transitions.
- Avoid 90-degree and acute-angle bends. Use 45-degree bends or curved traces wherever possible.
- Add filter capacitors to chip power input interfaces and place them close to the corresponding pins.
- When a high-speed signal must change layers and cross a split in its reference plane, add a stitching capacitor near the transition via. A capacitance in the nF range is recommended.
- Ensure that left-turn and right-turn bends in differential pairs are symmetrical. Keep the routing into and out of pads and vias symmetrical, as shown in the reference figure.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/general-hardware-design-guide-en/1791595149794_db162091_e724_4759_aa4c_88fcdca4e106.png)

- When serpentine routing is required, keep the width of each turning segment at least equal to the trace width. If this cannot be achieved, ensure that the trace width and spacing at the bends still comply with the design rules, as shown in the reference figure.

![](https://assets.forlinx.net/docs_assets/images/platform/p2p/ok3576j-up5/general-hardware-design-guide-en/1791595150176_8a40e8c6_4dd7_40b0_87f5_0ef0ec2509f4.png)

- Run a Design Rule Check (DRC) after completing the PCB layout.

### 2.2 Interface-Specific PCB Routing Guidelines

#### 2.2.1 I2C

- Place pull-up resistors as close to the signal source as possible.
- Some I2C devices are sensitive to signal transitions and may be triggered by even small glitches. When such a device shares an I2C bus with other peripherals, connecting another device may cause the sensitive device to malfunction.
- If necessary, add an RC filter circuit at the sensitive I2C device. Use a capacitor in the pF range.
- Keep the bus routing to the device as short and direct as possible.
- Ground shielding is recommended for the I2C clock line.

#### 2.2.2 USB

- **USB 2.0:** The intra-pair length mismatch must not exceed 20 mil. The total trace length must be less than 6 inches.
- **USB 3.0:** The intra-pair length mismatch must not exceed 12 mil.
- During component placement, position the USB connector as close to the chip as possible to minimize trace length.
- Place USB 3.0 AC-coupling capacitors symmetrically and close to the connector.
- Remove copper beneath the connector and AC-coupling capacitors to maintain impedance continuity.
- Differential pairs must not cross plane splits. If crossing a split is unavoidable, provide continuous ground shielding along the entire route.
- Maintain a spacing of at least 4 times the trace width between differential pairs and other signals.

#### 2.2.3 SDIO

- For 50 MHz signals, keep the trace length below 4 inches. For signals below 50 MHz, keep the trace length below 6 inches.
- Provide continuous ground shielding along the SD_CLK trace, with ground stitching vias at intervals of 300 mil.
- Place the SD_CLK series termination resistor close to the CPU.
- Place TVS devices close to the card connector. ESD current must pass through the TVS devices before reaching the chip.
- Do not route traces or pour copper beneath the card connector. Ensure that the connector shield is properly grounded.

#### 2.2.4 Display Interfaces (LVDS/MIPI-DSI/eDP/HDMI)

- Maintain strict intra-pair length matching for LVDS, MIPI, and eDP differential pairs.
- The intra-pair length mismatch for MIPI/LVDS signals must not exceed 20 mil.
- Maintain a spacing of at least 3 times the trace width between differential pairs. Where possible, add a ground trace between adjacent pairs for isolation.
- Match the lengths of RGB-LCD single-ended signals within each signal group.
- For HDMI TMDS differential pairs, the intra-pair length mismatch must not exceed 12 mil.
- Keep the length difference between differential pairs within 480 mil, while prioritizing impedance continuity.

#### 2.2.5 Ethernet (RGMII/RMII/SGMII)

- Route multiple PHY devices on the MDIO bus in a daisy-chain configuration. Do not use branched routing.
- Place RGMII TX series resistors close to the CPU and RX series resistors close to the PHY.
- Match the lengths of signals within the RGMII TX and RX groups.
- Keep RGMII trace lengths within 5 inches, with an intra-group length mismatch of no more than 120 mil.
- The intra-pair length mismatch for MDI differential pairs must not exceed ±5 mil.
- Provide ground shielding for clock signals.
- Maintain 3W spacing between clock signals and other signal traces.
- A PCB with four or more layers is recommended for Gigabit Ethernet designs.

#### 2.2.6 RS-485/CAN

- Use differential routing for bus signals.
- Reserve footprints for 120 Ω termination resistors.
- Reserve a protective earth (PE) pin on the interface connector.
- Route CANH/CANL and RS-485 A/B signals as tightly coupled, symmetrical differential pairs.
- The recommended differential trace length within the PCB is no more than 10 cm.
- Avoid long parallel routing between these differential signals and other signal traces.

#### 2.2.7 CSI Camera Interface (MIPI-CSI)

- Match the lengths within each MIPI-CSI differential pair.
- Keep MIPI-CSI traces away from antennas and other high-power RF radiation sources.
- Place camera connector power decoupling capacitors as close to the connector as possible.

#### 2.2.8 Audio

- Match the lengths of I2S signals. Reserve series resistor footprints for timing adjustment.
- Reserve filtering for clock signals.
- **SPKP/SPKN:** These signals can drive a speaker individually in single-ended mode or together in differential mode.
  - When using differential drive, route SPKP/SPKN according to differential signal routing requirements and provide ground shielding around the entire pair.
  - A trace width of 20 mil is recommended.
  - Keep the traces as short as possible.
- Route HP_L and HP_R as separate signals with individual ground shielding. Do not combine them into a differential pair.
- For single-ended MIC connections, route each signal separately and provide individual ground shielding.
- For differential MIC connections, use differential routing and provide ground shielding around the entire pair.
- Keep all analog audio signals away from high-speed digital signals and inductors. Ensure that the analog section references a continuous ground plane.

#### 2.2.9 PCIe

- The required impedance for PCIe 2.1 signals depends on the platform:
  - RK3588, RK3576, RK3572, RK3568, and RK3562: 85 Ω.
  - RK3399 and T536: 100 Ω.
- The intra-pair length mismatch must not exceed 5 mil. The total trace length must be less than 6 inches.
- Maintain a spacing of at least 4 times the trace width between differential pairs and between differential pairs and other signals. Ground isolation is recommended.
- Provide continuous ground shielding along the REFCLK differential pair.
- Place AC-coupling capacitors symmetrically and close to the PCIe slot.
- Remove copper beneath the slot pads to maintain impedance continuity.

#### 2.2.10 Wi-Fi/BT RF

- Keep antenna traces as short as possible.
- Do not route other signal traces or power traces on any layer beneath the module antenna or antenna routing area.
- RF traces should be short and wide, with controlled impedance. Use an adjacent reference layer with a continuous ground plane.
- Place the antenna matching network close to the antenna connector.
- Do not route other signals or power traces on any layer beneath the antenna routing area.
- Add ground vias along the RF routing path to form a via fence for isolation.

#### 2.2.11 SATA

- During component placement, position the SATA connector as close to the SoM as possible to minimize trace length.
- The differential pair trace length must be less than 6 inches.
- Maintain a spacing of at least 4 times the trace width between TXP/N and RXP/N pairs. Where possible, add a ground trace between the pairs for isolation.
- Maintain a spacing of at least 4 times the trace width between TXP/N, RXP/N, and other signals. Ground isolation is recommended where possible.
- Place AC-coupling capacitors symmetrically and close to the SATA connector.

#### 2.2.12 DVP

- The signal trace length must be less than 5 inches.
- Keep the delay difference between CLK and DATA/HREF/VSYNC signals within 180 mil.
- Maintain a spacing of at least 2 times the trace width between DVP signals and at least 3 times the trace width between DVP signals and other signals. Ground isolation is recommended where possible.
- Place the CLK series termination resistor close to the CPU (signal source).

#### 2.2.13 CVBS

- The signal trace length must be less than 5 inches.
- Place the 75 Ω termination resistor and filter circuit for the CVBS output close to the connector.
- Use a 37.5 Ω characteristic impedance for CVBS signal traces.
- Ensure that CVBS signals reference a continuous ground plane.

#### 2.2.14 4G/5G and SIM

- Place the DC-DC power supply for the module close to the module.
- Place the SIM card connector close to the module. Keep SIM signal traces no longer than 200 mm wherever possible.
- Keep SIM signals away from RF traces and the VBAT power supply.
- To prevent crosstalk between USIM_CLK and USIM_DATA, do not route these signals too close to each other. Add a ground shielding trace between them.
- Place SIM peripheral components as close to the SIM card connector as possible.
- Do not route traces or pour copper beneath the metal contact