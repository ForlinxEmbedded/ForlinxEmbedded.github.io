# OK3562 5.10.198 Modifying the Ethernet Port LED Status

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

This article provides a method for modifying the status of the network port light in the 3562 Linux 5.10.198 system.

1. Introduction
The 3562 development board has two network ports, one 100 Mbps and one 1 Gbps. The 100 Mbps network port uses the YT8512 chip. The Gigabit Ethernet port uses the YT8521 chip. This article modifies the status of the Gigabit Ethernet port light.

The flashing status of the standard Ethernet port light is:

1. No network connection; the yellow and green lights are off.
2. With network connection, the yellow light is on and the green light is off for both 10M and 100M.
3. With network connection, the yellow light flashes and the green light turns off for 10M and 100M data streams.
4. With internet connection, greater than 100M, yellow light and green light are on
5. With network connection, greater than 100M. The yellow light flashes to indicate data flow, and the green light is on.

The current flashing status of the network port LED does not meet the above requirements. If you want to change it to the flashing status described above, you can do so using this method. You can also configure the appropriate flashing status based on the approach provided in this method, in combination with the register parameters.

# 2. Modification Method
## 2.1 General Hardware LED Connection
LED0->ETH0_PHYADDR0

LED1->ETH0_LED1/CFG_LDO0 (Green)

LED2->ETH0_LED2/CFG_LDO1 (Yellow)

## 2.2 Check the LED section in the register manual
Chip Datasheet Path: /User Data/Hardware Data/Datasheets/YT8521SH-CA_YT8521SC-CA_Datasheet_v1.03.pdf --> Page 35

##### LED1 (Green) --> 0xA00D changed to: 0x0040 (0100 0000)
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3562-5-10-198-modifying-the-ethernet-port-led-status-en/1764403389656_3f25568c_ba91_4bb1_9256_1f27edfb7e3f.png)

##### LED2 (Yellow) --> Change 0xA00E to: 0x2670 (0010 0110 0111 0000)
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3562-5-10-198-modifying-the-ethernet-port-led-status-en/1764403401775_8ca8c437_70f6_463a_918e_70e217adbc27.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3562-5-10-198-modifying-the-ethernet-port-led-status-en/1764403415934_120cf259_98fa_478f_bbed_68661bad8736.png)

##  2.3 Modify the register value in the network port driver
```plain
diff --git a/kernel/drivers/net/phy/motorcomm.c b/kernel/drivers/net/phy/motorcomm.c
index 48d1807a4..640e8c595 100644
--- a/kernel/drivers/net/phy/motorcomm.c
+++ b/kernel/drivers/net/phy/motorcomm.c
@@ -482,8 +482,8 @@ static int yt8521_config_init(struct phy_device *phydev)
        netdev_info(phydev->attached_dev, "%s done, phy addr: %d, strap mode = %d, polling mode = %d\n",
                    __func__, phydev->mdio.addr, hw_strap_mode, yt8521_hw_strap_polling(phydev));

-       ret = ytphy_write_ext(phydev, YT8521_EXTREG_LED1, 0x0060);
-       ret = ytphy_write_ext(phydev, YT8521_EXTREG_LED2, 0x2600);
+       ret = ytphy_write_ext(phydev, YT8521_EXTREG_LED1, 0x0040);
+       ret = ytphy_write_ext(phydev, YT8521_EXTREG_LED2, 0x2670);

        return ret;
 }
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
