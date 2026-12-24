# OK3576 / OK3588 / OK3572 LT9211 (9211_U5) and LT9211C (9211c_U2) Adaptation Guide (Non-Shared Driver)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2026/11/27 | V1.0 | Initial release |

## Overview

This document uses the I2C2 bus as an example.
**Lontium LT9211 (9211_U5) / LT9211C (9211c_U2)**: Mounted on the **I2C2** bus at address `0x2d`; converts the output MIPI DSI signal into an LVDS signal for the display.
**Touch Panel (Goodix GT9xx)**: Also mounted on I2C2, using an interrupt (INT) pin and a reset (RESET) pin.

## Annex
### patch
[3588_android14_kernel_9211_touch_display.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1795745579997-c5f24535-111d-4731-aab6-c6284c395bee.patch)

[3588_5.10.66_kernel_9211_display_touch.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1795745590485-1c16b20c-252d-41ce-a714-e4ebc1569d81.patch)

[3588-5.10.209_kernel_9211_display_touch.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1795745640351-43552b91-e30f-42f7-b0e4-b133f7c2efab.patch)

[3588-6.1.118-kernel_9211_display_touch.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1795745651899-f93e8264-8f4e-4c55-92bf-2bea7b9966fb.patch)

[3576_6.1.118-6.1.84-ubuntu24.04.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/60826624/1795745694531-49b7cc7e-16f6-4fb0-81a0-e30cc6be39b8.zip)

[3572-linux6.12.58.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/60826624/1795745808568-2cea214f-3c6e-419f-b72f-16446d07fb04.zip)

