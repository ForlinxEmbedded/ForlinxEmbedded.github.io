# RK Series Development Boards Boot Logo and Animation Replacement

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/10/2025 | V1.0 | Initial release |

## Overview

This manual describes how to customize a Forlinx RK series SoM product for your own product. It explains how to replace the boot logo.

## Changing the System Logo Display Configuration

All RK series products display a logo at power-on and keep displaying it until the application starts. By default, the Forlinx logo is used. When customizing a product, you need to replace it with your own logo.

Across all RK platforms and systems, the logo is configured by two BMP files in the SDK `kernel` directory: `logo.bmp` and `logo_kernel.bmp`. To change the displayed logo, simply replace these two files in the `kernel` folder. The filenames must be exactly `logo.bmp` and `logo_kernel.bmp`.

![Logo BMP files in the kernel directory](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/rk-series-development-boards-boot-logo-and-animation-replacement-en/1762589132072_83e454ea_c18e_4458_927a_a7b3a1b13c43.png)

## Rotating the System Logo

Logo rotation can only be achieved by changing the orientation of the original BMP file.

## Selecting the System Logo Display Mode

During U-Boot and kernel startup, the two BMP files are displayed separately. The default display mode is `center`; you can change it to `fullscreen`. Configure this in the DTSI file of your platform. Taking the RK3568 as an example, modify the logo display mode under the `panel` node in `arch/arm64/boot/dts/rockchip/rk3568.dtsi`.

![Logo display mode in the panel node](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/rk-series-development-boards-boot-logo-and-animation-replacement-en/1762589367661_a252903d_7e99_4770_ab8f_4186185670cc.png)

Because BMP images are uncompressed, a small-resolution image displayed in `center` mode leaves the area outside the logo filled with black; for this reason, use a black background for the logo image. In `fullscreen` mode, obvious scaling blur occurs, while a large-resolution image makes the kernel image too large. Forlinx uses a small-resolution image with a black background in centered mode.

## BMP Format Considerations

1. When converting an image to BMP with Photoshop, select the Windows format, 24-bit color depth, and reversed row order.

   ![BMP export settings in Photoshop](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/rk-series-development-boards-boot-logo-and-animation-replacement-en/1762590188253_cce492ff_afc4_4005_a016_8fe437997fdc.png)

2. The resolution of the BMP image should not exceed 1080P. An oversized boot image requires changing the eMMC partition size; otherwise, flashing fails even though compilation succeeds.
3. Because the VOP virtual width is measured in words, RK platforms require the logo width to be 4-byte aligned. On RK356x platforms, the BMP width must be aligned to 4 pixels; otherwise, the system may crash intermittently during startup.

   ![Logo width alignment requirement](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Product_Design_Process/rk-series-development-boards-boot-logo-and-animation-replacement-en/1767056574596_e58aa4a2_39d1_4d33_be20_03d22851097b.png)

   The crash log contains the key message `rk_iommu Page fault`.

4. BMP supports only 8-bit, 16-bit, 24-bit, and 32-bit color depths. To reduce the logo size by changing the color depth, choose only one of these four values.

## Adding a Logo Partition to Replace the Logo from User Space

- OK3568 4.19.206 Buildroot: Replacing the Logo from User Space - [Forlinx documentation](https://forlinx-book.yuque.com/rh74yu/rkword/ki7mnf9oi0bfrgw0)
- OK3576 6.1.75 Android14: Creating a Logo Partition - [Forlinx documentation](https://forlinx-book.yuque.com/rh74yu/rkword/aw5qbp34rlapqnag)
- OK3562 5.10.198 Buildroot: Replacing the Boot Logo from User Space (Adding a Logo Partition) - [Forlinx documentation](https://forlinx-book.yuque.com/rh74yu/rkword/qvr6uwdtgrnvgnfu)

## Changing the Boot Animation

Buildroot and Forlinx Desktop systems have no boot animation by default. Some applications require one. You can draw the animation through a kernel process, but note that this method increases the system boot time.

- OK3568 4.19.206 Buildroot: Adding a Logo Animation - [Forlinx documentation](https://forlinx-book.yuque.com/rh74yu/rkword/edw25a57i25kwosq)
- OK3568 4.19.193 Android11: Android Boot Animation - [Forlinx documentation](https://forlinx-book.yuque.com/rh74yu/rkword/vg884ogowrh6uknv)
