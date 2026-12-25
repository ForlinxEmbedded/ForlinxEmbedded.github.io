# OK3568 4.19.206 Forlinx Desktop 20.04 Disabling Touch Input in the System (Alternate)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/05/2025 | V1.0 | Initial release |


## Overview

How to disable touch input within the system.

## Procedure

```text
forlinx@ok3568:~$ sudo apt update
forlinx@ok3568:~$ sudo apt install xinput
forlinx@ok3568:~$ xinput list    # Find the ID of the touch controller; here ft5x06 has ID 8
⎡ Virtual core pointer                    	id=2	[master pointer  (3)]
⎜   ↳ Virtual core XTEST pointer              	id=4	[slave  pointer  (2)]
⎜   ↳ A4tech A4tech KB Consumer Control       	id=11	[slave  pointer  (2)]
⎜   ↳ PixArt USB Optical Mouse                	id=14	[slave  pointer  (2)]
⎜   ↳ generic ft5x06 (79)                     	id=8	[slave  pointer  (2)]
⎣ Virtual core keyboard                   	id=3	[master keyboard (2)]
    ↳ Virtual core XTEST keyboard             	id=5	[slave  keyboard (3)]
    ↳ adc-keys                                	id=6	[slave  keyboard (3)]
    ↳ rk805 pwrkey                            	id=7	[slave  keyboard (3)]
    ↳ rk-headset                              	id=9	[slave  keyboard (3)]
    ↳ A4tech A4tech KB System Control         	id=10	[slave  keyboard (3)]
    ↳ A4tech A4tech KB Consumer Control       	id=12	[slave  keyboard (3)]
    ↳ A4tech A4tech KB                        	id=13	[slave  keyboard (3)]
forlinx@ok3568:~$ xinput disable 8  # Temporarily disable
```
To disable touch permanently, add this command to a boot autostart script.