### Driver
[lt9211.c](https://forlinx-book.yuque.com/attachments/yuque/0/2026/c/60826624/1796001133430-edbac2c5-8c0f-4aa6-acb3-c6c518a2f990.c)

[lt9211c.c](https://forlinx-book.yuque.com/attachments/yuque/0/2026/c/60826624/1796001144425-86cd3b6e-6dde-4aa9-9c2c-f14ae9cd6d86.c)

## 1. 3588
### Pin Assignment
During configuration, modify the reset pin and touch interrupt pin in the device tree according to the actual MIPI interface connected.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img001.png)

For the specific pin numbers, refer to the OK3588 pin multiplexing table; for usage instructions, see [How to Use the Hardware Pin Multiplexing Table](https://forlinx-book.yuque.com/rh74yu/rkword/btsg8gbzf8h377r0).

The following configuration uses MIPI_DSI1 as an example.

### 9211_U5
**The following configuration applies to: all OK3588 systems**

#### Display Configuration
##### 1. Add the LT9211 Node
```bash
lt9211: lt9211@2d {
        compatible = "lontium,lt9211";
        reg = <0x2d>;
        // reset‐gpio = <&gpio3 RK_PB7 GPIO_ACTIVE_HIGH>;
        status = "okay";
    };

```

##### 2. Display Timing Configuration
Configure the LVDS panel parameters under the `dsi0_panel` node. The parameters below are for the Forlinx 10.1-inch LVDS display; modify them according to the actual panel for other displays.

```bash
panel0_disp_timings0: display-timings {
        native-mode = <&panel0_7_1280x800>;
        panel0_7_1280x800: timings {
        clock-frequency = <72000000>;
        hactive         = <1280>;
        vactive         = <800>;
        hback-porch     = <10>;
        hfront-porch    = <100>;
        vback-porch     = <1>;
        vfront-porch    = <2>;
        hsync-len       = <10>;
        vsync-len       = <20>;
        vsync-active    = <0>;
        hsync-active    = <0>;
        de-active       = <0>;
        pixelclk-active = <0>;
            };
        };
```

##### 3. Driver Build Configuration
Add a line in `drivers/gpu/drm/bridge/Makefile`:

```bash
obj-y += lt9211.o
```

##### 4. Driver Panel Parameter Settings
After the modification, build the kernel and flash `boot.img` separately.

If you change the `video_timing` parameters, update the corresponding parameters in the `LT9211_SetVideoTiming(struct video_timing*video_format)` function at lines 305 and 306 of the driver so they are written to the LT9211 chip.

```bash
struct video_timing *pVideo_Format;

//hfp, hs, hbp, hact, htotal, vfp, vs, vbp, vact, vtotal, pixclk
// static struct video_timing video_640x480_60Hz     = {8, 96, 40, 640, 800, 33, 2, 10, 480, 525, 25000};
// static struct video_timing video_720x480_60Hz     = {16, 62, 60, 720,   858,  9,  6,  30, 480,   525,  27000};
// static struct video_timing video_1280x720_60Hz    = {110,40, 220,1280,  1650,  5,  5,  20, 720,   750,  74250};
// static struct video_timing video_1280x720_30Hz    = {110,40, 220,1280,  1650,  5,  5,  20, 720,   750,  37125};
// static struct video_timing video_1366x768_60Hz    = {26, 110,110,1366,  1592,  13, 6,  13, 768,   800,  81000};
// static struct video_timing video_1920x720_60Hz    = {148,44, 88, 1920,  2200, 28,  5,  12, 720,   765,  88000};
//static struct video_timing video_1920x1080_30Hz   = {88, 44, 148,1920,  2200,  4,  5,  36, 1080, 1125,  74250};
static struct video_timing video_1280x800_60Hz   = {10, 100, 10, 1280,  1400, 1,  2,  20, 800, 823,  72000};
//static struct video_timing video_1920x1200_60Hz   = {48, 32,  80,1920,  2080,  3,  6,  26, 1200, 1235, 154000};
//                                                    hfp, hs, hbp, hact, htotal, vfp, vs, vbp, vact, vtotal, pixclk
//static struct video_timing video_1024x600_60Hz     ={40, 48, 48, 1024, 1160, 40, 4, 48, 600, 700, 45000};

# Lines 305 and 306
pVideo_Format = &video_1280x800_60Hz;
LT9211_SetVideoTiming(&video_1280x800_60Hz);
```

#### Touch Configuration
##### 1. Touch Configuration for OK3588 Linux, Ubuntu, and Android 12
Modify the touch resolution under the `gt9xx_dsi0` touch node in the device tree.

```bash
    gt9xx_dsi0: gt9xx@14 {
        compatible = "goodix,gt911";
        reg = <0x14>;
        pinctrl-names = "gt9xx_default";
        pinctrl-0 = <&gt911_dsi0_gpio>;
        interrupt-parent = <&gpio3>;  // Uncomment the reset and irq pins
        interrupts = <RK_PC0 IRQ_TYPE_EDGE_FALLING>;
        irq-gpio = <&gpio3 RK_PC0 GPIO_ACTIVE_HIGH>;
        reset-gpio = <&gpio3 RK_PB7 GPIO_ACTIVE_HIGH>;
        touchscreen-size-x = <1280>;  // Adjust the touch area according to the resolution
        touchscreen-size-y = <800>;
          touchscreen-swapped-x-y;
                is-mutex;
                filter-reg = <0x38>;
                bus-reg = <0x02>;
        status = "okay";
    };
```

On OK3588, all systems except Android 12/14 enable the LT9211 touch configuration by default in the kernel; no separate configuration is required.

##### 2. Android 14 Touch Configuration
Add the following under the I2C2 node in the device tree:

```bash
gt911_14: gt911_14_ts@14 {
        compatible = "goodix,gt911";
        reg = <0x14>;
        pinctrl-names = "default";
        pinctrl-0 = <&gt911_dsi1_gpio>;
        interrupt-parent = <&gpio3>;
        interrupts = <RK_PC0 IRQ_TYPE_EDGE_FALLING>;
        irq-gpio = <&gpio3 RK_PC0 GPIO_ACTIVE_HIGH>;//
        reset-gpio = <&gpio3 RK_PB7 GPIO_ACTIVE_HIGH>;
        touchscreen-size-x = <1280>;
        touchscreen-size-y = <800>;
        // touchscreen-inverted-x;
        // touchscreen-inverted-y;
        touchscreen-swapped-x-y;
        status = "okay";
    };
```

Comment out the original `ft5x06_dsi0` node.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img002.png)

Add the LT911 touch reset and IRQ definitions under the `pinctrl > tp_int` node in the device tree:

```bash
gt911_dsi1_gpio:gt911-dsi0-gpio {
            rockchip,pins = <3 RK_PB7 RK_FUNC_GPIO &pcfg_pull_none>,
                            <3 RK_PC0 RK_FUNC_GPIO &pcfg_pull_none>;
        };
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img003.png)

Add the following line at the end of the `OK3588-C-Android.config` file:

```bash
CONFIG_TOUCHSCREEN_GOODIX=y
```

#### Test Results
```bash
[    5.971826] *************LT9211 MIPI2LVDS Config**SV4_1***********
[    5.972623]
[    5.972623] LT9211 Chip ID:18,
[    5.973093] 1,
[    5.973561] e4
[    5.978093] Port A PHY Config
[    5.983593] Set to DSI Mode
[    6.097950] Input MIPI FMT: RGB888
[    6.303538] pixclk: 72000
[    6.303544] pclk_khz < 88000
[    7.319997] LT9211 pcr stable
[    7.320797] LT9211 pcr_stable_M=17
[    7.327957] LT9211 LVDS_OUTPUT_MODE:
[    7.328613] Data Format: VESA
[    7.329411] ColorDepth: 8Bit
[    7.330207] LVDS_MODE: De Mode
[    7.331654] LVDS Output Port Num: 1Port
[    7.440061] LT9211 tx pll lock
[    7.440066] LT9211 tx pll cal done
[    7.542141] mipi input byteclk: 59998
[    7.644223] mipi input pixclock: 71997
[    7.753500] lvds pixclk: 71998
[    7.753500]
```

### 9211c_U2
**The following configuration applies to: all OK3588 systems**

#### Display Configuration
The reset pin is hardware-connected to the GT911 reset pin; resetting the GT911 also resets the LT9211. It can normally be commented out, or enabled as needed.

##### 1. Add the LT9211 Node
```bash
lt9211: lt9211@2d {
        compatible = "lontium,lt9211c";  // Note the name
        reg = <0x2d>;
    panel-timing = <&panel0_7_1280x800>;  // Modify according to the node name set in the panel parameters
        // reset‐gpio = <&gpio3 RK_PB7 GPIO_ACTIVE_HIGH>;
        status = "okay";
    };
```

##### 2. Display Timing Configuration
Configure the LVDS panel parameters under the `dsi0_panel` node. The parameters below are for the Forlinx 10.1-inch LVDS display; modify them according to the actual panel for other displays.

```text
    disp_timings0: display-timings {
            native-mode = <&dsi_timing0>;
            dsi_timing0: timing0 {
                clock-frequency = <72000000>;
                hactive         = <1280>;
                vactive         = <800>;
                hback-porch     = <10>;
                hfront-porch    = <100>;
                vback-porch     = <1>;
                vfront-porch    = <2>;
                hsync-len       = <10>;
                vsync-len       = <20>;
                vsync-active    = <0>;
                hsync-active    = <0>;
                de-active       = <0>;
                pixelclk-active = <0>;
                };
            };
```

##### 3. Driver Build Configuration
Add a line in `drivers/gpu/drm/bridge/Makefile`:

```bash
obj-y += lt9211c.o
```

#### Touch Configuration
##### 1. Touch Configuration for OK3588 Linux, Ubuntu, and Android 12
Modify the touch resolution under the `gt9xx_dsi0` touch node in the device tree.

```bash
    gt9xx_dsi0: gt9xx@14 {
        compatible = "goodix,gt911";
        reg = <0x14>;
        pinctrl-names = "gt9xx_default";
        pinctrl-0 = <&gt911_dsi0_gpio>;
        interrupt-parent = <&gpio3>;  // Enable interrupts
        interrupts = <RK_PC0 IRQ_TYPE_EDGE_FALLING>;
        irq-gpio = <&gpio3 RK_PC0 GPIO_ACTIVE_HIGH>;
        reset-gpio = <&gpio3 RK_PB7 GPIO_ACTIVE_HIGH>;
        touchscreen-size-x = <1280>;  // Adjust the touch area according to the resolution
        touchscreen-size-y = <800>;
          touchscreen-swapped-x-y;
                is-mutex;
                filter-reg = <0x38>;
                bus-reg = <0x02>;
        status = "okay";
    };
```

OK3588 enables the LT9211 touch configuration by default in the kernel; no separate configuration is required.

##### 2. Android 14 Touch Configuration
Add the following under the I2C2 node in the device tree:

```bash
gt911_14: gt911_14_ts@14 {
        compatible = "goodix,gt911";
        reg = <0x14>;
        pinctrl-names = "default";
        pinctrl-0 = <&gt911_dsi0_gpio>;
        interrupt-parent = <&gpio3>;
        interrupts = <RK_PC0 IRQ_TYPE_EDGE_FALLING>;
        irq-gpio = <&gpio3 RK_PC0 GPIO_ACTIVE_HIGH>;//
        reset-gpio = <&gpio3 RK_PB7 GPIO_ACTIVE_HIGH>;
        touchscreen-size-x = <1280>;
        touchscreen-size-y = <800>;
        // touchscreen-inverted-x;
        // touchscreen-inverted-y;
        touchscreen-swapped-x-y;
        status = "okay";
    };
```

Comment out the original `ft5x06_dsi0` node.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img002.png)

Add the LT911 touch reset and IRQ definitions under the `pinctrl > tp_int` node in the device tree:

```bash
gt911_dsi0_gpio:gt911-dsi0-gpio {
            rockchip,pins = <3 RK_PB7 RK_FUNC_GPIO &pcfg_pull_none>,
                            <3 RK_PC0 RK_FUNC_GPIO &pcfg_pull_none>;
        };
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img004.png)

