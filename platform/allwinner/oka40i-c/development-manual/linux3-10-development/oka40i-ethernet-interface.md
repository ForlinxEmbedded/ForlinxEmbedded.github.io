# OKA40i Ethernet Interface Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/03/2021 | V1.0 | Initial Version |
| 22/12/2022 | V1.1 | Replaced JL1111 with YT8512 and improved the pin configuration and driver modification instructions. |
| 21/08/2023 | V1.2 | Added the method for generating different MAC addresses. |

## Overview

This document introduces the Ethernet interface on the OKA40i-C development board; users can refer to it for operation.

## I. Dual Ethernet Port Modification

### Pin Configuration

Pin configuration is introduced first; it is common to all dual-port solutions, whether dual 100M, 100M + Gigabit, or replacing the PHY chip.

Note: The `rst` pins of the two Ethernet ports do not need to be configured; the default hardware design does not use them.

We use `sys_config1024x600.fex` as an example; open it to see the pin configuration below (**the Function column is provided only to make pin roles easy to read and has no practical effect**):

1. EMAC needs a different set of pins; the EMAC pin multiplexing modification is as follows:

```text
function				pin		original function				handling of the original function
emac_rxd3 	PH08		gpio					disable
emac_rxd2 	PH09
emac_rxd1		PH10
emac_rxd0		PH11
emac_txd3		PH14		touch ctp				use PI16 and disable uart2, or disable ctp
emac_txd2		PH15		touch ctp				use PI17 and disable uart2, or disable ctp
emac_txd1		PH16		SIMSMC card			disable
emac_txd0		PH17		OTGusbc0 port		disable it or substitute another pin
emac_rxclk 	PH18		SIMSMC card			disable
emac_rxerr	PH19		SIMSMC card			disable
emac_rxdv		PH20
emac_mdc 		PH21		OTGusbc0 port		disable it or substitute another pin
emac_mdio		PH22
emac_txen 	PH23		gpio					disable
emac_txclk 	PH24		gpio					disable
emac_crs 		PH25		gpio					disable
emac_col 		PH26
emac_txerr 	PH27		gpio					disable
phy-rst 		PB09		display lcd0			use PB04 or disable lcd0 (the hardware schematic does not use this pin; only relevant for custom base boards using it)
emac_power1     = "vcc-pa: 3300000"	this is 3.3 V
emac_power2     = ""
emac_power3     = ""
```

EMAC uses pins assigned to other functions, so **the original functions of those pins must be handled accordingly**.

2. Points to note for GMAC modification

GMAC directly reuses the original EMAC pins; enable the GMAC function, with `phy-mode` set to 100M mode `mii` or Gigabit mode `rgmii` (depending on the chip used).

```text
[gmac0]
gmac0_used		= 1			//1 enables the GMAC port, 0 disables it
phy-mode		= "mii"		//mii is 100M mode, rgmii is Gigabit mode
```

Configuration at the end of the pin configuration:

```text
gmac_power1	= "vcc-pa: 3300000"	//change the voltage level to 3.3 V
gmac_power2	= ""
gmac_power3	= ""
tx-delay		= 0
rx-delay		= 0
```

The pins used are as follows:

```text
miifunction				rgmiifunction			pin
gmac_rxd3			same					PA00
gmac_rxd2			same					PA01
gmac_rxd1			same					PA02
gmac_rxd0			same					PA03
gmac_txd3			same					PA04
gmac_txd2			same					PA05
gmac_txd1			same					PA06
gmac_txd0			same					PA07
gmac_rxclk		same					PA08
gmac_rxerr		this pin does not exist	PA09
gmac_rxdv			gmac_rxctl		PA10
gmac_mdc			same					PA11
gmac_mdio			same					PA12
gmac_txen			gmac_txctl		PA13
gmac_txclk		this pin does not exist	PA14
gmac_crs			gmac_txclk		PA15
gmac_col			gmac_clkin		PA16
gmac_txerr		this pin does not exist	PA17
;phy-rst			same					not used by hardware; same as emac
```

**Note: Some functions differ between MII and RGMII; pins absent from one mode can be left unconfigured (commented out). For pins whose function names differ but whose register values are unchanged, the driver handles the difference and the `.fex` file does not need modification.**

3. Also modify the device tree file `linux-3.10/arch/arm/boot/dts/sun8iw11p1_pwm1.dtsi` and comment out the two lines shown in the figure to avoid affecting the SD card.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-ethernet-interface/1719456848941_833d3cbe_67e3_483e_a3bb_09d1ed08f372.png)

### Driver Modification

After modifying the pins above, modify the driver to adapt to the PHY chip.

The driver path in the source code is `linux-3.10/drivers/net/ethernet/allwinner/`; place the modified driver there or modify the driver inside it yourself.

1. 100M PHY chip IP101

