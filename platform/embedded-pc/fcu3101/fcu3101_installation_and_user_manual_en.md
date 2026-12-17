

# Installation User's Manual_V1.0

## 1. Product Overview

The FCU3101 embedded control unit is developed on the basis of Forlinx's FET1126B-S / FET1126BJ-S system-on-module. It runs at up to 1.6 GHz with a quad-core 64-bit Arm Cortex-A53 architecture and integrates NEON, FPU, NPU and MCU. The NPU delivers up to 3.0 TOPS, meeting the requirements of lightweight edge AI computing. The unit supports up to 4 GB of memory and up to 64 GB of storage.

The product uses a system-on-module plus carrier-board design and offers a wide range of hardware interfaces, including Ethernet, Wi-Fi, 4G, RTC, DI, DO, RS485, RS232, USB 3.0 and HDMI. It is the first Forlinx product to adopt the company's family-style enclosure design, and it provides a user-programmable LED strip. Dimensions: 202 mm (L) x 123 mm (W) x 42 mm (H).

Applications: security and surveillance, in-vehicle vision and intelligent transportation, smart home and consumer electronics, industrial vision, energy inspection, and more.

### 1.1 Product Appearance and Interface Layout

**Product Appearance**

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_installation_and_user_manual_en/1787728387005_0df025cb_a363_4729_8f97_38f85be3c5af.png)

**Interface Layout**

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_installation_and_user_manual_en/fcu3101_interface_layout_en.png)

HDMI OUT: Video output port

USB2.0: USB 2.0 host port

ETH0: Gigabit Ethernet port

ETH1: 100 Mbps Ethernet port

DI & DO: Digital input/output ports

RS485 & RS232: Serial communication ports

DC 24V: DC power input

USB3.0: USB 3.0 host port

DEBUG: USB Type-C debug port

KEY: Function key

TF & SIM: TF card and Nano SIM card slots

AUDIO: Analog audio output port

4G: 4G module RF antenna

WIFI: Wi-Fi module RF antenna

LED: Status indicators

## 2. Hardware Specifications

| Item | Specification |
| :--- | --- |
| CPU | Rockchip RV1126B / RV1126BJ<br/>Arm Cortex-A53, 1.6 GHz |
| RAM | Up to 4 GB |
| ROM | eMMC, up to 64 GB |
| HDMI OUT | Maximum resolution: 1920 x 1080 |
| USB | USB 2.0 host + USB 3.0 host |
| Ethernet | 1 x 10/100/1000 Mbps auto-negotiating port + 1 x 10/100 Mbps auto-negotiating port |
| DO | 2 channels, digital output, normally open by default, contact rating 5 A / 30 VDC |
| DI | 2 channels, digital input, dry contact |
| RS232 | 2 channels, 115200 bps |
| RS485 | 2 channels, 115200 bps; no termination resistor by default. A 120 Ohm terminator can be selected via the internal DIP switch (see the appendix). |
| Power IN | Nominal 24 VDC; wide-range 9 to 36 VDC input, with reverse-polarity and overcurrent protection |
| DEBUG | USB Type-C serial debug; USB serial driver: CH340 |
| TF | Supports cards up to 128 GB |
| AUDIO | 3.5 mm AUX jack, analog audio output |
| 4G | Quectel EC20 module supported by default |
| WIFI & BT | Wi-Fi 4 + Bluetooth 4.2; Wi-Fi supports STA and AP modes |
| RTC | Real-time clock |
| LED 1 | Four LEDs indicating power, system running, and two user-defined indicators |
| LED 2 | Status LED strip on the enclosure |
| Dimensions | 202 mm x 123 mm x 42 mm (L x W x H) |
| Mounting | Desktop / mounting brackets |
| EMC | Level 3 protection |

## 3. Appendix

**RS485 Termination Resistor Location**

Set the DIP switch shown below to ON to select the 120 Ohm RS485 termination resistor.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_installation_and_user_manual_en/1787728388246_09c539a9_0ed2_4fe0_a500_fcca8bb328fe.jpeg)

**Mechanical Dimensions**

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu3101/fcu3101_installation_and_user_manual_en/1787728388688_9854aae8_6a99_4db9_97b5_444ecdb91d27.png)

L: 202 mm   W: 123 mm   H: 42 mm

Overall dimensions.

**Note: The mounting-bracket screws are M3.**

## 4. Power Consumption

| No. | Test Item | Power (W) |
| :---: | :---: | :---: |
| 1 | Peak power at startup with no load | 6.5 |
| 2 | Standby with no load | 2.8 |
| 3 | CPU at 100% utilization | 4.4 |
| 4 | Memory at 100% utilization | 3.5 |
| 5 | Full-interface test program running | 8.6 |
