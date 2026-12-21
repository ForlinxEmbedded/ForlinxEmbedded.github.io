# OK3568 4.19.206 Buildroot Configuring BusyBox

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Configuring BusyBox
This example shows how to add the `-z` option to the `tar` command.

1. Change to `OK3568-linux-source/buildroot/output/OK3568/` and run `make busybox-menuconfig`. Select the two options shown below.

   ![BusyBox option 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-4-19-206-buildroot-configuring-busybox-en/1719647369109_aefdeff1_c48a_4707_a8a2_de98b1f89c32.png)
   ![BusyBox option 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-4-19-206-buildroot-configuring-busybox-en/1719647369314_6473f9fc_f460_4c6c_b477_68c253f2585f.png)

2. Run `./build.sh buildroot`.

3. Copy `/OK3568-linux-source/buildroot/output/OK3568/build/busybox-1.27.2/busybox` to the `/bin` directory on the development board, replacing the existing `busybox` file.

4. Run `chmod +x /bin/busybox` to add execute permission.

Before replacement:

![Before replacement](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-4-19-206-buildroot-configuring-busybox-en/1719647369530_26c7ad08_9556_4a43_b9bc_bb5b696f2965.png)

After replacement:

![After replacement](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-4-19-206-buildroot-configuring-busybox-en/1719647369702_65b6d87e_209e_432a_92aa_e93a261d0f72.png)
