# OK1046A Ubuntu 18.04 Ethernet

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the LS1046 platform running Ubuntu 18.04. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/05/2022 | V1.0 | Initial Version |

## 1. Modifying the SerDes Configuration Scheme

Customers need different SerDes configuration schemes during LS1046 development. This document focuses on the software modifications.

Since the LS104x series development boards use the Reset Configuration Word (RCW) configuration method, customers can conveniently define pin functions, i.e., implement pin multiplexing (PinMUX).

The SerDes Module specific to the LS104x platform is also configured through the RCW to assign different functions to different SerDes channels. Taking the LS1046A as an example, the two configurable SerDes blocks are:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/OK1046A_Ubuntu18.04_Ethernet/1721975449529_ed2ec306_a89e_414f_885b_54f6e3cb0f00.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/OK1046A_Ubuntu18.04_Ethernet/1721975410147_9f322c8f_c0b7_4e01_91e5_933c00d44fbd.png)

However, many customers are still not familiar with the RCW configuration method, so this document takes an actual LS1046A requirement as an example to explain the modification procedure in detail for future customization reference.

Forlinx's OK1046A-C development board provides two SerDes configuration schemes: `1040_5559` and `1133_5559`. Corresponding to the functions in the table above, their SerDes functions are:

1040_5559:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/OK1046A_Ubuntu18.04_Ethernet/1721975533908_74841a28_9af7_46cd_b37b_dccc04a84f5d.png)

You can see one XFI for MAC9, one QSGMII for MAC6, MAC5, MAC10, and MAC1, plus three PCIe x1 interfaces.

1133_5559:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/OK1046A_Ubuntu18.04_Ethernet/1721975596632_96a31e09_0af0_44d5_9f17_314d686f4c7c.png)

You can see one XFI for MAC9, one XFI for MAC10, one SGMII for MAC5, one SGMII for MAC6, plus three PCIe x1 interfaces.

Now suppose a project requires five Ethernet ports: one RGMII port built into the SoM and four SGMII ports routed through SerDes. Neither of the two SerDes configurations provided by Forlinx meets this requirement. After consulting the SerDes configuration table, we find that `1333_5a59` meets the requirement:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/OK1046A_Ubuntu18.04_Ethernet/1721975646431_b9af15a9_e581_4ab5_972f_92414ae3c442.png)

Next, we will use this as an example for configuration changes.

First, let us summarize the PHY-to-MAC mapping in our project:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/OK1046A_Ubuntu18.04_Ethernet/1721975678982_0734fd2f_9f91_420a_b1b1_29faa41b2a61.png)

First, note the locations of the two RCW files for Forlinx OK1046A-C in the source tree:

flexbuild/packages/firmware/rcw/ls1046ardb/FORLINX/rcw_1800_qspiboot_1040_5559.rcw

flexbuild/packages/firmware/rcw/ls1046ardb/FORLINX/rcw_1800_qspiboot_1133_5559.rcw

For convenience, we will modify based on `rcw_1800_qspiboot_1133_5559.rcw`.

## **1.1 Modifying the RCW Configuration**

First change the RCW configuration to `1333_5a59` by modifying the values of `SRDS_PRTCL_S1` and `SRDS_PRTCL_S2`. Convert hexadecimal to decimal: `0x1333` is 4915 in decimal and `0x5a59` is 23129 in decimal.

```text

---a/flexbuild/packages/firmware/rcw/ls1046ardb/FORLINX/rcw_1800_qspiboot_1133_5559.rcw
+++b/flexbuild/packages/firmware/rcw/ls1046ardb/FORLINX/rcw_1800_qspiboot_1133_5559.rcw
@@ -69,8 +69,8 @@ SYS_PLL_RAT=7
MEM_PLL_RAT=21
CGA_PLL1_RAT=18
CGA_PLL2_RAT=16
-SRDS_PRTCL_S1=4403
-SRDS_PRTCL_S2=21849
+SRDS_PRTCL_S1=4915
+SRDS_PRTCL_S2=23129
SRDS_PLL_REF_CLK_SEL_S1=1
SRDS_PLL_REF_CLK_SEL_S2=0
SRDS_DIV_PEX_S1=1
@@ -88,7 +88,7 @@ SPI_EXT=1
SPI_BASE=2

```

## **1.2 Modifying the U-Boot Configuration**

First add the definitions of the required PHY addresses in the header file, located in the source tree at:

flexbuild/packages/firmware/u-boot/include/configs/ls1046ardb.h

```text

--- a/include/configs/ls1046ardb.h
+++ b/include/configs/ls1046ardb.h
@@ -179,7 +179,10 @@
#define RGMII_PHY1_ADDR                        0x1
#define RGMII_PHY2_ADDR                        0x2

-#define SGMII_PHY2_ADDR                        0x3
+#define SGMII_PHY1_ADDR                        0x2
+#define SGMII_PHY2_ADDR                        0x5
+#define SGMII_PHY3_ADDR                        0x3
+#define SGMII_PHY4_ADDR                        0x4

#define QSGMII_PORT1_PHY_ADDR          8
#define QSGMII_PORT2_PHY_ADDR          9

```

Location of the U-Boot network initialization code in the source tree:

flexbuild/packages/firmware/u-boot/board/freescale/ls1046ardb/eth.c