Add the following line at the end of the `OK3588-C-Android.config` file:

```bash
CONFIG_TOUCHSCREEN_GOODIX=y
```

After the modification, build the kernel and flash `boot.img` separately.

#### Test Results
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img005.png)

## 2. 3576
### Pin Assignment
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img006.png)

For the specific pin numbers, refer to the OK3588 pin multiplexing table; for usage instructions, see [How to Use the Hardware Pin Multiplexing Table](https://forlinx-book.yuque.com/rh74yu/rkword/btsg8gbzf8h377r0).

### 9211_U5
**The following configuration steps apply to: OK3576 Buildroot 6.1.118, Buildroot 6.1.84, and Ubuntu 24.04**

#### Display Configuration
##### 1. Add the LT9211 Node
```bash
lt9211: lt9211@2d {
        compatible = "lontium,lt9211";
        reg = <0x2d>;
        // reset‐gpio = <&gpio0 RK_PD0 GPIO_ACTIVE_HIGH>;
        status = "okay";
    };
```

##### 2. Display Timing Configuration
Configure the LVDS panel parameters under the `dsi_panel` node. The parameters below are for the Forlinx 10.1-inch LVDS display; modify them according to the actual panel for other displays.

```bash
disp_timings0: display-timings {
            native-mode = <&dsi_timing0>;
            dsi_timing0: timing0 {
            clock-frequency = <72000000>;
            hactive         = <1280>;
            vactive         = <800>;
            hback-porch     = <10>;
            hfront-porch    = <100>;
            vback-porch     = <1>;
            vfront-porch    = <2>;
            hsync-len       = <10>;
            vsync-len       = <20>;
            vsync-active    = <0>;
            hsync-active    = <0>;
            de-active       = <0>;
            pixelclk-active = <0>;
                };
            };
```

##### 3. Driver Build Configuration
```bash
obj-y += lt9211.o
```

##### 4. Driver Panel Parameter Settings
Modify the appropriate panel parameters in the driver to match the device tree configuration. If you change the `video_timing` parameters, update the corresponding parameters in the `LT9211_SetVideoTiming(struct video_timing*video_format)` function at lines 305 and 306 of the driver so they are written to the LT9211 chip.

```bash
struct video_timing *pVideo_Format;

//hfp, hs, hbp, hact, htotal, vfp, vs, vbp, vact, vtotal, pixclk
// static struct video_timing video_640x480_60Hz     = {8, 96, 40, 640, 800, 33, 2, 10, 480, 525, 25000};
// static struct video_timing video_720x480_60Hz     = {16, 62, 60, 720,   858,  9,  6,  30, 480,   525,  27000};
// static struct video_timing video_1280x720_60Hz    = {110,40, 220,1280,  1650,  5,  5,  20, 720,   750,  74250};
// static struct video_timing video_1280x720_30Hz    = {110,40, 220,1280,  1650,  5,  5,  20, 720,   750,  37125};
// static struct video_timing video_1366x768_60Hz    = {26, 110,110,1366,  1592,  13, 6,  13, 768,   800,  81000};
// static struct video_timing video_1920x720_60Hz    = {148,44, 88, 1920,  2200, 28,  5,  12, 720,   765,  88000};
//static struct video_timing video_1920x1080_30Hz   = {88, 44, 148,1920,  2200,  4,  5,  36, 1080, 1125,  74250};
static struct video_timing video_1280x800_60Hz   = {10, 100, 10, 1280,  1400, 1,  2,  20, 800, 823,  72000};
//static struct video_timing video_1920x1200_60Hz   = {48, 32,  80,1920,  2080,  3,  6,  26, 1200, 1235, 154000};
//                                                    hfp, hs, hbp, hact, htotal, vfp, vs, vbp, vact, vtotal, pixclk
//static struct video_timing video_1024x600_60Hz     ={40, 48, 48, 1024, 1160, 40, 4, 48, 600, 700, 45000};

# Lines 305 and 306
pVideo_Format = &video_1280x800_60Hz;
LT9211_SetVideoTiming(&video_1280x800_60Hz);
```

#### Touch Configuration
##### 1. Add the `gt9xx_dsi` Touch Node:
```bash
gt9xx_dsi: gt9xx@5d {
        power-supply = <&vcc3v3_lcd_n>;
        compatible = "goodix,gt911";
        reg = <0x5d>;
        pinctrl-names = "gt9xx_default";
        pinctrl-0 = <&gt911_gpio>;  //gt911_gpio
        interrupt-parent = <&gpio0>;
        interrupts = <RK_PC5 IRQ_TYPE_EDGE_FALLING>;   //MIPI_DSI1_INT
        irq-gpio = <&gpio0 RK_PC5 GPIO_ACTIVE_HIGH>;   //MIPI_DSI1_INT
        reset-gpio = <&gpio0 RK_PD0 GPIO_ACTIVE_LOW>;  //MIPI_DSI1_RESET
        touchscreen-size-x = <1280>;
        touchscreen-size-y = <800>;
        touchscreen-swapped-x-y;
        status = "okay";
        };

gt911_gpio:gt911_gpio {
            rockchip,pins =
              <0 RK_PC5 RK_FUNC_GPIO &pcfg_pull_none>,   //MIPI_DSI1_INT
              <0 RK_PD0 RK_FUNC_GPIO &pcfg_pull_none>;	 //MIPI_DSI1_RESET
        };

```

Comment out the original `ft5x06` node, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img007.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img008.png)

