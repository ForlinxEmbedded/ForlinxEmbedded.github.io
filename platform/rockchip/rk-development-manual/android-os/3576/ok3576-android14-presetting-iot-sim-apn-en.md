# OK3576 Android 14 Presetting the APN for a Dedicated IoT SIM Card

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 28/09/2026 | V1.0 | Initial release |

## Overview

Applicable platform: Forlinx RK3576-C, Android 14.

This guide describes how to preset the APN for a China Mobile dedicated IoT SIM card, so the device can connect to the network on first boot or after a factory reset.

## Requirement Background

An ordinary SIM card can connect to the network normally, but after replacing it with a dedicated IoT card, it cannot connect. The test card is a China Mobile dedicated IoT card reporting `46024 + CMIOT`. When the system's default APN database does not contain this configuration, a dedicated APN must be preset.

## 1. Source Code Source

| Content | Path |
| --- | --- |
| APN source file | `vendor/rockchip/common/phone/etc/apns-full-conf.xml` |
| APN copy rule | `device/rockchip/rk3576/device.mk` |
| Path after build | `/system/etc/apns-conf.xml` |

`device/rockchip/rk3576/device.mk` already has the copy rule:

```makefile
PRODUCT_COPY_FILES += vendor/rockchip/common/phone/etc/apns-full-conf.xml:system/etc/apns-conf.xml
```

OK3576-C only needs to modify `apns-full-conf.xml`.

## 2. Implementation and Build

### 2.1 Presetting the APN

Add the following before `</apns>` in `vendor/rockchip/common/phone/etc/apns-full-conf.xml`:

```xml
  <apn carrier="China Mobile IoT (CMIOT)"
      mcc="460"
      mnc="24"
      apn="CMIOT"
      type="default,supl"
      protocol="IP"
      roaming_protocol="IP"
  />
```

### 2.2 Querying the APN

#### Querying the SIM's MCC/MNC

```bash
adb shell getprop gsm.sim.operator.numeric
adb shell getprop gsm.sim.operator.alpha
```

Expected result:

```latex
46024
China Mobile
```

#### Querying the Android APN Database

```bash
adb root
adb shell content query --uri content://telephony/carriers --projection name,numeric,mcc,mnc,apn,type,protocol,roaming_protocol,current --where "numeric='46024'"
```

Expected result:

```latex
name=China Mobile IoT (CMIOT), numeric=46024, mcc=460, mnc=24, apn=CMIOT
```

If the device does not support `--where`:

```bash
adb shell content query --uri content://telephony/carriers --projection name,numeric,mcc,mnc,apn,type | grep CMIOT
```

Query the currently selected APN:

```bash
adb shell content query --uri content://telephony/carriers/preferapn --projection name,numeric,mcc,mnc,apn,type,protocol,roaming_protocol
adb shell content query --uri content://telephony/carriers/current --projection name,numeric,mcc,mnc,apn,type,protocol,roaming_protocol
```

Query the APN file in the system image:

```bash
adb root
adb shell grep -n -A 8 "CMIOT" /system/etc/apns-conf.xml
```

#### Querying the Module's PDP/APN

Use the module's idle AT port to query; adjust the port according to the actual hardware:

```bash
PORT=/dev/ttyUSB2

printf 'AT+CIMI\r\n' > $PORT
timeout 1 cat $PORT

printf 'AT+CGDCONT?\r\n' > $PORT
timeout 1 cat $PORT

printf 'AT+QICSGP=1\r\n' > $PORT
timeout 1 cat $PORT

printf 'AT+CGCONTRDP\r\n' > $PORT
timeout 1 cat $PORT
```

Typical result:

```latex
+CGDCONT: 1,"IP","CMIOT",...
+QICSGP: 1,"IP","CMIOT","","",0
+CGCONTRDP: 1,5,"CMIOT",...
```

Different modules support different commands; refer to the module manual.

### 2.3 Building

```bash
source build/envsetup.sh
lunch ok3576_c-userdebug
./build.sh -Aup
```

## 3. Test Method

| Test item | Command or operation | Expected result |
| --- | --- | --- |
| Image contains APN | `grep` the built `apns-conf.xml` | Contains the dedicated IoT APN entry |
| First boot network | Insert the IoT card and boot | Connects to the network automatically |
| Factory reset | Reset to factory settings and reboot | Connects to the network automatically |