Now modify the network configuration section <u>(commenting out the MDIO bus applies only to modifications based on the C1 source; for C2/C3 source, changing SerDes does not require commenting it out)</u>

```text

--- a/board/freescale/ls1046ardb/eth.c
+++ b/board/freescale/ls1046ardb/eth.c
@@ -35,28 +35,33 @@ int board_eth_init(bd_t *bis)
/* Register the 1G MDIO bus */
fm_memac_mdio_init(bis, &dtsec_mdio_info);


+       /*
+       //comment out the definition of the 10G MDIO bus on the original base board
        tgec_mdio_info.regs =
                (struct memac_mdio_controller *)CONFIG_SYS_FM1_TGEC_MDIO_ADDR;
        tgec_mdio_info.name = DEFAULT_FM_TGEC_MDIO_NAME;
+       */


/* Register the 10G MDIO bus */
-       fm_memac_mdio_init(bis, &tgec_mdio_info);
+       //comment out the initialization of the 10G MDIO bus on the original base board
+       /*fm_memac_mdio_init(bis, &tgec_mdio_info);*/


/* Set the two on-board RGMII PHY address */
        fm_info_set_phy_address(FM1_DTSEC3, RGMII_PHY1_ADDR);
-       fm_info_set_phy_address(FM1_DTSEC4, RGMII_PHY2_ADDR);
+       //comment out the MAC-to-PHY binding of MAC4 RGMII on the original base board
+       //fm_info_set_phy_address(FM1_DTSEC4, RGMII_PHY2_ADDR);


/* Set the on-board AQ PHY address */
-       fm_info_set_phy_address(FM1_10GEC1, FM1_10GEC1_PHY_ADDR);
+       //comment out the MAC-to-PHY binding of the 10G port on the original base board
+       //fm_info_set_phy_address(FM1_10GEC1, FM1_10GEC1_PHY_ADDR);


        switch (srds_s1) {
+       //modify the SerDes SGMII network configuration
-       case 0x1133:
+       case 0x1333:
        /* Set the two on-board SGMII PHY address */
        //fm_info_set_phy_address(FM1_DTSEC5, SGMII_PHY1_ADDR);
        //disable MAC5 and bind MAC6 to its associated PHY address
-               fm_disable_port(FM1_DTSEC5);
-               fm_info_set_phy_address(FM1_DTSEC6, SGMII_PHY2_ADDR);
-               run_command("setenv serdes1 1133", 0);
+               fm_disable_port(FM1_DTSEC4);
+               //bind MAC10, MAC5, MAC6, and MAC2 to their associated PHY addresses
+               fm_info_set_phy_address(FM1_DTSEC10, SGMII_PHY1_ADDR);
+               fm_info_set_phy_address(FM1_DTSEC5, SGMII_PHY2_ADDR);
+               fm_info_set_phy_address(FM1_DTSEC6, SGMII_PHY3_ADDR);
+               fm_info_set_phy_address(FM1_DTSEC2, SGMII_PHY4_ADDR);
+               //set the environment variable serdes1 to 1333
+               run_command("setenv serdes1 1333", 0);
                break;
        case 0x1040:
                /* QSGMII on lane B, MAC 6/5/10/1 */
@@ -81,9 +86,11 @@ int board_eth_init(bd_t *bis)
                fm_info_set_mdio(i, dev);
        /* XFI on lane A, MAC 9 */
+       /*
+       //comment out the registration of MACs attached to the 10G MDIO bus on the original base board
        dev = miiphy_get_dev_by_name(DEFAULT_FM_TGEC_MDIO_NAME);
        fm_info_set_mdio(FM1_10GEC1, dev);
-
+       */
        cpu_eth_init(bis);
#endif

```

After this part is modified, the U-Boot network configuration code changes are complete.

## **1.3 Modifying the Device Tree**

**Note: When following these steps, refer to the actual device tree path in your source tree.**

First, note the device tree files corresponding to the two RCW configurations of Forlinx OK1046A-C in the source tree:

flexbuild/packages/linux/linux/arch/arm64/boot/dts/freescale/fsl-ls1046a-rdb-sdk-1040-5559.dts

flexbuild/packages/linux/linux/arch/arm64/boot/dts/freescale/fsl-ls1046a-rdb-sdk-1133-5559.dts

We can also modify based on `fsl-ls1046a-rdb-sdk-1133-5559.dts`. First modify the device tree Makefile to add compilation of the required DTS file.

```text

--- a/arch/arm64/boot/dts/freescale/Makefile
+++ b/arch/arm64/boot/dts/freescale/Makefile
@@ -14,6 +14,7 @@ dtb-$(CONFIG_ARCH_LAYERSCAPE) += fsl-ls1046a-qds-sdk.dtb
dtb-$(CONFIG_ARCH_LAYERSCAPE) += fsl-ls1046a-rdb.dtb
dtb-$(CONFIG_ARCH_LAYERSCAPE) += fsl-ls1046a-rdb-sdk.dtb
dtb-$(CONFIG_ARCH_LAYERSCAPE) += fsl-ls1046a-rdb-sdk-1133-5559.dtb
+dtb-$(CONFIG_ARCH_LAYERSCAPE) += fsl-ls1046a-rdb-sdk-1333-5a59.dtb
dtb-$(CONFIG_ARCH_LAYERSCAPE) += fsl-ls1046a-rdb-sdk-1040-5559.dtb
dtb-$(CONFIG_ARCH_LAYERSCAPE) += fsl-ls1046a-rdb-usdpaa-1133-5559.dtb
dtb-$(CONFIG_ARCH_LAYERSCAPE) += fsl-ls1046a-rdb-usdpaa-1040-5559.dtb

```