##### 2. Enable Touch Configuration in the Kernel
Add the following line in `kernel-6.1/arch/arm64/configs/OK3576-C-linux_defconfig`:

```bash
CONFIG_TOUCHSCREEN_GOODIX=y
```

After the modification, build the kernel and flash `boot.img` separately.

#### Test Results
```bash
[    5.971826] *************LT9211 MIPI2LVDS Config**SV4_1***********
[    5.972623]
[    5.972623] LT9211 Chip ID:18,
[    5.973093] 1,
[    5.973561] e4
[    5.978093] Port A PHY Config
[    5.983593] Set to DSI Mode
[    6.097950] Input MIPI FMT: RGB888
[    6.303538] pixclk: 72000
[    6.303544] pclk_khz < 88000
[    7.319997] LT9211 pcr stable
[    7.320797] LT9211 pcr_stable_M=17
[    7.327957] LT9211 LVDS_OUTPUT_MODE:
[    7.328613] Data Format: VESA
[    7.329411] ColorDepth: 8Bit
[    7.330207] LVDS_MODE: De Mode
[    7.331654] LVDS Output Port Num: 1Port
[    7.440061] LT9211 tx pll lock
[    7.440066] LT9211 tx pll cal done
[    7.542141] mipi input byteclk: 59998
[    7.644223] mipi input pixclock: 71997
[    7.753500] lvds pixclk: 71998
[    7.753500]
```

