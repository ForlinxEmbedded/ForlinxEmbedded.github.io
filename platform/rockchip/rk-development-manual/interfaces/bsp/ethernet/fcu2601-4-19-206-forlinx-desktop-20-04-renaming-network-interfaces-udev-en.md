# FCU2601 4.19.206 Forlinx Desktop 20.04 Renaming Network Interfaces (udev)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 04/03/2025 | V1.0 | Initial release |

DISCLAIMER
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.
All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

General
To facilitate the initial configuration of multiple devices, a method for modifying the image is provided.
View Changelog

| **Date**    | **Manual Version**    | **Updates**    |
| --- | --- | --- |
| March 4, 2025    | V1.0    | Filing    |


## 1. Application Scenarios
+ In some cases, the Forlinx Desktop system of FCU2601 will change the network node name to start with "enx" and rename it after calculating the physical address.
+ This situation mainly occurs on the eth2 and eth3 ports. When the network service is started, the configured IP cannot find the corresponding port, so it cannot connect to the network.

## 2. Specific Implementation Plan
The specific cause of this issue is still under investigation, and a temporary workaround is provided here.

### 1. Obtain identification information related to network nodes
<font style="color:black;background-color:#FFFFFF;"></font>

```plain
root@FCU2601:~# lsusb
```

<font style="color:black;background-color:#FFFFFF;"> View the device number and bus number of a specific module </font>

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/fcu2601-4-19-206-forlinx-desktop-20-04-renaming-network-interfaces-udev-en/1741068145925_aa44b3c7_86bf_4262_a438_fa8c82f50862.png)

<font style="color:black;background-color:#FFFFFF;"> The AX88772B chip information was found. This chip is followed by a 100M Ethernet module. The corresponding bus number and device number information for this device was found in the system. </font>

<font style="color:black;background-color:#FFFFFF;"> Bus 00x is the bus number, and Device 00y is the device number. This information will vary depending on the device loading order, so you need to use the command to view the device-related information based on the actual module information: </font>

```plain
root@FCU2601:~# udevadm info -a -p $(udevadm info -q path -n /dev/bus/usb/00x/00y)
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/fcu2601-4-19-206-forlinx-desktop-20-04-renaming-network-interfaces-udev-en/1741068146021_0cd1c632_c49c_4cb2_9e49_516aa1844058.png)

<font style="color:black;background-color:#FFFFFF;"> Mainly look for the </font><font style="color:black;background-color:#FFFFFF;">KERNEL</font><font style="color:black;background-color:#FFFFFF;"> item of the top-level node. Based on this kernel identifier, create a new </font><font style="color:black;background-color:#FFFFFF;">udev</font><font style="color:black;background-color:#FFFFFF;"> rules file and rename the node.</font>

### <font style="color:black;background-color:#FFFFFF;">2. Set udev rules to rename network nodes</font>
<font style="color:black;background-color:#FFFFFF;"> Note that eth2 and eth3 are similar in terms of device structure, and there is currently no way to directly distinguish the correspondence between eth2 and eth3 in the KERNEL entry.</font>

<font style="color:black;background-color:#FFFFFF;"> After the recommended modification, rely on a separately configured network port and insert the corresponding network cable to see if it can be tested. This is how to determine the correspondence between eth2 and eth3 in the KERNEL entry.</font>

```plain
root@FCU2601:~# vi /etc/udev/rules.d/99rename.rules
```


<font style="color:black;background-color:#FFFFFF;"> The following is an example of renaming the nodes of two 100M Ethernet modules to fixed </font><font style="color:black;background-color:#FFFFFF;">eth2</font><font style="color:black;background-color:#FFFFFF;"> and </font><font style="color:black;background-color:#FFFFFF;">eth3</font>

```plain
SUBSYSTEM=="net",KERNELS=="2-1",MODE:="0777",NAME="eth3"
SUBSYSTEM=="net",KERNELS=="1-1",MODE:="0777",NAME="eth2"
```

<font style="background-color:#FFFFFF;"></font>

<font style="color:black;background-color:#FFFFFF;">SUBSYSTEM=="net"</font><font style="color:black;background-color:#FFFFFF;"> indicates that this rule is for devices in the network subsystem.</font>

<font style="color:black;background-color:#FFFFFF;">KERNELS=="1 - 1"</font><font style="color:black;background-color:#FFFFFF;"> is the kernel identifier for this device. In rules related to network devices, this identifier can be used to uniquely identify a specific network interface device.</font>

<font style="color:black;background-color:#FFFFFF;">MODE:="0777"</font><font style="color:black;background-color:#FFFFFF;">Indicates that the permission mode of the device is set to</font><font style="color:black;background-color:#FFFFFF;">0777</font>

<font style="color:black;background-color:#FFFFFF;">NAME="eth2"</font><font style="color:black;background-color:#FFFFFF;"> is the name assigned to this network device.</font>

<font style="background-color:#FFFFFF;"></font>

<font style="color:black;background-color:#FFFFFF;"> The configuration is carried out according to this method. The kernel ID of the same device will not change and is related to the physical address. However, differences currently exist between devices, so adjustments can only be made individually for each device, and there is currently no universal method.</font>
