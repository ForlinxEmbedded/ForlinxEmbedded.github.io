# OK3562 5.10.198 Buildroot Controlling GPIO in U-Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/02/2025 | V1.0 | Initial release |

## Controlling GPIO in the U-Boot Stage

The degree to which U-Boot source code is open on the OK3562 platform differs from other platforms. On other platforms the relevant board file is generally one of the following:

- OK3568 4.19.206: `uboot/board/rockchip/ok3568/ok3568.c`
- OK3568 5.10.160: `uboot/board/forlinx/ok3568/ok3568.c`

For OK3562, only the compiled `ok3562.o` file is visible under `uboot/board/forlinx/ok3562/`.

![OK3562 U-Boot board directory](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-controlling-gpio-in-u-boot-en/1776669421008_d0cfe9ca_c395_4f28_99dc_10ab4b9679a4.png)

Take driving GPIO3_D3 high as an example. According to the pin multiplexing table:

![Pin multiplexing table for GPIO3_D3](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-controlling-gpio-in-u-boot-en/1776669483092_25da86db_72a1_466a_aced_9b38ae232939.png)

This pin is currently multiplexed as SPI2. To prevent the kernel stage from changing the pin state after the U-Boot stage, disable SPI2 in the device tree.

![Disabling SPI2 in the device tree](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-controlling-gpio-in-u-boot-en/1776669615222_1cad7e7f_4404_42d8_86a3_9fefed81401e.png)

Modify the `uboot/arch/arm/mach-rockchip/board.c` file. You can add the following code in any suitable node; here it is added in `int board_late_init(void)`. A value of 1 drives the pin high and 0 drives it low.

```text
    if (gpio_request(123, "power_led") == 0) {
        gpio_direction_output(123, 1);
        }
```

![GPIO control code added in board.c](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-controlling-gpio-in-u-boot-en/1776669724927_b5d2face_0795_443d_af2a_1c54e3e7d783.png)

Compile `uboot.img`, flash it to the board, and the pin state can be observed from the serial console.

![Serial console output showing the pin state](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-controlling-gpio-in-u-boot-en/1776669798664_79c232a0_6b39_4135_a45c_d2d8ee6b5c2a.png)
