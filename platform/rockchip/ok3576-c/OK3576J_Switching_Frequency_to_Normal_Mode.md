# OK3576J Switching Frequency to Normal Mode

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20260707 | V1.0 | Initial release |

## Overview

According to the official Rockchip document *Rockchip RK3576J Datasheet V1.2-20260420.pdf*:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576J_Switching_Frequency_to_Normal_Mode/1783406123334_eac797b0_2455_478b_9e35_f49dd551ef7f.png)

The RK3576J CPU supports two operating modes: normal mode, suitable for industrial-grade environments, and overdrive mode, which runs at a higher frequency with correspondingly higher voltage and temperature, but a shorter lifespan. Customers should select the mode based on their product characteristics.

In our default software configuration, the FET3576J runs in overdrive mode. If you want it to run in normal mode, follow the modifications below.

## Application Scope

This document mainly applies to the various operating systems on the Forlinx OK3576 platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Switching the Industrial-Grade SoM Frequency to Normal Mode

### 1. Modification Procedure

1. Enter the source code directory and add `#include "rk3576j.dtsi"` to the kernel device tree. The path is:

```plain
forlinx@ubuntu20:~/3576/OK3576-linux-source$ vi kernel/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
```

2. Modify the `.dtsi` file as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576J_Switching_Frequency_to_Normal_Mode/1783405833823_60e8e57c_b543_4ea6_b068_2d4c3171e660.png)

3. Compile the kernel image separately, or perform a full build.

```bash
./build.sh kernel
```

After compilation succeeds, flash `sdk/kernel/boot.img` separately, or flash the full `sdk/rockdev/update.img`.

4. Reflash the image using RKDevTool.

### 2. Verification

Use the following command to check the CPU frequency levels currently supported:

```plain
root@ok3576:/#  cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_available_frequencies
```

Before switching (in overdrive mode), the tested frequencies are as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576J_Switching_Frequency_to_Normal_Mode/1783405989679_90d8e176_3466_4ec3_af43_8e9225b36e00.png)

After switching (in normal mode), the tested frequencies are as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576J_Switching_Frequency_to_Normal_Mode/1783406010831_f06a3ca2_8162_4531_a6fb_6dac234ba6c6.png)