### 9211c_U2
**The following configuration steps apply to: OK3576 Buildroot 6.1.118, Buildroot 6.1.84, and Ubuntu 24.04**

#### Display Configuration
The reset pin is hardware-connected to the GT911 reset pin; resetting the GT911 also resets the LT9211. It can normally be commented out, or enabled as needed.

##### 1. Add the LT9211 Node
```bash
lt9211: lt9211@2d {
        compatible = "lontium,lt9211c";  // Note the name
        reg = <0x2d>;
    panel-timing = <&panel0_7_1280x800>;  // Modify according to the node name set in the panel parameters
        // reset‐gpio = <&gpio0 RK_PD0 GPIO_ACTIVE_HIGH>;
        status = "okay";
    };
```

##### 2. Display Timing Configuration
Configure the LVDS panel parameters under the `dsi_panel` node. The parameters below are for the Forlinx 10.1-inch LVDS display; modify them according to the actual panel for other displays.

```text
disp_timings0: display-timings {
            native-mode = <&panel0_7_1280x800>;
            panel0_7_1280x800: timing0 {
            clock-frequency = <72000000>;
            hactive         = <1280>;
            vactive         = <800>;
            hback-porch     = <10>;
            hfront-porch    = <100>;
            vback-porch     = <1>;
            vfront-porch    = <2>;
            hsync-len       = <10>;
            vsync-len       = <20>;
            vsync-active    = <0>;
            hsync-active    = <0>;
            de-active       = <0>;
            pixelclk-active = <0>;
                };
            };
```

