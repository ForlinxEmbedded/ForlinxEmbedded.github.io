# OKMX8MP Linux 5.4.70 GPIO Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to multiplex GPIO pins and add GPIO keys on the OKMX8MP Linux 5.4.70 system.

## 1. GPIO Multiplexing

### 1.1 Source Code Modification

Take multiplexing the SD2 pins as general-purpose GPIO as an example:

1. Check the pin multiplexing table to determine which pins are available.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-gpio-usage/1719391174612_06a4679e_4cd8_4f80_b231_a4b9c4a2f746.png)

As shown in the figure, most SD2 pins affect TF card flashing. They can be changed if TF card flashing is not used; LD38 is used as an example here.

+ **Note: LD44 is occupied by the system-on-module, so this pin must never be multiplexed for any other function.**
2. Modify the pin definition in the kernel device tree.

```plain
forlinx@ubuntu:~$ cd OK8MP-linux-sdk
forlinx@ubuntu:~/OK8MP-linux-sdk/$ vi OK8MP-linux-kernel/arch/arm64/boot/dts/freescale/OK8MP-C.dts
```

Locate the `usdhc2` node in the device tree:

```plain
1067 &usdhc2 {
1068         pinctrl-names = "default", "state_100mhz", "state_200mhz";
1069         pinctrl-0 = <&pinctrl_usdhc2>, <&pinctrl_usdhc2_gpio>;
1070         pinctrl-1 = <&pinctrl_usdhc2_100mhz>, <&pinctrl_usdhc2_gpio>;
1071         pinctrl-2 = <&pinctrl_usdhc2_200mhz>, <&pinctrl_usdhc2_gpio>;
1072         cd-gpios = <&gpio2 12 GPIO_ACTIVE_LOW>;
1073         vmmc-supply = <&reg_usdhc2_vmmc>;
1074         bus-width = <4>;
1075         status = "okay";
1076 };
```

This section of the device tree configures the SD2 function. To use its pins for GPIO, disable this function by changing line 1075 from `"okay"` to `"disabled"`:

```plain
1075         status = "disabled";
```

3. Modify the definition of the specific pin.

```plain
1387	pinctrl_usdhc2: usdhc2grp {
1388		fsl,pins = <
1389			MX8MP_IOMUXC_SD2_CLK__USDHC2_CLK			0x190
1390			MX8MP_IOMUXC_SD2_CMD__USDHC2_CMD			0x1d0
1391			MX8MP_IOMUXC_SD2_DATA0__USDHC2_DATA0		0x1d0
1392			MX8MP_IOMUXC_SD2_DATA1__USDHC2_DATA1		0x1d0
1393			MX8MP_IOMUXC_SD2_DATA2__USDHC2_DATA2		0x1d0
1394			MX8MP_IOMUXC_SD2_DATA3__USDHC2_DATA3		0x1d0
1395			MX8MP_IOMUXC_GPIO1_IO04__USDHC2_VSELECT	0xc1
1396                 >;
1397         };
```

As shown on line 1389, the `SD2_CLK` pin is multiplexed as `USDHC2_CLK`. To use it as GPIO, comment out this line first:

```plain
1389		/*	MX8MP_IOMUXC_SD2_CLK__USDHC2_CLK			0x190   */
```

4. Locate the `pinctrl_hog` node under `iomuxc` in the device tree:

```plain
1095 &iomuxc {
1096         pinctrl-names = "default";
1097         pinctrl-0 = <&pinctrl_hog>;
1098
1099         pinctrl_hog: hoggrp {
1100                 fsl,pins = <
1101  MX8MP_IOMUXC_HDMI_DDC_SCL__HDMIMIX_HDMI_SCL     0x400001c3
1102  MX8MP_IOMUXC_HDMI_DDC_SDA__HDMIMIX_HDMI_SDA     0x400001c3
1103  MX8MP_IOMUXC_HDMI_HPD__HDMIMIX_HDMI_HPD         0x40000019
1104  MX8MP_IOMUXC_HDMI_CEC__HDMIMIX_HDMI_CEC         0x40000019
1105                 >;
1106         };
```

Add the command to multiplex `SD2_CLK` as GPIO in this node:

```plain
1095 &iomuxc {
1096         pinctrl-names = "default";
1097         pinctrl-0 = <&pinctrl_hog>;
1098
1099         pinctrl_hog: hoggrp {
1100                 fsl,pins = <
1101  MX8MP_IOMUXC_HDMI_DDC_SCL__HDMIMIX_HDMI_SCL		0x400001c3
1102  MX8MP_IOMUXC_HDMI_DDC_SDA__HDMIMIX_HDMI_SDA		0x400001c3
1103  MX8MP_IOMUXC_HDMI_HPD__HDMIMIX_HDMI_HPD			0x40000019
1104  MX8MP_IOMUXC_HDMI_CEC__HDMIMIX_HDMI_CEC			0x40000019
1105  MX8MP_IOMUXC_SD2_CLK__GPIO2_IO13						0x159
1106                 >;
1107         };
```

You can check the other functions available for each pin in `OK8MP-linux-kernel/arch/arm64/boot/dts/freescale/imx8mp-pinfunc.h`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-gpio-usage/1719391174836_bef382f1_e193_4198_95d5_395f87c5391a.png)

