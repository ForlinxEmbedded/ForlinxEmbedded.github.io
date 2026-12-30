# T536 Linux 5.10 Display Interface Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ok536 platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/06/2026 | V1.0 | Document Created |

## Overview

This document applies to LVDS panel debugging on T536; other MIPI or LCD panels can refer to similar device tree node names.

## T536 Display Debugging Method

Normally you can modify the display interface and timing parameters directly in the device tree. The following uses adapting the Forlinx 10.1-inch LVDS display as an example.

### Pin Definitions

Normally we do not need to modify the pin definitions, but to explain how the display interface works, we briefly introduce them here.

Open the device tree `bsp/configs/linux-5.10-origin/sun55iw6p1.dtsi`; the LVDS panel pin definitions are already present.

```text
lvds0_pins_a: lvds0@0 {
    pins = "PD0", "PD1", "PD2", "PD3", "PD4", "PD5", "PD6", "PD7", "PD8", "PD9";
    function = "lvds0";
    drive-strength = <30>;
};

lvds0_pins_b: lvds0@1 {
pins = "PD0", "PD1", "PD2", "PD3", "PD4", "PD5", "PD6", "PD7", "PD8", "PD9";
function = "gpio_in";
};

lvds1_pins_a: lvds1@0 {
pins = "PD10", "PD11", "PD12", "PD13", "PD14", "PD15", "PD16", "PD17", "PD18", "PD19";
function = "lvds1";
drive-strength = <30>;
};

lvds1_pins_b: lvds1@1 {
pins = "PD10", "PD11", "PD12", "PD13", "PD14", "PD15", "PD16", "PD17", "PD18", "PD19";
function = "gpio_in";
};
```

Since the Forlinx LVDS panel uses only the `lvds0` interface, we only need to focus on the two nodes `lvds0_pins_a` and `lvds0_pins_b`.

### Timings

Open the device tree `okt536-c/linux-5.10-origin/OKT536-C-Common.dtsi` and search for the `lvds_panel` node; it contains a `display-timings` node.

```text
display-timings {
    native-mode = <&lvds_timing0>;
    lvds_timing0: timing0 {
        clock-frequency = <71000000>;
        hback-porch = <40>;
        hactive = <1280>;
        hfront-porch = <40>;
        hsync-len = <80>;
        vback-porch = <10>;
        vactive = <800>;
        vfront-porch = <8>;
        vsync-len = <10>;
    };
    dual_lvds_timing0: t1iming1 {
        clock-frequency = <149970240>;
        hback-porch = <64>;
        hactive = <1920>;
        hfront-porch = <64>;
        hsync-len = <16>;
        vback-porch = <4>;
        vactive = <1200>;
        vfront-porch = <4>;
        vsync-len = <3>;
    };
};
```

The `display-timings` node defines parameters such as the panel clock frequency, resolution, and front/back porch. The parameters required for the Forlinx 10.1-inch LVDS panel are already written here, so no adjustment is needed. If you use your own panel, modify this section according to the panel datasheet.

### Interface Selection

Because display output uses the RGB interface by default, switch the display interface to LVDS.

First look at `okt536-c/linux-5.10-origin/OKT536-C-Common.dtsi`. This device tree contains `rgb_panel0` and `rgb0`; change the `status` property of both to `disabled`. It also contains `lvds_panel` and `lvds0`; change the `status` property of both to `okay`. After this change, the system automatically maps video output to the LVDS interface.

Next, look at `okt536-c/uboot-2023/uboot-board.dts`. Most modifications are the same as in `OKT536-C-Common.dtsi`, except that this file contains the following additional nodes:

```text
&route_lvds0 {
    status = "disabled";
    logo,uboot = "bootlogo.bmp";
};

&route_rgb0 {
status = "okay";
logo,uboot = "bootlogo.bmp";
};

&route_dsi0 {
status = "disabled";
logo,uboot = "bootlogo.bmp";
};
```

Here, set `route_lvds0` to `okay` and `route_rgb0` to `disabled`.

### Verification

Flash the modified image to the core board, connect the Forlinx 10.1-inch LVDS display, and power on. The Forlinx logo appears and the desktop loads, indicating the modification was successful.

## Adapting LVDS Touch

Because the pin definitions differ, you must additionally modify the pin definitions of the touch chip to enable touch on the LVDS display.

Look at `okt536-c/linux-5.10-origin/OKT536-C-Common.dtsi` and search for the `gt9xx` device node:

```text
gt9xx {
    compatible = "goodix,gt9xx";
    reg = <0x5d>;
    status = "okay";
    //	irq-gpios = <&pio PA 9 GPIO_ACTIVE_LOW>;      //lvds
    //	reset-gpios = <&pio PI 13 GPIO_ACTIVE_LOW>;
    irq-gpios = <&pio PH 8 GPIO_ACTIVE_LOW>;
    reset-gpios = <&pio PH 14 GPIO_ACTIVE_LOW>;
		irq-flags = <2>;
		vdd_ana-supply = <&reg_dcdc4>;

touchscreen-max-id = <11>;
touchscreen-size-x = <800>;
touchscreen-size-y = <480>;
remainder omitted
```

