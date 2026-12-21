# OK3588 5.10.209 Buildroot Modifying the I2C Rate of HDMI DDC

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/07/2025 | V1.0 | Initial release |

## Overview

This manual applies to the Buildroot and Ubuntu 22.04 systems of Linux 5.10.209. It describes how to modify the DDC I2C rate for the 5.10.209 kernel.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/07/2025 | V1.0 | Initial release |

## 1. Configuring the I2C Rate of DDC

Modify as follows according to the method provided in the manual from Rockchip.

The I2C rate is currently adjusted through the high and low levels of the clock. The following is the configuration when the measured I2C rate is 50 kHz.

```text
&hdmi {
        ddc-i2c-scl-high-time-ns = <9625>;
        ddc-i2c-scl-low-time-ns = <10000>;
}
```

To adjust the I2C rate, modify these two values in the corresponding proportion. For example, to set the rate to 100 kHz:

```text
&hdmi {
        ddc-i2c-scl-high-time-ns = <4812>;
        ddc-i2c-scl-low-time-ns = <5000>;
}
```

The calculation method is:

```text
T_SCL = T_high + T_low = scl_high_time + scl_low_time
f_SCL = 1 / T_SCL
```

## 2. The Above Method Does Not Take Effect on the 5.10.209 Kernel

In version 5.10.209, `dw-hdmi-qp.c` reads `ddc-i2c-scl-low-time-ns` and `ddc-i2c-scl-high-time-ns`, but no function writes these values to the corresponding registers.

Therefore, this part must be added. The patch is as follows.

```text
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
index ca57b7d2d..432d20392 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -976,6 +976,8 @@ &pwm6 {//dsi1

 &hdmi0 {
        enable-gpios = <&gpio4 RK_PB1 GPIO_ACTIVE_HIGH>;
+       ddc-i2c-scl-high-time-ns = <9625>;
+       ddc-i2c-scl-low-time-ns = <10000>;            // 50 kHz as an example
        status = "disabled";
 };

diff --git a/drivers/gpu/drm/bridge/synopsys/dw-hdmi-qp.c b/drivers/gpu/drm/bridge/synopsys/dw-hdmi-qp.c
index ff53a9dbf..0a72d2854 100644
--- a/drivers/gpu/drm/bridge/synopsys/dw-hdmi-qp.c
+++ b/drivers/gpu/drm/bridge/synopsys/dw-hdmi-qp.c
@@ -998,9 +998,22 @@ static const struct hdmi_quirk *get_hdmi_quirk(u8 *vendor_id)

 static void dw_hdmi_i2c_init(struct dw_hdmi_qp *hdmi)
 {
+       u64 scl_high_cnt, scl_low_cnt, val;
+
+       scl_high_cnt = hdmi->i2c->scl_high_ns;
+       scl_low_cnt = hdmi->i2c->scl_low_ns;
+
+       scl_high_cnt = scl_high_cnt * hdmi->refclk_rate;
+       scl_high_cnt = DIV_ROUND_CLOSEST_ULL(scl_high_cnt, 1000000000);
+
+       scl_low_cnt = scl_low_cnt * hdmi->refclk_rate;
+       scl_low_cnt = DIV_ROUND_CLOSEST_ULL(scl_low_cnt, 1000000000);
+
+       val = (scl_high_cnt & 0xffff) << 16 | (scl_low_cnt & 0xffff);
+
        /* Software reset */
        hdmi_writel(hdmi, 0x01, I2CM_CONTROL0);
+
+       hdmi_writel(hdmi, val, I2CM_SM_SCL_CONFIG0);
        hdmi_modb(hdmi, 0, I2CM_FM_EN, I2CM_INTERFACE_CONTROL0);

        /* Clear DONE and ERROR interrupts */
```

![DDC I2C waveform](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-hdmi-ddc-i2c-rate-modification-en/1753865858570_4d045dae_72cf_4240_a200_70cf0370c93d.jpeg)

## 3. Test

You can use the following commands to turn off and then on the output and check the DDC I2C waveform.

```text
echo off >  /sys/class/drm/card0-HDMI-1/status   
echo on >  /sys/class/drm/card0-HDMI-1/status
```

![DDC I2C waveform comparison](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-hdmi-ddc-i2c-rate-modification-en/1753865858570_4d045dae_72cf_4240_a200_70cf0370c93d.jpeg)
