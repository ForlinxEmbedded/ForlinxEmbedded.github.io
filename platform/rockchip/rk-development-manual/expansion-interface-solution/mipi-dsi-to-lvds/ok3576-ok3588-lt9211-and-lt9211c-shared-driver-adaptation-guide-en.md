# OK3576 / OK3588 LT9211 (9211_U5) and LT9211C (9211c_U2) Shared Driver Adaptation Guide (New Version)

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

**The driver described in this document supports two converter chips: Lontium LT9211 (9211_U5) and LT9211C (9211c_U2)**, providing MIPI-DSI/CSI to LVDS conversion.
Adaptation Notes:
When switching converter modules, you only need to modify the `compatible` property and the `display-timings` panel-timing node in the device tree. The driver distinguishes chip models by the `compatible` field:
+ LT9211:`compatible = "lontium,lt9211";`
You can reference `display-timings` via `panel-timing` under this node to configure panel parameters. If `panel-timing` is not configured, the driver loads the built-in `video_1280x800_60Hz` timing by default for the Forlinx 10.1-inch LVDS display.
+ LT9211C:`compatible = "lontium,lt9211c";`
Panel parameters are also configured by pointing `panel-timing` to the `display-timings` node; simply specify the corresponding timing node in the LT9211C device tree node without modifying the driver source code. LT9211C has no built-in default panel timing.
The configurations below apply to: all OK3588 systems, and OK3576 Linux 6.1.118 / 6.1.84 / Ubuntu 24.04.

## Annex
### patch
[3576-kernel_9211_9211c_display_touch_6.1.84.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1796005724081-0dc8a739-e3ee-4baa-a32d-6af2011037c4.patch)

[3576-kernel_9211_9211c_display_touch_6.1.118.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1796005724255-064ef5b3-3f08-4f82-b39d-29975ec9b6f5.patch)

[3588-android14_kernel_9211_9211c_display_touch.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1796000526576-6abf4f1c-766a-4f8e-a028-6986febc8523.patch)

[3588-6.1.118_kernel_9211_9211c-display_touch.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1796000536442-29cbc798-c6ea-4514-8bd7-6b38321f2106.patch)

[3588-5.10.209_kernel_9211_9211c_display_touch.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1796009342769-e3913bc2-6b22-48a0-9639-c8f138c4db1f.patch)

### Driver
[lt9211.c](https://forlinx-book.yuque.com/attachments/yuque/0/2026/c/60826624/1796001211111-0e1f6c57-2c39-4fd2-b391-fef96eaf497c.c)

## 1. 3588
**The following configuration applies to: all OK3588 systems**

### Display Configuration
#### 1. Add the LT9211 Node
Add the LT9211 node under the I2C2 node, and modify the name in `compatible` according to the converter chip used.

```bash
lt9211: lt9211@2d {
        compatible = "lontium,lt9211";  // For the 9211c_U2 converter chip, change to "lontium,lt9211c"
        reg = <0x2d>;
        panel-timing = <&panel0_7_1280x800>;
        // reset‐gpio = <&gpio3 RK_PB7 GPIO_ACTIVE_HIGH>;
        status = "okay";
    };
```

#### 2. Display Timing Configuration
Configure the LVDS panel parameters under the `dsi0_panel` node; the parameters below are for the Forlinx 10.1-inch LVDS display.

```text
panel0_disp_timings0: display-timings {
                        native-mode = <&panel0_7_1280x800>;
                        panel0_7_1280x800: timings {
                                hback-porch     = <10>;
                                hfront-porch    = <140>;
                                hactive         = <1280>;
                                hsync-len       = <10>;
                                vback-porch     = <1>;
                                vfront-porch    = <2>;
                                vactive         = <800>;
                                vsync-len       = <10>;
                                clock-frequency = <72000000>;
                                vsync-active    = <0>;
                                hsync-active    = <0>;
                                de-active       = <0>;
                                pixelclk-active = <0>;
                            };
                };
```

#### 3. Driver Build Configuration
Add a line in `drivers/gpu/drm/bridge/Makefile`:

```bash
obj-y += lt9211.o
```


### Touch Configuration
#### 1. Touch Configuration for OK3588 Linux, Ubuntu, and Android 12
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

#### 2. Android 14 Touch Configuration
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

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-lt9211-and-lt9211c-shared-driver-adaptation-guide-en/d09_img001.png)

Add the LT911 touch reset and IRQ definitions under the `pinctrl > tp_int` node in the device tree:

```bash
gt911_dsi0_gpio:gt911-dsi0-gpio {
            rockchip,pins = <3 RK_PB7 RK_FUNC_GPIO &pcfg_pull_none>,
                            <3 RK_PC0 RK_FUNC_GPIO &pcfg_pull_none>;
        };
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-lt9211-and-lt9211c-shared-driver-adaptation-guide-en/d09_img002.png)

Add the following line at the end of the `OK3588-C-Android.config` file:

```bash
CONFIG_TOUCHSCREEN_GOODIX=y
```

### Test Results
You can trace the root cause of issues through the serial console log.

#### 9211
```bash
[    5.566216][    T1] lt9211 2-002d: lt9211: probe, matched chip=1 (1=LT9211, 2=LT9211C)
[    5.566252][    T1] lt9211: DTS timing 1280x800 htotal=1440 vtotal=813 pclk=72000kHz
[    5.566256][    T1] ****LT9211 MIPI2LVDS ConfigSV4_1
[    5.567030][    T1]
[    5.567030][    T1] LT9211 Chip ID:18,
[    5.567479][    T1] 1,
[    5.567928][    T1] e4
[    5.572448][    T1] Port A PHY Config
[    5.577947][    T1] Set to DSI Mode
[    5.692230][    T1] Input MIPI FMT: RGB888
[    5.897797][    T1] pixclk: 72000
[    5.897801][    T1] pclk_khz < 88000
[    6.914246][    T1]  LT9211 pcr stable
[    7.722266][    T1]  LT9211 pcr_stable_M=1a
[    7.727957][    T1] LT9211 LVDS_OUTPUT_MODE:
[    7.840061][    T1] LT9211 tx pll lock
[    7.840066][    T1] LT9211 tx pll cal done
```

#### 9211c
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-lt9211-and-lt9211c-shared-driver-adaptation-guide-en/d09_img003.png)

## 2. 3576
The following configuration applies to: OK3576 Linux 6.1.118 / 6.1.84 and Ubuntu 24.04.

### Display Configuration
#### 1. Add the LT9211 Node
Add the LT9211 node under the I2C2 node, and modify the name in `compatible` according to the converter chip used.

```bash
lt9211: lt9211@2d {
        compatible = "lontium,lt9211";  // For the 9211c_U2 converter chip, change to "lontium,lt9211c"
        reg = <0x2d>;
        panel-timing = <&panel0_7_1280x800>;
        // reset‐gpio = <&gpio3 RK_PB7 GPIO_ACTIVE_HIGH>;
        status = "okay";
    };
```

#### 2. Display Timing Configuration
Configure the LVDS panel parameters under the `dsi0_panel` node; the parameters below are for the Forlinx 10.1-inch LVDS display.

```text
panel0_disp_timings0: display-timings {
                        native-mode = <&panel0_7_1280x800>;
                        panel0_7_1280x800: timings {
                                hback-porch     = <10>;
                                hfront-porch    = <140>;
                                hactive         = <1280>;
                                hsync-len       = <10>;
                                vback-porch     = <1>;
                                vfront-porch    = <2>;
                                vactive         = <800>;
                                vsync-len       = <10>;
                                clock-frequency = <72000000>;
                                vsync-active    = <0>;
                                hsync-active    = <0>;
                                de-active       = <0>;
                                pixelclk-active = <0>;
                            };
                };