Next, copy and rename the DTS file by running the command

```text

cp flexbuild/packages/linux/linux/arch/arm64/boot/dts/freescale/fsl-ls1046a-rdb-sdk-1133-5559.dts 
   flexbuild/packages/linux/linux/arch/arm64/boot/dts/freescale/fsl-ls1046a-rdb-sdk-1333-5a59.dts

```

Now modify the `fsl-ls1046a-rdb-sdk-1333-5a59.dts` file

```text

--- arch/arm64/boot/dts/freescale/fsl-ls1046a-rdb-sdk-1333-5a59.dts
+++ arch/arm64/boot/dts/freescale/fsl-ls1046a-rdb-sdk-1333-5a59.dts
@@ -54,8 +54,9 @@
        };
        
+       /* enable MAC2 and register it as an sgmii interface with PHY address sgmii_phy4, i.e., 4 */
        ethernet@e2000 {
-               status = "disabled";
-       };
+               phy-handle = <&sgmii_phy4>;
+               phy-connection-type = "sgmii";
+       };


        ethernet@e4000 {
                phy-handle = <&rgmii_phy1>;
@@ -63,27 +64,26 @@
        };

        
+       /* disable MAC4 */
        ethernet@e6000 {
-               phy-handle = <&rgmii_phy2>;
-               phy-connection-type = "rgmii-txid";
+               status = "disabled";
        };

        
+       /* enable MAC5 and register it as an sgmii interface with PHY address sgmii_phy2, i.e., 5 */
         ethernet@e8000 {
-               status = "disabled";
-       };
+               phy-handle = <&sgmii_phy2>;
+               phy-connection-type = "sgmii";
+        };


+       /* enable MAC6 and register it as an sgmii interface with PHY address sgmii_phy3, i.e., 3 */
        ethernet@ea000 {
-               phy-handle = <&sgmii_phy2>;
+               phy-handle = <&sgmii_phy3>;
                phy-connection-type = "sgmii";
        };

        
+       /* disable MAC9, i.e., disable the 10G Ethernet port on the base board */
-       ethernet@f0000 { /* 10GEC1 */
-               phy-handle = <&aqr105_phy>;
-               phy-connection-type = "xgmii";
+       ethernet@f0000 {
+               status = "disabled";
        };

        
+       /* enable MAC10 and register it as an sgmii interface with PHY address sgmii_phy1, i.e., 2 */
-       ethernet@f2000 { /* 10GEC2 */
-               fixed-link = <0 1 1000 0 0>;
-               phy-connection-type = "xgmii";
+       ethernet@f2000 {
+               phy-handle = <&sgmii_phy1>;
+               phy-connection-type = "sgmii";
        };

        
        mdio@fc000 {
@@ -91,20 +91,21 @@
                     reg = <0x1>;
        };

        
+               /* modify the PHY address */
-               rgmii_phy2: ethernet-phy@2 {
-                       reg = <0x2>;
-               };
+               sgmii_phy1: ethernet-phy@2 {
+                        reg = <0x2>;
+               };

-               sgmii_phy2: ethernet-phy@3 {
-                       reg = <0x3>;
+               sgmii_phy2: ethernet-phy@5 {
+                       reg = <0x5>;
+
+               sgmii_phy3: ethernet-phy@3 {
+                        reg = <0x3>;
+                };
+
+               sgmii_phy4: ethernet-phy@4 {
+                        reg = <0x4>;
+                };
         };

         
+       /* disable the 10G MDIO */
-       mdio@fd000 {
-               aqr105_phy: ethernet-phy@0 {
-                       compatible = "ethernet-phy-ieee802.3-c45";
-                       reg = <0x0>;
-               };
         };
};


@@ -130,13 +131,15 @@
        ethernet@0 {
                status = "disabled";
        };
+       /*modify the dpaa configuration: disable MAC1, MAC4, and MAC9; enable MAC2, MAC3, MAC5, MAC6, and MAC10*/
-       ethernet@1 {
+       ethernet@3 {
                status = "disabled";
        };
-       ethernet@4 {
-               status = "disabled";
-       };
-
+       ethernet@8 {
+               status = "disabled";
+        };
        ethernet@9 {
                compatible = "fsl,dpa-ethernet";
                fsl,fman-mac = <&enet7>;

```

At this point, the device tree code changes are complete.

The complete modified device tree source is as follows:

