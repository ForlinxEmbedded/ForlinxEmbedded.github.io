# OKA40I Ethernet Interface Application Note (Linux 5.10)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 5.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/03/2024 | V1.0 | Initial Version |
| 25/09/2024 | V1.1 | Added the method for changing Ethernet interface names. |

## Overview

This document introduces the Ethernet interface on the OKA40i-C development board; users can refer to it for operation.

## Dual Ethernet Port Modification

### Modifying the Driver File

Open the driver file with `vi OKA40i-linux-sdk/bsp/drivers/gmac/sunxi-gmac.c` and **add recognition of MII mode**.

Change `chip->phy_interface != PHY_INTERFACE_MODE_RMII) {` around line 2730 to:

```text
chip->phy_interface != PHY_INTERFACE_MODE_RMII &&
chip->phy_interface != PHY_INTERFACE_MODE_MII) {
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-ethernet-interface/1719472571056_e2595cd0_72e2_4a18_9920_59c4a2eb18a6.png)

### Adding the Driver

Run `./build.sh menuconfig` in `OKA40i-linux-sdk/`.

Allwinner BSP->Device Drivers->Gmac Drivers

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-ethernet-interface/1719472571276_38eb384c_64ea_4aab_b70f_926a4f9beca9.png)

### Pin Configuration

We have placed the modified Gigabit + 100M configuration files in `OKA40i-linux-sdk/device/config/chips/a40i_h/configs/OKA40i-C/linux-5.10`, named `board-1000M-100M.dts` and `board.dts`; use the following command to point the device tree link file to the desired one:

```text
cd OKA40i-linux-sdk/device/config/chips/a40i_h/configs/OKA40i-C
ln -snf linux-5.10/board-1000M-100M.dts board.dts
```

`board-lcd1024x600.dts` is used as an example for modification.

Open it with `vi OKA40i-linux-sdk/device/config/chips/a40i_h/configs/OKA40i-C/linux-5.10/board-lcd1024x600.dts`.

1. EMAC needs a different set of pins; modify the EMAC pin multiplexing according to the configuration below:

```text
emac_pins_a: emac@0 {
                allwinner,pins = "PH8", "PH9", "PH10", "PH11",
                                "PH14", "PH15", "PH16", "PH17", "PH18",
                                "PH19", "PH20", "PH21", "PH22", "PH23",
                                "PH24", "PH25", "PH26", "PH27";
                allwinner,function = "emac0";
                allwinner,muxsel = <3>;
                allwinner,drive = <3>;
                allwinner,pull = <0>;
        };
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-ethernet-interface/1719472571593_eb7eba49_a4b6_4ad0_9647_1ed0759d91ef.png)

EMAC uses pins assigned to other functions, so **the original functions of those pins must be handled accordingly:**

Disable `&uart2`, `&twi3`, `&twi4`, `&btlpm`, `&sdc3`, `&usbc0`, and `&csi0`.

Comment out the `led5` configuration section.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-ethernet-interface/1719473409198_00bd1d34_2a21_4f9c_a2d9_95ed5ce33f03.png)

2. Points to note for GMAC modification

GMAC directly reuses the original EMAC pins; enable the GMAC function, with `phy-mode` set to 100M mode `mii` or Gigabit mode `rgmii` (depending on the chip used).

```text
&gmac0 {
    phy-mode = "mii";  // mii is 100M mode, rgmii is Gigabit mode
    tx-delay = <0>;    // 3 for Gigabit mode, 100M mode is 0
    rx-delay = <0>;    // 2 for Gigabit mode, 100M mode is 0
    status = "okay";
}
```

The pins used by GMAC in MII mode are as follows:

```text
gmac_pins_a: gmac@0 {
    allwinner,pins = "PA0", "PA1", "PA2", "PA3",
                                    "PA4", "PA5", "PA6", "PA7",
                                    "PA8", "PA9", "PA10", "PA11",
                                    "PA12", "PA13", "PA14",
                                    "PA15", "PA16";                
    allwinner,function = "gmac0";
    allwinner,muxsel = <5>;
    allwinner,drive = <3>;
    allwinner,pull = <0>;
};
```

**Note: Some functions differ between MII and RGMII; RGMII does not have** PA9, PA14, or PA17, so they can be left unconfigured. **For other functions that differ, the driver handles the difference and no modification is needed.**

### Modifying the Device Tree File

Open the device tree file with `vi OKA40i-linux-sdk/bsp/configs/linux-5.10/sun8iw11p1.dtsi`.

Change the content around lines 1143 and 1144 to:

```text
reg = <1>;          // 1 for MII mode, 0 for RGMII mode
max-speed = <100>;  // 100 for MII mode, 1000 for RGMII mode
```

Compile and package:

```text
./build.sh saveconfig   # save the configuration
./build.sh kernel
./build.sh dts
./build.sh pack
```

### Common Issues

1. No `eth1` node appears with `ifconfig -a`.

Check whether the GMAC driver was added successfully and the save statement was executed;

Check whether the device tree link file points to the device tree you modified:

cd OKA40i-linux-sdk/device/config/chips/a40i_h/configs/OKA40i-C

Check with `ls -al board.dts`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-ethernet-interface/1719472572100_a39525aa_d0cd_48a0_8cc2_cf4ceadd54f8.png)

If it does not point to the modified device tree, run `ln -snf linux-5.10/board-lcd1024x600.dts board.dts` to change the link.

2. The node exists, but `No such device` is reported when bringing it up.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-ethernet-interface/1719472572355_9a937d25_6b6f_40a1_a476_17bcbe8e783e.png)

Check the hardware soldering; if hardware can be ruled out, check for pin conflicts. Because EMAC has been moved to a different pin group, the original functions of those pins must be handled accordingly.

## Changing the Ethernet Interface Name

By default, the Ethernet interface is named `eth0`; in a dual-port solution, the interfaces are `eth0` and `eth1`.

If in special cases you need to change the interface names, refer to the two methods below:

- Create the file `111.rules` in `/etc/udev/rules.d` and add `KERNEL=="eth0",NAME+="eth13"` to rename `eth0` to `eth13`; this takes effect automatically after reboot.

- Rename at the command line with `ifconfig eth0 down` and `ip link set eth0 name other`; this method is lost after reboot.
