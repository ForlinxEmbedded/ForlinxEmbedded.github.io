# OK1028A-C Ubuntu 18.04 Ethernet Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the OK1028A-C platform running Ubuntu 18.04, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 17/05/2022 | V1.0 | Initial Version |

## 1. Using the RGMII Ethernet Interface Design Scheme

## 1.1 Hardware Design Reference

### 1.1.1 Overview

The LS1028 SoM supports up to six Ethernet ports: four are routed through QSGMII and expanded by the Switch integrated in the LS1028 SoM, one is routed through SGMII, and the last one is RGMII whose pins are multiplexed as audio by default. To use the RGMII interface, the software must be reconfigured. This document describes the hardware reference design for using the RGMII interface on LS1028.

### 1.1.2 SoM Pin Assignment

The pins used for the RGMII Ethernet interface on the LS1028 SoM are as follows:

| Pin No. | RGMII Signal | SoM Pin Name |
| --- | --- | --- |
| L36 | CLK125 | AK2_EC1_GTX_CLK125 |
| L38 | RXD3 | AE1_EC1_RXD3 |
| L40 | RXD2 | AE3_EC1_RXD2 |
| L42 | RXD1 | AF2_EC1_RXD1 |
| L44 | RXD0 | AG1_EC1_RXD0 |
| L46 | RX_DV | AH2_EC1_RX_DV |
| L50 | RX_CLK | AD2_EC1_RX_CLK |
| L52 | TX_EN | AJ3_EC1_TX_EN |
| L54 | TX_CLK | AH4_EC1_GTX_CLK |
| L56 | TXD0 | AF6_EC1_TXD0 |
| L58 | TXD1 | AF4_EC1_TXD1 |
| L60 | TXD2 | AD4_EC1_TXD2 |
| L62 | TXD3 | AG5_EC1_TXD3 |
| L64 | MDC | AK6_EMI1_MDC |
| L66 | MDIO | AK4_EMI1_MDIO |

Here, `L` denotes the left-side connector of the SoM.

### 1.1.3 Reference Schematic

The RGMII interface connects to an external Gigabit PHY; taking YT8521S as an example, the reference schematic is shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722062051782-16c35404-a67c-4695-9d2e-5fd86007fa47.png)

Note: On the LS1028 platform, when using an RGMII Ethernet port, the SoM CLK125 pin must be connected to the PHY CLK_OUT pin; otherwise the network will not work.

### 1.1.4 PCB Design Considerations

Precautions for PCB layout:

1. YT8521S has strict power supply requirements; a 4-layer PCB design is strongly recommended;

2. Pin 32 of YT8521S is the PWM output of the internal DC/DC converter. During layout, place the inductor close to the chip to minimize the power loop area;

3. Ensure the integrity of the reference plane for YT8521S and its associated circuitry;

4. Place the series matching resistors on data and clock lines close to the SoM at the transmit end and close to the PHY at the receive end;

5. It is recommended to control the YT8521S reset signal with an IO pin to facilitate later debugging;

6. During PCB layout, place the crystal close to the PHY and do not route traces underneath it;

7. Place power decoupling capacitors as close to the chip pins as possible;

8. During power-on reset, the PHY reads external strapping levels to determine its configuration, including operating mode and PHY address. Refer to the schematic for this part of the circuit.

## 1.2 Software Design Reference

The software changes below register device nodes based on Forlinx's existing configuration to illustrate the RGMII software modification scheme. Note that native RGMII is not enabled on the Forlinx base board: the relevant pins are used for audio signals by default, so using them for RGMII disables the audio function.

### 1.2.1 Modifying the RCW

RCW path: `OK1028-linux-fs/packages/firmware/rcw/ls1028ardb/R_SQPP_0x85bb/rcw_1500_gpu600.rcw`

```text

GTX_CLK125_PMUX=0
EC1_SAI3_6_PMUX=0
EC1_SAI4_5_PMUX=0

```

### 1.2.2 Modifying the U-Boot Device Tree

Device tree path: `OK1028-linux-fs/packages/firmware/u-boot/arch/arm/dts/fsl-ls1028a-rdb.dts`

This example uses an actual PHY address of 6; configure it according to the PHY address on your custom base board.

