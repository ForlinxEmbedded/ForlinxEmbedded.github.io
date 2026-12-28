# OKMX8MP Linux 5.4.70 Converting Type-C to Standard USB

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

This document describes how to convert the Type-C interface on the OKMX8MP Linux 5.4.70 development board into a standard USB interface by removing the Type-C controller chip FUSB302.

## 1.1 Hardware Modification

### 1.1.1 Removing the Type-C Chip

1. By default, the carrier board uses I2C to implement device role (host/device) switching:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-type-c-as-standard-usb/1719450933894_7830da1d_5702_431f_9b4c_719d5ccfa03c.png)

2. After removing the Type-C chip, the USB data lines connect directly to the system-on-module, and role switching is controlled by GPIO, as shown by `USB_ID` and `USB_VBUS_3V3` below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-type-c-as-standard-usb/1719450934194_172baaef_8ae6_4339_8711_99add4540d01.png)

## 1.2 Source Code Modification

### 1.2.1 Device Tree

Modify the device tree in the development environment:

```plain
forlinx@ubuntu:/$ vim OK8MP-linux-sdk/OK8MP-linux-kernel/arch/arm64/boot/dts/freescale/OK8MP-C.dts
```

1. Comment out the Type-C device node.

The modified file content is as follows:

```plain
/*	fusb302: typec-portc@22 {
        compatible = "fcs,fusb302";
        reg = <0x22>;
        pinctrl-names = "default";
        pinctrl-0 = <&pinctrl_typec>;
        vbus-supply = <&reg_usb1_host_vbus>;
        interrupt-parent = <&gpio4>;
        interrupts = <19 IRQ_TYPE_LEVEL_LOW>;
        status = "okay";
……
                    typec_con_ss: endpoint {
                        remote-endpoint = <&usb3_data_ss>;
                    };
                };
            };
        };
    };
    codec: wm8960@1a {
        compatible = "wlf,wm8960";
        reg = <0x1a>;
```

2. Modify the `usb_dwc3_0` node.

The modified file content is as follows:

```plain
&usb3_phy0 {
//	vbus-power-supply = <&fusb302>;
    vbus-supply = <&reg_usb1_host_vbus>;
    fsl,phy-tx-vref-tune = <6>;
    fsl,phy-tx-rise-tune = <0>;
    fsl,phy-tx-preemp-amp-tune = <3>;
    fsl,phy-comp-dis-tune = <7>;
    fsl,pcs-tx-deemph-3p5db = <0x21>;
    fsl,phy-pcs-tx-swing-full = <0x7f>;
    status = "okay";
};

&usb3_0 {
    status = "okay";
};

&usb_dwc3_0 {
    dr_mode = "otg";
    hnp-disable;
    srp-disable;
    adp-disable;
//	usb-role-switch;
    extcon = <&usb1_id>;
    maximum-speed = "high-speed";
    status = "okay";

/*	port {
        usb3_drd_sw: endpoint {
            remote-endpoint = <&typec_dr_sw>;
        };
    };
*/
};

&usb3_phy1 {
```

3. Add the `usb1_id` node under the root node:

```plain
forlinx_control{
        status = "disabled";
        video-mipi = "off";
        video-lvds = "on";
        video-hdmi = "on";
    };
    usb1_id: usb1-id {
               compatible = "linux,extcon-usb-gpio";
               id-gpio = <&gpio4 24 GPIO_ACTIVE_HIGH>;
        };
};

&aud2htx {
    status = "okay";
};
```

4. Comment out the GPIO that conflicts with the USB ID:

```plain
    keys {
        compatible = "gpio-keys";
        pinctrl-names = "default";
        pinctrl-0 = <&pinctrl_gpio_key>;

/*	up {
            label = "GPIO Key UP";
            linux,code = <103>;
            debounce-interval = <20>;
            gpios = <&gpio4 24 GPIO_ACTIVE_LOW>;
        };
*/

        down {
            label = "GPIO Key DOWN";
……
        gpio = <&gpio4 29 GPIO_ACTIVE_HIGH>;
        enable-active-high;
        regulator-always-on;
    };
/*	cbtl04gp {
        compatible = "nxp,cbtl04gp";
        pinctrl-names = "default";
        pinctrl-0 = <&pinctrl_typec_mux>;
        switch-gpios = <&gpio4 20 GPIO_ACTIVE_LOW>;
        orientation-switch;

        port {
            usb3_data_ss: endpoint {
                remote-endpoint = <&typec_con_ss>;
            };
        };
    };
*/
    bt_sco_codec: bt_sco_codec {
        #sound-dai-cells = <1>;
        compatible = "linux,bt-sco";

```

### 1.2.2 Kernel Source Code

1. Comment out the VBUS return value in the `imx8mq_phy_power_on` function:

```plain
forlinx@ubuntu:/$ vim OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/phy/freescale/phy-fsl-imx8mq-usb.c
```

Change it to:

```plain
static int imx8mq_phy_power_on(struct phy *phy)
{
    struct imx8mq_usb_phy *imx_phy = phy_get_drvdata(phy);
    u32 value;
    int ret;
/*
    ret = regulator_enable(imx_phy->vbus);
    if (ret)
        return ret;
*/
    ret = clk_prepare_enable(imx_phy->clk);
    if (ret)
        return ret;
.…..
……
    writel(value, imx_phy->base + PHY_CTRL6);

    clk_disable_unprepare(imx_phy->clk);
//	regulator_disable(imx_phy->vbus);

    return 0;
}
```

2. Add host/device role switching logic:

```plain
static int imx8mq_phy_set_mode(struct phy *phy, enum phy_mode mode,
                   int submode)
{
    struct imx8mq_usb_phy *imx_phy = phy_get_drvdata(phy);

/*	if (mode == PHY_MODE_USB_DEVICE)
        return imx8mq_phy_charger_detect(imx_phy);
*/
    if (mode == PHY_MODE_USB_HOST)
        regulator_enable(imx_phy->vbus);
    if (mode == PHY_MODE_USB_DEVICE) {
        regulator_disable(imx_phy->vbus);
         return imx8mq_phy_charger_detect(imx_phy);
    }
    return 0;
```
