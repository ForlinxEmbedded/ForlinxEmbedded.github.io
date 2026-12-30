# OK1028A-C Ubuntu 18.04 Modifying CPU Junction Temperature

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the LS1028 platform running Ubuntu 18.04. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

The CPU junction temperature of OK1028A-C is set to 103 °C by default, which meets customers' high- and low-temperature test requirements. To change the CPU junction temperature, you can modify the device tree configuration file directly on the development board using the following method:

Command: `dtc -I dtb -O dts -f devicetree_file_name.dtb -o devicetree_file_name.dts`

Convert `OK1028A-C.dtb` to `OK1028A-C.dts`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-modifying-cpu-junction-temperature/1722052125461_68c9a4ae_e5b5_4d83_8fc3_55b21f632d9b.png)

Note: The values in the device tree file edited by this method are hexadecimal. For example, `0x19258` in the figure corresponds to 103 °C; to change it to 90 °C, use the hexadecimal value `0x15F90`.

Command: `dtc -I dts -O dtb -f devicetree_file_name.dts -o devicetree_file_name.dtb`

Convert `OK1028A-C.dts` back to `OK1028A-C.dtb`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-modifying-cpu-junction-temperature/1722052143977_b6663928_b52d_4d83_9655_00ce8e05333e.png)

After completing the procedure, the `OK1028A-C.dts` file will remain; simply delete it, then reboot the board to apply the modified device tree.
