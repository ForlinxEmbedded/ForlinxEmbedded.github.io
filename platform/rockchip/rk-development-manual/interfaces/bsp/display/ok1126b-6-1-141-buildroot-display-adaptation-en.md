# OK1126B 6.1.141 Buildroot Display Adaptation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 03/04/2026 | V1.0 | Initial release |

## Overview

This article mainly introduces the screen adaptation method for OK1126B, which is applicable to OK1126B Linux 6.1.141 R1. Other platforms can refer to it, but there will be differences between different platforms, and customers need to modify it themselves to suit their own use.

# **<font style="color:rgb(34, 34, 34);">1. Screen Compatibility</font>**
Refer to the following links:

[RK Series Development Boards - Optional Display Adaptation](https://forlinx-book.yuque.com/rh74yu/rkword/gnc4egi8hm27r1od)

# **<font style="color:rgb(34, 34, 34);">2. Introduction to the Device Tree</font>**
The file path of the device tree for modifying the display parameters of OK1126B is:

**kernel/arch/arm64/boot/dts/rockchip/OK1126B-S-display.dtsi**

## 2.1 RGB Interface
Open the device tree file, find the panel_lcd node, and modify the parameters according to the screen manual provided by the screen manufacturer. The following are the default screen parameters in the source code.

```plain
panel_lcd: panel-lcd {
                compatible = "simple-panel";
                bus-format = <MEDIA_BUS_FMT_RGB888_1X24>;
                backlight = <&backlight_lcd>;
                enable-gpios = <&gpio7 RK_PA3 GPIO_ACTIVE_HIGH>;
                enable-delay-ms = <20>;
                pinctrl-names = "default";
                pinctrl-0 = <&lcd_pwr_en_pins>;
                status = "disabled";

                display-timings {
                        native-mode = <&lcd_timing>;

                        lcd_timing: timing0 {
                                clock-frequency = <51200000>;
                                hactive         = <1024>;
                                vactive         = <600>;
                                hback-porch     = <320>;
                                hfront-porch    = <160>;
                                vback-porch     = <35>;
                                vfront-porch    = <12>;
                                hsync-len       = <1>;
                                vsync-len       = <1>;
                                hsync-active    = <0>;
                                vsync-active    = <0>;
                                de-active       = <1>;
                                pixelclk-active = <1>;
                        };
                };

                port {
                        panel_in_rgb: endpoint {
                                remote-endpoint = <&rgb_out_panel>;
                        };
                };
        };

```

After modifying the device tree, save the configuration, recompile the kernel to generate the boot.img image, and flash the image to the board.

Refer to [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok1126b/fb99f67586559c43dead6f45bc68dba2#GRv19) and [06_Flashing the System](https://forlinx-book.yuque.com/rh74yu/ok1126b/aa9d8c9437dc103847119a4a14868121) (click on the blue text to go to the relevant pages)

## <font style="color:rgb(34, 34, 34);">2.2 MIPI Interface</font>
Open the device tree file, find the &dsi node, and modify the parameters according to the screen manual provided by the screen manufacturer. The following are the default screen parameters in the source code.

```plain
&dsi {
        status = "disabled";
        //rockchip,lane-rate = <1000>;
        dsi_panel: panel@0 {
                status = "okay";
                compatible = "simple-panel-dsi";
                reg = <0>;
                backlight = <&backlight_dsi>;
                reset-delay-ms = <60>;
                enable-delay-ms = <60>;
                prepare-delay-ms = <60>;
                unprepare-delay-ms = <60>;
                disable-delay-ms = <60>;
                enable-gpios = <&gpio0 RK_PC5 GPIO_ACTIVE_HIGH>;
                pinctrl-names = "default";
                pinctrl-0 = <&mipi_dsi_en_pins>;

                dsi,flags = <(MIPI_DSI_MODE_VIDEO | MIPI_DSI_MODE_VIDEO_BURST |
                        MIPI_DSI_MODE_LPM | MIPI_DSI_MODE_NO_EOT_PACKET)>;
                dsi,format = <MIPI_DSI_FMT_RGB888>;
                dsi,lanes  = <4>;
                panel-init-sequence = [
                ];

                panel-exit-sequence = [
                ];

                disp_timings0: display-timings {
                        native-mode = <&dsi0_timing0>;
                        dsi0_timing0: timing0 {
                                clock-frequency = <45000000>;
                                hactive         = <1024>;
                                vactive         = <600>;
                                hfront-porch    = <40>;
                                hsync-len       = <48>;
                                hback-porch     = <48>;
                                vfront-porch    = <40>;
                                vsync-len       = <4>;
                                vback-porch     = <48>;
                                hsync-active    = <0>;
                                vsync-active    = <0>;
                                de-active       = <0>;
                                pixelclk-active = <0>;
                        };
                };

                ports {
                        #address-cells = <1>;
                        #size-cells = <0>;

                        port@0 {
                                reg = <0>;
                                panel_in_dsi: endpoint {
                                        remote-endpoint = <&dsi_out_panel>;
                                };
                        };
                };
        };

        ports {
                #address-cells = <1>;
                #size-cells = <0>;

                port@1 {
                        reg = <1>;
                        dsi_out_panel: endpoint {
                                remote-endpoint = <&panel_in_dsi>;
                        };
                };
        };
};

```

After modifying the device tree, save the configuration, recompile the kernel to generate the boot.img image, and flash the image to the board.

Refer to [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok1126b/fb99f67586559c43dead6f45bc68dba2#GRv19) and [06_Flashing the System](https://forlinx-book.yuque.com/rh74yu/ok1126b/aa9d8c9437dc103847119a4a14868121) (click on the blue text to go to the relevant pages)

# 3. MIPI to HDMI
[OK1126B-S 6.1.141 Buildroot Adapting the 8912 MIPI-to-HDMI Converter](https://forlinx-book.yuque.com/rh74yu/rkword/dwcd9spp5gs4lpv4)
