# OK3568 4.19.206 Buildroot Disabling Hotkey Functions

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Disabling Hotkeys
Modify the `Makefile` in `/home/forlinx/3568/OK3568-linux-source/u-boot/arch/arm/mach-rockchip/` and comment out the following line:

![Commented Makefile line](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-4-19-206-buildroot-disabling-hotkey-functions-en/1769653590517_c1637381_5655_44d0_9f95_d407d918eefd.png)

At this point, compilation will fail because `board.c` still calls key-related functions whose implementations cannot be found during linking:

```text
undefined reference to `is_hotkey'
undefined reference to `hotkey_run'
```

Add the following code to the end of `board.c` to provide weak default implementations:

```text
__attribute__((weak)) bool is_hotkey(enum hotkey_t id)
{
    return false;
}

__attribute__((weak)) void hotkey_run(enum hotkey_t id)
{
    return;
}
```

Rebuild U-Boot separately and flash it to the board. After the board starts, pressing Ctrl+S will have no effect.
