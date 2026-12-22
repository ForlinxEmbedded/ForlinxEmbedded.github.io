# OK3568 4.19.206 Modifying the Ethernet Port LED Status

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 29/11/2025 | V1.0 | Initial release |

## Overview

This article provides a method for modifying the status of the network port light in the 3568 Linux 4.19.206 system.

1. Introduction
The flashing status of the standard Ethernet port light is:

1. No network connection; the yellow and green lights are off.
2. With network connection, the yellow light is on and the green light is off for both 10M and 100M.
3. With network connection, the yellow light flashes and the green light turns off for 10M and 100M data streams.
4. With internet connection, greater than 100M, yellow light and green light are on
5. With network connection, greater than 100M. The yellow light flashes to indicate data flow, and the green light is on.

The current flashing status of the Ethernet port LED does not meet the above requirements. If you want to change it to the above flashing status, you can do so using this method. You can also configure the appropriate flashing status by combining the register parameters according to the approach provided in the test method.

# 2. Modification Method
## 2.1 General Hardware LED Connection
LED0->ETH0_PHYADDR0

LED1->ETH0_LED1/CFG_LDO0 (Green)

LED2->ETH0_LED2/CFG_LDO1 (Yellow)

## 2.2 Check the LED section in the register manual
Chip Datasheet Path: /User Data/Hardware Data/Datasheets/RTL8211FS(I)(-VS)-CG_DataSheet_1.2.pdf --> Page 62

##### Change the value of register 0x10 to 0x6d00 (0110 1101 0000 0000)
For the desired state, refer to the PHY manual and convert the corresponding data:

![Image](assets/image-20251127103431-gevowpl.png)![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3568-4-19-206-modifying-the-ethernet-port-led-status-en/1764402618056_08310333_eb54_4df2_b1ed_56be6f5e3139.png)

##### Change 0x11 to 0x600c (0110 0000 0000 1100):
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3568-4-19-206-modifying-the-ethernet-port-led-status-en/1764402628108_a9b95d45_2f4c_41ce_a3b9_f668900c6961.png)

##  2.3 Modify the register value in the network port driver
```plain
diff --git a/kernel/drivers/net/phy/realtek.c b/kernel/drivers/net/phy/realtek.c
index 2de4d34da..9aef9b05c 100644
--- a/kernel/drivers/net/phy/realtek.c
+++ b/kernel/drivers/net/phy/realtek.c
@@ -171,10 +171,15 @@ static int rtl8211f_config_init(struct phy_device *phydev)

        //OK3568 net LED set
        phy_write(phydev, 31, 0xd04);     //page to 0xd04 to set LED
-       phy_write(phydev, 0x10, 0x6d68);  //set LED 0\1 alive and LED2 active
+       phy_write(phydev, 0x10, 0x6d00);  //set LED 0\1 alive and LED2 active
+       phy_write(phydev, 0x11, 0x600c);
        phy_write(phydev, 31, 0xa42);     //page to 0xa42 for end LED set

        if (ret < 0)
                return ret;
```

After completing the above modifications and saving them, recompile the source code and flash it with the newly generated image.

# 3. Verification Method
Use the programmed development board to connect to the network port for testing:

Check the status of the network port:

```plain
ethtool eth0
```

Switch the network port to 100 Mbps:

```plain
ethtool -s eth0 speed 100 duplex full
```

Operate the network port using the above command and visually inspect whether the status of the network port light is as expected.
