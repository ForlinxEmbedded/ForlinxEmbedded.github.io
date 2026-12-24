# Troubleshooting Custom Carrier Board Boot Issues (General Skills)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## Overview

This document describes common issues encountered when developing with Forlinx SoMs. It is updated periodically without version numbering.

## SoM LED Status

Each Forlinx SoM has one red and one blue LED.

The red LED indicates SoM power. If it is off, the SoM power supply is abnormal; check the power circuitry on the carrier board.

The blue LED is a heartbeat indicator. If the kernel boots and the system runs normally, this LED breathes/blinks steadily.

## Common Platform

### Q: No console output at all after powering on the SoM

1. Check whether the red SoM power LED is on. If it is off, check the carrier board power supply.
2. Check whether pull-up resistors are designed on `emmc_boot`, `resten`, and `recovery`. Adding pull-up resistors prevents the device from booting; if not required, leave these three signals floating.
3. Inspect the soldering for solder bridges or shorts, especially around `emmc_boot`, `resten`, and `recovery`, where TVS devices may be used and solder bridging is a risk.
4. If none of the three signals has pull-up/pull-down resistors and there are no soldering defects, measure whether the level on each signal is pulled low to 0 when the corresponding button is pressed. If not, check the circuit again for pull-ups or leakage.
5. The button itself may be normally closed, keeping the three signals permanently low and preventing boot.
6. Check whether `EXT_EN` is high.
7. Check whether the SoM connector is seated properly.
8. Check the debug port and debug cable. If your design does not include PCIe 3.0, try a test image with that function disabled and observe the SoM heartbeat LED. If the heartbeat LED blinks normally, the issue lies with the debug serial port.

## RK3568

### Q: FET3568 SoMs from earlier batches boot normally, but new batches fail to boot or crash during operation

First check whether you are using the latest software package. If not, download the latest software from the "Downloads" section of the Forlinx forum (`RK3568 Downloads`, `XXX Development Board Product Release Record`) and upgrade all software. If a full upgrade is not possible, try upgrading `rkbin` alone. See "Recommendation to Upgrade rkbin to the Latest Version".

### Q: FET3568-C SoM fails to boot on fast power cycles

When the PMIC sees the 5 V supply drop to 4.5 V and then rise rapidly, it may stop generating downstream power rails. Add a slow-start circuit on the carrier board in the hardware design.

### Q: FET3568-C SoM occasionally fails to boot or prints "Please Contact Forlinx" after a WDT or reset-button reboot

You can work around this issue by fixing the CPU frequency to `performance` mode.

### Q: FET3568-C SoM stalls at PCIe in the debug console and then reboots

If PCIe 3.0 is not implemented on the carrier board, the RK3568 PCIe controller cannot detect the PCIe reference clock when enabled, which delays U-Boot watchdog feeding and eventually causes repeated reboots. Disable PCIe 3.0 in the kernel device tree if the carrier board does not implement it.

If PCIe 3.0 is implemented and the issue still occurs, check the PCIe reference clock circuit.

## RK3588

### Q: FET3588 SoM stalls in the kernel stage after power-on

Because PCIe 3.0 is not implemented and the watchdog is not enabled by default in U-Boot, boot stalls at the kernel PCIe stage. Disable PCIe 3.0 in the kernel device tree if the carrier board does not implement it.

If PCIe 3.0 is implemented and the issue still occurs, check the PCIe reference clock circuit.
