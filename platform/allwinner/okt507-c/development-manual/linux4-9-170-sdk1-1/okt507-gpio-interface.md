# OKT507 GPIO Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Linux 4.9.170. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/03/2021 | V1.0 | Initial Version |
| 202205.8 | V1.1 | 1. Added the implementation method for removing the IO expander while retaining expanded pin functions; 2. Corrected the erroneous test description in "GPIO Configuration in the Kernel Stage". |
| 20/06/2023 | V1.2 | 1. Added the method for changing the default GPIO voltage domain. |
| 29/06/2024 | V1.3 | 1. Corrected the method for changing the default GPIO voltage domain. |
| 29/10/2024 | V1.4 | 1. Added the formula for calculating IO expander pin numbers; 2. Added detailed device tree configuration instructions. |

## Overview

This document introduces how to use GPIO on the OKT507-C development board; users can refer to it for operation.

## I. Configuring GPIO in U-Boot

If you need to set a GPIO output high or low during the U-Boot stage, you can configure it in the device tree; refer to the LVDS power pins from Forlinx.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623744128_91b368fe_15f0_4b9c_9f69_9052a1d8ff76.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623744372_6ffcb7bb_a877_4b17_80d1_5d5fff179453.png)

Currently, GPIO0–GPIO31 (32 pins in total) can be configured. For the meaning of pinctrl, refer to `T507_pinctrl Interface Usage Guide.pdf` in the original manufacturer materials folder on the network drive.

## II. Configuring GPIO in the Kernel Stage

The PH2 pin used for UART5_TX is taken as an example to introduce GPIO configuration.

Note: The voltage domain of GPIO bank PE (corresponding to the OV5640-DVP camera pins) and GPIO bank PI (corresponding to the Gigabit Ethernet GMAC0 pins) defaults to 2.8 V. To change the voltage domain to 3.3 V, refer to the method in Section V.

### 1. Disabling the Default Function of the Selected Pin:

Modify the device tree to disable the original function of PH2; the pin can then be used as a general-purpose GPIO.

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623744785_8645cc77_4518_46e2_8ade_749bfea5a6cb.png)

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623745000_10e692c6_97a9_4842_bdf5_5cb49c3507cf.png)

### 2. Test Method

GPIO number = `(n - 1) * 32 + x`

(Let A = 1, B = 2, and so on; in PH2, H corresponds to 8 and x is 2.)

The value corresponding to PH2 is: (8 - 1) x 32 + 2 = 226.

For pins on an expander chip, the formula is: pin number = pin index on the chip + 488.

- **Setting PH2 as Output**:

```text
echo 226 > /sys/class/gpio/export
echo out > /sys/class/gpio/gpio226/direction 
echo 1 > /sys/class/gpio/gpio226/value    # measure the voltage of PH2 with a multimeter, should be high
echo 0 > /sys/class/gpio/gpio226/value    # measure the voltage of PH2 with a multimeter, should be low
```

- **Setting PH2 as Input**:

```text
echo 226 > /sys/class/gpio/export
echo in > /sys/class/gpio/gpio226/direction 	# set to input mode
```

- **Unexporting the GPIO:**

```text
echo 226 > /sys/class/gpio/unexport
```

## III. Removing the IO Expander Chip While Retaining Expanded Pin Functions

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623745207_68e079ef_42e3_43b0_99ea_5dd47d3423a6.png)

The IO pins on the expander chip are referenced by Wi-Fi, Bluetooth, the MIPI camera TP2854, the DVP camera, and the lineout power enable pin. To retain these functions, these pins must be multiplexed onto core board pins.

This document uses the LCD pins on the development board as an example; users may choose according to their actual situation. Disable the original function of the selected pins and configure them in the device tree of the desired function. The method is as follows:

### 1. Selecting Pins

| Function | Pin Function | Pin on IO Expander | Pin on Core Board |
| --- | --- | --- | --- |
| mipi5640 or tp2854 | MIPI_RST | Pin 15 (P16) | PD1 |
| | MIPI_PWRDN | Pin 14 (P15) | PD3 |
| dvp5640 | CSI_RST | Pin 12 (P13) | PD5 |
| | CSI_PWRDN | Pin 11 (P12) | PD7 |
| Wi-Fi | WIFI_REG_ON | Pin 5 (P04) | PD17 |
| Bluetooth | BT_REG_ON | Pin 1 (P00) | PD18 |
| Codec | CODEC_PWREN | Pin 10 (P11) | PD13 |

### 2. Disabling `gpio_ext` and the Original Functions of Multiplexed Pins

Modify the device tree; after disabling the LCD function, this group of pins can be used as general-purpose GPIOs.

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C

Common.dtsi

#### 2.1 Disabling the IO Expander Chip Function

Because the expander chip has been removed, disable its device tree node.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623745550_107205ae_10de_46c4_aa4e_74384a02158b.png)

#### 2.2 Disabling the Functions of Pins to Be Multiplexed

Disable the LCD function. This document selects LCD pins for function multiplexing; users should disable the function of the pins they actually use.

Change `lcd_used` to `0`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623745777_4155eb9e_475c_40ac_a8ae_ec9e196b27f1.png)

Add `status = "disabled";` to the `lcd0` node.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623745970_10f89398_2c45_42c1_b5a0_56244493471b.png)

### 3. Changing the GPIOs Referenced in Device Nodes

#### 3.1 MIPI-5640 Pin Configuration

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623746284_b57d2105_1ff1_4164_8f4b_19272fba3b0e.png)