```

#### 3. Driver Build Configuration
Add a line in `drivers/gpu/drm/bridge/Makefile`:

```bash
obj-y += lt9211.o
```

### Touch Configuration
#### 1. Add the `gt9xx_dsi` Touch Node:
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

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-lt9211-and-lt9211c-shared-driver-adaptation-guide-en/d09_img004.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-lt9211-and-lt9211c-shared-driver-adaptation-guide-en/d09_img005.png)

#### 2. Enable Touch Configuration in the Kernel
Add the following line in `kernel-6.1/arch/arm64/configs/OK3576-C-linux_defconfig`:

```bash
CONFIG_TOUCHSCREEN_GOODIX=y
```

After the modification, build the kernel separately and flash `boot.img` to the board.

### Test Results
#### 9211
```c
[    5.880902] lt9211 2-002d: lt9211: probe, matched chip=1 (1=LT9211, 2=LT9211C)
[    5.880962] lt9211: DTS timing 1280x800 htotal=1440 vtotal=813 pclk=72000kHz
[    5.880969] ****LT9211 MIPI2LVDS ConfigSV4_1
[    5.881741]
[    5.881741] LT9211 Chip ID:18,
[    5.882191] 1,
[    5.882639] e4
[    5.887137] Port A PHY Config
[    5.888736] rk-pcie 2a200000.pcie: PCIe Linking... LTSSM is 0x3
[    5.892593] Set to DSI Mode
...
[    6.006840] Input MIPI FMT: RGB888
...
[    6.212345] pixclk: 72000
[    6.212352] pclk_khz < 88000
[    7.228633] LT9211 pcr unstable!!!!
...
[    9.035767] LT9211 pcr unstable!!!!
[    9.036542] LT9211 pcr_stable_M=1b
[    9.043620] LT9211 LVDS_OUTPUT_MODE:
[    9.044269] Data Format: VESA
[    9.045039] ColorDepth: 8Bit
[    9.045809] LVDS_MODE: De Mode
[    9.047223] LVDS Output Port Num: 1Port
[    9.155504] LT9211 tx pll lock
[    9.155510] LT9211 tx pll cal done
```

#### 9211c
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-dsi-to-lvds/ok3576-ok3588-lt9211-and-lt9211c-shared-driver-adaptation-guide-en/d09_img006.png)

## FAQ
### 1. Build Error
1.1 The return type of the I2C `remove` callback differs between kernels: Linux 5.10 requires `int`, while Linux 6.1 requires `void`.

```text
drivers/gpu/drm/bridge/lt9211.c:1460:13: error: incompatible function pointer types initializing 'int (*)(struct i2c_client *)' with an expression of type 'void (struct i2c_client *)'
.remove   = lt9211_remove,
```

Solution: Modify the driver.

```bash
static void lt9211_remove(struct i2c_client *client)   // Change void to int
{
int chip = lt9211_get_chip(&client->dev);

if (chip == CHIP_LT9211C) {
struct lt9211c_priv *priv = i2c_get_clientdata(client);
if (priv)
cancel_delayed_work_sync(&priv->init_work);
lt_info("LT9211C driver removed\n");
} else {
dev_info(&client->dev, "lt9211: driver removed\n");
}
// add2: Add return 0;
}

```

1.2 Error:

```bash
drivers/gpu/drm/bridge/lt9211.c:1459:13: error: initialization of ‘int (*)(struct i2c_client *)’ from incompatible pointer type ‘int (*)(struct i2c_client *, const struct i2c_device_id *)’ [-Werror=incompatible-pointer-types]
```

Fix: Modify the driver.

```bash
static int lt9211_probe(struct i2c_client *client, const struct i2c_device_id *id)
// Change to
static int lt9211_probe(struct i2c_client *client)
```

1.3 A permission error occurs when rebuilding after modifying the source code.

```c
forlinx@ubuntu:~/3588-5.10.209/OK3588-linux-source/kernel$ ../build.sh kernel
Log colors: message notice warning error fatal

Log saved at /home/forlinx/3588-5.10.209/OK3588-linux-source/output/sessions/2026-11-30_11-00-35
rm: cannot remove '2026-11-18_17-16-56/final.env': Permission denied
rm: cannot remove '2026-11-18_17-16-56/build.log': Permission denied
rm: cannot remove '2026-11-18_17-16-56/.config': Permission denied
rm: cannot remove '2026-11-18_17-16-56/99-all-build.log': Permission denied
rm: cannot remove '2026-11-18_17-16-56/part-table': Permission denied
rm: cannot remove '2026-11-18_17-16-56/initial.env': Permission denied
rm: cannot remove '2026-11-18_17-16-56/build_2026-11-18_17-16-56.log': Permission denied
rm: cannot remove '2026-11-18_17-16-56/post-build_2026-11-18_17-19-17.log': Permission denied
rm: cannot remove '2026-11-18_17-16-56/99-all-build_2026-11-18_17-16-56.log': Permission denied
rm: cannot remove '2026-11-18_17-16-56/post-build.log': Permission denied
ERROR: Running ../build.sh - main failed!
ERROR: exit code 1 from line 613:
    rm -rf $(ls -t | sed '1,10d')
ERROR: call stack:
    build.sh: main(613)
    build.sh: main(757)
```

`build.sh` automatically cleans old build log session directories. If a previous build was run as `sudo`/root, the old log files are owned by root and cannot be deleted by the normal `forlinx` user, so the process gets stuck at `rm -rf`.

Solution: Grant root ownership/permissions to the files.

```c
sudo chown -R forlinx:forlinx /home/forlinx/3588-5.10.209/OK3588-linux-source/output/sessions/
```