5. After completing the above modifications, save the device tree and return to the command line to build:

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk/$ . /opt/fsl-imx-xwayland/5.4-zeus/environment-setup-aarch64-poky-linux
forlinx@ubuntu:~/OK8MP-linux-sdk/$ . environment-setup-aarch64-poky-linux
forlinx@ubuntu:~/OK8MP-linux-sdk/$ ./build.sh all
```

After the build finishes, flash the image to the development board for verification.

### 1.2 Verification on the Development Board

1. Calculate the GPIO number:

`GPIOn_IOx = (n - 1) * 32 + x`

For example: `GPIO2_IO13 = (2 - 1) * 32 + 13 = 45`

2. Configure the GPIO.

```plain
root@OK8MP:~# echo 45 > /sys/class/gpio/export
root@OK8MP:~# echo out > /sys/class/gpio/gpio45/direction
root@OK8MP:~# echo 1 > /sys/class/gpio/gpio45/value
root@OK8MP:~# cat  /sys/class/gpio/gpio45/value
1
```

GPIO 45 is now configured as an output and driven high. Measure the voltage on the corresponding carrier board pin with a multimeter; it should be approximately 3.3 V. For the location of GPIO 45 on the board, refer to the hardware schematic:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-gpio-usage/1719391175031_efcf3fe4_9d80_48bf_9915_89e99f5286a8.png)

```plain
root@OK8MP:~# echo 0 > /sys/class/gpio/gpio45/value
root@OK8MP:~# cat > /sys/class/gpio/gpio45/value
0
```

Drive the GPIO low and measure the hardware pin again; the voltage should now be 0 V.

In summary, this confirms that the device tree configuration has taken effect.

## 2. Adding a GPIO Key

### 2.1 Modifying the Device Tree

To use a GPIO as a key, modify the device tree as follows:

1. Modify the pin configuration.

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk/$ vi OK8MP-linux-kernel/arch/arm64/boot/dts/freescale/OK8MP-C.dts
```

Move the pin configuration previously added to the `pinctrl_hog` node under `iomuxc` into `pinctrl_gpio_key`:

```plain
1207	pinctrl_gpio_key: gpiokeygrp {
1208			fsl,pins = <
1209					MX8MP_IOMUXC_SAI2_TXFS__GPIO4_IO24      0x159
1210					MX8MP_IOMUXC_SAI1_TXD6__GPIO4_IO18      0x159
1211					MX8MP_IOMUXC_SD2_CLK__GPIO2_IO13		0x159
1212                 >;
1213         };
```

2. Configure the key function.

```plain
89         keys {
90                 compatible = "gpio-keys";
91                 pinctrl-names = "default";
92                 pinctrl-0 = <&pinctrl_gpio_key>;
93
94                 up {
95                         label = "GPIO Key UP";
96                         linux,code = <103>;
97                         debounce-interval = <20>;
98                         gpios = <&gpio4 24 GPIO_ACTIVE_LOW>;
99                 };
100
101                 down {
102                         label = "GPIO Key DOWN";
103                         linux,code = <108>;
104                         debounce-interval = <20>;
105                         gpios = <&gpio4 18 GPIO_ACTIVE_LOW>;
106                 };
107         };
```

The above is the location of the two existing keys on the i.MX8MP. Add your own key following the same format:

```plain
89         keys {
90                 compatible = "gpio-keys";
91                 pinctrl-names = "default";
92                 pinctrl-0 = <&pinctrl_gpio_key>;
93
94                 up {
95                         label = "GPIO Key UP";
96                         linux,code = <103>;
97                         debounce-interval = <20>;
98                         gpios = <&gpio4 24 GPIO_ACTIVE_LOW>;
99                 };
100
101                 down {
102                         label = "GPIO Key DOWN";
103                         linux,code = <108>;
104                         debounce-interval = <20>;
105                         gpios = <&gpio4 18 GPIO_ACTIVE_LOW>;
106                 };
107
108                 test {
109                         label = "GPIO Key TEST";
110                         linux,code = <109>;
111                         debounce-interval = <20>;
112                         gpios = <&gpio2 13 GPIO_ACTIVE_LOW>;
113                 };
114
115         };
```

3. After completing the above modifications, save the device tree and return to the command line to build:

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk/$ . /opt/fsl-imx-xwayland/5.4-zeus/environment-setup-aarch64-poky-linux
forlinx@ubuntu:~/OK8MP-linux-sdk/$ . environment-setup-aarch64-poky-linux
forlinx@ubuntu:~/OK8MP-linux-sdk/$ ./build.sh all
```

After the build finishes, flash the image to the development board for verification.

### 2.2 Verification

1. Connect a push button to the corresponding pin on the hardware.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-gpio-usage/1719391170019_a2ec61d6_4b13_4840_9029_34659840d915.jpeg)

2. Verify on the development board using the existing `fltest_keytest` utility:

```plain
root@OK8MP:~# fltest_keytest
key103 Presse
key103 Released
key108 Presse
key108 Released
key109 Presse
key109 Released
```

The test above shows that the newly added key 109 works properly, confirming that the device tree configuration has taken effect.
