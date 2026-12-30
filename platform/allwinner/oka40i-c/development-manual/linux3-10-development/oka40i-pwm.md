# OKA40i PWM Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/03/2021 | V1.0 | Initial Version |
| 12/12/2023 | V1.1 | 1. Updated the adaptation method; 2. Added other PWM register configurations. |

## Overview

This document introduces how to use PWM on the OKA40i-C development board; users can refer to it for operation.

Date: 12/12/2023

## Adding and Testing PWM

### 1. Adding PWM2 & PWM3

The modifications below are for the v1.2 core board and are based on the source code released on 30/07/2021.

The configuration of PWM2 and PWM3 differs slightly from other PWMs and is described separately. Enter the source path and open the device tree file `arch/arm/boot/dts/sun8iw11p1_pwm1.dtsi`.

Add `pwm2 = &pwm2` and `pwm3 = &pwm3` under `aliases`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-pwm/1719371074336_0591836f_aa46_42b3_9a1a_26ac14ce8509.png)

Find `pwm: pwm@01c23400`, change the PWM count (write however many PWMs there are), and add PWM2 and PWM3.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-pwm/1719371074568_a0b3adb0_0493_4bd5_9965_d8982aaa7ebd.png)

Add `pwm2: pwm2@01c23400` and `pwm3: pwm3@01c23400` after `pwm1: pwm1@01c23400`.