```text

#include "fsl-ls1046a-rdb.dts"
#include "qoriq-qman-portals-sdk.dtsi"
#include "qoriq-bman-portals-sdk.dtsi"

&fman0 {
       ethernet@e0000 {
               status = "disabled";
       };
       
       ethernet@e2000 {
               phy-handle = <&sgmii_phy4>;
               phy-connection-type = "sgmii";
       };
       
       ethernet@e4000 {
               phy-handle = <&rgmii_phy1>;
               phy-connection-type = "rgmii-txid";
       };
       
      ethernet@e6000 {
               status = "disabled";
       };
       
      ethernet@e8000 {
               phy-handle = <&sgmii_phy2>;
               phy-connection-type = "sgmii";
       };
       
      ethernet@ea000 {
               phy-handle = <&sgmii_phy3>;
               phy-connection-type = "sgmii";
       };
       
      ethernet@f0000 {
               status = "disabled";
       };
       
      ethernet@f2000 {
               phy-handle = <&sgmii_phy1>;
               phy-connection-type = "sgmii";
       };
       
      mdio@fc000 {
               rgmii_phy1: ethernet-phy@1 {
                        reg = <0x1>;
               };
       
               sgmii_phy1: ethernet-phy@2 {
                        reg = <0x2>;
               };
       
               sgmii_phy2: ethernet-phy@5 {
                        reg = <0x5>;
               };
       
               sgmii_phy3: ethernet-phy@3 {
                        reg = <0x3>;
               };
       
                sgmii_phy4: ethernet-phy@4 {
                        reg = <0x4>;
               };
      };
};

&bman_fbpr {
       compatible = "fsl,bman-fbpr";
       alloc-ranges = <0 0 0x10000 0>;
};

&qman_fqd {
       compatible = "fsl,qman-fqd";
       alloc-ranges = <0 0 0x10000 0>;
};

&qman_pfdr {
       compatible = "fsl,qman-pfdr";
       alloc-ranges = <0 0 0x10000 0>;
};

&soc {
       #include "qoriq-dpaa-eth.dtsi"
       #include "qoriq-fman3-0-6oh.dtsi"
};

&fsldpaa {
         ethernet@0 {
                 status = "disabled";
         };
        ethernet@3 {
                 status = "disabled";
         };
        ethernet@8 {
                status = "disabled";
         };
         ethernet@9 {
                 compatible = "fsl,dpa-ethernet";
                 fsl,fman-mac = <&enet7>;
                 dma-coherent;
         };
};

&fman0 {
       compatible = "fsl,fman", "simple-bus";
};

```

## **1.4 Modifying the flex-build Tool**

Because we added a device tree file and changed the SerDes configuration in the RCW, the flex-build tool may encounter issues when creating the flashing image; corresponding changes are needed.

Mainly, U-Boot reads the `serdes1` environment variable to select which DTS file to load

The relevant file is located in the source tree at:

flexbuild/configs/board/ls1046ardb/manifest

Modify as follows:

```text

--- a/flexbuild/configs/board/ls1046ardb/manifest
+++ b/flexbuild/configs/board/ls1046ardb/manifest
@@ -39,7 +39,7 @@ securevalidate_enc="setenv secureboot_validate 'load \$devtype \$devnum:2 \$kern
securevalidate_dec="setenv secureboot_validate 'size \$devtype \$devnum:2 /Image;setexpr imgsize \$filesize - 0x30 ;echo Decapsulating linux image; setenv key_addr 0x87000000; mw \$key_addr $key_id_1;setexpr \$key_addr \$key_addr + 0x4; mw \$key_addr $key_id_2;setexpr \$key_addr \$key_addr + 0x4; mw \$key_addr key_id_3;setexpr \$key_addr \$key_addr + 0x4; mw \$key_addr $key_id_4; blob dec \$kernel_addr_r \$load_addr \$imgsize \$key_addr; cp.b \$load_addr \$kernel_addr_r \$filesize ;size \$devtype \$devnum:2 /fsl-ls1046a-rdb-sdk.dtb;setexpr imgsize \$filesize - 0x30 ;echo Decapsulating dtb image; blob dec \$fdt_addr_r \$load_addr \$imgsize \$key_addr; cp.b \$load_addr \$fdt_addr_r \$filesize ; '"
-distroboot='part uuid $devtype $devnum:3 partuuid3; setenv bootargs console=ttyS0,115200 earlycon=uart8250,mmio,0x21c0500 root=PARTUUID=$partuuid3 rw rootwait $othbootargs; if load $devtype $devnum:2 $load_addr /boot/uEnv.txt; then echo Importing environment from uEnv.txt ...; env import -t $load_addr $filesize; fi; load $devtype $devnum:2 $kernel_addr_r /boot/Image;load $devtype $devnum:2 $fdt_addr_r /boot/fsl-ls1046a-rdb-sdk-$serdes1-5559.dtb; env exists secureboot && echo validating secureboot && run secureboot_validate;booti $kernel_addr_r - $fdt_addr_r'
+distroboot='part uuid $devtype $devnum:3 partuuid3; setenv bootargs console=ttyS0,115200 earlycon=uart8250,mmio,0x21c0500 root=PARTUUID=$partuuid3 rw rootwait $othbootargs; if load $devtype $devnum:2 $load_addr /boot/uEnv.txt; then echo Importing environment from uEnv.txt ...; env import -t $load_addr $filesize; fi; load $devtype $devnum:2 $kernel_addr_r /boot/Image;load $devtype $devnum:2 $fdt_addr_r /boot/fsl-ls1046a-rdb-sdk-$serdes1-5a59.dtb; env exists secureboot && echo validating secureboot && run secureboot_validate;booti $kernel_addr_r - $fdt_addr_r'

```

The change above is from `fsl-ls1046a-rdb-sdk-$serdes1-5559.dtb` to `fsl-ls1046a-rdb-sdk-$serdes1-5a59.dtb`; please inspect it carefully.

