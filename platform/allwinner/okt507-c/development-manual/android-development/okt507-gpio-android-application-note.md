# OKT507 GPIO Interface (Android Application Note)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Android 10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/07/2022 | V1.0 | Initial Version |
| 28/10/2022 | V1.1 | Added the method for granting GPIO access permissions to applications. |
| 26/06/2023 | V1.2 | Added the method for changing the default GPIO voltage domain. |

## Overview

This document introduces the GPIO interface on the OKT507-C development board; users can refer to it for operation.

## I. Configuring GPIO in U-Boot on Android

If you need to set a GPIO output high or low during the U-Boot stage, you can configure it in the device tree; refer to the LVDS power pins from Forlinx.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560834419-de430f0c-5a17-4fbc-9258-4078366d1079.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560834583-5153b60b-e84b-4884-aa5c-af8f736a94ed.png)

Currently, GPIO0–GPIO31 (32 pins in total) can be configured. For the meaning of pinctrl, refer to `T507_pinctrl Interface Usage Guide.pdf` in the original manufacturer materials folder on the network drive.

## II. Configuring GPIO in Android

This document uses the PH2 and PH3 pins of UART5 on the development board as an example; users may choose pins according to their actual situation. Disable the original function of the selected pins and configure them in the device tree of the desired function.

Note: The voltage domain of GPIO bank PE (corresponding to the OV5640-DVP camera pins) and GPIO bank PI (corresponding to the Gigabit Ethernet GMAC0 pins) defaults to 2.8 V. To change it to 3.3 V, refer to the method in Section IV.

The method is as follows:

## 1. Selecting Pins

Taking the multiplexing of PH2 and PH3 in UART5 as an example:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729561238872-b1565c36-b1a5-42dc-b278-83808b6f93de.png)

## 2. Modifying the Device Tree

**Disabling the Default Function of the Selected Pins**:

After disabling the functions of PH2 and PH3, they can be used as general-purpose GPIOs.

```text
vi OKT507-android-source/longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560835004-272bb770-0b51-4c8b-91cd-4cee8092e949.png)

```text
vi OKT507-android-source/longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560835207-28b757ac-3638-4c15-ae72-7b7010b8572c.png)

## 3. Modifying the Configuration

**Adding the GPIO Driver**

```text
vi OKT507-android-source/longan/kernel/linux-4.9/arch/arm64/configs/sun50iw9p1smp_t507_android_defconfig
```

Pay attention to the order of the additions!

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560835536-750971d6-06b8-414d-94d1-60783caa1972.png)

GPIO permission configuration:

```text
vi OKT507-android-source/android/device/softwinner/okt507-c/init.device.rc
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560835758-20d201f8-e150-4192-bbd1-53392b13a561.png)

PuTTY terminal output:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560836002-abd88dd7-c06a-4c95-8521-4a8b03ec5af8.png)

Compile and package to generate the image, then flash it.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560836213-5d24a15e-1f6e-402f-87aa-67d7b62ef9bb.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560836538-00141305-caac-4f14-ab39-7efe74b21892.png)

The node can be viewed under `/sys/class/`:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560836793-ac15178f-ffdf-44f5-b444-ede0d3d7829b.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560836988-e920cfb9-c5b4-4a15-9e47-b9b8d0c1e96f.png)

## 4. Test Method

**Enter `su` mode for testing**

GPIO pin value = (n - 1) * 32 + x (let A = 1, B = 2, and so on; H corresponds to 8; in PH2, x is 2).

The value corresponding to PH2 is: (8 - 1) x 32 + 2 = 226.

The value corresponding to PH3 is: (8 - 1) x 32 + 3 = 227.

**Entering `su` Mode:**

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560837304-7adcc9fa-616a-44ec-ae7d-14c7223bfc2a.png)

**Setting PH2 as Output**:

```text
echo 226 > /sys/class/gpio/export 
echo out > /sys/class/gpio/gpio226/direction 
echo 1 > /sys/class/gpio/gpio226/value //measure the voltage of PH2 with a multimeter，should be high（3.3V）
echo 0 > /sys/class/gpio/gpio226/value //measure the voltage of PH2 with a multimeter，should be low（0V）
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560837524-d6a85ed1-3ac5-4af2-b40f-8c19d110b5d8.png)

**Setting PH3 as Input**:

```text
echo 227 > /sys/class/gpio/export 
echo in > /sys/class/gpio/gpio227/direction //set to input mode
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560837740-736dab97-386f-4170-a81b-8571aca7abdb.png)

**Unexporting from the System**:

```text
echo 226 > /sys/class/gpio/unexport
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560838092-320e9bac-f5ab-4293-baf3-d5261ff7e59f.png)

```text
echo 227 > /sys/class/gpio/unexport
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560838305-ccaa1910-1e87-4538-a503-8b94cae31549.png)

## III. Granting Application Access Permissions for OKT507 GPIO

This document adds two GPIO pins, using PH2 and PH3 as examples. For pin selection, refer to `FETT507-C Pin Multiplexing Reference.xlsx` in the user materials.

## 1. Adding the GPIO Driver

```text
vi kernel/linux-4.9/arch/arm64/configs/sun50iw9p1smp_t507_android_defconfig
```

Back up the `sun50iw9p1smp_t507_android_defconfig` file before modification.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560838561-9304ea9c-aa4c-4e01-ad09-42c490b4e509.png)

## 2. Modifying the Device Tree

After disabling the functions of PH2 and PH3, they can be used as general-purpose GPIOs.

```text
vi OKT507-android-source/longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560838781-ac5c1098-094a-4471-ad25-efa1dbbdfbf0.png)

```text
vi OKT507-android-source/longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560838977-d82c20f0-8102-478b-a360-14822a9c6929.png)

## 3. Adding GPIO Permissions

```text
vi OKT507-android-source/android/device/softwinner/okt507-c/init.device.rc
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560839161-2669e28a-a080-4480-a19a-c2845281621f.png)​

## 4. Adding Application Access Permissions

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560839364-33d7aa8f-1632-4844-aa4e-3eccd286a9d4.png)

## 5. Setting the Application as a System-Level App

To set the app as `system_app`, a signature file and UID are required; see [Android System Build Manual, Section 5.2](https://forlinx-book.yuque.com/pxh4d1/ngtapw/zpkukxzl6p510upd#Qs9df) for details.

## IV. Modifying the Default GPIO Voltage Domain

The voltage domain of GPIO bank PE (corresponding to the OV5640-DVP camera pins) and GPIO bank PI (corresponding to the Gigabit Ethernet GMAC0 pins) defaults to 2.8 V. The voltage domain is controlled by the power management chip; to change it to 3.3 V, modify the related configuration.

## 1. Modifying the Device Tree File

After disabling the original functions of banks PE and PI, these two banks can be used as general-purpose GPIOs; then change their voltage-domain nodes to 3.3 V.

```text
vi longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560839684-e7ef946b-5853-49a3-8477-629163be6735.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560840030-dfad2a25-acb8-42a3-8082-23435f1ebfc5.png)

```text
vi longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560840276-3cc6824d-3961-4533-9054-8f80f9038889.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560840621-af06da4e-c9f6-4be4-abb3-e27719614d21.png)

```text
vi longan/device/config/chips/t507/configs/okt507/sys_config.fex
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729560840883-0ed5efc3-b75e-448a-9df5-ec34f94cae0e.png)

## 2. Test Method

The test method is the same as in Section 2.4 above.
