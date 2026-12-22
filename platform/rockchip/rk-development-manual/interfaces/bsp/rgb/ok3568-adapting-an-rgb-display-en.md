# OK3568 Adapting an RGB Display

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

Guide the customer on how to adapt the RGB interface screen according to the screen manual.

****

# RK3568 chip supports RGB interface and maximum resolution
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/rgb/ok3568-adapting-an-rgb-display-en/1772500142696_4b4701b4_6652_4cdd_8fe6_bcd0c9ef4187.png)

```plain
From the chipset datasheet, we can see that the RGB display supports up to 1920x1080@60Hz.
```

Hardware Connections
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/rgb/ok3568-adapting-an-rgb-display-en/1772500199093_cbe52b19_8aa9_4fb1_a074_04a741893ac7.png)

```plain
R[7:0] 8 red data lines.
G[7:0] 8 green data lines.
B[7:0] 8 blue data lines.
DE data enable line.
VSYNC vertical sync signal line.
HSYNC horizontal sync signal line.
PCLK pixel clock signal line.
```

# DE Mode and HV Mode
```plain
RGB LCDs generally have two driving modes: DE mode and HV mode. The difference between these two modes is that DE mode requires the use of the DE signal line, while HV mode does not require the use of the DE signal line. In DE mode, the HSYNC signal line is not necessary, and the LCD can function normally even without connecting the HSYNC signal line.
```

Driver
```plain
The original manufacturer has already written the driver for us. We only need to add the RGB node in the device tree and describe the screen parameter information.
/kernel/drivers/gpu/drm/rockchip/rockchip_rgb.c
/kernel/drivers/gpu/drm/panel/panel-simple.c
```

# SoC-level device tree file rk3568.dtsi
```plain
VOP (Video Output Processor) refers to the LCD Controller.
A chip typically integrates 1 to 2 VOPs. Only chips supporting two VOPs can drive two different displays simultaneously.
The RK3568 chip contains three VOPs: vop0, vop1, and vop2. As can be seen in rk3568.dtsi, RGB display output is supported only from vop2.

rgb: rgb {
    compatible = "rockchip,rk3568-rgb";
    pinctrl-names = "default";
    pinctrl-0 = <&lcdc_ctl>;
    status = "disabled";

    ports {
        #address-cells = <1>;
        #size-cells = <0>;

        port@0 {
            reg = <0>;
            #address-cells = <1>;
            #size-cells = <0>;

            rgb_in_vp2: endpoint@2 {
                reg = <2>;
                remote-endpoint = <&vp2_out_rgb>;
                status = "disabled";
            };
        };
    };
};
```

# Analyzing display timing parameters
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/rgb/ok3568-adapting-an-rgb-display-en/3b37f69513721e32c2c7b05af1accd79.png)

```plain
Related parameter descriptions:
HSYNC: horizontal sync signal
HOZVAL(thd): horizontal resolution
HSPW(thp thpw): HSYNC signal width
HBP(thb): horizontal sync signal back porch
HFP(thf thfp): horizontal sync signal front porch

VSYNC: frame sync signal
LINE(tvd): vertical resolution
VSPW(tvp tvpw): VSYNC signal width
VBP(tvb): frame sync signal back porch
VFP(tvf tvfp): frame sync signal front porch

th=thb+thd+thfp=160+1024+160=1344
tv=tvb+tvd+tvfp=23+600+12=635
```

# Configuring the board-level device tree file
```plain
Note: The display parameters in the device tree must be adjusted according to the actual panel datasheet.

panel {
    compatible = "simple-panel";
    backlight = <&rgb_backlight>;
    power-supply = <&vcc3v3_lcd2_n>;
    enable-delay-ms = <20>;
    prepare-delay-ms = <20>;
    unprepare-delay-ms = <20>;
    disable-delay-ms = <20>;
    bus-format = <MEDIA_BUS_FMT_RGB888_1X7X4_SPWG>;
    width-mm = <152>;
    height-mm = <91>;

    display-timings {
        native-mode = <&timing0>;
        timing0: timing0 {
               	clock-frequency = <51200000>;	// Clock frequency in Hz, obtained from the DCLK Frequency in the figure above.
               	// Pixel clock frequency = (hactive+hbp+hfp+hsync-len) x (vactive+vbp+vfp+vsync-len) x fps
                hactive = <1024>;		//thd
                vactive = <600>;		//tvd
                hfront-porch = <160>;	//thfp
                hback-porch = <160>;	//thb
                hsync-len = <1>;		//thpw
                vback-porch = <23>;		//tvb
                vfront-porch = <12>;	//tvfp
                vsync-len = <1>;		//tvpw
                hsync-active = <0>;		// Horizontal sync signal polarity: 0 means active low, 1 means active high.
                vsync-active = <0>;		// Vertical sync signal polarity: 0 means active low, 1 means active high.
                de-active = <1>;		// Data enable signal polarity: 0 means active low, 1 means active high.
                pixelclk-active = <0>;	// Pixel clock enable polarity: 0 means active low, 1 means active high.
        };
    };
    
    ports {
        #address-cells = <1>;
        #size-cells = <0>;

        port@0 {
            reg = <0>;
            panel_in_rgb: endpoint {
                remote-endpoint = <&rgb_out_panel>;
            };
        };
    };
};

rgb_backlight: rgb-backlight {
    compatible = "pwm-backlight";
    pwms = <&pwm14 0 20000 0>;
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

&rgb {
    status = "okay";
    ports {
        port@1 {
            reg = <1>;
            rgb_out_panel: endpoint {
                remote-endpoint = <&panel_in_rgb>;
            };
        };
    };
};

&rgb_in_vp2 {
    status = "okay";
};

&route_rgb {
    status = "okay";
    connect = <&vp2_out_rgb>;
};
```
