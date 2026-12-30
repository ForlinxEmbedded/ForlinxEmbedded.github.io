# OKA40i-C PWM Application Note (Android)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Android 7.1. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/03/2023 | V1.0 | Initial Version |

## Overview

This document introduces how to use PWM on the OKA40i-C development board; users can refer to it for operation.

## I. Adapting PWM2 and PWM3

1. Updating the Driver

Replace the driver files inside the container.

Replace `lichee/linux-3.10/drivers/pwm` with the provided `pwm` folder.

Replace `lichee/linux-3.10/include/linux/pwm.h` with the provided `pwm.h` file.

2. Modifying the Configuration File

Fex file modification, taking 1024*600 as an example:

lichee/tools/pack/chips/sun8iw11p1/configs/a40-OKA40i_C/sys_config1024x600.fex

Add the PWM2 and PWM3 enables.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-pwm/1719475194415_ec404be5_e0bd_47d4_9dc2_ac5de26c6424.png)

Disable the conflicting pin `uart7`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-pwm/1719475194707_392ac806_7c16_4000_b4bf_036a2ef48035.png)

3. Modifying the Device Tree

linux-3.10/arch/arm/boot/dts/sun8iw11p1.dtsi

Add under `aliases`:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-pwm/1719475194941_e39a5ad6_f275_4e9d_893e_7172dee92933.png)

Find `pwm: pwm@01c23400`, change the PWM count (write however many PWMs there are), and add PWM2 and PWM3.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-pwm/1719475195126_e6e60f97_0044_494d_ad47_19ed68d1c5bd.png)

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

Modify `linux-3.10/arch/arm/boot/dts/sun8iw11p1-pinctrl.dtsi`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-pwm/1719475195354_33c1561c_7972_42dc_9632_0669da2e64f8.png)

After modification, compile the source code, package the image, and flash it according to the manual.

4. Test Method

Run the following commands on the development board, then use an oscilloscope to check whether the output waveform is correct.

pwm2:

```text
echo 2 >/sys/class/pwm/pwmchip0/export
echo 1000000 > /sys/class/pwm/pwmchip0/pwm2/period
echo 500000 > /sys/class/pwm/pwmchip0/pwm2/duty_cycle
echo 1 > /sys/class/pwm/pwmchip0/pwm2/enable
```

pwm3:

```text
echo 3 > /sys/class/pwm/pwmchip0/export
echo 1000000 > /sys/class/pwm/pwmchip0/pwm3/period
echo 500000 > /sys/class/pwm/pwmchip0/pwm3/duty_cycle
echo 1 > /sys/class/pwm/pwmchip0/pwm3/enable
```
