# OK3588 5.10.66 Buildroot Multiplexing eDP1 as HDMI1

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/02/2025 | V1.0 | Initial release |

# <font style="color:rgb(51, 51, 51);"> Disclaimer </font>
<font style="color:rgb(51, 51, 51);"> The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable. All services provided by Baoding Forlinx Embedded Technology Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during use for any reason. </font>

# <font style="color:rgb(51, 51, 51);"> Overview </font>
<font style="color:rgb(51, 51, 51);"> This article describes how to support HDMI1 using the 3588 core board. Users can refer to the document for instructions. </font>**<font style="color:rgb(51, 51, 51);">Scope of Application</font>**<font style="color:rgb(51, 51, 51);">This document primarily applies to the various operating systems on the Forlinx OK3588 platform, but there may be some differences between different systems.</font>

# <font style="color:rgb(51, 51, 51);"> Update History </font>
| **<font style="color:rgb(51, 51, 51);">Date</font>** | **<font style="color:rgb(51, 51, 51);">Manual Version</font>** | **<font style="color:rgb(51, 51, 51);">Update Contents</font>** |
| :--- | :--- | :--- |
| <font style="color:rgb(51, 51, 51);">02/24/2025</font> | <font style="color:rgb(51, 51, 51);">V1.0</font> | <font style="color:rgb(51, 51, 51);">Archiving</font> |


  
 

# <font style="color:rgb(51, 51, 51);"> HDMI, EDP Overview </font>
In <font style="color:rgb(51, 51, 51);">OK3588, hdmi1 and edp1 are in a combo relationship (hdmi0 and edp0 are also in a combo relationship), and only one of them can be turned on at the same time. ForWin's baseboard supports edp1 by default. If you want to use hdmi1, you need to multiplex edp1 as hdmi1. </font>

<font style="color:rgb(51, 51, 51);"></font>

# <font style="color:rgb(51, 51, 51);"> Modification Method </font>
## <font style="color:rgb(51, 51, 51);"> Modify Path </font>
<font style="color:rgb(51, 51, 51);">OK3588_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/rk3588.dtsi</font>

<font style="color:rgb(51, 51, 51);">OK3588_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/rk3588s-pinctrl.dtsi</font>

<font style="color:rgb(51, 51, 51);">OK3588_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi</font>

## <font style="color:rgb(51, 51, 51);"> Revised as follows: </font>
<font style="color:rgb(51, 51, 51);">OK3588_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/rk3588.dtsi</font>

<font style="color:rgb(51, 51, 51);"> Modify the scl and sda required for hdmi1, based on the selection of your own baseboard design. The following uses 3 RK_PC6 and 3 RK_PC5 as examples.</font>

```c
...
    hdmi1: hdmi@fdea0000 {
        compatible = "rockchip,rk3588-dw-hdmi";
        reg = <0x0 0xfdea0000 0x0 0x20000>;
        interrupts = <GIC_SPI 173 IRQ_TYPE_LEVEL_HIGH>,
        <GIC_SPI 174 IRQ_TYPE_LEVEL_HIGH>,
        <GIC_SPI 175 IRQ_TYPE_LEVEL_HIGH>,
        <GIC_SPI 176 IRQ_TYPE_LEVEL_HIGH>,
        <GIC_SPI 361 IRQ_TYPE_LEVEL_HIGH>;
        clocks = <&cru PCLK_HDMITX1>,
        <&cru CLK_HDMIHDP1>,
        <&cru CLK_HDMITX1_EARC>,
        <&cru CLK_HDMITX1_REF>,
        <&cru MCLK_I2S6_8CH_TX>,
        <&cru DCLK_VOP0>,
        <&cru DCLK_VOP1>,
        <&cru DCLK_VOP2>,
        <&cru DCLK_VOP3>,
        <&hclk_vo1>;
        clock-names = "pclk",
        "hpd",
        "earc",
        "hdmitx_ref",
        "aud",
        "dclk_vp0",
        "dclk_vp1",
        "dclk_vp2",
        "dclk_vp3",
        "hclk_vo1";
        resets = <&cru SRST_HDMITX1_REF>, <&cru SRST_HDMIHDP1>;
        reset-names = "ref", "hdp";
        power-domains = <&power RK3588_PD_VO1>;
        pinctrl-names = "default";
pinctrl-0 = <&hdmim2_tx1_cec &hdmim0_tx1_hpd &hdmim1_tx1_scl &hdmim1_tx1_sda>;   // These are the scl and sda for HDMI, and then find hdmim1_tx1_scl and hdmim1_tx1_sda in rk3588s-pinctrl.dtsi
        reg-io-width = <4>;
        rockchip,grf = <&sys_grf>;
        rockchip,vo1_grf = <&vo1_grf>;
        phys = <&hdptxphy_hdmi1>;
        phy-names = "hdmi";
        #sound-dai-cells = <0>;
        status = "disabled";
        ...
```