```text

&enetc0 {
status = "okay";
phy-mode = "sgmii";
phy-handle = <&rdb_phy0>;
};

+&enetc1 {
+        status = "okay";
+        phy-mode = "rgmii";
+        phy-handle = <&rgm_phy0>;
+};
ðsw_ports {
port@0 {
status = "okay";
phy-mode = "qsgmii";
phy-handle = <&sw_phy0>;
};
port@1 {
status = "okay";
phy-mode = "qsgmii";
phy-handle = <&sw_phy1>;
};
port@2 {
status = "okay";
phy-mode = "qsgmii";
phy-handle = <&sw_phy2>;
};
port@3 {
status = "okay";
phy-mode = "qsgmii";
phy-handle = <&sw_phy3>;
};
};

&mdio0 {
status = "okay";
+         rgm_phy0: phy@6 {
+                reg = <6>;
+        };

rdb_phy0: phy@2 {
reg = <2>;
};

sw_phy0: phy@8 {
reg = <0x08>;
};
sw_phy1: phy@9 {
reg = <0x09>;
};
sw_phy2: phy@a {
reg = <0x0a>;
};
sw_phy3: phy@b {
reg = <0x0b>;
};
};

```

### 1.2.3 Modifying the Kernel Device Tree

Kernel device tree path: `OK1028-linux-fs/packages/linux/linux/arch/arm64/boot/dts/freescale/OK1028A-C.dts`

```text

&enetc_port0 {
phy-handle = <&sgmii_phy0>;
phy-connection-type = "sgmii";
mdio {
#address-cells = <1>;
#size-cells = <0>;
sgmii_phy0: ethernet-phy@2 {
reg = <0x2>;
};
};
};

+&enetc_port1 {
+       phy-handle = <&rgmii_phy0>;
+        phy-connection-type = "rgmii";
+        mdio {
+                #address-cells = <1>;
+                #size-cells = <0>;
+                rgmii_phy0: ethernet-phy@6 {
+                        reg = <0x6>;
+                };
+        };
+};

```

## 2. Modifying the SerDes Configuration Scheme

The LS1028 development board uses the Reset Configuration Word (RCW) configuration method, which allows customers to conveniently define pin functions, i.e., implement pin multiplexing.

The SerDes Module specific to the LS1028 platform is also configured through the RCW to assign different functions to different SerDes channels. LS1028 has one SerDes block.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722062361105-96ae28d0-1eaa-4870-9cd3-f6857908663e.png)

## **2.1 Project Requirement**

The current SerDes mode of LS1028 is `8 5 B E`: one SGMII, four QSGMII, one PCIe, and one SATA.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722062384051-5985c9de-542c-42a2-ace3-810c5949adea.png)

A project requires two SGMII lanes. According to the CPU manual, mode `99BB` meets this requirement.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722062405568-7ac62567-7544-422b-8e61-a4bde66aea43.png)

## **2.2 Software Modification**

### 2.2.1 Modifying the RCW

Location of the LS1028 RCW configuration file in the source tree:

OK1028-linux-fs/packages/firmware/rcw/ls1028ardb/R_SQPP_0x85bb/rcw_1500_gpu600.rcw

Change the RCW configuration to `99BB` by modifying the values of `SRDS_PRTCL_S1_L0`, `L1`, `L2`, and `L3`. Convert hexadecimal to decimal; for `99BB`, the decimal values are 9, 9, 11, 11.

```text

SRDS_PRTCL_S1_L0=9
SRDS_PRTCL_S1_L1=9
SRDS_PRTCL_S1_L2=11
SRDS_PRTCL_S1_L3=11

```

### 2.2.2 Modifying the U-Boot Device Tree

This example uses actual SGMII PHY addresses SGMII0: 1 and SGMII1: 2; modify them according to the physical addresses of the PHY chips in your schematic.

U-Boot device tree path: `OK1028-linux-fs/packages/firmware/u-boot/arch/arm/dts/fsl-ls1028a-rdb.dts`