The IP101 chip requires no driver modification, as the default driver already supports it. Therefore, whether single-port or dual-100M, if the PHY is IP101, no driver modification is needed and the image can be generated and used directly.

2. Gigabit PHY chip AR8031

AR8031 can only be used as a Gigabit NIC, i.e. GMAC in RGMII mode. Simply replace the Gigabit NIC driver: place the two provided files `sunxi-gmac.lo` and `Makefile` into `linux-3.10/drivers/net/ethernet/allwinner/` and compile the source to generate a working image. The driver source is not open-sourced and detailed modifications are not provided.

3. Yutai YT8512 100M PHY used with EMAC

Add the following changes around line 960 of `sun4i-emac.c`: on one hand to modify the Ethernet link LED state, and on the other hand to disable PHY sleep so the port does not sleep when no cable is connected.

```text
if(phy_read(db->phy_dev, 0x2) == 0x0000 && phy_read(db->phy_dev, 0x3 ) == 0x0128)
{
	//modify YT8512 led state
	phy_write(db->phy_dev, 0x1e, 0x40c0);
	udelay(50);
	phy_write(db->phy_dev, 0x1f, 0x0c30);
	udelay(50);
	phy_write(db->phy_dev, 0x1e, 0x40c3);
	udelay(50);
	phy_write(db->phy_dev, 0x1f, 0x0330);
	udelay(50);
	//close sleep
	phy_write(db->phy_dev, 0x1e, 0x2027);
	udelay(50);
	phy_write(db->phy_dev, 0x1f, 0x2010);
	udelay(50);
}
```

Make the following modification in the `emac_stop` function around line 1012 to restore the Ethernet LED state after the port is stopped.

```text
static int emac_stop(struct net_device *ndev)
{
	struct emac_board_info *db = netdev_priv(ndev);
	if(phy_read(db->phy_dev, 0x2) == 0x0000 && phy_read(db->phy_dev, 0x3 ) == 0x0128)
	{
		//modify YT8512 led state
		phy_write(db->phy_dev, 0x1e, 0x40c0);
		udelay(50);
		phy_write(db->phy_dev, 0x1f, 0x8000);
		udelay(50);
		phy_write(db->phy_dev, 0x1e, 0x40c3);
		udelay(50);
		phy_write(db->phy_dev, 0x1f, 0x8000);
		udelay(50);
	}
```

Modify around line 755 of `linux-3.10/drivers/net/phy/phy_device.c`.

```text
int genphy_config_aneg(struct phy_device *phydev)
{
        int result;
        int i=0;
        if (AUTONEG_ENABLE != phydev->autoneg)
                return genphy_setup_forced(phydev);

result = genphy_config_advert(phydev);
if(!strncmp(phydev->bus->name, "sun4i_mii_bus", 13))
{
while(! (phy_read(phydev, MII_BMSR) & BMSR_ANEGCOMPLETE))
{
if(i > 10)
break;
msleep(1);
i++;
}
}
```

With these modifications, YT8512 works properly with EMAC.

4. Yutai YT8512 100M PHY or YT8521 Gigabit PHY used with GMAC

Add the following changes around line 596 of `sunxi-gmac.c` to fix the Ethernet LED state and clock of YT8521, as well as the Ethernet LED state of YT8512 and disable PHY sleep.

```text
// YT8521
if(phy_read(phydev, 0x2) == 0 && phy_read(phydev, 0x3) == 282)
{
	//modify YT8521 led state
	phy_write(phydev, 0x1e, 0xa00e);
	phy_write(phydev, 0x1f, 0x70);
	phy_write(phydev, 0x1e, 0xa00d);
	phy_write(phydev, 0x1f, 0x670);
	//output 125M clk, increase txdelay
	phy_write(phydev, 0x1e, 0x27);
	phy_write(phydev, 0x1f, 0x2010);
	phy_write(phydev, 0x1e, 0xa012);
	phy_write(phydev, 0x1f, 0x68);
	phy_write(phydev, 0x1e, 0xa003);
 	phy_write(phydev, 0x1f, 0xfb);
}
if(phy_read(phydev, 0x2) == 0x0000 && phy_read(phydev, 0x3 ) == 0x0128)
{
	//modify YT8512 led state
	phy_write(phydev, 0x1e, 0x40c0);
	udelay(50);
	phy_write(phydev, 0x1f, 0x0c30);
	udelay(50);
	phy_write(phydev, 0x1e, 0x40c3);
	udelay(50);
	phy_write(phydev, 0x1f, 0x0330);
	udelay(50);
	//close sleep
	phy_write(phydev, 0x1e, 0x2027);
	udelay(50);
	phy_write(phydev, 0x1f, 0x2010);
	udelay(50);
}
```

After modification, both YT8512 as 100M GMAC and YT8521 as Gigabit GMAC work properly.

Solution 2 cannot be used together with Solution 4. In addition, the driver modification does not affect IP101 usage. After modification, compile and test according to the Build Manual.