##### 3. Driver Build Configuration
Add a line in `drivers/gpu/drm/bridge/Makefile`:

```bash
obj-y += lt9211c.o
```

#### Touch Configuration
##### 1. Add the `gt9xx_dsi` Touch Node:
```bash
gt9xx_dsi: gt9xx@5d {
        power-supply = <&vcc3v3_lcd_n>;
        compatible = "goodix,gt911";
        reg = <0x5d>;
        pinctrl-names = "gt9xx_default";
        pinctrl-0 = <&gt911_gpio>;  //gt911_gpio
        interrupt-parent = <&gpio0>;
        interrupts = <RK_PC5 IRQ_TYPE_EDGE_FALLING>;   //MIPI_DSI1_INT
        irq-gpio = <&gpio0 RK_PC5 GPIO_ACTIVE_HIGH>;   //MIPI_DSI1_INT
        reset-gpio = <&gpio0 RK_PD0 GPIO_ACTIVE_LOW>;  //MIPI_DSI1_RESET
        touchscreen-size-x = <1280>;
        touchscreen-size-y = <800>;
        touchscreen-swapped-x-y;
        status = "okay";
        };

gt911_gpio:gt911_gpio {
            rockchip,pins =
              <0 RK_PC5 RK_FUNC_GPIO &pcfg_pull_none>,   //MIPI_DSI1_INT
              <0 RK_PD0 RK_FUNC_GPIO &pcfg_pull_none>;	 //MIPI_DSI1_RESET
        };

```