Next, modify the flex-builder source code to copy the newly added DTB file into the generated image path

Relevant file: `flexbuild/tools/flex-builder`

Modify as follows:

```text

--- a/flexbuild/tools/flex-builder
+++ b/flexbuild/tools/flex-builder
@@ -459,7 +459,7 @@ gen_bootpart() {
if [ "$MACHINE" = "ls1046ardb" ]; then
cp $FBDIR/build/linux/linux/arm64/Image $FBDIR/build/images/boot
-       cp $FBDIR/build/linux/linux/arm64/fsl-ls1046a-rdb-sdk-1133-5559.dtb $FBDIR/build/images/boot
+       cp $FBDIR/build/linux/linux/arm64/fsl-ls1046a-rdb-sdk-1333-5a59.dtb $FBDIR/build/images/boot
cp $FBDIR/build/linux/linux/arm64/fsl-ls1046a-rdb-sdk-1040-5559.dtb $FBDIR/build/images/boot
cp $FBDIR/build/firmware/u-boot/ls1046ardb/ls1046ardb_boot.scr $FBDIR/build/images/boot
cp $FBDIR/build/firmware/u-boot/ls1046ardb/ls1046ardb_update.scr $FBDIR/build/images

```

At this point, all networking code changes are complete.

You can then build the system following the compilation chapter of the software manual and update the system via a USB flash drive.

## 2. Implementing a Router with Any WAN Port

## 2.1 Overview and Principle

To implement a router, first set up a bridge `br0` on the OK1046A-C development board to distribute IP addresses, then use any interface with Internet access as the WAN port to forward traffic. This test uses Wi-Fi, 4G/5G, and Ethernet as examples; detailed steps are given below. (Note: `udhcpd` is not installed by default on the development board; install it in advance with `apt-get install udhcpd` while connected to the Internet.)

## 2.2 Configuration Procedure

### 2.2.1 Setting Up the Bridge

#### 2.2.1.1 Creating the Bridge Interface with systemd

```text

root@localhost:~# vi /etc/systemd/network/br0.netdev
enter the following content：
[NetDev] 
Name=br0 
Kind=bridge

```

```text

root@localhost:~# vi /etc/systemd/network/br0.network
enter the following content：
[Match]
Name=br0
KernelCommandLine=!root=/dev/nfs
[Network]
Address=192.168.3.1/24

```

#### 2.2.1.2 Binding Ethernet Interfaces to br0

This test uses the C2 base board, so `fm1-mac2`, `fm1-mac3`, `fm1-mac4`, `fm1-mac5`, and `fm1-mac6` are added to `br0`, creating five corresponding `.network` files.

```text

root@localhost:~# vi /etc/systemd/network/fm1-mac2.network
root@localhost:~# vi /etc/systemd/network/fm1-mac3.network
root@localhost:~# vi /etc/systemd/network/fm1-mac4.network
root@localhost:~# vi /etc/systemd/network/fm1-mac5.network
root@localhost:~# vi /etc/systemd/network/fm1-mac6.network

```

The contents of each file are similar, but the `[Name=swp0]` property differs and must match the file name; taking `fm1-mac2.network` as an example:

```text

root@localhost:~# vi /etc/systemd/network/fm1-mac2.network
enter the following content：
[Match]
Name=fm1-mac2
KernelCommandLine=!root=/dev/nfs

[Network]
Bridge=br0

```

### 2.2.2 Configuring udhcpd

`udhcpd` is not installed by default on the development board; install it in advance with `apt-get install udhcpd` while connected to the Internet.

#### 2.2.2.1 Editing /etc/udhcpd.conf

Customize the IP pool, interface, DNS, router, and so on.

```text

root@localhost:~# vi /etc/udhcpd.conf
modify the following content：
# Sample udhcpd configuration file (/etc/udhcpd.conf)

# The start and end of the IP lease block

start           192.168.3.20    #default: 192.168.0.20
end             192.168.3.254   #default: 192.168.0.254

# The interface that udhcpd will use

interface       br0             #default: eth0
*
*
intermediate output omitted
*
*
# lines. The only option with a default is 'lease'.

#Examles
opt     dns     114.114.114.114 8.8.8.8
option  subnet  255.255.255.0
opt     router  192.168.3.1
opt     wins    192.168.3.10
option  dns     129.219.13.81   # appened to above DNS servers for a total of 3
option  domain  local
option  lease   864000          # 10 days of seconds


# Currently supported options, for more info, see options.c
#opt subnet
*
*
*wo'men'dao'd'j'w'do'i'j'j'do'w'j'o'ji'j'd'w'i

```

#### 2.2.2.2 Editing /etc/default/udhcpd

Change `DHCPD_ENABLED` to `yes`.

```text

root@localhost:~# vi /etc/default/udhcpd
modify the following content：
# Comment the following line to enable
DHCPD_ENABLED="yes"

# Options to pass to busybox' udhcpd.
#
# -S    Log to syslog
# -f    run in foreground

DHCPD_OPTS="-S"

```

#### 2.2.2.3 Enabling udhcpd.service

