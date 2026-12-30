# OKA40i 4G Module Application Note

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
| 07/11/2023 | V1.0 | Initial Version |
| 21/11/2024 | V1.1 | Added the method for debugging with AT commands. |

## Overview

This document introduces the 4G interface on the OKA40i-C development board; users can refer to it for operation.

## I. Porting the EC200U-EU

First obtain the module's VID and PID, either from the module datasheet or by plugging it into the board and running `lsusb`. With the VID and PID, add the following code at line 1274 of `lichee/linux-3.10/drivers/usb/serial/option.c`:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-4g-module/1728713177870_4a2f3517_b54b_49da_aebc_94cae723e7dd.png)

Compile and package, then extract the provided `quectel-CM.zip` onto the board to establish a dial-up connection.

## II. Debugging the 4G Module with AT Commands

During development, you can debug the 4G module with AT commands. An AT command is a string starting with `AT` and ending with a carriage return; each command returns a corresponding result indicating success or failure. Follow the steps below for AT debugging.

### 1. Disabling Serial Echo and Setting the Baud Rate

You can configure the serial port with the following command, where `/dev/ttyUSB0` is the actual serial device and 9600 is the configured baud rate.

```text
# stty -echo -F /dev/ttyUSB0 9600
```

### 2. Monitoring the Serial Port with `cat`

```text
# cat /dev/ttyUSB0 &
```

### 3. Sending AT Commands with `echo`

You can send AT commands to the serial port via `echo`, for example:

```text
# echo AT+COPS? > /dev/ttyUSB0
```

Different modules define different AT commands; determine them from the module datasheet.

## Attachments
