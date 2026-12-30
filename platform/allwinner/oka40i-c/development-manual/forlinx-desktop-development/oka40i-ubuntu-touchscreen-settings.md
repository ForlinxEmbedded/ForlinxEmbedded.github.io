# OKA40i Ubuntu Touchscreen Settings Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Forlinx Desktop 16.04. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/08/2023 | V1.0 | Initial Version |

## Overview

This document introduces touch functionality on the OKA40i-C development board; users can refer to it for operation.

## UBUNTU Touch

### LCD 1024x600 7-inch Capacitive Touchscreen

No changes needed; works normally.

### LVDS 1280x800 10.1-inch Capacitive Touchscreen

Boot the board and press Space during U-Boot to enter the U-Boot menu.

Enter the menu, type 2, and select the display panel.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473769525_ecce6400_d8d7_4072_b049_64021a14c1d0.png)

Type 0 to return to the top-level menu, then type 3 to select touch.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473769791_6443d94e_2cf4_478e_bccf_4655c690b141.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473770009_666c900d_e162_46cf_8ae7_8cd00b8b0734.png)

Select 0 to enter the command line terminal.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473770292_bc9087f9_f9b4_4d34_a2c7_63c49a3259e1.png)

Modify the capacitive touch configuration parameters in the device tree.

```text
# fdt set /soc/ctp ctp_touch_panel_max_x <0x00000500>
# fdt set /soc/ctp ctp_touch_panel_max_y <0x00000320>
# fdt set /soc/ctp ctp_revert_x_flag  <0>
# fdt set /soc/ctp ctp_revert_y_flag  <0>
# fdt set /soc/ctp ctp_exchange_x_y_flag <1>
# fdt save
```

View the capacitive touch configuration with `fdt list /soc/ctp`, then reboot with `reset`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473770519_dd3203de_caa2_41a2_905d_3c84564c3945.png)

After boot and user login, check `/etc/init.d/ts_module.conf`; the string `gt9` indicates the driver module is correct. If absent, modify according to the figure below, save, and reboot.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473770791_b4642fe3_d9eb_4fa9_a630_da2431aab418.png)

### MIPI 1024x600 7-inch Capacitive Panel

Boot the board and press Space during U-Boot to enter the U-Boot menu.

Enter the menu, type 2, and select the display panel.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473770981_823efb3e_7766_487d_86a7_6cbaba8bdf21.png)

Type 0 to return to the top-level menu, then type 3 to select touch.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473771268_ed4aeaf2_0c5a_40d6_be3c_682d5a9b001e.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473771467_f00dbf46_0451_4f24_95db_2165f978587d.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473771767_c7346766_ebac_4f7f_89b4_b803640dc96a.png)

Select 0 to enter the command line terminal.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473771992_7ddd8d6e_a0aa_456b_93c4_d2831325dc64.png)

Modify the capacitive touch configuration parameters in the device tree.

```text
# fdt set /soc/ctp ctp_touch_panel_max_x <0x00000400>
# fdt set /soc/ctp ctp_touch_panel_max_y <0x00000258>
# fdt set /soc/ctp ctp_revert_x_flag  <0>
# fdt set /soc/ctp ctp_revert_y_flag  <0>
# fdt set /soc/ctp ctp_exchange_x_y_flag <0>
# fdt save
```

After boot and user login, check `/etc/init.d/ts_module.conf`; the string `ft5` indicates the driver module is correct. If absent, modify according to the figure below, save, and reboot.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473772220_08a46ffe_f2b9_4599_942d_a5e7e09028be.png)

### LCD 800x480 7-inch Resistive Panel

In the U-Boot menu, select the display panel and touch.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473772440_4b862af5_3870_42b1_b982_c184e20c6ccc.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473772653_0e337027_463b_4229_ad73_4bcd45d794b3.png)

Determine the device node with `cat /proc/bus/input/devices`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-touchscreen-settings/1719473772885_2b8df89b_dd57_4bb2_b7f3_6d81871f2b02.png)

Set environment variables after boot.

```text
# export TSLIB_FBDEVICE=/dev/fb0
# export TSLIB_CONSOLEDEVICE=none
# export TSLIB_TSDEVICE=/dev/input/event3     # select according to the actual device node
# export TSLIB_CONFFILE=/etc/ts.conf
# export TSLIB_CALIBFILE=/etc/pointercal
# export TSLIB_PLUGINDIR=/usr/lib/ts
```

Enter `ts_calibrate` to calibrate, run `sync` to save, and reboot the development board.