The specific adaptation is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img007.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img008.png)

##### 2. Enable Touch Configuration in the Kernel
Add the following line in `kernel-6.1/arch/arm64/configs/OK3576-C-linux_defconfig`:

```bash
CONFIG_TOUCHSCREEN_GOODIX=y
```

After the modification, build the kernel and flash `boot.img` separately.

## 3. 3572
### Pin Assignment
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img009.png)

For the specific pin numbers, refer to the OK3572 pin multiplexing table; for usage instructions, see [How to Use the Hardware Pin Multiplexing Table](https://forlinx-book.yuque.com/rh74yu/rkword/btsg8gbzf8h377r0).

### 9211_U5
The following adaptation applies to: Linux 6.12.58

#### Display Settings
##### 1. Add the LT9211 Node
```bash
lt9211: lt9211@2d {
        compatible = "lontium,lt9211";
        reg = <0x2d>;
        // reset‐gpio = <&gpio0 RK_PD0 GPIO_ACTIVE_HIGH>;
        status = "okay";
    };
```

##### 2. Display Timing Configuration
Configure the LVDS panel parameters under the `dsi_panel` node. The parameters below are for the Forlinx 10.1-inch LVDS display; modify them according to the actual panel for other displays.

```bash
disp_timings0: display-timings {
            native-mode = <&dsi_timing0>;
            dsi_timing0: timing0 {
            clock-frequency = <72000000>;
            hactive         = <1280>;
            vactive         = <800>;
            hback-porch     = <10>;
            hfront-porch    = <100>;
            vback-porch     = <1>;
            vfront-porch    = <2>;
            hsync-len       = <10>;
            vsync-len       = <20>;
            vsync-active    = <0>;
            hsync-active    = <0>;
            de-active       = <0>;
            pixelclk-active = <0>;
                };
            };
```

##### 3. Driver Build Configuration
```bash
obj-y += lt9211.o
```

##### 4. Driver Panel Parameter Settings
Modify the appropriate panel parameters in the driver to match the device tree configuration. If you change the `video_timing` parameters, update the corresponding parameters in the `LT9211_SetVideoTiming(struct video_timing*video_format)` function at lines 305 and 306 of the driver so they are written to the LT9211 chip.

```bash
struct video_timing *pVideo_Format;

//hfp, hs, hbp, hact, htotal, vfp, vs, vbp, vact, vtotal, pixclk
// static struct video_timing video_640x480_60Hz     = {8, 96, 40, 640, 800, 33, 2, 10, 480, 525, 25000};
// static struct video_timing video_720x480_60Hz     = {16, 62, 60, 720,   858,  9,  6,  30, 480,   525,  27000};
// static struct video_timing video_1280x720_60Hz    = {110,40, 220,1280,  1650,  5,  5,  20, 720,   750,  74250};
// static struct video_timing video_1280x720_30Hz    = {110,40, 220,1280,  1650,  5,  5,  20, 720,   750,  37125};
// static struct video_timing video_1366x768_60Hz    = {26, 110,110,1366,  1592,  13, 6,  13, 768,   800,  81000};
// static struct video_timing video_1920x720_60Hz    = {148,44, 88, 1920,  2200, 28,  5,  12, 720,   765,  88000};
//static struct video_timing video_1920x1080_30Hz   = {88, 44, 148,1920,  2200,  4,  5,  36, 1080, 1125,  74250};
static struct video_timing video_1280x800_60Hz   = {10, 100, 10, 1280,  1400, 1,  2,  20, 800, 823,  72000};
//static struct video_timing video_1920x1200_60Hz   = {48, 32,  80,1920,  2080,  3,  6,  26, 1200, 1235, 154000};
//                                                    hfp, hs, hbp, hact, htotal, vfp, vs, vbp, vact, vtotal, pixclk
//static struct video_timing video_1024x600_60Hz     ={40, 48, 48, 1024, 1160, 40, 4, 48, 600, 700, 45000};

# Lines 305 and 306
pVideo_Format = &video_1280x800_60Hz;
LT9211_SetVideoTiming(&video_1280x800_60Hz);
```

#### Touch Settings
##### 1. Add the GT911 Touch Node
```text
gt911_14: gt911_14_ts@14 {
        compatible = "goodix,gt911";
        reg = <0x14>;
        pinctrl-names = "default";
        pinctrl-0 = <&gt911_gpio>;
        interrupt-parent = <&gpio0>;
        interrupts = <RK_PC5 IRQ_TYPE_EDGE_FALLING>;
        irq-gpio = <&gpio0 RK_PC5 GPIO_ACTIVE_HIGH>;
        reset-gpio = <&gpio0 RK_PD0 GPIO_ACTIVE_HIGH>;
        touchscreen-size-x = <1280>;
        touchscreen-size-y = <800>;
        // touchscreen-inverted-x;
        // touchscreen-inverted-y;
        touchscreen-swapped-x-y;
        status = "okay";
    };
```

```c
gt911_gpio:gt911_gpio {
            rockchip,pins =
              <0 RK_PC5 RK_FUNC_GPIO &pcfg_pull_none>,   //MIPI_DSI1_INT
              <0 RK_PD0 RK_FUNC_GPIO &pcfg_pull_none>;	 //MIPI_DSI1_RESET
        };

```

Comment out the original `ft5x06` touch node.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img010.webp)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img008.png)

