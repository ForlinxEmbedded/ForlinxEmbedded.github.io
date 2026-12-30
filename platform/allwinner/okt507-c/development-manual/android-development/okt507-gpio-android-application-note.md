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

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560834419_de430f0c_5a17_4fbc_9258_4078366d1079.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560834583_5153b60b_e84b_4884_aa5c_af8f736a94ed.png)

Currently, GPIO0–GPIO31 (32 pins in total) can be configured. For the meaning of pinctrl, refer to `T507_pinctrl Interface Usage Guide.pdf` in the original manufacturer materials folder on the network drive.

## II. Configuring GPIO in Android

This document uses the PH2 and PH3 pins of UART5 on the development board as an example; users may choose pins according to their actual situation. Disable the original function of the selected pins and configure them in the device tree of the desired function.

Note: The voltage domain of GPIO bank PE (corresponding to the OV5640-DVP camera pins) and GPIO bank PI (corresponding to the Gigabit Ethernet GMAC0 pins) defaults to 2.8 V. To change it to 3.3 V, refer to the method in Section IV.

The method is as follows:

### 1. Selecting Pins

Taking the multiplexing of PH2 and PH3 in UART5 as an example:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729561238872_b1565c36_b1a5_42dc_b278_83808b6f93de.png)

### 2. Modifying the Device Tree

**Disabling the Default Function of the Selected Pins**:

After disabling the functions of PH2 and PH3, they can be used as general-purpose GPIOs.

```text
vi OKT507-android-source/longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560835004_272bb770_0b51_4c8b_91cd_4cee8092e949.png)

```text
vi OKT507-android-source/longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560835207_28b757ac_3638_4c15_ae72_7b7010b8572c.png)

### 3. Modifying the Configuration

**Adding the GPIO Driver**

```text
vi OKT507-android-source/longan/kernel/linux-4.9/arch/arm64/configs/sun50iw9p1smp_t507_android_defconfig
```

Pay attention to the order of the additions!

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560835536_750971d6_06b8_414d_94d1_60783caa1972.png)

GPIO permission configuration:

```text
vi OKT507-android-source/android/device/softwinner/okt507-c/init.device.rc
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560835758_20d201f8_e150_4192_bbd1_53392b13a561.png)

PuTTY terminal output:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560836002_abd88dd7_c06a_4c95_8521_4a8b03ec5af8.png)

Compile and package to generate the image, then flash it.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560836213_5d24a15e_1f6e_402f_87aa_67d7b62ef9bb.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560836538_00141305_caac_4f14_ab39_7efe74b21892.png)

The node can be viewed under `/sys/class/`:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560836793_ac15178f_ffdf_44f5_b444_ede0d3d7829b.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560836988_e920cfb9_c5b4_4a15_9e47_b9b8d0c1e96f.png)

### 4. Test Method

**Enter `su` mode for testing**

GPIO pin value = (n - 1) * 32 + x (let A = 1, B = 2, and so on; H corresponds to 8; in PH2, x is 2).

The value corresponding to PH2 is: (8 - 1) x 32 + 2 = 226.

The value corresponding to PH3 is: (8 - 1) x 32 + 3 = 227.

**Entering `su` Mode:**

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560837304_7adcc9fa_616a_44ec_ae7d_14c7223bfc2a.png)

**Setting PH2 as Output**:

```text
echo 226 > /sys/class/gpio/export 
echo out > /sys/class/gpio/gpio226/direction 
echo 1 > /sys/class/gpio/gpio226/value //measure the voltage of PH2 with a multimeter, should be high(3.3V)
echo 0 > /sys/class/gpio/gpio226/value //measure the voltage of PH2 with a multimeter, should be low(0V)
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560837524_d6a85ed1_3ac5_4af2_b40f_8c19d110b5d8.png)

**Setting PH3 as Input**:

```text
echo 227 > /sys/class/gpio/export 
echo in > /sys/class/gpio/gpio227/direction //set to input mode
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560837740_736dab97_386f_4170_a81b_8571aca7abdb.png)

**Unexporting from the System**:

```text
echo 226 > /sys/class/gpio/unexport
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560838092_320e9bac_f5ab_4293_baf3_d5261ff7e59f.png)

```text
echo 227 > /sys/class/gpio/unexport
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560838305_ccaa1910_1e87_4538_a503_8b94cae31549.png)

## III. Granting Application Access Permissions for OKT507 GPIO

This document adds two GPIO pins, using PH2 and PH3 as examples. For pin selection, refer to `FETT507-C Pin Multiplexing Reference.xlsx` in the user materials.

### 1. Adding the GPIO Driver

```text
vi kernel/linux-4.9/arch/arm64/configs/sun50iw9p1smp_t507_android_defconfig
```

Back up the `sun50iw9p1smp_t507_android_defconfig` file before modification.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560838561_9304ea9c_aa4c_4e01_ad09_42c490b4e509.png)

### 2. Modifying the Device Tree

After disabling the functions of PH2 and PH3, they can be used as general-purpose GPIOs.

```text
vi OKT507-android-source/longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560838781_ac5c1098_094a_4471_ad25_efa1dbbdfbf0.png)

```text
vi OKT507-android-source/longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560838977_d82c20f0_8102_478b_a360_14822a9c6929.png)

### 3. Adding GPIO Permissions

```text
vi OKT507-android-source/android/device/softwinner/okt507-c/init.device.rc
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560839161_2669e28a_a080_4480_a19a_c2845281621f.png)​

### 4. Adding Application Access Permissions

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560839364_33d7aa8f_1632_4844_aa4e_3eccd286a9d4.png)

### 5. Setting the Application as a System-Level App

To set the app as `system_app`, a signature file and UID are required; see [Android System Build Manual, Section 5.2](https://forlinx-book.yuque.com/pxh4d1/ngtapw/zpkukxzl6p510upd#Qs9df) for details.

## IV. Modifying the Default GPIO Voltage Domain

The voltage domain of GPIO bank PE (corresponding to the OV5640-DVP camera pins) and GPIO bank PI (corresponding to the Gigabit Ethernet GMAC0 pins) defaults to 2.8 V. The voltage domain is controlled by the power management chip; to change it to 3.3 V, modify the related configuration.

### 1. Modifying the Device Tree File

After disabling the original functions of banks PE and PI, these two banks can be used as general-purpose GPIOs; then change their voltage-domain nodes to 3.3 V.

```text
vi longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560839684_e7ef946b_5853_49a3_8477_629163be6735.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560840030_dfad2a25_acb8_42a3_8082_23435f1ebfc5.png)

```text
vi longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560840276_3cc6824d_3961_4533_9054_8f80f9038889.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560840621_af06da4e_c9f6_4be4_abb3_e27719614d21.png)

```text
vi longan/device/config/chips/t507/configs/okt507/sys_config.fex
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-gpio-android-application-note/1729560840883_0ed5efc3_b75e_448a_9df5_ec34f94cae0e.png)

### 2. Test Method

The test method is the same as in Section 2.4 above.