```text
		pwm2: pwm2@01c23400 {
			compatible = "allwinner,sunxi-pwm2";
			pinctrl-names = "active", "sleep";
			pinctrl-0 = <&pwm2_pins_a>;
			pinctrl-1 = <&pwm2_pins_b>;
			reg_base = <0x01c23400>;
			reg_peci_offset = <0x00>;
			reg_peci_shift = <0x02>;
			reg_peci_width = <0x01>;
			reg_pis_offset = <0x04>;
			reg_pis_shift = <0x02>;
			reg_pis_width = <0x01>;
			reg_crie_offset = <0x10>;
			reg_crie_shift = <0x04>;
			reg_crie_width = <0x01>;
			reg_cfie_offset = <0x10>;
			reg_cfie_shift = <0x05>;
			reg_cfie_width = <0x01>;
			reg_cris_offset = <0x14>;
			reg_cris_shift = <0x04>;
			reg_cris_width = <0x01>;
			reg_cfis_offset = <0x14>;
			reg_cfis_shift = <0x05>;
			reg_cfis_width = <0x01>;
			reg_clk_src_offset = <0x24>;
			reg_clk_src_shift = <0x07>;
			reg_clk_src_width = <0x02>;
			reg_bypass_offset = <0x24>;
			reg_bypass_shift = <0x05>;
			reg_bypass_width = <0x01>;
			reg_clk_gating_offset = <0x24>;
			reg_clk_gating_shift = <0x04>;
			reg_clk_gating_width = <0x01>;
			reg_clk_div_m_offset = <0x24>;
			reg_clk_div_m_shift = <0x00>;
			reg_clk_div_m_width = <0x04>;
			reg_pdzintv_offset = <0x34>;
			reg_pdzintv_shift = <0x08>;
			reg_pdzintv_width = <0x08>;
			reg_dz_en_offset = <0x34>;
			reg_dz_en_shift = <0x00>;
			reg_dz_en_width = <0x01>;
			reg_enable_offset = <0x40>;
			reg_enable_shift = <0x02>;
			reg_enable_width = <0x01>;
			reg_cap_en_offset = <0x44>;
			reg_cap_en_shift = <0x02>;
			reg_cap_en_width = <0x01>;
			reg_period_rdy_offset = <0xa0>;
			reg_period_rdy_shift = <0x0b>;
			reg_period_rdy_width = <0x01>;
			reg_pul_start_offset = <0xa0>;
			reg_pul_start_shift = <0x0a>;
			reg_pul_start_width = <0x01>;
			reg_mode_offset = <0xa0>;
			reg_mode_shift = <0x09>;
			reg_mode_width = <0x01>;
			reg_act_sta_offset = <0xa0>;
			reg_act_sta_shift = <0x08>;
			reg_act_sta_width = <0x01>;
			reg_prescal_offset = <0xa0>;
			reg_prescal_shift = <0x00>;
			reg_prescal_width = <0x08>;
			reg_entire_offset = <0xa4>;
			reg_entire_shift = <0x10>;
			reg_entire_width = <0x10>;
			reg_active_offset = <0xa4>;
			reg_active_shift = <0x00>;
			reg_active_width = <0x10>;
		};
		pwm3: pwm3@01c23400 {
			compatible = "allwinner,sunxi-pwm3";
			pinctrl-names = "active", "sleep";
			pinctrl-0 = <&pwm3_pins_a>;
			pinctrl-1 = <&pwm3_pins_b>;
			reg_base = <0x01c23400>;
			reg_peci_offset = <0x00>;
			reg_peci_shift = <0x03>;
			reg_peci_width = <0x01>;
			reg_pis_offset = <0x04>;
			reg_pis_shift = <0x03>;
			reg_pis_width = <0x01>;
			reg_crie_offset = <0x10>;
			reg_crie_shift = <0x06>;
			reg_crie_width = <0x01>;
			reg_cfie_offset = <0x10>;
			reg_cfie_shift = <0x07>;
			reg_cfie_width = <0x01>;
			reg_cris_offset = <0x14>;
			reg_cris_shift = <0x06>;
			reg_cris_width = <0x01>;
			reg_cfis_offset = <0x14>;
			reg_cfis_shift = <0x07>;
			reg_cfis_width = <0x01>;
			reg_clk_src_offset = <0x24>;
			reg_clk_src_shift = <0x07>;
			reg_clk_src_width = <0x02>;
			reg_bypass_offset = <0x24>;
			reg_bypass_shift = <0x06>;
			reg_bypass_width = <0x01>;
			reg_clk_gating_offset = <0x24>;
			reg_clk_gating_shift = <0x04>;
			reg_clk_gating_width = <0x01>;
			reg_clk_div_m_offset = <0x24>;
			reg_clk_div_m_shift = <0x00>;
			reg_clk_div_m_width = <0x04>;
			reg_pdzintv_offset = <0x34>;
			reg_pdzintv_shift = <0x08>;
			reg_pdzintv_width = <0x08>;
			reg_dz_en_offset = <0x34>;
			reg_dz_en_shift = <0x00>;
			reg_dz_en_width = <0x01>;
			reg_enable_offset = <0x40>;
			reg_enable_shift = <0x03>;
			reg_enable_width = <0x01>;
			reg_cap_en_offset = <0x44>;
			reg_cap_en_shift = <0x03>;
			reg_cap_en_width = <0x01>;
			reg_period_rdy_offset = <0xc0>;
			reg_period_rdy_shift = <0x0b>;
			reg_period_rdy_width = <0x01>;
			reg_pul_start_offset = <0xc0>;
			reg_pul_start_shift = <0x0a>;
			reg_pul_start_width = <0x01>;
			reg_mode_offset = <0xc0>;
			reg_mode_shift = <0x09>;
			reg_mode_width = <0x01>;
			reg_act_sta_offset = <0xc0>;
			reg_act_sta_shift = <0x08>;
			reg_act_sta_width = <0x01>;
			reg_prescal_offset = <0xc0>;
			reg_prescal_shift = <0x00>;
			reg_prescal_width = <0x08>;
			reg_entire_offset = <0xc4>;
			reg_entire_shift = <0x10>;
			reg_entire_width = <0x10>;

reg_active_offset = <0xc4>;
reg_active_shift = <0x00>;
reg_active_width = <0x10>;
};
```

Open `arch/arm/boot/dts/sun8iw11p1_pinctrl.dtsi` and add the following content.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-pwm/1719371074837_b6e5fc74_ca17_4316_9494_593a12155eae.png)

Fex file modification: taking `sys_config1024x600.fex` as an example, make the following changes.

Add the PWM2 and PWM3 enables.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-pwm/1719371075098_b604c13f_1d97_4e2c_8465_b9f7d7d6e9ca.png)

Disable the conflicting pin `uart7`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-pwm/1719371075288_6891196e_e513_46e0_a029_a1be30ffe4b5.png)

### 2. Adding Other PWMs

Adding one PWM channel is illustrated using PWM4 as an example; other channels are similar and this is for reference only.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-pwm/1719371075502_74543af1_df67_497d_8833_3dea39e37626.png)

Enter the source path and open `arch/arm/boot/dts/sun8iw11p1_pwm1.dtsi`.

