# FCU2601 4.19.206 Forlinx Desktop 20.04 Using Multiple Network Interfaces Simultaneously (Disabling the Default Route)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 10/03/2025 | V1.0 | Initial release |

During the use of the 2601 device, as an EMS storage device, multiple networks are often used together to configure network policies.

Problems often occur when multiple networks are connected to the external network simultaneously, resulting in gateway conflicts in the routing table. Therefore, a more common configuration method is to use Wi-Fi to connect to the external network and use Ethernet to connect to the local area network as a remote connection channel.

The configuration methods for Wi-Fi and Ethernet are already provided in the user manual. Additionally, the gateway information in the Ethernet configuration file can be commented out. This way, the network will still be automatically configured at startup, but the Ethernet will not have a default gateway configured. This prevents conflicts while not affecting the Wi-Fi connection to the external network or the remote connection to devices within the local area network via Ethernet.

The example diagram is as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/fcu2601-4-19-206-forlinx-desktop-20-04-using-multiple-network-interfaces-simultaneously-disabling-the-default-route-en/1725441898159_8bcd37a8_2163_4eda_aa0e_3e5f427ea2aa.png)