```text

&enetc0 {
-       status = "okay";
-       phy-mode = "sgmii";
-       phy-handle = <&rdb_phy0>;
+       status = "disabled";
};

ðsw_ports {
port@0 {
status = "okay";
-               phy-mode = "qsgmii";
+               phy-mode = "sgmii";
phy-handle = <&sw_phy0>;
};
port@1 {
status = "okay";
-               phy-mode = "qsgmii";
+               phy-mode = "sgmii";
phy-handle = <&sw_phy1>;
};
-       port@2 {
-                status = "okay";
-               phy-mode = "qsgmii";
-                phy-handle = <&sw_phy2>;
-        };
-        port@3 {
-                status = "okay";
-               phy-mode = "qsgmii";
-               phy-mode = "sgmii";
-                phy-handle = <&sw_phy3>;
-        };
};

&mdio0 {
status = "okay";
-       rdb_phy0: phy@2 {
-               reg = <2>;
-       };

-       sw_phy0: phy@8 {
-               reg = <0x08>;
+       sw_phy0: phy@1 {
+               reg = <0x01>;
};
-       sw_phy1: phy@9 {
-               reg = <0x09>;
+       sw_phy1: phy@2 {
+               reg = <0x02>;
};
-       sw_phy2: phy@a {
-               reg = <0x0a>;
};
-       sw_phy3: phy@b {
-               reg = <0x0b>;

};
};

```

### 2.2.3 Modifying the Kernel Device Tree

Kernel device tree path: `OK1028-linux-fs/packages/linux/linux/arch/arm64/boot/dts/freescale/OK1028A-C.dts`

```text

-&enetc_port0 {
-        phy-handle = <&sgmii_phy0>;
-        phy-connection-type = "sgmii";
-        mdio {
-                #address-cells = <1>;
-                #size-cells = <0>;
-                sgmii_phy0: ethernet-phy@2 {
-                        reg = <0x2>;
-                };
-        };
-};
&enetc_mdio_pf3 {
-        qsgmii_phy1: ethernet-phy@08 {
-                reg = <0x08>;
-        };

-        qsgmii_phy2: ethernet-phy@09 {
-                reg = <0x09>;
-        };

-        qsgmii_phy3: ethernet-phy@0a {
-                reg = <0x0a>;
-        };

-       qsgmii_phy4: ethernet-phy@0b {
-                reg = <0x0b>;
-        };

+ sgmii_phy1: ethernet-phy@01 {
+                reg = <0x01>;
+        };

+ sgmii_phy2: ethernet-phy@02 {
+                reg = <0x02>;
+        };

};
/* l2switch ports */
&mscc_felix_ports {
+        port@0 {
+                status = "okay";
+                phy-handle = <&sgmii_phy1>;
+                phy-mode = "sgmii";
+                managed = "in-band-status";
+        };

+        port@1 {
+                status = "okay";
+                phy-handle = <&sgmii_phy2>;
+                phy-mode = "sgmii";
+                managed = "in-band-status";
+        };

-        port@2 {
-                status = "okay";
-                phy-handle = <&qsgmii_phy3>;
-                phy-mode = "qsgmii";
-                managed = "in-band-status";
-        };

-        port@3 {
-                status = "okay";
-                phy-handle = <&qsgmii_phy4>;
-                phy-mode = "qsgmii";
-                managed = "in-band-status";
-        };
};

```

After the modifications, perform a full build as described in the user compilation manual, and flash the image. The generated device nodes are `swp0` and `swp1`.

(Note: after completing the software changes, verify that a PHY chip at the address defined in the device tree actually exists on your custom board; otherwise the MDIO bus will not detect the address and neither `swp` nor `eno` interfaces will appear in `ifconfig -a`.)

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1723596500499-dacc579b-cb7f-4d39-84c6-bf749085e2b4.png)

## 3. Automatically Changing the MAC Address at Boot

This section describes how to create a systemd service to change the MAC address automatically at boot.

## 3.1 Creating the Script File

```text

root@forlinx:~# touch mac.sh
root@forlinx:~# vi mac.sh
//write the following content
#!/bin/sh
ifconfig swp0 hw ether c2:b6:98:52:c9:c5
ifconfig swp1 hw ether dc:b6:98:52:c9:88
ifconfig swp2 hw ether b2:b6:98:52:46:c4
ifconfig swp3 hw ether e6:02:7f:60:d1:57

```

