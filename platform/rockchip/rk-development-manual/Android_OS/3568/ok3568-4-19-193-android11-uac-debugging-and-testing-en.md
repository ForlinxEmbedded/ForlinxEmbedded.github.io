# OK3568 4.19.193 Android 11 UAC Debugging and Testing

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/07/2025 | V1.0 | Initial release |

## Overview

This guide provides the UAC debugging and testing steps for the OK3568 4.19.193 Android 11 platform.

## 1. Hardware Connection

Connect one USB port and one headphone jack to the development board respectively.

![Hardware connection](https://tc-cdn.flowus.cn/oss/fa115736-d9c5-4154-99da-d977f6edfbc4/d17da80133c162413c097a0d5175643.jpg?time=1734917400&token=6ccaa7c1b15ac4ac7c50fe4f1b74840eff48dd6874ee012cef5bfb44f64e79d5&role=sharePaid)

### 1.1 USB Ring Mic Information

```typescript
Brand:bothlent（）

Model:BLS_BH6080_6MEMS_C_R

Dimensions:85mm diameter maximum height10mm mounting-hole diameter 2.2mm

Microphone count:on-board6MEMS MIC

Microphone SNR:SNR 65dB

Microphone sensitivity:-32db 2db

Wake-up distance:3～5m

Recognition distance:3～5m

Operating temperature:-20°C~70°C

Sound-source localization:6michorizontal360 degrees ( degrees±15°)

Supports AEC, sound pickup beams (3 beams with 6 microphones), and DNN noise reduction

Power requirement:5V 80Ma (max)
```

## 2. Adding Kernel Configuration

```diff
diff --git a/arch/arm64/configs/OK3568-C-android_defconfig b/arch/arm64/configs/OK3568-C-android_defconfig
index 2f6d19f80..9306d8340 100644
--- a/arch/arm64/configs/OK3568-C-android_defconfig
+++ b/arch/arm64/configs/OK3568-C-android_defconfig
@@ -949,3 +949,7 @@ CONFIG_SCHED_STACK_END_CHECK=y
 # CONFIG_DEBUG_PREEMPT is not set
 CONFIG_ENABLE_DEFAULT_TRACERS=y
 CONFIG_BUG_ON_DATA_CORRUPTION=y
+CONFIG_USB_AUDIO=y
+CONFIG_GADGET_UAC1=y
+CONFIG_GADGET_UAC1_LEGACY=y
+CONFIG_SND_USB_AUDIO=y
```

## 3. Testing

### 3.1 Confirming the Sound Card Is Created

```shell
console:/ # cat /proc/asound/cards
 0 [Dongle         ]: USB-Audio - Bothlent UAC Dongle
                      Bothlent Bothlent UAC Dongle at usb-fd880000.usb-1, high speed
 1 [rockchiprk809co]: rockchip_rk809- - rockchip,rk809-codec
                      rockchip,rk809-codec
```

### 3.2 Viewing USB Sound Card Information

```shell
console:/ # cat /proc/asound/card0/stream0
Bothlent Bothlent UAC Dongle at usb-fd880000.usb-1, high speed : USB Audio

Capture:
  Status: Stop
  Interface 1
    Altset 1
    Format: S16_LE
    Channels: 8
    Endpoint: 1 IN (SYNC)
    Rates: 16000
    Data packet interval: 1000 us
```

### 3.3 Recording Based on the Information in Section 3.2

If the `tinycap` parameters are not set according to the information in section 3.2, a parameter error will be printed: `hw params: Invalid argument`.

```shell
tinycap /sdcard/rec_uac_v1.wav -D 0 -d 0 -c 8 -r 16000 -b 16 -p 1024 -n 3 
```

Recording result file: 6 channels of mic + one loopback channel.

![Recording result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-uac-debugging-and-testing-en/1734921279331_d3730c5f_1d04_4631_a3e6_22ffc97dc921.png)

### 3.4 APK Test

You can also use the system's built-in recorder APK for testing; this will not be described in detail here. Note, however, that you need to disable RK809 in the device tree in advance, because the recorder does not support testing with multiple sound cards.