<font style="color:rgb(51, 51, 51);">OK3588_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/rk3588s-pinctrl.dtsi</font>

```c
              ...
              /omit-if-no-ref/
                hdmim1_tx1_scl: hdmim1-tx1-scl {
                        rockchip,pins =
                                /* hdmim1_tx1_scl */
<3 RK_PC6 5 &pcfg_pull_none>;   // This is the number of the selected pin to be modified. Currently selected: HDMI_TX1_SCL_M1
                };

                /omit-if-no-ref/
                hdmim1_tx1_sda: hdmim1-tx1-sda {
                        rockchip,pins =
                                /* hdmim1_tx1_sda */
<3 RK_PC5 5 &pcfg_pull_none>;     //This is the number of the selected pin to be modified. Currently selected: HDMI_TX1_SDA_M1
                };
              ...
```

![Image](https://typroa-xua.oss-cn-beijing.aliyuncs.com/20240418094101.png)

![Image](https://typroa-xua.oss-cn-beijing.aliyuncs.com/20240418094027.png)

<font style="color:rgb(51, 51, 51);"> After the modification is completed, it is necessary to check whether there is a multiplexing conflict, because HDMI1 was not enabled before, and its pins were multiplexed to other functions, which need to be disabled.</font>

<font style="color:rgb(51, 51, 51);">kernel/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi </font>

```c
....
	gpios = <&gpio3 RK_PB2 GPIO_ACTIVE_HIGH>;
		vin-supply = <&vcc5v0_sys>;
	};
/*	dsi1_en: dsi1-en {
		compatible = "regulator-fixed";
		pinctrl-names = "default";
		pinctrl-0 = <&mipi1_enable_gpio>;
		regulator-name = "dsi1_en";
		regulator-min-microvolt = <1800000>;
		regulator-max-microvolt = <1800000>;
		enable-active-high;
		regulator-boot-on;
		regulator-always-on;
		gpios = <&gpio3 RK_PC6 GPIO_ACTIVE_HIGH>;
		vin-supply = <&vcc5v0_sys>;
	};
*/
	adc_keys: adc-keys {
		compatible = "adc-keys";
		io-channels = <&saradc 1>;
		io-channel-names = "buttons";
		keyup-threshold-microvolt = <1800000>;
		poll-interval = <100>;
....
//		gt911_dsi1_gpio:gt911-dsi0-gpio {
//			rockchip,pins = <3 RK_PB7 RK_FUNC_GPIO &pcfg_pull_none>,
//							<3 RK_PC0 RK_FUNC_GPIO &pcfg_pull_none>;
//		};
.....
        &can2 {
            status = "disabled";
            assigned-clocks = <&cru CLK_CAN2>;
            assigned-clock-rates = <200000000>;
        };
....

	/*gt9xx_dsi0: gt9xx@14 {
        compatible = "goodix,gt911";
        reg = <0x14>;
        pinctrl-names = "gt9xx_default";
        pinctrl-0 = <&gt911_dsi1_gpio>;
        //interrupt-parent = <&gpio3>;
        //interrupts = <RK_PC0 IRQ_TYPE_EDGE_FALLING>;
        irq-gpio = <&gpio3 RK_PC0 GPIO_ACTIVE_HIGH>;
        reset-gpio = <&gpio3 RK_PB7 GPIO_ACTIVE_HIGH>;
        touchscreen-size-x = <1024>;
        touchscreen-size-y = <600>;
		is-mutex;
		filter-reg = <0x38>;
		bus-reg = <0x02>;
        status = "okay";
    };
*/

....
```

# <font style="color:rgb(51, 51, 51);"> Test Method </font>
<font style="color:rgb(51, 51, 51);"> Refer to </font>[<font style="color:rgb(65, 131, 196);">https://forlinx-book.yuque.com/rh74yu/ok3588/2ecd419f06ef9ddb62de63c999bb8edb#jh6BI</font>](https://forlinx-book.yuque.com/rh74yu/ok3588/2ecd419f06ef9ddb62de63c999bb8edb#jh6BI)