## 3.2 Changing Permissions

```text

root@forlinx:~# chmod 777 mac.sh

```

## 3.3 Creating the Service File for Setting the MAC Address

```text

root@forlinx:~# touch /etc/systemd/system/mac.service
root@forlinx:~# vi /etc/systemd/system/mac.service
//write the following content
[Unit]
Description=MAC
After=basic.service X.service thermal-zone-init.service
[Service]
ExecStart=/root/mac.sh
[Install]
WantedBy=multi-user.target

```

In the `Description` line, enter the service name; in `ExecStart`, enter the absolute path of the executable.

## 3.4 Saving, Exiting, and Enabling the Service File

```text

root@forlinx:~# systemctl enable /etc/systemd/system/mac.service
Created symlink /etc/systemd/system/multi-user.target.wants/mac.service → /etc/systemd/system/mac.service.

```

The new auto-start service is now active. After rebooting the development board, the program runs automatically; run `ifconfig -a` to check `swp0` and you will see that the MAC address has changed:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722062775138-d685a3b0-dde5-4bae-80bc-2081ecc982e8.png)

Interface information before modification:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722062792814-c7a51de7-05a7-43ad-8104-44d9ae26df93.png)

## 4. Setting Up a Network Bridge

This section describes how to create a persistent network bridge using systemd.

## 4.1 Creating the Bridge Interface and Network Files

```text

root@forlinx:~# vi /etc/systemd/network/br0.netdev
//enter the following content：
[NetDev] 
Name=br0 
Kind=bridge

```

```text

root@forlinx:~# vi /etc/systemd/network/br0.network
//enter the following content：
[Match]
Name=br0
KernelCommandLine=!root=/dev/nfs
[Network]
Address=172.16.0.1/24

```

## 4.2 Binding swp Interfaces to the Bridge

```text

root@forlinx:~# touch /etc/systemd/network/swp0.network 
root@forlinx:~# touch /etc/systemd/network/swp1.network
root@forlinx:~# touch /etc/systemd/network/swp2.network
root@forlinx:~# touch /etc/systemd/network/swp3.network

```

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722062921508-0ea5f984-66cc-43d6-98e8-dc71c54030fc.png)

The contents of each file are similar to the `swp0.network` content below, except that the `[Name=swp0]` property differs and must match the file name.

```text

[Match] 
Name=swp0 
KernelCommandLine=!root=/dev/nfs 

[Network] 
Bridge=br0

```

## 4.3 Setting a Static IP for br0

```text

root@forlinx:~# vi /etc/network/interface.d/br0
auto br0
iface br0  inet static
address 172.16.0.1

```

## 4.4 Adding the Network Restart Command to the Script (in Red)

```text

root@forlinx:~# vi /lib/systemd/system/ifup@.service
[Unit]
Description=ifup for %I
After=local-fs.target network-pre.target apparmor.service systemd-sysctl.service
Before=network.target shutdown.target network-online.target
BindsTo=sys-subsystem-net-devices-%i.device
After=sys-subsystem-net-devices-%i.device
DefaultDependencies=no
IgnoreOnIsolate=yes

[Service]
# avoid stopping on shutdown via stopping system-ifup.slice
Slice=system.slice
ExecStart=/bin/sh -ec 'ifup --allow=hotplug %I; ifup --allow=auto %I; \
if ifquery %I >/dev/null; then ifquery --state %I >/dev/null; systemctl restart systemd-networkd.service; fi'
ExecStop=/sbin/ifdown %I
RemainAfterExit=true
TimeoutStartSec=5min

```

Step 5: Reboot the development board

```text

root@forlinx:~# reboot

```

After reboot, check the interfaces with `ifconfig` as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722063017989-5fb3e814-65db-4b52-8230-9670caea63db.png)

## 5. Changing Ethernet Interface Names

This section uses renaming `swp0` to `eth1` on the development board as an example.

## 5.1 Configuration File Path

`/etc/udev/rules.d/73-fsl-enetc-networking.rules` — modify it as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722063095971-58bb0538-a082-4d91-abff-875aadf8c5c3.png)

