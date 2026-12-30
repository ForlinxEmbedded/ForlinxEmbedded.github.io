# OKA40i Network Troubleshooting Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/11/2023 | V1.0 | Initial Version |

## Overview

This document introduces network troubleshooting on the OKA40i-C development board; users can refer to it for operation.

## I. Software Issues and Troubleshooting Approach

### 1. Issue 1

`No such device` occurs when operating the Ethernet port.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-troubleshooting/1719456838838_55688c2b_3634_484b_a969_6a148991fee5.png)

Check the messages with `dmesg`; `could not find the PHY` and `cannot probe MDIO bus` appear.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-troubleshooting/1719456839040_486a6573_dd6a_4d40_9e5c_758f1d39c679.png)

Analysis:

A common cause is a pin configuration conflict; inspect the pin configuration and compare it with the pin modifications in the application note.

It may also be a hardware circuit issue; inspect the Ethernet port circuit design and soldering.

### 2. Issue 2

The Ethernet port cannot be brought up normally, but an IP address can be set.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-troubleshooting/1719456839265_cb1587aa_fcd7_4f09_9ea5_5f92397bfc8e.png)

Check `dmesg`; `Initialize hardware error` appears on every operation.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-troubleshooting/1719456839534_570d977c_2e7d_4904_96d2_42cb578f133f.png)

Analysis:

This is generally because the PHY does not output a clock to the MAC controller, causing the MAC internal soft reset to fail. Measure the Ethernet port clock pin to confirm whether the clock is abnormal.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-troubleshooting/1719456839852_75fe55a8_278b_44ce_8db4_de07c0a6036a.png)

Possible causes of clock abnormality: incorrect Ethernet mode configuration (e.g. an RGMII chip configured as MII); or a special PHY mechanism requiring the driver to handle the timing of clock supply to ensure the clock is provided properly.

### 3. Issue 3

`ifconfig: SIOCSIFFLAGS: Invalid argument` appears when bringing up the port.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-troubleshooting/1719456840123_4441f31b_1c25_404d_a502_0f62775dc0a9.png)

Check `dmesg`; `No PHY found!` appears.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-troubleshooting/1719456840363_1ae2fb0b_8b19_4c77_a7e4_5c463721741c.png)

Analysis:

The clock supplied to the PHY may be abnormal, causing the PHY to malfunction.

Check the MDIO pin configuration and whether MDIO has a pull-up resistor.

Check whether the PHY address is correct and whether the power supply is abnormal.

Use an oscilloscope to check the PHY chip reset and inspect the reset circuit.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-troubleshooting/1719456840654_bd00ba62_edae_4056_8f74_576eb321f26f.png)

### 4. Issue 4

Severe packet loss when communicating between the virtual machine and the development board.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-troubleshooting/1719456840948_5dd678e9_5c83_4715_9f1e_2c0e88126fa4.png)

Analysis:

The virtual machine IP duplicates the host IP; change the IP to avoid conflict.

### 5. Approach 1: Troubleshooting Network Issues with `phytool`