Here you can see that the default `irq` and `reset` pins are PH8 and PH14, and the touch area is sized for 800x480. Change them to PA9 and PI13 used by the LVDS display, and update the corresponding touch size:

```text
gt9xx {
    compatible = "goodix,gt9xx";
    reg = <0x5d>;
    status = "okay";
    irq-gpios = <&pio PA 9 GPIO_ACTIVE_LOW>;      //lvds
    reset-gpios = <&pio PI 13 GPIO_ACTIVE_LOW>;
    // irq-gpios = <&pio PH 8 GPIO_ACTIVE_LOW>;
    // reset-gpios = <&pio PH 14 GPIO_ACTIVE_LOW>;
		irq-flags = <2>;
		vdd_ana-supply = <&reg_dcdc4>;

touchscreen-max-id = <11>;
touchscreen-size-x = <1280>;
touchscreen-size-y = <800>;
```

Flash the modified image to the core board, connect the Forlinx 10.1-inch LVDS display, and power on. Touch now works normally.

You can also use `evtest` to inspect the `goodix-ts` node and see data reported when touching the screen.

```text
root@OK536:~# evtest
No device specified, trying to scan all of /dev/input/event*
Available devices:
/dev/input/event0:      sunxi-keyboard
/dev/input/event1:      sunxi_ir_recv
/dev/input/event2:      sunxi-gpadc1/channel7/input0
/dev/input/event3:      sunxi-gpadc1/channel8/input0
/dev/input/event4:      sunxi-gpadc1/channel9/input0
/dev/input/event5:      sunxi-gpadc2/channel0/input0
/dev/input/event6:      sunxi-gpadc2/channel1/input0
/dev/input/event7:      sunxi-gpadc2/channel2/input0
/dev/input/event8:      sunxi-gpadc2/channel3/input0
/dev/input/event9:      sunxi-gpadc2/channel4/input0
/dev/input/event10:     sunxi-gpadc2/channel5/input0
/dev/input/event11:     sunxi-gpadc2/channel6/input0
/dev/input/event12:     sunxi-gpadc2/channel7/input0
/dev/input/event13:     sunxi-gpadc2/channel8/input0
/dev/input/event14:     sunxi-gpadc2/channel9/input0
/dev/input/event15:     sunxi-gpadc3/channel0/input0
/dev/input/event16:     sunxi-rtp
/dev/input/event17:     axp2202-pek
/dev/input/event18:     goodix-ts
/dev/input/event19:     user-key
Select the device event number [0-19]: 18
Input driver version is 1.0.1
Input device ID: bus 0x18 vendor 0xdead product 0xbeef version 0x28bb
Input device name: "goodix-ts"
Supported events:
  Event type 0 (EV_SYN)
  Event type 1 (EV_KEY)
    Event code 325 (BTN_TOOL_FINGER)
    Event code 330 (BTN_TOUCH)
    Event code 331 (BTN_STYLUS)
    Event code 332 (BTN_STYLUS2)
  Event type 3 (EV_ABS)
    Event code 48 (ABS_MT_TOUCH_MAJOR)
      Value      0
      Min        0
      Max      512
    Event code 53 (ABS_MT_POSITION_X)
      Value      0
      Min        0
      Max     1280
    Event code 54 (ABS_MT_POSITION_Y)
      Value      0
      Min        0
      Max      800
    Event code 57 (ABS_MT_TRACKING_ID)
      Value      0
      Min        0
      Max       11
    Event code 58 (ABS_MT_PRESSURE)
      Value      0
      Min        0
      Max      512
Properties:
  Property type 1 (INPUT_PROP_DIRECT)
Testing ... (interrupt to exit)
Event: time 572.372448, type 1 (EV_KEY), code 330 (BTN_TOUCH), value 1
Event: time 572.372448, type 3 (EV_ABS), code 57 (ABS_MT_TRACKING_ID), value 0
Event: time 572.372448, type 1 (EV_KEY), code 325 (BTN_TOOL_FINGER), value 1
Event: time 572.372448, type 3 (EV_ABS), code 53 (ABS_MT_POSITION_X), value 91
Event: time 572.372448, type 3 (EV_ABS), code 54 (ABS_MT_POSITION_Y), value 43
Event: time 572.372448, type 3 (EV_ABS), code 48 (ABS_MT_TOUCH_MAJOR), value 20
Event: time 572.372448, type 3 (EV_ABS), code 58 (ABS_MT_PRESSURE), value 20
Event: time 572.372448, ++++++++++++++ SYN_MT_REPORT ++++++++++++
Event: time 572.372448, -------------- SYN_REPORT ------------
```