## 5.2 Saving, Exiting, and Verifying

After reboot, check the interface names; the change should be effective:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722063119362-d37627e0-496b-421f-9c77-23bbd97e3d27.png)

Interface names before modification:

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722063141358-b3873130-6c4d-4e0a-95e6-d09db893ab52.png)

## 6. Configuring swp Interfaces on the Same Subnet

## **6.1 Configuring the Kernel**

Open the kernel configuration menu:

```text

root@ubuntu20:/home/forlinx/work/OK10xx-linux-fs# flex-builder -c linux:custom -m ls1028ardb -a arm64

```

Enable the kernel option:

```text

CONFIG_IP_ADVANCED_ROUTER=y
CONFIG_IP_MULTIPLE_TABLES=y
CONFIG_FIB_RULES=y  //after enabling the two options above, this option is configured by default

```

Rebuild the kernel:

```text

root@ubuntu20:/home/forlinx/work/OK10xx-linux-fs# cp build/linux/linux/arm64/LS/output/.config components/linux/linux/arch/arm64/configs/ok1028_defconfig
root@ubuntu20:/home/forlinx/work/OK10xx-linux-fs# flex-builder -c linux -a arm64 -m ls1028ardb
root@ubuntu20:/home/forlinx/work/OK10xx-linux-fs# flex-builder -i mkboot -m ls1028ardb

```

Copy the new kernel to the board, or reflash the image.

## **6.2 Configuring the SWP Interfaces**

This example uses `swp0` and `swp1` as independent Internet-capable interfaces.

Create the `swp0.network` file

```text

root@forlinx:~# vi /etc/systemd/network/swp0.network
[Match]
Name=swp0
KernelCommandLine=!root=/dev/nfs

[Network]
#DHCP=yes
Address=192.168.1.120/24
Gateway=192.168.1.1

[Link]
MACAddress=c2:b6:98:52:c9:c5

```

Create the `swp1.network` file

```text

root@forlinx:~# vi /etc/systemd/network/swp1.network
[Match]
Name=swp1
KernelCommandLine=!root=/dev/nfs

[Network]
#DHCP=yes
Address=192.168.1.121/24
Gateway=192.168.1.1

[Link]
MACAddress=dc:b6:98:52:c9:88

```

## **6.3 Configuring the Route Tables**

Modify the `rt_tables` file:

```text

root@forlinx:~# vi /etc/iproute2/rt_tables
#
# reserved values
#
255     local
254     main
253     default
0       unspec
21      swp_0
19      swp_1
#
# local
#
#1      inr.ruhep

```

Normally `route` or `route -n` displays the `main` table

Now create additional tables. Note that a smaller table number means higher priority. Two tables, `swp_0` and `swp_1`, are added here

Populate the `swp0` route table

```text

root@forlinx:~# ip route add 192.168.1.0/24 dev swp0 src 192.168.1.120 table swp_0
root@forlinx:~# ip route add default dev swp0 table swp_0
root@forlinx:~# ip route list table swp_0
default dev swp0 scope link
192.168.1.0/24 dev swp0 scope link src 192.168.1.120

Explanation:
ip route add 192.168.1.0/24 dev swp0 src 192.168.1.120 table swp_0
packets sent from 192.168.1.120 to 192.168.1.0/24 go out through swp0; add this route to table swp_0
ip route add default dev swp0 table swp_0
add a default route to the table, with traffic entering and leaving via swp0
ip route list table swp_0
display the routing table just added

```

Populate the `swp1` route table

```text

root@forlinx:~# ip route add 192.168.1.0/24 dev swp1 src 192.168.1.121 table swp_1
root@forlinx:~# ip route add default dev swp1 table swp_1
root@forlinx:~# ip route list table swp_1
default dev swp1 scope link
192.168.1.0/24 dev swp1 scope link src 192.168.1.121

```

## **6.4 Setting Table Rules**

```text

root@forlinx:~# ip rule add from 192.168.1.120 table swp_0
root@forlinx:~# ip rule add from 192.168.1.121 table swp_1

Explanation:
add a routing policy requiring traffic from 192.168.1.120 to use swp0
add a routing policy requiring traffic from 192.168.1.121 to use swp1

```