Add `pwm4 = &pwm4;` under `aliases`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-pwm/1719371075758_9421ec81_803c_4a8c_99c1_d0b3d413b5dd.png)

Find `pwm: pwm@01c23400`, change the PWM count, and add PWM4 as shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-pwm/1719371075980_d7c8d2e7_0f27_46bb_a5f3_c1dde82d10d4.png)

Add `pwm4: pwm4@01c23400` after `pwm1: pwm1@01c23400`; it is present by default, as shown below. Follow the same pattern when adding other PWMs:

```text
		pwm4: pwm4@01c23400 {
			compatible = "allwinner,sunxi-pwm4";
			pinctrl-names = "active", "sleep";
			reg_base = <0x01c23400>;
			reg_peci_offset = <0x00>;
			reg_peci_shift = <0x04>;
			reg_peci_width = <0x01>;
			reg_pis_offset = <0x04>;
			reg_pis_shift = <0x04>;
			reg_pis_width = <0x01>;
			reg_crie_offset = <0x10>;
			reg_crie_shift = <0x08>;
			reg_crie_width = <0x01>;
			reg_cfie_offset = <0x10>;
			reg_cfie_shift = <0x09>;
			reg_cfie_width = <0x01>;
			reg_cris_offset = <0x14>;
			reg_cris_shift = <0x08>;
			reg_cris_width = <0x01>;
			reg_cfis_offset = <0x14>;
			reg_cfis_shift = <0x09>;
			reg_cfis_width = <0x01>;
			reg_clk_src_offset = <0x28>;
			reg_clk_src_shift = <0x07>;
			reg_clk_src_width = <0x02>;
			reg_bypass_offset = <0x28>;
			reg_bypass_shift = <0x05>;
			reg_bypass_width = <0x01>;
			reg_clk_gating_offset = <0x28>;
			reg_clk_gating_shift = <0x04>;
			reg_clk_gating_width = <0x01>;
			reg_clk_div_m_offset = <0x28>;
			reg_clk_div_m_shift = <0x00>;
			reg_clk_div_m_width = <0x04>;
			reg_pdzintv_offset = <0x38>;
			reg_pdzintv_shift = <0x08>;
			reg_pdzintv_width = <0x08>;
			reg_dz_en_offset = <0x38>;
			reg_dz_en_shift = <0x00>;
			reg_dz_en_width = <0x01>;
			reg_enable_offset = <0x40>;
			reg_enable_shift = <0x04>;
			reg_enable_width = <0x01>;
			reg_cap_en_offset = <0x44>;
			reg_cap_en_shift = <0x04>;
			reg_cap_en_width = <0x01>;
			reg_period_rdy_offset = <0xe0>;
			reg_period_rdy_shift = <0x0b>;
			reg_period_rdy_width = <0x01>;
			reg_pul_start_offset = <0xe0>;
			reg_pul_start_shift = <0x0a>;
			reg_pul_start_width = <0x01>;
			reg_mode_offset = <0xe0>;
			reg_mode_shift = <0x09>;
			reg_mode_width = <0x01>;
			reg_act_sta_offset = <0xe0>;
			reg_act_sta_shift = <0x08>;
			reg_act_sta_width = <0x01>;
			reg_prescal_offset = <0xe0>;
			reg_prescal_shift = <0x00>;
			reg_prescal_width = <0x08>;
			reg_entire_offset = <0xe4>;
			reg_entire_shift = <0x10>;
			reg_entire_width = <0x10>;
			reg_active_offset = <0xe4>;
			reg_active_shift = <0x00>;
			reg_active_width = <0x10>;
		};
```

Modify the corresponding registers according to the PWM section of the manual.

Open the configuration file to modify pin configuration, e.g. `sys_config1024x600.fex`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-pwm/1719371076182_218928ff_a302_4bc6_8ac6_99e61a033b4a.png)

We select the I2C2 pins for PWM4: disable `twi2` and add the PWM4 pin.

Set `twi2_used=0` in `sys_config*.fex` to disable `twi2`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-pwm/1719371076440_1486b193_3b43_4617_aa64_37a4f72e7f7f.png)

And add PWM4:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-pwm/1719371076640_66fa62e0_2d0c_4427_a9b4_df8037d934b7.png)

After modification, compile the image and flash it.

