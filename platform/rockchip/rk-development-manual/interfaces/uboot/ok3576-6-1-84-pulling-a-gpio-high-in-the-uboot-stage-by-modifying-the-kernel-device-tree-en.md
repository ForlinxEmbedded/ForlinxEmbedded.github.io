# OK3576 6.1.84 Pulling a GPIO High in the U-Boot Stage by Modifying the Kernel Device Tree

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/09/2025 | V1.0 | Initial release |

## Overview

The method in this article modifies the kernel device tree to pull a GPIO high in the U-Boot stage. For finer control, U-Boot itself must still be modified; **<font style="color:#DF2A3F;">Note:</font>**<font style="color:#DF2A3F;">The user materials verified in this article are OK3576-C_Linux6.1.84_User_Material_R2. Other RK platforms or other material versions can use this method as a reference for similar modifications.</font>

# I. Defining the Goal
Before modifying U-Boot to control a GPIO, first confirm whether pulling the pin high in the U-Boot stage achieves your goal, to avoid unnecessary work;

If the hardware circuit uses a relay control that must be pulled high at power-on, but that GPIO pin is low initially at power-on, then the GPIO pin must be changed: select a GPIO that is already high after power-on (i.e., hardware support is required). U-Boot takes control roughly two seconds after power-on, so software can only help stabilize the GPIO high state once U-Boot is running; before U-Boot starts, the pin will still be low.

Pin selection can be determined by checking the hardware pin function table and schematic, or by measuring the pin level after power-on with a multimeter or oscilloscope;

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/uboot/ok3576-6-1-84-pulling-a-gpio-high-in-the-uboot-stage-by-modifying-the-kernel-device-tree-en/1759211321905_dfc4e830_eb2a_44aa_ba70_946238656ec4.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/uboot/ok3576-6-1-84-pulling-a-gpio-high-in-the-uboot-stage-by-modifying-the-kernel-device-tree-en/1759211400786_084e0189_4958_40ab_b347_a36ec28e198b.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/uboot/ok3576-6-1-84-pulling-a-gpio-high-in-the-uboot-stage-by-modifying-the-kernel-device-tree-en/1759211414218_019cb0dc_d025_420f_b177_447adace6be2.png)

If module reset/pull-high or power-on enable is not implemented by a hardware scheme and requires software control of the GPIO before kernel drivers load, then this method can be used to pull the corresponding GPIO high in the U-Boot stage.

# II. Modification and Verification Method
Taking `GPIO2_B4` as an example, this is the `PCIE0_PERSTn` pin of the PCIe interface on the 3576 baseboard. With a multimeter you can probe directly on resistor R354 (between the PCIe connector and the electrolytic capacitor on the baseboard). Flash the factory image, connect the debug serial port, and you will see the pin being pulled high only after the kernel starts;

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/uboot/ok3576-6-1-84-pulling-a-gpio-high-in-the-uboot-stage-by-modifying-the-kernel-device-tree-en/1759212905388_0052f15e_3129_4aa8_8929_2d101b6fd3de.png)

During power-on, press `CTRL+C` in the debug serial terminal to enter the U-Boot command line. U-Boot has not finished executing at this point, so control has not been handed over to the kernel for subsequent initialization. You can directly measure the pin voltage in the U-Boot stage with a multimeter;

```shell
Hit key to stop autoboot('CTRL+C'):  0
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
---------------------------------------------
```

In Rockchip's manual <font style="color:rgb(119, 119, 119);">Rockchip_Developer_Guide_UBoot_Nextdev_CN.pdf</font>, the Kernel-DTB chapter contains the following description, quoted below;

> Native U-Boot only supports using its own DTB. Rockchip platforms add support for the kernel DTB mechanism, i.e., using the kernel DTB to initialize peripherals. The main purpose is compatibility with board-level peripheral differences such as power, clock, and display.
>
> Roles of the two:
>
> + U-Boot DTB: responsible for initializing storage, debug serial port, and similar devices;
> + Kernel DTB: responsible for initializing devices other than storage and debug serial port.
>
> During initialization, U-Boot first uses the U-Boot DTB to complete storage and debug serial initialization, then loads the Kernel DTB from storage and switches to it to initialize the remaining peripherals. The Kernel DTB code is implemented in init_kernel_dtb().
>
> Developers generally do not need to modify the U-Boot DTB (unless changing the debug serial port); the defconfigs released for each platform have the kernel DTB mechanism enabled. Therefore, for peripheral DTS modifications, users should normally modify the kernel DTB.
>

This is the theoretical basis for pulling a GPIO high in the U-Boot stage by modifying the kernel device tree;

Refer to the patch below to modify the device tree, remove the `reset-gpio` reference in the pcie node to avoid pin definition conflicts (or simply delete the entire pcie0 node), and then add a `gpio2b4_high_test` node definition under the root node. After rebuilding the kernel separately per the build manual to generate boot.img and flashing it to the board, measuring the GPIO with a multimeter shows that it is already pulled high in the U-Boot stage;

```diff
--- a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
@@ -428,6 +428,16 @@ wifi_ext_clk: wifi_ext_clk {
                pinctrl-0 = <&net_5g_pwr_gpio>;
                status = "okay";
        };
+
+       gpio2b4_high_test {
+               compatible = "regulator-fixed";
+               gpio = <&gpio2 RK_PB4 GPIO_ACTIVE_HIGH>;
+               enable-active-high;
+               regulator-boot-on;
+               regulator-always-on;
+               status = "okay";
+       };
+
 };

 &can0 {
@@ -1164,7 +1174,7 @@ rgmii_phy1: phy@2 {
 };

 &pcie0 {
-       reset-gpios = <&gpio2 RK_PB4 GPIO_ACTIVE_HIGH>;
+       //reset-gpios = <&gpio2 RK_PB4 GPIO_ACTIVE_HIGH>;
        rockchip,skip-scan-in-resume;
        pinctrl-names = "default";
        status = "okay";
```