##### 2. Enable Touch Configuration in the Kernel
```bash
CONFIG_TOUCHSCREEN_GOODIX=y
```

After the modification, build the kernel and flash `boot.img` separately.

#### Test Results
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img011.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img012.png)


## FAQ
1. During the U-Boot stage the screen shows a white circle; after the kernel starts the screen shows a light bar. Running `dmesg | grep -i lt9211` shows that the LVDS panel is recognized, and `i2cdetect -y 2` shows that the driver is loaded.

Solution:

1. Try changing the frequency in the panel timing settings, for example to 71M or 73M.

2. Replace the FPC cable.


2. The message "LT9211 pcr unstable!!" is printed.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img013.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img014.png)

Solution: Modify the panel parameters in the driver and device tree, and enable the reset pin in the node.

```bash
lt9211: lt9211@2d {
        compatible = "lontium,lt9211";
        reg = <0x2d>;
        reset‐gpio = <&gpio0 RK_PD0 GPIO_ACTIVE_HIGH>;  // Enable the reset pin
        status = "okay";
    };
```


![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img015.png)

Issue 3: The display works normally, but the serial console continuously prints Bluetooth-related errors.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-ok3572-lt9211-and-lt9211c-adaptation-guide-non-shared-driver-en/d08_img016.png)

Solution: Perform a full build and flash the complete image.

Issue 4: An error occurs when running `./forlinx.sh kernel_pack` on OK3588 Android 12.

```bash
error: cannot open directory '/home/forlinx/3588-Android12/OK3588-android-source/out/target/product/ok3588_c/ramdisk'
```

The error indicates a missing ramdisk file. Perform a full build and then package the image.