### 3. Other PWM Register Configurations

Some PWM registers are already configured in the device tree.

```text
		pwm1: pwm1@01c23400 {
			compatible = "allwinner,sunxi-pwm1";
			pinctrl-names = "active", "sleep";
			reg_base = <0x01c23400>;
			reg_peci_offset = <0x00>;
			reg_peci_shift = <0x01>;
			reg_peci_width = <0x01>;
			reg_pis_offset = <0x04>;
			reg_pis_shift = <0x01>;
			reg_pis_width = <0x01>;
			reg_crie_offset = <0x10>;
			reg_crie_shift = <0x00>;
			reg_crie_width = <0x01>;
			reg_cfie_offset = <0x10>;
			reg_cfie_shift = <0x01>;
			reg_cfie_width = <0x01>;
			reg_cris_offset = <0x14>;
			reg_cris_shift = <0x01>;
			reg_cris_width = <0x01>;
			reg_cfis_offset = <0x14>;
			reg_cfis_shift = <0x01>;
			reg_cfis_width = <0x01>;
			reg_clk_src_offset = <0x20>;
			reg_clk_src_shift = <0x07>;
			reg_clk_src_width = <0x02>;
			reg_bypass_offset = <0x20>;
			reg_bypass_shift = <0x06>;
			reg_bypass_width = <0x01>;
			reg_clk_gating_offset = <0x20>;
			reg_clk_gating_shift = <0x04>;
			reg_clk_gating_width = <0x01>;
			reg_clk_div_m_offset = <0x20>;
			reg_clk_div_m_shift = <0x00>;
			reg_clk_div_m_width = <0x04>;
			reg_pdzintv_offset = <0x30>;
			reg_pdzintv_shift = <0x08>;
			reg_pdzintv_width = <0x08>;
			reg_dz_en_offset = <0x30>;
			reg_dz_en_shift = <0x00>;
			reg_dz_en_width = <0x01>;
			reg_enable_offset = <0x40>;
			reg_enable_shift = <0x01>;
			reg_enable_width = <0x01>;
			reg_cap_en_offset = <0x44>;
			reg_cap_en_shift = <0x01>;
			reg_cap_en_width = <0x01>;
			reg_period_rdy_offset = <0x80>;
			reg_period_rdy_shift = <0x0b>;
			reg_period_rdy_width = <0x01>;
			reg_pul_start_offset = <0x80>;
			reg_pul_start_shift = <0x0a>;
			reg_pul_start_width = <0x01>;
			reg_mode_offset = <0x80>;
			reg_mode_shift = <0x09>;
			reg_mode_width = <0x01>;
			reg_act_sta_offset = <0x80>;
			reg_act_sta_shift = <0x08>;
			reg_act_sta_width = <0x01>;
			reg_prescal_offset = <0x80>;
			reg_prescal_shift = <0x00>;
			reg_prescal_width = <0x08>;
			reg_entire_offset = <0x84>;
			reg_entire_shift = <0x10>;
			reg_entire_width = <0x10>;
			reg_active_offset = <0x84>;
			reg_active_shift = <0x00>;
			reg_active_width = <0x10>;
		};
		pwm5: pwm5@01c23400 {
			compatible = "allwinner,sunxi-pwm5";
			pinctrl-names = "active", "sleep";
			reg_base = <0x01c23400>;
			reg_peci_offset = <0x00>;
			reg_peci_shift = <0x05>;
			reg_peci_width = <0x01>;
			reg_pis_offset = <0x04>;
			reg_pis_shift = <0x05>;
			reg_pis_width = <0x01>;
			reg_crie_offset = <0x10>;
			reg_crie_shift = <0x0a>;
			reg_crie_width = <0x01>;
			reg_cfie_offset = <0x10>;
			reg_cfie_shift = <0x0b>;
			reg_cfie_width = <0x01>;
			reg_cris_offset = <0x14>;
			reg_cris_shift = <0x0a>;
			reg_cris_width = <0x01>;
			reg_cfis_offset = <0x14>;
			reg_cfis_shift = <0x0b>;
			reg_cfis_width = <0x01>;
			reg_clk_src_offset = <0x28>;
			reg_clk_src_shift = <0x07>;
			reg_clk_src_width = <0x02>;
			reg_bypass_offset = <0x28>;
			reg_bypass_shift = <0x06>;
			reg_bypass_width = <0x01>;
			reg_clk_gating_offset = <0x28>;
			reg_clk_gating_shift = <0x04>;
			reg_clk_gating_width = <0x01>;
			reg_clk_div_m_offset = <0x28>;
			reg_clk_div_m_shift = <0x00>;
			reg_clk_div_m_width = <0x04>;
			reg_pdzintv_offset = <0x38>;
			reg_pdzintv_shift = <0x08>;
			reg_pdzintv_width = <0x08>;
			reg_dz_en_offset = <0x38>;
			reg_dz_en_shift = <0x00>;
			reg_dz_en_width = <0x01>;
			reg_enable_offset = <0x40>;
			reg_enable_shift = <0x05>;
			reg_enable_width = <0x01>;
			reg_cap_en_offset = <0x44>;
			reg_cap_en_shift = <0x05>;
			reg_cap_en_width = <0x01>;
			reg_period_rdy_offset = <0x100>;
			reg_period_rdy_shift = <0x0b>;
			reg_period_rdy_width = <0x01>;
			reg_pul_start_offset = <0x100>;
			reg_pul_start_shift = <0x0a>;
			reg_pul_start_width = <0x01>;
			reg_mode_offset = <0x100>;
			reg_mode_shift = <0x09>;
			reg_mode_width = <0x01>;
			reg_act_sta_offset = <0x100>;
			reg_act_sta_shift = <0x08>;
			reg_act_sta_width = <0x01>;
			reg_prescal_offset = <0x100>;
			reg_prescal_shift = <0x00>;
			reg_prescal_width = <0x08>;
			reg_entire_offset = <0x104>;
			reg_entire_shift = <0x10>;
			reg_entire_width = <0x10>;
			reg_active_offset = <0x104>;
			reg_active_shift = <0x00>;
			reg_active_width = <0x10>;
		}; 
		pwm6: pwm6@01c23400 {
			compatible = "allwinner,sunxi-pwm6";
			pinctrl-names = "active", "sleep";
			reg_base = <0x01c23400>;
			reg_peci_offset = <0x00>;
			reg_peci_shift = <0x06>;
			reg_peci_width = <0x01>;
			reg_pis_offset = <0x04>;
			reg_pis_shift = <0x06>;
			reg_pis_width = <0x01>;
			reg_crie_offset = <0x10>;
			reg_crie_shift = <0xc>;
			reg_crie_width = <0x01>;
			reg_cfie_offset = <0x10>;
			reg_cfie_shift = <0xd>;
			reg_cfie_width = <0x01>;
			reg_cris_offset = <0x14>;
			reg_cris_shift = <0x0c>;
			reg_cris_width = <0x01>;
			reg_cfis_offset = <0x14>;
			reg_cfis_shift = <0x0d>;
			reg_cfis_width = <0x01>;
			reg_clk_src_offset = <0x2c>;
			reg_clk_src_shift = <0x07>;
			reg_clk_src_width = <0x02>;
			reg_bypass_offset = <0x2c>;
			reg_bypass_shift = <0x05>;
			reg_bypass_width = <0x01>;
			reg_clk_gating_offset = <0x2c>;
			reg_clk_gating_shift = <0x04>;
			reg_clk_gating_width = <0x01>;
			reg_clk_div_m_offset = <0x2c>;
			reg_clk_div_m_shift = <0x00>;
			reg_clk_div_m_width = <0x04>;
			reg_pdzintv_offset = <0x3c>;
			reg_pdzintv_shift = <0x08>;
			reg_pdzintv_width = <0x08>;
			reg_dz_en_offset = <0x3c>;
			reg_dz_en_shift = <0x00>;
			reg_dz_en_width = <0x01>;
			reg_enable_offset = <0x40>;
			reg_enable_shift = <0x06>;
			reg_enable_width = <0x01>;
			reg_cap_en_offset = <0x44>;
			reg_cap_en_shift = <0x06>;
			reg_cap_en_width = <0x01>;
			reg_period_rdy_offset = <0x120>;
			reg_period_rdy_shift = <0x0b>;
			reg_period_rdy_width = <0x01>;
			reg_pul_start_offset = <0x120>;
			reg_pul_start_shift = <0x0a>;
			reg_pul_start_width = <0x01>;
			reg_mode_offset = <0x120>;
			reg_mode_shift = <0x09>;
			reg_mode_width = <0x01>;
			reg_act_sta_offset = <0x120>;
			reg_act_sta_shift = <0x08>;
			reg_act_sta_width = <0x01>;
			reg_prescal_offset = <0x120>;
			reg_prescal_shift = <0x00>;
			reg_prescal_width = <0x08>;
			reg_entire_offset = <0x124>;
			reg_entire_shift = <0x10>;
			reg_entire_width = <0x10>;
			reg_active_offset = <0x124>;
			reg_active_shift = <0x00>;
			reg_active_width = <0x10>;
		};
		pwm7: pwm7@01c23400 {
			compatible = "allwinner,sunxi-pwm7";
			pinctrl-names = "active", "sleep";
			reg_base = <0x01c23400>;
			reg_peci_offset = <0x00>;
			reg_peci_shift = <0x07>;
			reg_peci_width = <0x01>;
			reg_pis_offset = <0x04>;
			reg_pis_shift = <0x07>;
			reg_pis_width = <0x01>;
			reg_crie_offset = <0x10>;
			reg_crie_shift = <0xe>;
			reg_crie_width = <0x01>;
			reg_cfie_offset = <0x10>;
			reg_cfie_shift = <0xf>;
			reg_cfie_width = <0x01>;
			reg_cris_offset = <0x14>;
			reg_cris_shift = <0xe>;
			reg_cris_width = <0x01>;
			reg_cfis_offset = <0x14>;
			reg_cfis_shift = <0xf>;
			reg_cfis_width = <0x01>;
			reg_clk_src_offset = <0x2c>;
			reg_clk_src_shift = <0x07>;
			reg_clk_src_width = <0x02>;
			reg_bypass_offset = <0x2c>;
			reg_bypass_shift = <0x05>;
			reg_bypass_width = <0x01>;
			reg_clk_gating_offset = <0x2c>;
			reg_clk_gating_shift = <0x04>;
			reg_clk_gating_width = <0x01>;
			reg_clk_div_m_offset = <0x2c>;
			reg_clk_div_m_shift = <0x00>;
			reg_clk_div_m_width = <0x04>;
			reg_pdzintv_offset = <0x3c>;
			reg_pdzintv_shift = <0x08>;
			reg_pdzintv_width = <0x08>;
			reg_dz_en_offset = <0x3c>;
			reg_dz_en_shift = <0x00>;
			reg_dz_en_width = <0x01>;
			reg_enable_offset = <0x40>;
			reg_enable_shift = <0x07>;
			reg_enable_width = <0x01>;
			reg_cap_en_offset = <0x44>;
			reg_cap_en_shift = <0x07>;
			reg_cap_en_width = <0x01>;
			reg_period_rdy_offset = <0x140>;
			reg_period_rdy_shift = <0x0b>;
			reg_period_rdy_width = <0x01>;
			reg_pul_start_offset = <0x140>;
			reg_pul_start_shift = <0x0a>;
			reg_pul_start_width = <0x01>;
			reg_mode_offset = <0x140>;
			reg_mode_shift = <0x09>;
			reg_mode_width = <0x01>;
			reg_act_sta_offset = <0x140>;
			reg_act_sta_shift = <0x08>;
			reg_act_sta_width = <0x01>;
			reg_prescal_offset = <0x140>;
			reg_prescal_shift = <0x00>;
			reg_prescal_width = <0x08>;
			reg_entire_offset = <0x144>;
			reg_entire_shift = <0x10>;
			reg_entire_width = <0x10>;

reg_active_offset = <0x144>;
reg_active_shift = <0x00>;
reg_active_width = <0x10>;
};
```

### 4. PWM Test

Taking the added PWM4 as an example, export the PWM node in `/sys/class/pwm/pwmchip0`. PWM device numbers are automatically filled in sequence: by default `pwm0` and `pwm1` are registered, so the newly added device is `pwm2` and you export `pwm2`.

```text
echo 2 >/sys/class/pwm/pwmchip0/export 
echo 1000000 > /sys/class/pwm/pwmchip0/pwm2/period
echo 500000 > /sys/class/pwm/pwmchip0/pwm2/duty_cycle
echo 1 > /sys/class/pwm/pwmchip0/pwm2/enable
```

A 1 kHz square wave is measured.