#### 3.2 TP2854 Pin Configuration

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common-TP2854M.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623746525_1b1262ca_cd4d_418b_868f_97751471f48a.png)

**Note: MIPI5640 and TP2854 share one MIPI interface, and both functions use the MIPI_PWRDN pin. Only one function can be used at a time, so this document selects the same pin when testing both functions.**

#### 3.3 DVP-5640 Pin Configuration

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623746787_d6876e35_6ec9_43ec_af99_591f1b3724e5.png)

#### 3.4 Wi-Fi Pin Configuration

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623747014_1578578d_a91c_45e1_bac5_c14173affcfb.png)

#### 3.5 Bluetooth Pin Configuration

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623747190_2a5716a6_1530_430c_8fd3_0b8cc10637d1.png)

#### 3.6 Audio Pins

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623747417_e4c9b45e_6d63_4e87_b4be_1d8182cec11b.png)

### 4. Test Method

Refer to the `OKT507-C_Linux User Manual` for the test method.

## IV. Adding GPIO Keys on OKT507

This document adds two GPIO keys, using PE5 and PE6 as examples. For pin selection, refer to `FETT507-C Pin Multiplexing Reference.xlsx` in the user materials.

### 1. How to Add GPIO Keys

#### 1.1 Adding Kernel Configuration

- Note:

Before configuring, back up the file `OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/configs/sun50iw9p1smp_longan_defconfig` in advance.

vi OKT507-linux-sdk/kernel/linux-4.9/.config

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623747648_d14f4e37_8903_4fd7_a209_5e1652965b8f.png)

#### 1.2 Adding the `key` Node

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623747914_8dbd1cb7_2f9f_4517_bdc3_fa6761f36bab.png)

The key codes are set as follows.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623748165_9e6d9f71_3b0f_4065_a42b_d8e434ef41a4.png)

The relevant key codes can be determined by inspecting `input-event-codes.h`.

vi OKT507-linux-sdk/kernel/linux-4.9/include/uapi/linux/input-event-codes.h

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623748365_93b1072c_2e28_4f61_b5be_c272a38d25f4.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623748579_90f0be06_78a5_497c_89c8_8b828690c554.png)

#### 1.3 Adding Pin Definitions

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623748816_9b7cb043_0329_413e_b004_99e500256266.png)

#### 1.4 Disabling Conflicting Functions

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623749029_d37581ca_e550_4c1c_9efa_b2443239828c.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719624802953_258bac08_c798_4302_b39b_d47868380069.png)

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623749471_809ba20c_f306_495f_b060_30fbe1bad6ac.png)

#### 1.5 Driver Modifications

vi OKT507-linux-sdk/kernel/linux-4.9/drivers/input/keyboard/gpio_keys.c

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623749687_9cbcafe3_5450_4b31_acb5_9512a2c1ffbe.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623749872_b836e53e_3f65_422d_b48c_fd9cc8b9201a.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623750089_30b6c0c0_5403_4c1d_b393_2997fc5a0be3.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623750259_2c97e8f1_c0be_4084_a72b_9f35d680871c.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623750487_54a13ec3_7f72_41ca_b411_90549d4290a1.png)

### 2. Test Method

Enter `evtest` in the terminal window and select 7.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623750676_0a1abc0c_4eb2_4e42_98b2_8922ce3cb873.png)

## V. Modifying the Default GPIO Voltage Domain

The voltage domain of GPIO bank PE (corresponding to the OV5640-DVP camera pins) and GPIO bank PI (corresponding to the Gigabit Ethernet GMAC0 pins) defaults to 2.8 V. The voltage domain is controlled by the power management chip; to change it to 3.3 V, modify the related configuration.

### 1. Modifying the Device Tree File

After disabling the original functions of banks PE and PI, these two banks can be used as general-purpose GPIOs; then change their voltage-domain nodes to 3.3 V.

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623751061_5d65957d_71b2_40db_8bde_2188cecfcbda.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623751397_f36f9c38_0745_4b59_86c8_ad7da3aae790.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1765331565924_2948908c_2b12_4d27_8e4a_9e9dd8bb4007.png)

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623751597_0a5f666e_043d_4480_9857_ace2dab5dff5.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623751857_fb5d125c_0348_498e_950e_5dd523aa0df9.png)

Modify `OKT507-linux-sdk/device/config/chips/t507/configs/okt507/sys_config.fex`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-gpio-interface/1719623752261_f6be30c1_81fa_4872_b292_219f098a721b.png)

### 2. Test Method

The test method is the same as in Section 2.2 above.

## VI. GPIO Configuration Notes

In the device tree, you can configure the pull-up/pull-down resistors and drive strength of a pin, as described below:

### 1. Pin Function Configuration

In the T507 device tree, the `allwinner,muxsel` property determines the pin function; see the header of the T507 pin multiplexing table for the mapping between specific values and functions.

There is also an `allwinner,function` property in the T507 pin device tree. This property does not directly participate in pin configuration and needs no special attention, but it must be retained; otherwise an error occurs at system startup and normal operation is affected.

Likewise, it is recommended to retain the `allwinner,pname` property.

### 2. Pin Pull-Up/Pull-Down Configuration

In the T507 device tree, the `allwinner,pull` property determines the pull-up/pull-down configuration: 0 means floating (no pull resistor configured), 1 means pull-up, and 2 means pull-down. Select according to actual requirements.

### 3. Pin Drive Strength Configuration

In the T507 device tree, the `allwinner,drive` property determines pin drive strength. This value determines the maximum drive current in milliamps, calculated as `(val + 1) * 10`.
