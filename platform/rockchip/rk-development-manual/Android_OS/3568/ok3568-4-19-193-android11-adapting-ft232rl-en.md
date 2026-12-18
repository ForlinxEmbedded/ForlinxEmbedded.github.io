# OK3568 4.19.193 Android 11 Adapting the FT232RL

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/03/2026 | V1.0 | Initial release |

## Overview

Adapting the FT232RL module.

## Adaptation Process

### Kernel Configuration and Compilation

If `/dev/ttyUSB0` does not exist in the system, first make sure the module is enabled in the kernel source. Select the following configuration in the configuration interface, or add it directly in the `defconfig` file.
![Kernel configuration](https://cdn.nlark.com/yuque/0/2026/png/58711201/1778812136786-50f598a1-9fce-41bc-8e76-72c5bf28fa4f.png)

```plain
CONFIG_USB_SERIAL_FTDI_SIO=y
```

## Environment Verification and Hardware Identification

If compiled as a module, load the driver manually:

```plain
modprobe ftdi_sio
lsmod | grep ftdi
```

Check the physical connection

```plain
lsusb
```

![Checking the connection](https://cdn.nlark.com/yuque/0/2026/png/58711201/1778812563698-33cd8f38-32d5-485f-8a6a-3d31ddd31337.png)

Confirm that ID `0403:6001` appears. If it does not, replace the cable with one that supports data transfer or check the OTG mode.

`ttyUSB0` can be found under `/dev`.
![ttyUSB0 node](https://cdn.nlark.com/yuque/0/2026/png/58711201/1791947971856-f547dabd-04a5-4929-b840-0b62485bfa72.png)