`phytool` is a general-purpose tool for debugging registers of most NIC chips (changes are lost on reboot). You need to compile an executable for your platform; the source can be downloaded online at [https://github.com/wkz/phytool](https://github.com/wkz/phytool).

Copy the compiled `phytool` to the board and run `./phytool` directly to see help information, including command formats and parameter meanings.

Taking the YT8512 chip as an example, its datasheet divides registers into two parts: MII REGISTERS and EXTENDED REGISTER. MII REGISTERS are directly accessible, while EXTENDED REGISTER must be accessed through the last two registers of MII REGISTERS.

**MII REGISTERS View/Modify Example**

```text
phytool read NIC name/PHY address/register address						# read the register value
phytool write NIC name/PHY address/register address register value		# write the register value
phytool print NIC name/PHY address											# print NIC information
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-troubleshooting/1719456841173_9468e61c_34c5_4926_9b83_e7f32305872b.png)

**EXTENDED REGISTER View/Modify**

This requires the `0x1e` and `0x1f` registers of MII REGISTERS. Write the address of the EXTENDED REGISTER to `0x1e` in MII REGISTERS, then perform the operation on the EXTENDED REGISTER through `0x1f`.

For example, read/write the Ethernet LED register `0x40c0`.

First write the target register address `0x40c0` to `0x1e`, then perform the desired operation on `0x1f`, such as reading the register or changing its value from `0xc30` to `0x330`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-troubleshooting/1719456841425_cca3aba4_5dfd_4c69_9f88_26caff5d88fa.png)

### 6. Approach 2: Troubleshooting with the ARP Table

In complex network environments, the ARP table can be used to confirm the mapping between IP and MAC addresses of devices on the LAN. ARP is a TCP/IP protocol that obtains a physical address from an IP address. It helps determine whether there is a MAC address conflict or abnormal MAC recognition.

For example, if a PC communicates abnormally with the board's three Ethernet ports, each configured with a different IP and MAC, but `arp -a` on the PC shows the same MAC for all, then ARP resolution has a problem with the IP-to-MAC mapping.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-troubleshooting/1719456841679_8cff654f_24a4_4b18_bab6_0ea195c95aed.png)

### 7. Approach 3: Troubleshooting with Packet Capture

When Ethernet communication data is faulty, capture packets with a packet capture tool and analyze them to determine the cause. (Installation packages and usage instructions are available online.)

We usually install Wireshark and xcap-gr on Windows for packet analysis and injection, and use `tcpdump` on the board to capture packets.

On the board, `tcpdump -i eth0 -w ./emac.pcap` specifies which interface to capture and stores the data in a `.pcap` file. Copy the file to the PC and use Wireshark to inspect the packet contents and analyze whether the data is correct.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-troubleshooting/1719456841959_940c4dce_b139_438e_bcd6_68ca0185e30f.png)

On the PC, xcap-gr can send specified packets to the board to facilitate analysis.

Besides viewing packets, Wireshark itself can capture packets on the PC to check whether outgoing packets are abnormal.

Analysis requires some understanding of protocols and packet structures; refer to online materials such as [https://blog.csdn.net/GFS_lele/article/details/105120405](https://blog.csdn.net/GFS_lele/article/details/105120405).

## II. Hardware Troubleshooting Approach

### 1. Ethernet Port Circuit Principles

The Ethernet port circuit mainly revolves around the Ethernet physical layer transceiver — the PHY chip.

1. First, the PHY chip power supply and reset circuits. The PHY has strict power requirements; design its power supply strictly according to the PHY datasheet. The supply voltage must be accurate, the current output capability must meet the PHY operating current with sufficient margin for stability, and power ripple must be minimized. Some PHYs require a power inductor on the LX pin; select its inductance and current rating strictly per the datasheet.

The PHY reset circuit must also follow the datasheet strictly. Reset is usually active-low, but different PHYs have different requirements for how long the low level must be held. The low-level hold time depends on the software reset signal logic and the values of the reset pull-up resistor and capacitor. Design strictly according to the datasheet.

2. The PHY's external bias resistors must have accurate values with 1% or higher precision.

3. For the PHY clock input, the crystal frequency must match the PHY datasheet, and pay attention to the circuit structure for different crystal types, e.g. active vs. passive crystals; refer to the datasheet for details.

4. PHY mode, signal level, address, and other parameters are determined by external pull-up/pull-down resistors; use values recommended in the datasheet.

Common interface types are as follows:

100M: MII, RMII, SMII

Gigabit: GMII, RGMII, SGMII, QSGMII

Select the PHY mode according to the required interface type and choose the proper signal level with pull-up/pull-down resistors according to the core board pin levels. If signal quality is poor or interference exists, series resistors at the signal source can absorb the interference. When using SMII, SGMII, or QSGMII, pay attention to the selection of coupling capacitors.

5. MDIO management bus: MDIO enables the MAC layer to manage and control the PHY layer. The MAC reads and writes PHY registers over MDIO to control the PHY operating state. MDIO requires a pull-up whose resistance is adjusted according to actual conditions to maximize MDIO signal quality; poor signal quality can easily prevent the CPU from detecting the PHY. In addition to rise edge, slope, amplitude, and ringing requirements, the MDIO hold time after the MDC rising edge when reading data must meet the datasheet specification.

The MDIO bus is synchronous, serial, and half-duplex, consisting of two signal lines: MDIO data and MDC clock. MDIO is bidirectional: when writing PHY registers the CPU drives the bus, and when the PHY replies to the CPU the CPU hands bus control to the PHY. MDC is unidirectional and always driven by the CPU.

6. Network transformer: located between the PHY chip and the Ethernet connector. It (1) strengthens the signal and increases transmission distance; (2) isolates the chip from the external world, improving noise immunity and protecting the chip; (3) normalizes Ethernet port levels so devices at different levels do not affect each other.

When designing the network transformer circuit, note the PHY UTP port drive type: for current-driven types, connect the transformer center tap to power; for voltage-driven types, connect a capacitor from each center tap to ground.

### 2. Level Conversion Issues

When designing an Ethernet port circuit, signal level mismatches may occur, usually on the MDIO management bus, requiring a level conversion circuit to match signal levels between the CPU and PHY for normal communication.

When designing the level conversion circuit, note that MDIO is bidirectional, so a bidirectional level shifter is required to ensure normal communication both when the MAC reads and writes PHY registers. If using an open-drain (OD) level-shifting chip, pay attention to the pull-up resistor values and adjust them according to measured MDIO and MDC waveforms: too large a pull-up causes a very slow rising edge, while too small a pull-up prevents the falling edge from reaching 0 V; both easily cause MDIO communication failure.

### 3. Soldering Issues

Most PHY chips use QFN packages, which demand high soldering quality; make sure the solder joints are reliable, otherwise the chip may malfunction. For batch soldering, ensure enough solder paste on each pad for good contact, and use a proper reflow temperature profile.

### 4. Troubleshooting Approach

When encountering Ethernet problems, first identify the symptom. If the Ethernet port is down, check whether the PHY is successfully attached by seeing whether the interface can be brought up. If no device node appears or bringing up the interface reports that the PHY cannot be found, the PHY is not attached. If the interface starts normally, the PHY is attached.

If the PHY is not attached, troubleshoot as follows:

1. First visually inspect for missing components, wrong component placement, or poor PHY soldering.

2. Check that all power rails are normal and stable, without significant voltage drops or dips, and that filter capacitor values meet requirements.

3. Check that the reset circuit asserts reset, releases reset properly afterward, and holds the reset low level long enough to meet the PHY requirement.

4. Check that the chip clock frequency, amplitude, and signal quality meet the datasheet, and that the clock input topology is correct for its type.

5. Check that the pull-up/pull-down resistors setting the PHY address, mode, and signal level are correct.

6. Check that the MDIO bus waveform amplitude and slope are normal, ringing is not severe, the falling edge reaches 0 V, and the MDIO hold time after the MDC rising edge meets the datasheet.

First get the chip attached successfully, then check whether the Ethernet port links. If the PHY attaches after the checks above but the port still does not work, continue inspecting the data interface section according to the specification of the interface in use.

7. Check that the data lines are connected correctly for the specific interface type, especially the line order for MII, RMII, GMII, and RGMII. Check that the reference clock waveform is normal.

8. Check that the network transformer center taps are connected according to the PHY UTP port drive type.

### 5. PCB Layout and Routing

1. For the power supply section, consider the current magnitude and make traces as wide as needed with sufficient current-carrying capacity. Place filter capacitors as close to the chip as possible, and minimize the power loop of the power inductor connected to the PHY's LX pin to reduce radiation.

2. Place the crystal as close to the PHY as possible and do not route traces underneath it.

3. When routing data lines across layers, place return vias next to the vias to maintain signal continuity. Place series resistors used to absorb interference on data lines at the signal source.

4. When routing the MDIO management bus with multiple PHYs, connect the PHYs in a bus daisy-chain topology without branches. Branching may cause PHYs not to be detected.

5. When routing Gigabit high-speed signals, match data line lengths. For serial buses such as SGMII or QSGMII, use differential routing with length matching and place DC-blocking capacitors at the signal source.

6. When routing the RJ45 Ethernet connector, pay attention to isolated ground.

7. Length-match the differential data lines from the PHY to the RJ45.