```text

root@localhost:~# systemctl start udhcpd.service
root@localhost:~# systemctl restart udhcpd.service
root@localhost:~# systemctl enable udhcpd.service
udhcpd.service is not a native service, redirecting to systemd-sysv-install.
Executing: /lib/systemd/systemd-sysv-install enable udhcpd
root@localhost:~# systemctl status udhcpd.service
● udhcpd.service - LSB: Start busybox udhcpd at boot time
   Loaded: loaded (/etc/init.d/udhcpd; generated)
   Active: active (exited) since Fri 2025-09-26 11:38:14 CST; 12s ago
     Docs: man:systemd-sysv-generator(8)
    Tasks: 0 (limit: 2226)
   CGroup: /system.slice/udhcpd.service

Sep 26 11:38:14 localhost systemd[1]: Starting LSB: Start busybox udhcpd at boot time...
Sep 26 11:38:14 localhost udhcpd[1748]: Starting very small Busybox based DHCP server: udhcpd.
Sep 26 11:38:14 localhost systemd[1]: Started LSB: Start busybox udhcpd at boot time.

```

Note: if the service reports that device br0 does not exist, reboot the board and restart the service. Make sure the service starts normally before performing the WAN forwarding setup in section 2.2.3.

#### 2.2.2.4 Common Errors

(Unable to find the lease file `udhcpd.leases`)

```text

root@localhost:/etc/systemd/network# systemctl status udhcpd.service
● udhcpd.service - LSB: Start busybox udhcpd at boot time
   Loaded: loaded (/etc/init.d/udhcpd; generated)
   Active: active (running) since Mon 2018-01-29 00:07:07 CST; 53s ago
     Docs: man:systemd-sysv-generator(8)
  Process: 5102 ExecStop=/etc/init.d/udhcpd stop (code=exited, status=0/SUCCESS)
  Process: 5106 ExecStart=/etc/init.d/udhcpd start (code=exited, status=0/SUCCESS)
    Tasks: 1 (limit: 2226)
   CGroup: /system.slice/udhcpd.service
           └─5110 /usr/sbin/udhcpd -S

Jan 29 00:07:07 localhost systemd[1]: Starting LSB: Start busybox udhcpd at boot time...
Jan 29 00:07:07 localhost udhcpd[5106]: Starting very small Busybox based DHCP server: udhcpd.
Jan 29 00:07:07 localhost systemd[1]: Started LSB: Start busybox udhcpd at boot time.
Jan 29 00:07:07 localhost udhcpd[5110]: started, v1.27.2
Jan 29 00:07:07 localhost udhcpd[5110]: can't open '/var/lib/misc/udhcpd.leases': No such file or directory

```

#### 2.2.2.5 Solution

(Manually create it in the `/var/lib/misc/` directory indicated in the message)

```text

root@localhost:/var/lib/misc# touch udhcpd.leases
root@localhost:/var/lib/misc# systemctl restart udhcpd.service
root@localhost:/var/lib/misc# systemctl status udhcpd.service
● udhcpd.service - LSB: Start busybox udhcpd at boot time
   Loaded: loaded (/etc/init.d/udhcpd; generated)
   Active: active (running) since Mon 2018-01-29 00:12:40 CST; 3s ago
     Docs: man:systemd-sysv-generator(8)
  Process: 5170 ExecStop=/etc/init.d/udhcpd stop (code=exited, status=0/SUCCESS)
  Process: 5174 ExecStart=/etc/init.d/udhcpd start (code=exited, status=0/SUCCESS)
    Tasks: 1 (limit: 2226)
   CGroup: /system.slice/udhcpd.service
           └─5110 /usr/sbin/udhcpd -S

Jan 29 00:12:40 localhost systemd[1]: Starting LSB: Start busybox udhcpd at boot time...
Jan 29 00:12:40 localhost udhcpd[5174]: Starting very small Busybox based DHCP server: /usr/sbin/udhcpd already running.
Jan 29 00:12:40 localhost udhcpd[5174]: udhcpd.
Jan 29 00:12:40 localhost systemd[1]: Started LSB: Start busybox udhcpd at boot time.

```

### 2.2.3 Setting Up WAN Forwarding

#### 2.2.3.1 Using Wi-Fi as the WAN Port

Use iptables rules to set the Wi-Fi interface `wlP1p1s0` as the WAN port for traffic forwarding

```text

root@localhost:~# ifconfig wlP1p1s0
wlP1p1s0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 192.168.41.197  netmask 255.255.255.0  broadcast 192.168.41.255
        inet6 fe80::2a7f:cfff:feca:5530  prefixlen 64  scopeid 0x20<link>
        ether 28:7f:cf:ca:55:30  txqueuelen 1000  (Ethernet)
        RX packets 110  bytes 11089 (11.0 KB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 221  bytes 29525 (29.5 KB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0

root@localhost:~# ping www.baidu.com -c 5 -I 192.168.41.197
PING www.a.shifen.com (220.181.111.232) from 192.168.41.197 : 56(84) bytes of data.
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=1 ttl=51 time=25.8 ms
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=2 ttl=51 time=33.9 ms
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=3 ttl=51 time=35.6 ms
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=4 ttl=51 time=24.3 ms
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=5 ttl=51 time=34.9 ms

--- www.a.shifen.com ping statistics ---
5 packets transmitted, 5 received, 0% packet loss, time 4006ms
rtt min/avg/max/mdev = 24.393/30.939/35.607/4.801 ms
root@localhost:~# iptables -t nat -A POSTROUTING -o wlP1p1s0 -j MASQUERADE
root@localhost:~# netfilter-persistent save
run-parts: executing /usr/share/netfilter-persistent/plugins.d/15-ip4tables save
run-parts: executing /usr/share/netfilter-persistent/plugins.d/25-ip6tables save
root@localhost:~# netfilter-persistent reload
run-parts: executing /usr/share/netfilter-persistent/plugins.d/15-ip4tables start
run-parts: executing /usr/share/netfilter-persistent/plugins.d/25-ip6tables start

```