**Note: We have placed the modified drivers and hardware documentation in the attachment for your reference. All the driver modifications above are based on the PHY chip datasheets; see the corresponding registers in those datasheets for details.**

## II. Generating Different MAC Addresses

### (I) Source Code Modification Method

1. EMAC calls a function to generate the MAC address; add the code at the red-box location below.

`lichee/linux-3.10/drivers/net/ethernet/allwinner/sun4i-emac.c`, around line 310.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-ethernet-interface/1719456849186_26b244a1_4626_48af_9a9f_2f8614bd3854.png)

```text
emac_mac_from_cpu_serial(ndev->dev_addr);
```

2. GMAC calls a function to generate the MAC address; add the code and header at the red-box location below.

`lichee/linux-3.10/drivers/net/ethernet/allwinner/sunxi-gmac.c`, around lines 11 and 967.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-ethernet-interface/1719456849426_f054143a_e598_4c70_985c_ec1eb4ecc34c.png)

```text
#include <linux/etherdevice.h>
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-ethernet-interface/1719456849619_cd62e4a5_a6dd_4a61_9083_a5364435ae39.png)

```text
gmac_mac_from_cpu_serial(ndev->dev_addr);
```

3. Encapsulate the function to be called at the path below and complete the headers.

`lichee/linux-3.10/include/linux/etherdevice.h`, around lines 27 and 164.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-ethernet-interface/1719456849827_496d85b8_fea0_45a5_ae96_3288c241a00d.png)

```text
#include <crypto/md5.h>
#include <linux/cryptohash.h>
#include <asm/system_info.h>
#include <linux/sunxi-sid.h>
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-ethernet-interface/1719456850034_97f1a2ae_2314_4975_909d_38b3be265e52.png)

```text
static inline int emac_mac_from_cpu_serial(u8 *eaddr)
{
	u32 inbuf[16]={0};
	u32 outbuf[4]={0};
	int ret;
	ret = sunxi_get_serial((u8 *)inbuf);
	printk("************Seria_forlinxl\t\t: %04x-----%08x-----%08x
",inbuf[2], inbuf[1], inbuf[0]);
	md5_transform(outbuf, inbuf);
	printk("************Serial_md5_output\t\t: %08x-----%08x-----%08x
",outbuf[0],outbuf[1],outbuf[2]);
	eaddr[0] = (outbuf[0] >> 24) & 0xfe;/* clear multicast bit */
	eaddr[1] = (outbuf[0] >> 16) | 0x02;/* set local assignment bit (IEEE802) */
	eaddr[2] = outbuf[0] >> 8;
	eaddr[3] = outbuf[0];
	eaddr[4] = outbuf[1] >> 24;
	eaddr[5] = outbuf[1] >> 16;

return 0;
}
static inline int gmac_mac_from_cpu_serial(u8 *gaddr)
{
u32 inbuf[16]={0};
u32 outbuf[4]={0};
int ret;
ret = sunxi_get_serial((u8 *)inbuf);
printk("************Seria_forlinxl\t\t: %04x-----%08x-----%08x
",inbuf[2], inbuf[1], inbuf[0]);
md5_transform(outbuf, inbuf);
printk("************Serial_md5_output\t\t: %08x-----%08x-----%08x
",outbuf[0],outbuf[1],outbuf[2]);
gaddr[0] = (outbuf[1] >> 8) & 0xfe;/* clear multicast bit */
gaddr[1] = outbuf[1] | 0x02;/* set local assignment bit (IEEE802) */
gaddr[2] = outbuf[2] >> 24;
gaddr[3] = outbuf[2] >> 16;
gaddr[4] = outbuf[2] >> 8;
gaddr[5] = outbuf[2];

return 0;
}
```

### (II) Boot Auto-Run Modification Method

The principle is to obtain the chip ID via `cat /sys/class/sunxi_info/sys_info`, compute its MD5 checksum, and take bitwise values as the MAC address.

Run the script `mac.sh` in `/autorun.sh` (Linux system) or `/etc/rc.local` (Desktop system). The script content is as follows.

```text
#!/bin/bash
serialnum=`cat /sys/class/sunxi_info/sys_info|grep "sunxi_chipid"|awk  '{print $3}'`
md5num=`echo -n $serialnum |md5sum |awk '{print $1}'`
eth0_mac=00: 14:${md5num: 8: 2}:${md5num: 6: 2}:${md5num: 4: 2}:${md5num: 2: 2}
ifconfig eth0 down
ifconfig eth0 hw ether $eth0_mac
ifconfig eth0 up
eth1_mac=00: 14:${md5num: 16: 2}:${md5num: 14: 2}:${md5num: 12: 2}:${md5num: 10: 2}
ifconfig eth1 down
ifconfig eth1 hw ether $eth1_mac
ifconfig eth1 up
```

## Attachments
