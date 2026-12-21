# OK3568 4.19.193 Android 11 Adapting a USB Printer

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 16/09/2025 | V1.0 | Initial release |

## Overview

This guide describes the configuration for adapting a USB printer in the system.

Android has its own USB framework that supports most standard USB printers. The node is generated at `/dev/usb/lp0`.

Kernel configuration:

```makefile
CONFIG_USB_PRINTER=y
```

## Creating the Node

Source path: `/system/core/init/devices.cpp`

```diff
--- a/core/init/devices.cpp
+++ b/core/init/devices.cpp
@@ -699,6 +699,14 @@ static void handle_generic_device_event(struct uevent *uevent)
#if 1 
    } else if (uevent.subsystem == "usbmisc" && !uevent.device_name.empty()) {
            devpath = "/dev/" + uevent.device_name;
#endif
```

After a full build and flash, connect the printer and check whether the node is generated.

## Customer Verification Method

Not all printers can be printed with the method below. If it does not work, the app layer needs to call the standard USB interface to operate; the system and lower layers support it.

```shell
#If customer access is rooted, add root permission，/dev/usb/lp0The node requires permission in the .rc file
cp /sdcard/img_src.pdf /dev/usb/lp0
```