Client test (here an OK1028A-C development board is used as the client):

```text

root@forlinx:~# cat /etc/network/interfaces.d/eno0
auto eno0
iface eno0 inet dhcp
root@forlinx:~# ifconfig eno0
eno0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 192.168.3.115  netmask 255.255.255.0  broadcast 192.168.3.255
        inet6 fe80::d868:2fff:fe73:61fd  prefixlen 64  scopeid 0x20<link>
        ether da:68:2f:73:61:fd  txqueuelen 1000  (Ethernet)
        RX packets 80  bytes 9649 (9.6 KB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 142  bytes 13195 (13.1 KB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0

root@forlinx:~# ping www.baidu.com -c 5 -I 192.168.3.115
PING www.a.shifen.com (220.181.111.1) from 192.168.3.115 : 56(84) bytes of data.
64 bytes from 220.181.111.1: icmp_seq=1 ttl=50 time=37.2 ms
64 bytes from 220.181.111.1: icmp_seq=2 ttl=50 time=32.0 ms
64 bytes from 220.181.111.1: icmp_seq=3 ttl=50 time=40.6 ms
64 bytes from 220.181.111.1: icmp_seq=4 ttl=50 time=40.6 ms
64 bytes from 220.181.111.1: icmp_seq=5 ttl=50 time=33.4 ms

--- www.a.shifen.com ping statistics ---
5 packets transmitted, 5 received, 0% packet loss, time 4006ms
rtt min/avg/max/mdev = 32.010/36.823/40.698/3.585 ms

```

#### 2.2.3.2 Using 4G/5G as the WAN Port

This uses the RM500U-CN module as a reference

```text

root@localhost:~# ifconfig usb0
usb0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 10.73.5.137  netmask 255.255.255.0  broadcast 10.73.5.255
        inet6 240e:440:5208:181c:fc07:43ff:feb7:f878  prefixlen 64  scopeid 0x0<global>
        inet6 fe80::fc07:43ff:feb7:f878  prefixlen 64  scopeid 0x20<link>
        inet6 240e:440:5208:181c:d880:f86f:fb48:87cb  prefixlen 64  scopeid 0x0<global>
        ether fe:07:43:b7:f8:78  txqueuelen 1000  (Ethernet)
        RX packets 89  bytes 10572 (10.5 KB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 136  bytes 15638 (15.6 KB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0

root@localhost:~# ping www.baidu.com -c 5 -I 10.73.5.137
PING www.baidu.com(240e:83:205:381:0:ff:b00f:96a2) from 240e:440:5208:181c:d880:f86f:fb48:87cb : 56 data bytes
64 bytes from 240e:83:205:381:0:ff:b00f:96a2: icmp_seq=1 ttl=53 time=27.7 ms
64 bytes from 240e:83:205:381:0:ff:b00f:96a2: icmp_seq=2 ttl=53 time=52.4 ms
64 bytes from 240e:83:205:381:0:ff:b00f:96a2: icmp_seq=3 ttl=53 time=27.5 ms
64 bytes from 240e:83:205:381:0:ff:b00f:96a2: icmp_seq=4 ttl=53 time=47.3 ms
64 bytes from 240e:83:205:381:0:ff:b00f:96a2: icmp_seq=5 ttl=53 time=47.5 ms

--- www.baidu.com ping statistics ---
5 packets transmitted, 5 received, 0% packet loss, time 4005ms
rtt min/avg/max/mdev = 27.555/40.534/52.460/10.663 ms

root@localhost:~# iptables -t nat -A POSTROUTING -o usb0 -j MASQUERADE
root@localhost:~# netfilter-persistent save
run-parts: executing /usr/share/netfilter-persistent/plugins.d/15-ip4tables save
run-parts: executing /usr/share/netfilter-persistent/plugins.d/25-ip6tables save
root@localhost:~# netfilter-persistent reload
run-parts: executing /usr/share/netfilter-persistent/plugins.d/15-ip4tables start
run-parts: executing /usr/share/netfilter-persistent/plugins.d/25-ip6tables start

```

Client test (here an OK1028A-C development board is used as the client):

```text

root@forlinx:~# ifconfig eno0
eno0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 192.168.3.67  netmask 255.255.255.0  broadcast 192.168.3.255
        inet6 fe80::e869:c3ff:fe41:684c  prefixlen 64  scopeid 0x20<link>
        ether ea:69:c3:41:68:4c  txqueuelen 1000  (Ethernet)
        RX packets 104  bytes 13734 (13.7 KB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 103  bytes 10830 (10.8 KB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0

root@forlinx:~# ping www.baidu.com -c 5 -I 192.168.3.67
PING www.a.shifen.com (220.181.111.1) from 192.168.3.67 : 56(84) bytes of data.
64 bytes from 220.181.111.1: icmp_seq=1 ttl=50 time=43.1 ms
64 bytes from 220.181.111.1: icmp_seq=2 ttl=50 time=33.3 ms
64 bytes from 220.181.111.1: icmp_seq=3 ttl=50 time=51.7 ms
64 bytes from 220.181.111.1: icmp_seq=4 ttl=50 time=49.7 ms
64 bytes from 220.181.111.1: icmp_seq=5 ttl=50 time=47.7 ms

--- www.a.shifen.com ping statistics ---
5 packets transmitted, 5 received, 0% packet loss, time 4015ms
rtt min/avg/max/mdev = 33.303/45.157/51.781/6.578 ms

```