Note: by default, the route tables have no configuration file, so they must be reconfigured after every boot. For auto-start at boot, refer to the following link:

[How to Configure Auto-Start Scripts and Automatic Wi-Fi Connection on OK1046A-C - Powered by Discuz! (witech.com.cn)](http://bbs.witech.com.cn/portal.php?mod=view&aid=337)

## 7. Implementing a Router

## **7.1 Overview**

`eno0` acts as the WAN port, while `swp0`, `swp1`, `swp2`, and `swp3` act as LAN ports. The WAN port obtains an IP dynamically from the upstream router, and the LAN ports dynamically assign IPs to connected devices.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722050701955-3e62787b-0bee-4d20-a991-12ecf3a00ace.png)

## 7.2 Modification Procedure

### 7.2.1 Configuring eno0

First, configure `eno0` in DHCP mode:

```text

vi /etc/network/interfaces.d/eno0
enter the following content：
auto eno0
iface eno0 inet dhcp
#address 192.168.0.232
#netmask 255.255.255.0
#gateway 192.168.1.1
#broadcast 192.168.0.255

```

### 7.2.2 Configuring the Network Bridge

#### 7.2.2.1 Creating a Persistent Bridge with systemd

```text

vi /etc/systemd/network/br0.netdev 
enter the following content：
[NetDev] 
Name=br0 
Kind=bridge

```

```text

vi /etc/systemd/network/br0.network
enter the following content：
[Match]
Name=br0
KernelCommandLine=!root=/dev/nfs
[Network]
Address=192.168.2.1/24

```

#### 7.2.2.2 Binding the Ethernet Ports to the Bridge

Here `swp0`, `swp1`, `swp2`, and `swp3` are added to `br0`. Four corresponding files must be created separately.

```text

touch /etc/systemd/network/swp0.network 
touch /etc/systemd/network/swp1.network 
touch /etc/systemd/network/swp2.network 
touch /etc/systemd/network/swp3.network

```

The contents of each file are similar to the `swp0.network` content below, except that the `[Name=swp0]` property differs and must match the file name.

```text

vi /etc/systemd/network/swp0.network 
enter the following content：
[Match] 
Name=swp0 
KernelCommandLine=!root=/dev/nfs 
[Network] 
Bridge=br0

```

```text

vi /etc/systemd/network/swp1.network
enter the following content：
[Match] 
Name=swp1
KernelCommandLine=!root=/dev/nfs 
[Network] 
Bridge=br0

```

```text

vi /etc/systemd/network/swp2.network
enter the following content：
[Match] 
Name=swp2 
KernelCommandLine=!root=/dev/nfs 
[Network] 
Bridge=br0

```

```text

vi /etc/systemd/network/swp3.network
enter the following content：
[Match] 
Name=swp3 
KernelCommandLine=!root=/dev/nfs 
[Network] 
Bridge=br0

```

#### 7.2.2.3 Setting a Static IP for br0

```text

vi /etc/network/interface.d/br0
enter the following content:
auto br0
iface br0 inet static
address 192.168.2.1

```

#### 7.2.2.4 Adding the Network Restart Command to the Script (in Red)

```text

vim /lib/systemd/system/ifup@.service
modify to the following content:
[Unit]
Description=ifup for %I
After=local-fs.target network-pre.target apparmor.service systemd-sysctl.service
Before=network.target shutdown.target network-online.target
BindsTo=sys-subsystem-net-devices-%i.device
After=sys-subsystem-net-devices-%i.device
DefaultDependencies=no
IgnoreOnIsolate=yes

[Service]
# avoid stopping on shutdown via stopping system-ifup.slice
Slice=system.slice
ExecStart=/bin/sh -ec 'ifup --allow=hotplug %I; ifup --allow=auto %I; \
if ifquery %I >/dev/null; then ifquery --state %I >/dev/null; systemctl restart systemd-networkd.service; fi'
ExecStop=/sbin/ifdown %I
RemainAfterExit=true
TimeoutStartSec=5min

```

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722050950020-17b3d04c-e364-431c-923d-e3cd7ee660ad.png)

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722050967444-b98f5382-dd7e-4d82-b296-5fc10f6db8f2.png)

