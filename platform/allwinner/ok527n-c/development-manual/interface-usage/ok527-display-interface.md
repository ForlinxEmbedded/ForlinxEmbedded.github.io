# OK527 Display Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK527 platforms running Linux 5.15. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

Date: 10/07/2025

## Debugging the MIPI Panel Initialization Sequence

This test is based on the OK527-C&OK527N-C Linux 5.15.147 + Qt 5.15.8 user documentation; older BSPs do not support this modification.

### Introduction

Display debugging on OK527 involves modifying both the U-Boot device tree and the kernel device tree. U-Boot is currently not open source, so debug the kernel first; once the kernel works, contact Forlinx to debug U-Boot.

device/config/chips/t527/configs/okt527/uboot-board.dts

kernel/linux-5.15/arch/arm64/boot/dts/allwinner/OKT527-C-Common.dtsi

Adjusting MIPI panel timings is not very different from other panels: configure pins, backlight, and timings. Some MIPI panels additionally require an initialization sequence.

### Modification Method

The kernel device tree is used here as an example; the U-Boot device tree follows the same principle.

```text
&dsi0 {
        status = "disabled";
        pinctrl-0 = <&dsi0_4lane_pins_a>;	//pin configuration
        pinctrl-1 = <&dsi0_4lane_pins_b>;	//pin configuration
        pinctrl-names = "active","sleep";

panel: panel@0 {
compatible = "allwinner,virtual-panel";
status = "okay";
reg = <0>;
power0-supply = <&reg_cldo3>;
power1-supply = <&reg_dcdc4>;
power2-supply = <&reg_cldo1>;

backlight = <&backlight0>;	// backlight configuration; note that the backlight enable pin PI12 must be commented out,
// or replaced with the pin actually used; this differs from the hardware here.


power-delay-ms = <0>;
reset-delay-ms = <0>;		// reset pin delay
enable-delay-ms = <0>;
reset-gpios = <&pio PI 12 GPIO_ACTIVE_HIGH>;	// configure the panel reset pin; remap the backlight enable pin here according to hardware.
width-mm = <68>;		// panel width
height-mm = <121>;		// panel height

dsi,flags = <(MIPI_DSI_MODE_VIDEO | MIPI_DSI_MODE_VIDEO_BURST | MIPI_DSI_MODE_NO_EOT_PACKET)>;
dsi,format = <0>; //<MIPI_DSI_FMT_RGB888>;
dsi,lanes  = <4>;		// number of lanes
panel-init-sequence = [	// initialization sequence
];
//  panel-exit-sequence = [	// exit sequence, required by some panels
//      ];

display-timings {
native-mode = <&dsi_timing0>;

dsi_timing0: timing0 {	// timing configuration
hback-porch     = <48>;
hfront-porch    = <40>;
hactive         = <1024>;
hsync-len       = <48>;
vback-porch     = <48>;
vfront-porch    = <40>;
vactive         = <600>;
vsync-len       = <4>;
clock-frequency = <45000000>;
vsync-active    = <0>;
hsync-active    = <0>;
de-active       = <0>;
pixelclk-active = <0>;
};
};
```

The above is the DSI configuration. The initialization sequence must be written according to Allwinner's definition logic. Panel vendors usually provide initialization commands intended for the driver, typically in the following format:

```text
#if 1 //zheng shao
SPI_WriteComm(0xFF);
SPI_WriteData(0x77);
SPI_WriteData(0x01);
SPI_WriteData(0x00);
SPI_WriteData(0x00);
SPI_WriteData(0x10);

SPI_WriteComm(0xC0);
SPI_WriteData(0x3B);
SPI_WriteData(0x00);
... ...		// some lines omitted
SPI_WriteComm(0x11);

Delay(120);

SPI_WriteComm(0x29);

SPI_WriteComm(0x36);
SPI_WriteData(0x00);

SPI_WriteComm(0x3A);
SPI_WriteData(0x60);
#endif
```

After conversion, it should be:

```text
39 00 06 FF 77 01 00 00 10
39 00 03 C0 3B 00
··· ···										//part of the content is omitted
05 78 01 11
05 00 01 29
15 00 02 36 00
15 00 02 3A 60
```

The original data format is: write several data bytes sequentially to a given address.

The new data format is: `[Packet Type] [Send Delay] [Data Length] [MIPI Panel Initialization Data * n]` (hexadecimal values).

Packet Type is `05`, `15`, or `39` when the data length is 1, 2, or 3 and above, respectively.

Send Delay is `00` if there is no delay; otherwise convert the delay to hexadecimal. For example, a delay of 120 corresponds to `78`.

Data Length is the number of bytes of the original address plus data. For example, the first group writes `0x77 0x01 0x00 0x00 0x10` to address `0xff`, i.e., 5 data bytes plus 1 address byte = 6 bytes in total.

Initialization Data: fill in the address and data bytes from the source.

Some source data may be arranged as address, data count, and data values:

```text
{0x9B,12,{0x03,0x6A,0x03,0x7F,0x03,0x96,0x03,0xB7,0x03,0xDF,0x03,0xFF}},
{0x36,1,{0x0A}},
{0x11,0,{0x00}},
{REGFLAG_DELAY, 120, {}},
```

Likewise, count the address and data bytes, determine the delay, and fill in according to Allwinner's format.

```text
39 00 0d 9b 03 6a 03 7f 03 96 03 b7 03 df 03 ff
15 00 02 36 0a
05 78 01 11
```

Fill all initialization sequences into the device tree in the format above, modify the other panel parameters, and build to test the MIPI display.

If nothing is displayed, check the backlight and measure the MIPI panel pin waveforms to confirm the initialization sequence was written successfully. If the display shows garbled content, adjust the panel timings.
