# OK1043A Ubuntu 18.04 Ethernet

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the LS1043 platform running Ubuntu 18.04. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/05/2022 | V1.0 | Initial Version |

## 1. Modifying the SerDes Configuration Scheme

This method uses an additional Ethernet port requirement on the 1043 platform as an example to show how to configure networking in the RCW, U-Boot, and device tree.
Forlinx's OK1043A-C3 uses SerDes configuration `1455`, as shown in the table below:

|    SRDS_PRTCL_S1   RCW[128:143]    | A   SD1_RX0_P/N   SD1_TX0_P/N    | B   SD1_RX1_P/N   SD1_TX1P/N    | C   SD1_RX2_P/N   SD1_TX2_P/N    | D   SD1_RX3_P/N   SD1_TX3_P/N    | PLL Mapping    |
| --- | --- | --- | --- | --- | --- |
| 1455    | XFI.m9    | QS.m1,2,5,6    | PCIe#2(x1)    | PCIe#3(x1)    | 1222    |

You can see one XFI for MAC9, QSGMII for MAC1, MAC2, MAC5, and MAC6, and two PCIe x1 interfaces. In addition, the SoM provides two native RGMII ports.
Now suppose a project requires changing the 10G XFI port to a 1G SGMII port. According to the SerDes configuration table, scheme `3455` meets this requirement:

|    SRDS_PRTCL_S1   RCW[128:143]    | A   SD1_RX0_P/N   SD1_TX0_P/N    | B   SD1_RX1_P/N   SD1_TX1P/N    | C   SD1_RX2_P/N   SD1_TX2_P/N    | D   SD1_RX3_P/N   SD1_TX3_P/N    | PLL Mapping    |
| --- | --- | --- | --- | --- | --- |
| 3455    | Sg.m9    | QS.m1,2,5,6    | PCIe#2(x1)    | PCIe#3(x1)    | 1222    |

We will use this as an example for the configuration changes. First, summarize the PHY-to-MAC mapping in the project:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1043a-ubuntu18-04-ethernet/1721380038283_4c2be65e_647c_4c8a_816c_ace6c24e24a6.webp)

Overall approach: modify the RCW configuration, U-Boot, and the device tree in order, then build and flash.

## 1.1 Modifying the RCW Configuration

RCW source path:

OK10xx-linux-fs/flexbuild/packages/firmware/rcw/ls1043ardb/RR_FQPP_1455/rcw_1600_qspiboot.rcw

Modify the values of `SRDS_PRTCL_S1` and `SRDS_PLL_REF_CLK_SEL_S1` respectively. Convert hexadecimal to decimal: for example, `0x3455` is 13397 in decimal.

```text

CGA_PLL1_RAT=16
CGA_PLL2_RAT=10
-SRDS_PRTCl_S1=5205
+SRDS_PRTCL_S1=13397
FM1_MAC_RAT=1
-SRDS_PLL_REF_CLK_SEL_S1=2
+SRDS_PLL_REF_CLK_SEL_S1=0
SRDS_DIV_PEX=1

```

## 1.2 Modifying the U-Boot Network Initialization Code

First add the required PHY definition in the header file, located in the source tree at:

OK10xx-linux-fs/flexbuild/packages/firmware/OK10xx-linux-uboot/include/configs/ls1043ardb.h

```text

#define RGMII_PHY1_ADDR 0x1
#define RGMII_PHY2_ADDR 0x2
+#define SGMII_PHY1_ADDR 0x3

#define QSGMII_PORT1_PHY_ADDR 8
#define QSGMII_PORT2_PHY_ADDR 9
#define QSGMII_PORT3_PHY_ADDR 10
#define QSGMII_PORT4_PHY_ADDR 11

-#define FM1_10GEC1_PHY_ADDR 0

```

Location of the U-Boot network initialization code in the source tree:

OK10xx-linux-fs/flexbuild/packages/firmware/OK10xx-linux-uboot/board/freescale/ls1043ardb/eth.c

Now modify the network configuration section:

```text

int board_eth_init(bd_t *bis)
{
#ifdef CONFIG_FMAN_ENET
int i;
struct memac_mdio_info dtsec_mdio_info;
struct memac_mdio_info tgec_mdio_info;
struct mii_dev *dev;
u32 srds_s1;
struct ccsr_gur *gur = (void *)(CONFIG_SYS_FSL_GUTS_ADDR);

srds_s1 = in_be32(&gur->rcwsr[4]) &
FSL_CHASSIS2_RCWSR4_SRDS1_PRTCL_MASK;
srds_s1 >>= FSL_CHASSIS2_RCWSR4_SRDS1_PRTCL_SHIFT;

dtsec_mdio_info.regs= (structmemac_mdio_controller*)CONFIG_SYS_FM1_DTSEC_MDIO_ADDR;

dtsec_mdio_info.name = DEFAULT_FM_MDIO_NAME;

/* Register the 1G MDIO bus */
fm_memac_mdio_init(bis, &dtsec_mdio_info);


//comment out the definition of the 10G MDIO bus on the original base board 
+/* 
tgec_ mdio_info.regs =
(struct memac_mdio_controller*)CONFIG_SYS_FM1_TGEC_MDIO_ADDR;
tgec_mdio_info.name = DEFAULT_FM_TGEC_MDIO_NAME;
+ */

+ //comment out the initialization of 10G Ethernet on the original base board 
/* Register the 10G MDIO bus */
+ // fm_memac_mdio_init(bis, &tgec_mdio_info);

/* Set the two on-board RGMII PHY address */
fm_info_set_phy_address(FM1_DTSEC3, RGMII_PHY1_ADDR);
fm_info_set_phy_address(FM1_DTSEC4, RGMII_PHY2_ADDR);

/* QSGMII on lane B, MAC 1/2/5/6 */
fm_info_set_phy_address(FM1_DTSEC1, QSGMII_PORT1_PHY_ADDR);
fm_info_set_phy_address(FM1_DTSEC2, QSGMII_PORT2_PHY_ADDR);
fm_info_set_phy_address(FM1_DTSEC5, QSGMII_PORT3_PHY_ADDR);
fm_info_set_phy_address(FM1_DTSEC6, QSGMII_PORT4_PHY_ADDR);

//add the SGMII MAC-to-PHY address binding 
+ /*SGMII 0n lane A MAC 9*/
+ fm_info_set_phy_address(FM1_DTSEC9, SGMII_PHY1_ADDR);

switch (srds_s1) {
- case 0x1455:
+ case 0x3455:
break;
default:
printf("Invalid SerDes protocol 0x%x for LS1043ARDB\n",
srds_s1);
break;
}

dev = miiphy_get_dev_by_name(DEFAULT_FM_MDIO_NAME);
for (i = FM1_DTSEC1; i < FM1_DTSEC1 + CONFIG_SYS_NUM_FM1_DTSEC; i++)
fm_info_set_mdio(i, dev);

//comment out the registration of MACs attached to the 10G MDIO bus on the original base board
/* XFI on lane A, MAC 9 */
+/* 
fm_info_set_phy_address(FM1_10GEC1, FM1_10GEC1_PHY_ADDR);
dev = miiphy_get_dev_by_name(DEFAULT_FM_TGEC_MDIO_NAME);
fm_info_set_mdio(FM1_10GEC1, dev); 
+*/ 

cpu_eth_init(bis);
#endif

return pci_eth_init(bis);
}

```

## 1.3 Modifying the Device Tree

Device tree path:

OK10xx-linux-fs/flexbuild/packages/linux/OK10xx-linux-kernel/arch/arm64/boot/dts/freescale/fsl-ls1043a-rdb.dts

Make the following changes:

```text

&fman0 {
        ethernet@e0000 {
                phy-handle = <&qsgmii_phy1>;
                phy-connection-type = "qsgmii";
        };

        ethernet@e2000 {
                phy-handle = <&qsgmii_phy2>;
                phy-connection-type = "qsgmii";
        };

        ethernet@e4000 {
                phy-handle = <&rgmii_phy1>;
                phy-connection-type = "rgmii-txid";
        };

        ethernet@e6000 {
                phy-handle = <&rgmii_phy2>;
                phy-connection-type = "rgmii-txid";
        };

        ethernet@e8000 {
                phy-handle = <&qsgmii_phy3>;
                phy-connection-type = "qsgmii";
        };

        ethernet@ea000 {
                phy-handle = <&qsgmii_phy4>;
                phy-connection-type = "qsgmii";
        };
       //disable 10G Ethernet
-       //ethernet@f0000 { /* 10GEC1 */
-       //      phy-handle = <&aqr105_phy>;
-       //      phy-connection-type = "xgmii";
-       //};

//enable MAC9 and register it as an SGMII interface
 +     ethernet@f0000 {
 +                phy-handle = <&sgmii_phy1>;
 +               phy-connection-type = "sgmii";
 +      };

  mdio@fc000 {
                rgmii_phy1: ethernet-phy@1 {
                        reg = <0x1>;
                };

                rgmii_phy2: ethernet-phy@2 {
                        reg = <0x2>;
                };

                qsgmii_phy1: ethernet-phy@8 {
                        reg = <0x8>;
                };

                qsgmii_phy2: ethernet-phy@9 {
                        reg = <0x9>;
                };

                qsgmii_phy3: ethernet-phy@a {
                        reg = <0xa>;
                };

                qsgmii_phy4: ethernet-phy@b {
                        reg = <0xb>;
                };
//add the SGMII PHY address
+                sgmii_phy1:ethernet-phy@3{
+                       reg = <0x3>;
+              };
        };
//disable the 10G MDIO
+ /*      mdio@fd000 {
                aqr105_phy: ethernet-phy@0 {
                        compatible = "ethernet-phy-ieee802.3-c45";
                        reg = <0x0>;
                };
        };
+ */
};

```

