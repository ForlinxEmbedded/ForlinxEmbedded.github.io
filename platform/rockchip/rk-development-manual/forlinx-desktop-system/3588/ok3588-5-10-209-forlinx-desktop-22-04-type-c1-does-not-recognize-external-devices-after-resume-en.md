# OK3588 5.10.209 Forlinx Desktop 22.04 Type-C1 Does Not Recognize External Devices After Resume

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/06/2025 | V1.0 | Initial release |


## Overview

Solution for Type-C1 not recognizing external devices after suspend/resume on OK3588 with 5.10.66/5.10.209 and other kernel versions.

## 1. Issue

On systems with the 5.10.66/5.10.209 kernel, when a USB device is connected to the Type-C1 controller, the device is not re-recognized after system suspend and resume. Type-C0 can be re-recognized normally.

**Before suspend/resume:**

![Before suspend/resume](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-forlinx-desktop-22-04-type-c1-does-not-recognize-external-devices-after-resume-en/1751269316353_4d085671_e0a9_4b30_829c_ad1ed9b9b080.png)

**After suspend/resume:**

![After suspend/resume](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-forlinx-desktop-22-04-type-c1-does-not-recognize-external-devices-after-resume-en/1751269331197_ec1bdb57_9aaf_4b7b_b5d9_0815a77edef0.png)

**Error messages after resume:**

![Error messages after resume](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-forlinx-desktop-22-04-type-c1-does-not-recognize-external-devices-after-resume-en/1751269335770_adbfdd47_f11c_4f8e_9ca9_3ffcb510d594.png)

## 2. Modification

Edit the device tree `kernel/arch/arm64/boot/dts/rockchip/rk3588.dtsi`:

```text
        usbdrd_dwc3_1: usb@fc400000 {
            compatible = "snps,dwc3";
            reg = <0x0 0xfc400000 0x0 0x400000>;
            interrupts = <GIC_SPI 221 IRQ_TYPE_LEVEL_HIGH>;
            power-domains = <&power RK3588_PD_USB>;
            resets = <&cru SRST_A_USB3OTG1>;
            reset-names = "usb3-otg";
            dr_mode = "host";
            phys = <&u2phy1_otg>, <&usbdp_phy1_u3>;
            phy-names = "usb2-phy", "usb3-phy";
            phy_type = "utmi_wide";
            snps,dis_enblslpm_quirk;
            snps,dis-u2-freeclk-exists-quirk;
            snps,dis-del-phy-power-chg-quirk;
            snps,dis-tx-ipgap-linecheck-quirk;
            quirk-skip-phy-init;                    /// Add this property
            status = "disabled";
        };
    };
```text
## 3. Verification

Type-C1 after suspend/resume with the fix applied:

![Type-C1 recognized after resume](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-forlinx-desktop-22-04-type-c1-does-not-recognize-external-devices-after-resume-en/1751269347347_d765d476_d646_4ecc_899b_31ed7b887a6c.png)