#### 2.2.3.3 Using an Ethernet Port as the WAN Port

Separate one of the Ethernet ports that was previously bridged, assign it a static IP to connect to the external network, and use `fm1-mac3` as an example.

Static IP configuration: [https://forlinx-book.yuque.com/okypkp/ok1046/clo7fm3tggvyykxw#0LlS1](https://forlinx-book.yuque.com/okypkp/ok1046/clo7fm3tggvyykxw#0LlS1)

```text

root@localhost:~# ifconfig fm1-mac3
fm1-mac3: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 172.20.2.103  netmask 255.255.255.0  broadcast 172.20.2.255
        inet6 fe80::cc0d:26ff:fedc:13f1  prefixlen 64  scopeid 0x20<link>
        ether ce:0d:26:dc:13:f1  txqueuelen 1000  (Ethernet)
        RX packets 57371  bytes 13929806 (13.9 MB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 322  bytes 39506 (39.5 KB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0
        device memory 0x1ae4000-1ae4fff

root@localhost:~# ping www.baidu.com -c 5 -I fm1-mac3
PING www.a.shifen.com (220.181.111.232) from 172.20.2.103 fm1-mac3: 56(84) bytes of data.
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=1 ttl=53 time=12.1 ms
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=2 ttl=53 time=11.3 ms
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=3 ttl=53 time=11.7 ms
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=4 ttl=53 time=11.3 ms
64 bytes from 220.181.111.232 (220.181.111.232): icmp_seq=5 ttl=53 time=13.2 ms

--- www.a.shifen.com ping statistics ---
5 packets transmitted, 5 received, 0% packet loss, time 4006ms
rtt min/avg/max/mdev = 11.362/11.984/13.209/0.681 ms
root@localhost:~# iptables -t nat -A POSTROUTING -o fm1-mac3 -j MASQUERADE
root@localhost:~# netfilter-persistent save
run-parts: executing /usr/share/netfilter-persistent/plugins.d/15-ip4tables save
run-parts: executing /usr/share/netfilter-persistent/plugins.d/25-ip6tables save
root@localhost:~# netfilter-persistent reload
run-parts: executing /usr/share/netfilter-persistent/plugins.d/15-ip4tables start
run-parts: executing /usr/share/netfilter-persistent/plugins.d/25-ip6tables start

```

Client test (here an OK1028A-C development board is used as the client):

```text

root@forlinx:~# ifconfig eno0
eno0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 192.168.3.67  netmask 255.255.255.0  broadcast 192.168.3.255
        inet6 fe80::e869:c3ff:fe41:684c  prefixlen 64  scopeid 0x20<link>
        ether ea:69:c3:41:68:4c  txqueuelen 1000  (Ethernet)
        RX packets 66  bytes 9022 (9.0 KB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 58  bytes 6867 (6.8 KB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0

root@forlinx:~# ping www.baidu.com -c 5 -I eno0
PING www.a.shifen.com (220.181.111.232) from 192.168.3.67 eno0: 56(84) bytes of data.
64 bytes from 220.181.111.232: icmp_seq=1 ttl=52 time=11.9 ms
64 bytes from 220.181.111.232: icmp_seq=2 ttl=52 time=11.4 ms
64 bytes from 220.181.111.232: icmp_seq=3 ttl=52 time=11.7 ms
64 bytes from 220.181.111.232: icmp_seq=4 ttl=52 time=12.3 ms
64 bytes from 220.181.111.232: icmp_seq=5 ttl=52 time=13.0 ms

--- www.a.shifen.com ping statistics ---
5 packets transmitted, 5 received, 0% packet loss, time 4005ms
rtt min/avg/max/mdev = 11.490/12.112/13.067/0.568 ms

```

## 2.3 Usage Notes

It is not recommended to test a second WAN port immediately after one WAN port passes; configuring different WAN forwarding modes consecutively may corrupt the iptables rule table. If rules are corrupted or the client test fails, you can reset with the commands below, but a reset is not guaranteed to work every time. Therefore, use only one WAN port mode for verification.

```text

# 1. flush all rules (including filter, nat, and mangle tables)
iptables -F           # flush the filter table
iptables -t nat -F    # flush the nat table
iptables -t mangle -F # flush the mangle table

# 2. delete all custom chains
iptables -X           # delete custom chains in the filter table
iptables -t nat -X    # delete custom chains in the nat table
iptables -t mangle -X # delete custom chains in the mangle table

# 3. reset all counters
iptables -Z

# 4. set the default policy to ACCEPT (to avoid blocking connections after flushing)
iptables -P INPUT ACCEPT
iptables -P FORWARD ACCEPT
iptables -P OUTPUT ACCEPT

```
