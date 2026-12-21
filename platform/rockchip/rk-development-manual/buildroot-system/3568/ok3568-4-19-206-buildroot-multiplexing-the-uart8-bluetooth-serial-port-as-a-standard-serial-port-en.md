# OK3568 4.19.206 Buildroot Multiplexing the UART8 Bluetooth Serial Port as a Standard Serial Port

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Multiplexing UART8 Bluetooth Serial Port as a General Serial Port

Remove the executable permission of the /etc/init.d/S97BT script.

Execute the command: chmod -x /etc/init.d/S97BT.

Execute the command: sync for synchronization.

Execute the command: reboot to restart the development board.
