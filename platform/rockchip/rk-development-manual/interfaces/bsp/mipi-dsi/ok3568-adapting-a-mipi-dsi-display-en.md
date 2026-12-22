# OK3568 Adapting a MIPI-DSI Display

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 03/03/2026 | V1.0 | Initial release |

## Overview

Guide customers on how to adapt MIPI_DSI interface screens according to the screen manual

****

# RK3568 chip supports RGB interface and maximum resolution
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/mipi-dsi/ok3568-adapting-a-mipi-dsi-display-en/1772500796103_34077190_2de1_429e_8650_17cd24af2f4b.png)

```plain
From the chip datasheet, we can see that the MIPI_DSI single-channel display supports up to 1920x1080@60Hz.
From the chip datasheet, we can see that the MIPI_DSI dual-channel display supports up to 2048x1536@60Hz.
```

# Compatible with MIPI screen touch
```plain
gt9xx_lvds: gt9xx-lvds@5d {
            compatible = "goodix,gt9xx";
            reg = <0x5d>;
            pinctrl-names = "default";
            pinctrl-0 = <&touch_gpio>;
            touch-gpio = <&gpio1 RK_PA4 IRQ_TYPE_LEVEL_LOW>;
            reset-gpio = <&gpio1 RK_PB0 GPIO_ACTIVE_HIGH>;
            max-x = <1280>;
            max-y = <800>;
            tp-size = <970>;
            status = "okay";
    };
```

# Frequently Asked Questions About Touch
```plain
There is a touch point, but the edge of the screen has not been touched, yet the mouse pointer has reached the edge of the screen. Swap the following parameters.
touchscreen-size-x = <800>;
touchscreen-size-y = <1280>;
```

# MIPI_DSI Initialization Sequence Command Introduction
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/mipi-dsi/ok3568-adapting-a-mipi-dsi-display-en/282ffce3535f4f85b19c7d144962bf6e.png)

```plain
Example: 13 00 02 01 00
Description: Data Type Delay Number of Data Items (Including Registers)  Register Register Data

Example: 39 00 04 FF 98 81 03
Description: Data Type Delay Number of Data Items (Including Registers)  Register Register Data  Register Data Register Data

// Common data types for initialization sequences: Generic Write
0x03: No register data
0x13: 1 register data
0x23: 2 Register Data
0x29: Multiple Register Data
//Common data types for initialization sequences: DCS Write
0x05: No register data
0x15: 1 register data
0x07: 1 register data, DSC EN
    0x0a：DCS long WRITE, PPS, 128 bytes
0x39: Multiple Register Data
```

# Compatible with MIPI screen display
```plain
dsi0_backlight: dsi0-backlight {
    compatible = "pwm-backlight";
    pwms = <&pwm3 0 20000 0>;
    brightness-levels = <
              0  20  20  21  21  22  22  23
             23  24  24  25  25  26  26  27
             27  28  28  29  29  30  30  31
             31  32  32  33  33  34  34  35
             35  36  36  37  37  38  38  39
             40  41  42  43  44  45  46  47
             48  49  50  51  52  53  54  55
             56  57  58  59  60  61  62  63
             64  65  66  67  68  69  70  71
             72  73  74  75  76  77  78  79
             80  81  82  83  84  85  86  87
             88  89  90  91  92  93  94  95
             96  97  98  99 100 101 102 103
            104 105 106 107 108 109 110 111
            112 113 114 115 116 117 118 119
            120 121 122 123 124 125 126 127
            128 129 130 131 132 133 134 135
            136 137 138 139 140 141 142 143
            144 145 146 147 148 149 150 151
            152 153 154 155 156 157 158 159
            160 161 162 163 164 165 166 167
            168 169 170 171 172 173 174 175
            176 177 178 179 180 181 182 183
            184 185 186 187 188 189 190 191
            192 193 194 195 196 197 198 199
            200 201 202 203 204 205 206 207
            208 209 210 211 212 213 214 215
            216 217 218 219 220 221 222 223
            224 225 226 227 228 229 230 231
            232 233 234 235 236 237 238 239
            240 241 242 243 244 245 246 247
            248 249 250 251 252 253 254 255
    >;
    default-brightness-level = <200>;
  };
  
&dsi0 {
        status = "okay";
        //rockchip,lane-rate = <1000>;
        dsi0_panel: panel@0 {
                status = "okay";
                compatible = "simple-panel-dsi";
                reg = <0>;
                reset-delay-ms = <60>;
                enable-delay-ms = <60>;
                prepare-delay-ms = <60>;
                unprepare-delay-ms = <60>;
                disable-delay-ms = <60>;
                dsi,flags = <(MIPI_DSI_MODE_VIDEO | MIPI_DSI_MODE_VIDEO_BURST |
                        MIPI_DSI_MODE_LPM | MIPI_DSI_MODE_EOT_PACKET)>;
                dsi,format = <MIPI_DSI_FMT_RGB888>;
                dsi,lanes  = <4>;
                panel-init-sequence = [         
                ];

                panel-exit-sequence = [
                ];

                panel-width-mm = <68>;
                panel-height-mm = <121>;
                backlight = <&dsi0_backlight>;
                enable-gpios = <&gpio0 RK_PC7 GPIO_ACTIVE_HIGH>;

                display-timings {
                        native-mode = <&panel10_1280x800>;
                        panel10_1280x800: timings {
                            hback-porch     = <40>;
                            hfront-porch    = <40>;
                            hactive         = <800>;
                            hsync-len       = <20>;
                            vback-porch     = <20>;
                            vfront-porch    = <20>;
                            vactive         = <1280>;
                            vsync-len       = <10>;
                            clock-frequency = <72000000>;
                            vsync-active    = <0>;
                            hsync-active    = <0>;
                            de-active       = <0>;
                            pixelclk-active = <0>;
                        };
                };
                
                ports {
                        #address-cells = <1>;
                        #size-cells = <0>;

                        port@0 {
                                reg = <0>;
                                panel_in_dsi0: endpoint {
                                        remote-endpoint = <&dsi0_out_panel>;
                                };
                        };
                };
        };

        ports {
                #address-cells = <1>;
                #size-cells = <0>;

                port@1 {
                        reg = <1>;
                        dsi0_out_panel: endpoint {
                                remote-endpoint = <&panel_in_dsi0>;
                        };
                };
        };
};

// Enable U-Boot and kernel logo
&route_dsi0 {
        status = "okay";
        connect = <&vp0_out_dsi0>;
};

&dsi0_in_vp0 {
    status = "okay";
};

&dsi0_in_vp1 {
    status = "disabled";
};

&pwm3 {
    status = "okay";
```

};
