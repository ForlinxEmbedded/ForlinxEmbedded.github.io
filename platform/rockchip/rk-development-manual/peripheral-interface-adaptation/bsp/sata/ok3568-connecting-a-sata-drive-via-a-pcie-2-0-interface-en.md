# OK3568 Connecting a SATA Drive via a PCIe 2.0 Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/01/2025 | V1.0 | Initial release |

## Overview

Platform: OK3568 Linux5.10.160 Target file: kernel/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi

This article was verified on OK3568 5.10.160; the same modification method applies to OK3568 4.19.

The functional pins of the OK3568 PCIe 2.0 interface natively support multiplexing to the SATA function. For convenience, we provide the FIT-PCIE-SATA adapter board to convert the PCIe 2.0 interface on the development board into a SATA interface.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/sata/ok3568-connecting-a-sata-drive-via-a-pcie-2-0-interface-en/1731047109582_efe9dd1f_4869_4224_97f6_bac46a856251.jpeg)

#### I. Device Tree Modification:
```plain
forlinx@ubuntu22:~/3568.5.10/OK3568-linux-sdk5.10$ vi kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
```

Edit the device tree file, around line 704: change the pcie2x1 node to disabled and add a sata2 node.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/sata/ok3568-connecting-a-sata-drive-via-a-pcie-2-0-interface-en/1733361694859_0863abb2_d4ab_4a77_86cc_509e981c8539.png)

#### II. Kernel Configuration Modification
```plain
forlinx@ubuntu22:~/3568.5.10/OK3568-linux-sdk5.10$ vi kernel/arch/arm64/configs/OK3568-C-linux_defconfig
// Add configuration items
//CONFIG_ATA=y
//CONFIG_SATA_AHCI=y
//CONFIG_SATA_AHCI_PLATFORM=y
//CONFIG_PHY_ROCKCHIP_NANENG_COMBO_PHY=y
// The result is shown in the figure below
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/sata/ok3568-connecting-a-sata-drive-via-a-pcie-2-0-interface-en/1733361882940_38271e92_b444_4f8b_8f6c_a40ad91820da.png)

After rebuilding the kernel, flash boot.img individually.

```plain
forlinx@ubuntu22:~/3568.5.10/OK3568-linux-sdk5.10$ ./build.sh kernel
forlinx@ubuntu22:~/3568.5.10/OK3568-linux-sdk5.10$ ls kernel/boot.img
kernel/boot.img
```

#### III. Testing
Connect the hard drive, adapter board, and development board, then power on.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/sata/ok3568-connecting-a-sata-drive-via-a-pcie-2-0-interface-en/1733362412287_f10da346_cb9f_4133_b100_f244de218ffd.png)

```plain
root@OK3568-buildroot:~# cd /run/media/sda2/							// Automatically mounted under /run/media
root@OK3568-buildroot:/run/media/sda2# touch test
root@OK3568-buildroot:/run/media/sda2# dd if=/dev/zero of=test bs=1M count=500
500+0 records in
500+0 records out
524288000 bytes (524 MB, 500 MiB) copied, 5.72168 s, 91.6 MB/s    // Write speed
// To test read speed, reboot first; otherwise the speed will be inaccurate
root@OK3568-buildroot:/run/media/sda2#  dd if=test of=/dev/null bs=1M
500+0 records in
500+0 records out
524288000 bytes (524 MB, 500 MiB) copied, 2.53447 s, 207 MB/s     // Read speed
```
