# OK3576 6.1.84 Buildroot Bluetooth Driver Error After Installing the Real-Time Patch

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/12/2025 | V1.0 | Initial release |

## Overview
After applying the real-time patch to the OK3576 6.1.84 source code, building and flashing only the kernel repeatedly produces the error `Bluetooth: hci0: Frame reassembly failed (-84)`. A full build and flash resolves this issue.

## Symptoms
After applying the real-time patch, building and flashing only the kernel repeatedly produces the error `Bluetooth: hci0: Frame reassembly failed (-84)`, and the Bluetooth test tool reports that no device is found.

![Bluetooth error](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-bluetooth-driver-error-after-installing-the-real-time-patch-en/1764830594424_bb832a5c_8346_4a69_9a1d_52aac845c2d9.png)

![No device found](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-bluetooth-driver-error-after-installing-the-real-time-patch-en/1764810094988_11608b53_dada_4244_8b26_601a1c4892a6.webp)

## Diagnosis
Checking the Wi-Fi/Bluetooth driver messages based on the error shows that the error is caused by a kernel version mismatch. The modules currently loaded on the development board support only the "standard" kernel, while the current kernel is the "real-time" version, so the error persists.

![Kernel version mismatch](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-bluetooth-driver-error-after-installing-the-real-time-patch-en/1764810039462_9d6aff64_b4ef_4ee0_8fdb_037bc0691682.png)

Solution: perform a full build after applying the real-time patch. The full-build script runs a copy command that places the Wi-Fi/Bluetooth drivers for the real-time kernel into the image.

![Full build copying drivers](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-bluetooth-driver-error-after-installing-the-real-time-patch-en/1764811361171_80132e5b_c33b_4298_8560_4404ad7e3d3b.webp)

![Build result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-bluetooth-driver-error-after-installing-the-real-time-patch-en/1766469865918_52d72d4c_ce51_41a2_9b51_28110b1bcaeb.png)

## Correct Output
![Correct Bluetooth output](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-bluetooth-driver-error-after-installing-the-real-time-patch-en/1766472517690_91740b91_01e7_4757_a4a4_d2255ba8aa20.png)

![Correct Bluetooth output 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-bluetooth-driver-error-after-installing-the-real-time-patch-en/1766471781100_77b2c337_ebea_4a19_aead_b9aefadef94a.png)
