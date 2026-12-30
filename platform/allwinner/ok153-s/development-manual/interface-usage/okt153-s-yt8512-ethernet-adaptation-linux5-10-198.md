# OKT153-S YT8512 Ethernet PHY Adaptation (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ok153 platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 14/07/2026 | V1.0 | Document Created |

## Overview

This document describes replacing the Ethernet PHY on OKT153-S with the 100 Mbps YT8512. The porting steps can also be used as a reference for Gigabit PHYs.

### 1. Hardware Environment

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-yt8512-ethernet-adaptation-linux5-10-198/1778549618474_2b4b06ac_4f0d_4a34_ae8e_860d3c91c921.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-yt8512-ethernet-adaptation-linux5-10-198/1778549630887_20115bbe_14d8_437c_b137_9bb94ca21516.png)

## 2. Modification Procedure

### 2.1 Adding the Driver

Attachment:

Add this driver to `kernel/linux-5.10-origin/drivers/net/phy/motorcomm.c`.

Path: `kernel/linux-5.10-origin/drivers/net/phy/Makefile`

```text
obj-$(CONFIG_MOTORCOMM_PHY)	+= motorcomm.o
```

Path: `kernel/linux-5.10-origin/drivers/net/phy/Kconfig`

```text
config MOTORCOMM_PHY
	tristate "Motorcomm PHYs"
	help
	  Supports the YT8010, YT8510, YT8511, YT8512 PHYs.
```

### 2.2 Modifying the Device Tree

Path: `device/config/chips/t153/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux.dts`

```text
&mdio0 {
	status = "okay";
	/*delete-node*/gmac0_phy0;
	gmac0_phy1: ethernet-phy@0 {
        compatible = "ethernet-phy-ieee802.3-c22", "ethernet-phy-id0000.0128";
        reg = <0x0>;
        max-speed = <100>;  /* Max speed capability */
		//reset-gpios = <&pio PA 14 GPIO_ACTIVE_LOW>;
        /* PHY datasheet rst time */
        reset-assert-us = <10000>;
        reset-deassert-us = <30000>;
		rx-internal-delay-ps = <0>;
		tx-internal-delay-ps = <0>;
    };
};

&gmac0 {
compatible = "allwinner,sunxi-gmac-211", "snps,dwmac-4.20a";
phy-mode = "rmii";
pinctrl-names = "default", "sleep";
pinctrl-0 = <&gmac0_pins_default>;
pinctrl-1 = <&gmac0_pins_sleep>;
phy-handle = <&gmac0_phy1>;
aw,soc-phy-clk-en;
// phy-supply = <&reg_dcdc1>;
tx-delay = <9>;
rx-delay = <12>;
status = "okay";
};
```

Parameter explanation:

/*delete-node*/gmac0_phy0:

Remove the influence of the configuration in `bsp/configs/linux-5.10-origin/sun8iw22p1.dtsi`.

compatible = "ethernet-phy-ieee802.3-c22", "ethernet-phy-id0000.0128":

`ethernet-phy-ieee802.3-c22`: the PHY complies with the standard IEEE 802.3 Clause 22 management interface.

`ethernet-phy-id0000.0128`: a string matching a specific PHY model, formatted as `ethernet-phy-id` + Vendor ID (4 hex digits) + Model ID (4 hex digits).

reg = <0x0>;

The PHY physical address, which defaults to 0 if not configured in hardware.

max-speed = <100>; /* Max speed capability */

Configure the negotiated speed; the maximum here is 100M.

//reset-gpios = <&pio PA 14 GPIO_ACTIVE_LOW>;

Configure the reset pin. Configuring it is recommended, as it is used when bringing the NIC up and down.

phy-mode = "rmii";

Configure the PHY operating mode, commonly `rgmii`, `rmii`, etc.

tx-delay = <9>;rx-delay = <12>;

Configure the TX or RX data line delay, with 0–31 steps of about 536 ps (picoseconds) per step.

## 3. Verification Method

Ping test:

```text
root@OKT153:/# ping 192.168.0.24
PING 192.168.0.24 (192.168.0.24): 56 data bytes
64 bytes from 192.168.0.24: seq=0 ttl=128 time=0.822 ms
64 bytes from 192.168.0.24: seq=1 ttl=128 time=0.441 ms
^C
--- 192.168.0.24 ping statistics ---
2 packets transmitted, 2 packets received, 0% packet loss
round-trip min/avg/max = 0.441/0.631/0.822 ms
```

Traffic test:

```text
root@OKT153:/# iperf3 -c 192.168.0.24
Connecting to host 192.168.0.24, port 5201
[  5] local 192.168.0.232 port 52686 connected to 192.168.0.24 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]   0.00-1.00   sec  11.6 MBytes  96.9 Mbits/sec    0    134 KBytes       
[  5]   1.00-2.00   sec  11.2 MBytes  93.8 Mbits/sec    0    141 KBytes       
[  5]   2.00-3.00   sec  11.4 MBytes  95.4 Mbits/sec    0    141 KBytes       
[  5]   3.00-4.00   sec  11.2 MBytes  93.8 Mbits/sec    0    141 KBytes       
[  5]   4.00-5.00   sec  11.2 MBytes  93.8 Mbits/sec    0    141 KBytes       
[  5]   5.00-6.00   sec  11.2 MBytes  93.8 Mbits/sec    0    141 KBytes       
[  5]   6.00-7.00   sec  11.2 MBytes  93.8 Mbits/sec    0    141 KBytes       
^C[  5]   7.00-7.47   sec  5.41 MBytes  96.9 Mbits/sec    0    141 KBytes       
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-7.47   sec  84.3 MBytes  94.6 Mbits/sec    0             sender
[  5]   0.00-7.47   sec  0.00 Bytes  0.00 bits/sec                  receiver
iperf3: interrupt - the client has terminated
```

## 4. Common Issues

### 4.1 PHY Not Found

Symptom:

```text
root@OKT153:/# ifconfig eth0 up
[   36.321735] dwmac-sunxi 4500000.ethernet eth0: no phy found
[   36.328000] dwmac-sunxi 4500000.ethernet eth0: stmmac_open: Cannot attach to PHY (error: -19)
ifconfig: SIOCSIFFLAGS: No such device
```

No device node exists or the address is incorrect. Read the address over the MDIO bus; the value read here is the PHY register address.

`0x00`: the PHY physical address, shown in the schematic.

`0x02/0x03`: the high and low parts of the PHY register address.

```text
root@OKT153:/sys/devices/platform/soc@3000000/4500000.ethernet# echo "0x00 0x02" > mii_read && cat mii_read 
ADDR[0x00]:REG[0x02] = 0x0000
root@OKT153:/sys/devices/platform/soc@3000000/4500000.ethernet# echo "0x00 0x03" > mii_read && cat mii_read 
ADDR[0x00]:REG[0x03] = 0x0128
```

The test shows the PHY address is 0; modify the device tree accordingly.

### 4.2 DMA Issue

Symptom:

```text
root@OKT153:/# ifconfig eth0 up 
[   33.408078] dwmac-sunxi 4500000.ethernet: Failed to reset the dma
[   33.414886] dwmac-sunxi 4500000.ethernet eth0: stmmac_hw_setup: DMA engine initialization failed
[   33.424731] dwmac-sunxi 4500000.ethernet eth0: stmmac_open: Hw setup failed
ifconfig: SIOCSIFFLAGS: Connection timed out
```

The `clkin` pin is not connected. The MAC requires a reference clock at startup; if none is connected, switch to using the internal clock.

Modify the device tree:

Path: `bsp/configs/linux-5.10-origin/sun8iw22p1.dtsi`

```text
gmac0: ethernet@4500000 {
			compatible = "allwinner,sunxi-gmac-211";
			reg = <0x0 0x04500000 0x0 0x8000>, <0x0 0x04508000 0x0 0x1000>;
			interrupts = <GIC_SPI 46 IRQ_TYPE_LEVEL_HIGH>;
			interrupt-names = "macirq";
			clocks = <&ccu CLK_BUS_GMAC0_AHB>, <&ccu CLK_MBUS_BUS_GMAC0>, <&ccu CLK_GMAC0_PHY>, <&ccu CLK_GMAC0_PTP_REF>,
					<&ccu CLK_BUS_GMAC0_AHB_SW_CFG>, <&ccu CLK_MBUS_BUS_GMAC0_SW_CFG>;
			clock-names = "stmmaceth", "pclk", "phy", "ptp_ref",
						"ahb_sw_cfg", "mhub_sw_cfg";
			assigned-clocks = <&ccu CLK_GMAC0_PHY>;
			assigned-clock-rates = <25000000>;
			resets = <&ccu RST_BUS_GMAC0_AXI>, <&ccu RST_BUS_GMAC0_AHB>;
			reset-names = "stmmaceth", "ahb";
			phy-mode = "rgmii";
			phy-handle = <&gmac0_phy0>;
			status = "disabled";
			device_id = <0>;

//aw,rgmii-clk-ext;   // comment out this line to use the internal clock
snps,fixed-burst;
snps,en-tx-lpi-clockgating;
snps,axi-config = <&gmac_stmmac_axi_setup>;
snps,mtl-rx-config = <&gmac_mtl_rx_setup>;
snps,mtl-tx-config = <&gmac_mtl_tx_setup>;
```
