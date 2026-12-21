# OK3568 4.19.206 Buildroot Changing the Boot Image

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Overview
The boot logo on the OK3568 platform has two stages: the U-Boot stage logo and the kernel stage logo. If both stages use the same image, the transition is seamless.

To replace the boot logo, overwrite `kernel/logo.bmp` and `kernel/logo_kernel.bmp`. The logo display mode can also be changed in the device tree: centered or full screen. In centered mode, the logo is not scaled; if the image is smaller than the screen, the remaining area is filled with black. In full-screen mode, an image smaller than the screen is scaled up. To avoid distortion or black borders, use a logo with the same resolution as the screen.

![Boot logo display mode](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-4-19-206-buildroot-changing-the-boot-image-en/1719646143145_3f7b414f_1cdb_48f6_94ac_53026be4165e.png)

After replacing the logo, rebuild the kernel and flash `boot.img`.

The logo size should be close to that of the Forlinx logo. The image must be in BMP format. If you convert the image with Photoshop, press Ctrl+Shift+S, save it as BMP, and select Windows with a color depth of 24 bits.

## 2. Precautions
1. Do not use a BMP image with a resolution higher than 1080p. If `boot.img` becomes too large, the eMMC partition size must be increased; otherwise, flashing will fail even though compilation succeeds.
2. Because the VOP virtual width is word-aligned, all Rockchip platforms require the logo to be aligned to 4 bytes. On the 356x platform, the BMP image width must be a multiple of 4 pixels. Otherwise, the system may crash intermittently during startup.

![IOMMU page fault screenshot](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-4-19-206-buildroot-changing-the-boot-image-en/1767056574596_e58aa4a2_39d1_4d33_be20_03d22851097b.png)

A typical crash message is `rk_iommu Page fault`.

3. BMP supports only 8-bit, 16-bit, 24-bit, and 32-bit color depths. To reduce the logo size, choose one of these four depths.
