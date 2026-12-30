# OK536x-C GPADC Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Linux 5.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This document describes using the T536 Linux 5.10 Touch Screen pins as a general-purpose GPADC; users can refer to it for operation.

## **Symptom:**

Measuring a 0.98 V DC voltage on core-board pin 63 (`TP-X2`, configured in software as `GPADC1-1`) returns 0 V.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-gpadc/1789022700853_aaffad7a_1d3d_43bb_8fc2_bc0202b9c0ac.png)

## **Cause:**

By analyzing `bsp/drivers/rtp/sunxi-rtp.c`, Allwinner controls the low-level hardware operating mode through a core macro definition:

`CONFIG_RTP_USED_AS_NORMAL_ADC`: the key macro that switches the driver between touch-screen mode and general-purpose ADC mode.

When this macro is not enabled in the kernel:

During `sunxi_rtp_hw_init`, the driver takes the default `sunxi_rtp_reg_setup(chip)` branch.

In this branch, the driver reads `allwinner,tp-sensitive-adjust` from the device tree and writes `BIT(chip->hwdata->tp_mode_en_bitofs)` to the `RTP_CTRL1` register to forcibly enable the hardware TP (touch panel) state machine.

Cause of the hang: once the TP state machine is enabled, the underlying hardware hangs waiting for a physical "Pen Down" interrupt to trigger sample conversion. Because the board pin is left floating, that interrupt never arrives and the ADC core never starts a conversion.

Meanwhile, the IIO read function `sunxi_rtp_read_raw` triggered via sysfs directly executes `readl(chip->base + RTP_DATA) & 0xfff`. Because it does not check the conversion-complete flag, it reads the residual random power-on value in the data register (1539).

If this macro is enabled:

the driver takes the `sunxi_rtp_normal_mode_reg_setup(chip)` branch.

Here the driver explicitly writes `ADC_CH0_SELECT | ADC_CH1_SELECT | ADC_CH2_SELECT | ADC_CH3_SELECT` to `RTP_CTRL1`, enabling normal ADC conversion on channels 0–3.

## **Solution**

### Option 1

okt536-linux-sdk$ ./build.sh menuconfig

Then select the `RTP_USED_AS_NORMAL_ADC` driver option.

Build.

### Option 2

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-gpadc/1789022725795_c0a045f7_283e_4faa_b6c0_4bdabffe31fe.png)

## **Test Result**

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-gpadc/1789022715824_d6505616_88b7_465a_a100_731f9fa0118d.png)