## 1.4 Modifying the SerDes Configuration Table

SerDes configuration source path:

OK10xx-linux-fs/flexbuild/packages/firmware/OK10xx-linux-uboot/arch/arm/cpu/armv8/fsl-layerscape/ls1043a_serdes.c

Modify as follows:

```text

static struct serdes_config serdes1_cfg_tbl[] = {
/* SerDes 1 */
{0x1555, {XFI_FM1_MAC9, PCIE1, PCIE2, PCIE3} },
{0x2555, {SGMII_2500_FM1_DTSEC9, PCIE1, PCIE2, PCIE3} },
{0x4555, {QSGMII_FM1_A, PCIE1, PCIE2, PCIE3} },
{0x4558, {QSGMII_FM1_A, PCIE1, PCIE2, SATA1} },
{0x1355, {XFI_FM1_MAC9, SGMII_FM1_DTSEC2, PCIE2, PCIE3} },
{0x2355, {SGMII_2500_FM1_DTSEC9, SGMII_FM1_DTSEC2, PCIE2, PCIE3} },
{0x3335, {SGMII_FM1_DTSEC9, SGMII_FM1_DTSEC2, SGMII_FM1_DTSEC5,
PCIE3} },
{0x3355, {SGMII_FM1_DTSEC9, SGMII_FM1_DTSEC2, PCIE2, PCIE3} },
{0x3358, {SGMII_FM1_DTSEC9, SGMII_FM1_DTSEC2, PCIE2, SATA1} },
{0x3555, {SGMII_FM1_DTSEC9, PCIE1, PCIE2, PCIE3} },
{0x3558, {SGMII_FM1_DTSEC9, PCIE1, PCIE2, SATA1} },
{0x7000, {PCIE1, PCIE1, PCIE1, PCIE1} },
{0x9998, {PCIE1, PCIE2, PCIE3, SATA1} },
{0x6058, {PCIE1, PCIE1, PCIE2, SATA1} },
{0x1455, {XFI_FM1_MAC9, QSGMII_FM1_A, PCIE2, PCIE3} },
{0x2455, {SGMII_2500_FM1_DTSEC9, QSGMII_FM1_A, PCIE2, PCIE3} },
{0x2255, {SGMII_2500_FM1_DTSEC9, SGMII_2500_FM1_DTSEC2, PCIE2, PCIE3} },
{0x3333, {SGMII_FM1_DTSEC9, SGMII_FM1_DTSEC2, SGMII_FM1_DTSEC5,
SGMII_FM1_DTSEC6} },
+ {0x3455,{SGMII_FM1_DTSEC9,QSGMII_FM1_A, PCIE2, PCIE3} },
{}
};

```

At this point, all networking code changes are complete. You can then perform a full build following the compilation chapter of the software manual and update the system via a USB flash drive.

## 2. Changing Ethernet Interface Names

This section uses renaming `fm1-mac1` to `eth1` on the development board as an example.
Configuration file path: `/etc/udev/rules.d/72-fsl-dpaa-persistent-networking.rules`

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1043a-ubuntu18-04-ethernet/1721965699943_7faa8929_09d4_45d5_a663_032be4328e21.png)

Save the changes, exit, and reboot; check the interface names to confirm the change took effect:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1043a-ubuntu18-04-ethernet/1721965655744_1f973c42_61d1_4bda_b4bf_aac5cb18fcfa.png)

Interface names before modification:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok1043a-ubuntu18-04-ethernet/1721965732111_ea7b11de_5a15_48b0_be4b_faa9d540c8a0.png)