### 7.2.3 Configuring the DHCP Service

The original `dhcpd` service on OK1028 does not assign IPs properly, so disable it with `systemctl disable isc-dhcp-server.service` and install the `udhcpd` service. Use `apt-cache search` to find the package to install.

Update the package sources before using `apt-get`: `apt-get update`

```text

root@forlinx:~# apt-cache search udhcpd
busybox - Tiny utilities for small and embedded systems
python-reconfigure - simple config file management library (Python 2)
python3-reconfigure - simple config file management library (Python 3)
udhcpd - Provides the busybox DHCP server implementation
root@forlinx:~# apt-get install udhcpd

```

Check whether the installation succeeded:

dpkg -l | grep udhcpd

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051010893-c9425488-a4bd-4965-b903-e5f38609a14f.png)

Modify `/etc/udhcpd.conf` to customize the IP pool, gateway, DNS, interface, and so on.

Here the assigned IP range is 192.168.2.20 – 192.168.2.254 and the interface is `br0`.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051038610-60ab2168-4011-4f55-857c-5018b6fd1292.png)

Modify the DNS and gateway; the bridge here uses the 192.168.2.x subnet.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051063260-7d34c596-4be4-4d8a-a42e-e3d8659c2e88.png)

Modify `/etc/default/udhcpd` to enable the DHCP service (`yes`). (This step is important.)

DHCPD_ENABLE="yes"

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051091102-14c1d78b-a035-4891-984d-a01a6ecae683.png)

After configuration, enable the service at boot: `systemctl enable udhcpd.service`

After reboot, once `eno0` has obtained an IP and can ping external addresses, configure forwarding:

```text

root@forlinx:~# ifconfig eno0
eno0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
inet 192.168.0.100  netmask 255.255.255.0  broadcast 192.168.0.255
inet6 fe80::87:5dff:fe95:aded  prefixlen 64  scopeid 0x20<link>
ether 02:87:5d:95:ad:ed  txqueuelen 1000  (Ethernet)
RX packets 51  bytes 4713 (4.7 KB)
RX errors 0  dropped 0  overruns 0  frame 0
TX packets 226  bytes 20295 (20.2 KB)
TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0
root@forlinx:~# ping www.baidu.com
PING www.a.shifen.com (220.181.38.150) 56(84) bytes of data.
64 bytes from 220.181.38.150: icmp_seq=1 ttl=52 time=17.0 ms
64 bytes from 220.181.38.150: icmp_seq=2 ttl=52 time=21.2 ms
^C
--- www.a.shifen.com ping statistics ---
2 packets transmitted, 2 received, 0% packet loss, time 1001ms
rtt min/avg/max/mdev = 17.007/19.143/21.279/2.136 ms
root@forlinx:~# iptables -t nat -A POSTROUTING -o eno0 -j MASQUERADE

```

After configuring forwarding rules with `iptables`, to save the configuration so it is restored automatically at the next power-on, use the following command to save the `iptables` configuration:

```text

root@localhost:~# netfilter-persistent save 
run-parts: executing /usr/share/netfilter-persistent/plugins.d/15-ip4tables save 
run-parts: executing /usr/share/netfilter-persistent/plugins.d/25-ip6tables save 
root@localhost:~# netfilter-persistent reload 
run-parts: executing /usr/share/netfilter-persistent/plugins.d/15-ip4tables start 
run-parts: executing /usr/share/netfilter-persistent/plugins.d/25-ip6tables start

```

Devices connected to the LAN ports can obtain a dynamic IP (range: 192.168.2.20 – 192.168.2.254)

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051181119-b2b2e9e2-80b9-4867-970c-920aaeb9b05e.png)

At this point, the router function is implemented on OK1028.

### 7.2.4 Troubleshooting DHCP Service Installation

Error: `unable to open /var/lib/misc/udhcpd.leases: No such file or directory`. Run the following commands on the board:

#mkdir -p /var/lib/misc

#touch /var/lib/misc/udhcpd.leases

Start the `udhcpd` process again

#udhcpd /etc/udhcpd.conf &

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1722051214150-10cc44a9-fc13-473f-a9f8-533ae78bb226.png)
