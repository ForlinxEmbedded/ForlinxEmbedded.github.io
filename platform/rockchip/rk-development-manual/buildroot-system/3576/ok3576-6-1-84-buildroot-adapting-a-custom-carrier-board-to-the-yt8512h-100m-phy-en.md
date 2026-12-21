# OK3576 6.1.84 Buildroot Adapting a Custom Carrier Board to the YT8512H 100M PHY

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/11/2026 | V1.0 | Initial release |

## Overview
A customer uses the RK3576 SoM with a self-designed carrier board to adapt the YT8512H 100M PHY.

The 3576 device tree adapts the RTL8211 gigabit PHY by default, so adapting the YT8512H requires changes to the GMAC node in the device tree.

## Key Device Tree Configuration Points
Take the YT8512H schematic of the 3562 as an example:

![YT8512H schematic](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-adapting-a-custom-carrier-board-to-the-yt8512h-100m-phy-en/1795758951391_11c85ca9_6a7e_4b5a_9b1d_63f1abdc4bd5.png)

In the schematic above, the PHY outputs a 50 MHz clock to the MAC (TXC outputs RMII_CLK), and the PHY address is `0x01`.

Configuration points:

1. Interface mode: the YT8512H is a 100M PHY, so configure the device tree with `phy-mode = "rmii";`.
2. PHY address:
   - PIN24: LED0/PHYAD0, currently pulled high, so `PHYAD0=1`.
   - PIN25: LED1/PHYAD1, currently pulled low, so `PHYAD1=0`.
   - The corresponding device tree entry `reg = <0x01>` means the PHY address is `0x01`.
3. Input/output state:
   - PIN12: RXD3/CLK_CTL, currently pulled low, so `CLK_CTL=0`, meaning the PHY outputs a 50 MHz clock to the MAC; configure `clock_in_out = "input";` in the device tree.
   - If the pin is currently pulled high, meaning MAC to PHY, use `clock_in_out = "output";`.
4. Reset pin: PIN21, RESET_N, corresponds to `reset-gpios = <&gpioX RK_PXX GPIO_ACTIVE_LOW>;` in the device tree. Modify the actual pin as needed.
5. TXD0/1, TX_EN, RXD0/1, RX_DV pins: configure them as the GMAC RMII function in the device tree pinctrl.

## Adapting the RK3576 to the YT8512H
Device tree changes:

```text
&gmac1 {
        /* Use rgmii-rxid mode to disable rx delay inside Soc */
        phy-mode = "rmii";      // Change the interface mode
        clock_in_out = "input";  // The customer schematic matches the 3562 design

        snps,reset-gpio = <&gpio3 RK_PD5 GPIO_ACTIVE_LOW>;  // Modify to match the actual pins
        snps,reset-active-low;
        /* Reset time is 20ms, 100ms for rtl8211f */
        snps,reset-delays-us = <0 10000 50000>;

        pinctrl-names = "default";
        pinctrl-0 = <&eth1m0_miim
                     &eth1m0_tx_bus2
                     &eth1m0_rx_bus2
                //      &eth1m0_rgmii_clk  // Remove GMAC1_TXCTL_M0
                         &eth1m0_mclk
                    //  &eth1m0_rgmii_bus   // Remove the TXD2/TXD3 pins
                     &ethm0_clk1_25m_out>;

        // tx_delay = <0x44>;
        /* rx_delay = <0x3f>; */

        phy-handle = <&rgmii_phy1>;
        status = "okay";
};

&mdio1 {
        rgmii_phy1: phy@0 {
                compatible = "ethernet-phy-ieee802.3-c22";
                reg = <0x0>;
                // clocks = <&cru REFCLKO25M_GMAC1_OUT>;
        };
};
```

Important: the TX_CTL of the RTL8211 gigabit PHY connects to GMAC1_TXCTL_M0 of the 3576. After switching to the 100M PHY, the TXC of the YT8512H must connect to MCLK_Mx of the 3576. An incorrect pin connection causes `DMA Initialization Failed` at link up.

```text
[  100.198353] rk_gmac-dwmac 2a230000.ethernet: Failed to reset the dma
```

![DMA initialization failure](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-adapting-a-custom-carrier-board-to-the-yt8512h-100m-phy-en/1795758744917_c866fef2_290e_44f5_a32d_be08b12498db.png)

## Testing
```text
root@ok3576-buildroot:~# ls /sys/bus/mdio_bus/devices/
stmmac-1:00

root@ok3576-buildroot:~# readlink /sys/bus/mdio_bus/devices/stmmac-1:00/driver
../../../../../../bus/mdio_bus/drivers/YT8512B Ethernet

root@ok3576-buildroot:~# cat /sys/bus/mdio_bus/devices/*/phy_id
0x00000128
```

![Test result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-adapting-a-custom-carrier-board-to-the-yt8512h-100m-phy-en/1795770333186_3a5a711a_3aa1_4245_9924_236850562fa6.png)
