# OK3588-C-3588J: Switch Frequency to Normal Mode - Application Note_V1.0

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.

Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## Application Scope

This document mainly applies to the Linux 5.10.66 operating system on the Forlinx OK3588 platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/03/2024 | V1.0 | Initial Version |

## Switching the Industrial-Grade SoM Frequency to Normal Mode

### Modification Steps

1. Navigate to the source code directory and add the reference `#include "rk3588j.dtsi"` in the kernel device tree. The file path is as follows:

```plain
forlinx@ubuntu20:~/3588/OK3588_Linux_fs$ vi kernel/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
```

2. Modify the `.dtsi` file as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/resources/solutions/OK3588-C-3588J_Switch_Frequency_to_Normal_Mode_Application_Note/1721955358351_95f678d7_d3da_4f22_9e2e_6334e1b058c0.png)

3. Perform a full compilation to generate `update.img`:

```plain
forlinx@ubuntu20:~/3588/OK3588_Linux_fs$ sudo ./build.sh
```

After the compilation succeeds, the system image will be generated in the `rockdev` folder, as shown in the figure below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/resources/solutions/OK3588-C-3588J_Switch_Frequency_to_Normal_Mode_Application_Note/1721955358579_bdb13747_959b_4112_b176_aa7d974ade02.png)

4. Re-flash the image using RKDevTool.

### Test

Use the command below to check the frequency levels supported by the current CPU:

```plain
root@ok3588:/# cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_available_frequencies
```

Before the switch, that is, in overdrive mode, the tested frequencies are as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/resources/solutions/OK3588-C-3588J_Switch_Frequency_to_Normal_Mode_Application_Note/1721955596996_beb86908_8b76_47b1_bc83_957cb6ec04a1.png)

After the switch, that is, in normal mode, the tested frequencies are as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/resources/solutions/OK3588-C-3588J_Switch_Frequency_to_Normal_Mode_Application_Note/1721955607774_da52ff69_64ee_4c51_885b_8051169a1a15.png)
