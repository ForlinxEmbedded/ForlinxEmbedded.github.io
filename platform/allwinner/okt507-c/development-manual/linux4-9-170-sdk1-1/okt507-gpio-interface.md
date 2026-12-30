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

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623744128-91b368fe-15f0-4b9c-9f69-9052a1d8ff76.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623744372-6ffcb7bb-a877-4b17-80d1-5d5fff179453.png)

Currently, GPIO0–GPIO31 (32 pins in total) can be configured. For the meaning of pinctrl, refer to `T507_pinctrl Interface Usage Guide.pdf` in the original manufacturer materials folder on the network drive.

## II. Configuring GPIO in the Kernel Stage

The PH2 pin used for UART5_TX is taken as an example to introduce GPIO configuration.

Note: The voltage domain of GPIO bank PE (corresponding to the OV5640-DVP camera pins) and GPIO bank PI (corresponding to the Gigabit Ethernet GMAC0 pins) defaults to 2.8 V. To change the voltage domain to 3.3 V, refer to the method in Section V.

## 1. Disabling the Default Function of the Selected Pin:

Modify the device tree to disable the original function of PH2; the pin can then be used as a general-purpose GPIO.

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623744785-8645cc77-4518-46e2-8ade-749bfea5a6cb.png)

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623745000-10e692c6-97a9-4842-bdf5-5cb49c3507cf.png)

## 2. Test Method

GPIO number = `(n - 1) * 32 + x`

(Let A = 1, B = 2, and so on; in PH2, H corresponds to 8 and x is 2.)

The value corresponding to PH2 is: (8 - 1) x 32 + 2 = 226.

For pins on an expander chip, the formula is: pin number = pin index on the chip + 488.

- **Setting PH2 as Output**:

```text
echo 226 > /sys/class/gpio/export
echo out > /sys/class/gpio/gpio226/direction 
echo 1 > /sys/class/gpio/gpio226/value    # measure the voltage of PH2 with a multimeter，should be high
echo 0 > /sys/class/gpio/gpio226/value    # measure the voltage of PH2 with a multimeter，should be low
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

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623745207-68e079ef-42e3-43b0-99ea-5dd47d3423a6.png)

The IO pins on the expander chip are referenced by Wi-Fi, Bluetooth, the MIPI camera TP2854, the DVP camera, and the lineout power enable pin. To retain these functions, these pins must be multiplexed onto core board pins.

This document uses the LCD pins on the development board as an example; users may choose according to their actual situation. Disable the original function of the selected pins and configure them in the device tree of the desired function. The method is as follows:

## 1. Selecting Pins

| Function | Pin Function | Pin on IO Expander | Pin on Core Board |
| --- | --- | --- | --- |
| mipi5640 or tp2854 | MIPI_RST | Pin 15 (P16) | PD1 |
| | MIPI_PWRDN | Pin 14 (P15) | PD3 |
| dvp5640 | CSI_RST | Pin 12 (P13) | PD5 |
| | CSI_PWRDN | Pin 11 (P12) | PD7 |
| Wi-Fi | WIFI_REG_ON | Pin 5 (P04) | PD17 |
| Bluetooth | BT_REG_ON | Pin 1 (P00) | PD18 |
| Codec | CODEC_PWREN | Pin 10 (P11) | PD13 |

## 2. Disabling `gpio_ext` and the Original Functions of Multiplexed Pins

Modify the device tree; after disabling the LCD function, this group of pins can be used as general-purpose GPIOs.

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C

Common.dtsi

### 2.1 Disabling the IO Expander Chip Function

Because the expander chip has been removed, disable its device tree node.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623745550-107205ae-10de-46c4-aa4e-74384a02158b.png)

### 2.2 Disabling the Functions of Pins to Be Multiplexed

Disable the LCD function. This document selects LCD pins for function multiplexing; users should disable the function of the pins they actually use.

Change `lcd_used` to `0`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623745777-4155eb9e-475c-40ac-a8ae-ec9e196b27f1.png)

Add `status = "disabled";` to the `lcd0` node.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623745970-10f89398-2c45-42c1-b5a0-56244493471b.png)

## 3. Changing the GPIOs Referenced in Device Nodes

### 3.1 MIPI-5640 Pin Configuration

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623746284-b57d2105-1ff1-4164-8f4b-19272fba3b0e.png)

### 3.2 TP2854 Pin Configuration

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common-TP2854M.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623746525-1b1262ca-cd4d-418b-868f-97751471f48a.png)

**Note: MIPI5640 and TP2854 share one MIPI interface, and both functions use the MIPI_PWRDN pin. Only one function can be used at a time, so this document selects the same pin when testing both functions.**

### 3.3 DVP-5640 Pin Configuration

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623746787-d6876e35-6ec9-43ec-af99-591f1b3724e5.png)

### 3.4 Wi-Fi Pin Configuration

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623747014-1578578d-a91c-45e1-bac5-c14173affcfb.png)

### 3.5 Bluetooth Pin Configuration

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623747190-2a5716a6-1530-430c-8fd3-0b8cc10637d1.png)

### 3.6 Audio Pins

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623747417-e4c9b45e-6d63-4e87-b4be-1d8182cec11b.png)

## 4. Test Method

Refer to the `OKT507-C_Linux User Manual` for the test method.

## IV. Adding GPIO Keys on OKT507

This document adds two GPIO keys, using PE5 and PE6 as examples. For pin selection, refer to `FETT507-C Pin Multiplexing Reference.xlsx` in the user materials.

## 1. How to Add GPIO Keys

### 1.1 Adding Kernel Configuration

- Note:

Before configuring, back up the file `OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/configs/sun50iw9p1smp_longan_defconfig` in advance.

vi OKT507-linux-sdk/kernel/linux-4.9/.config

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623747648-d14f4e37-8903-4fd7-a209-5e1652965b8f.png)

### 1.2 Adding the `key` Node

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623747914-8dbd1cb7-2f9f-4517-bdc3-fa6761f36bab.png)

The key codes are set as follows.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623748165-9e6d9f71-3b0f-4065-a42b-d8e434ef41a4.png)

The relevant key codes can be determined by inspecting `input-event-codes.h`.

vi OKT507-linux-sdk/kernel/linux-4.9/include/uapi/linux/input-event-codes.h

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623748365-93b1072c-2e28-4f61-b5be-c272a38d25f4.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623748579-90f0be06-78a5-497c-89c8-8b828690c554.png)

### 1.3 Adding Pin Definitions

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623748816-9b7cb043-0329-413e-b004-99e500256266.png)

### 1.4 Disabling Conflicting Functions

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623749029-d37581ca-e550-4c1c-9efa-b2443239828c.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719624802953-258bac08-c798-4302-b39b-d47868380069.png)

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623749471-809ba20c-f306-495f-b060-30fbe1bad6ac.png)

### 1.5 Driver Modifications

vi OKT507-linux-sdk/kernel/linux-4.9/drivers/input/keyboard/gpio_keys.c

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623749687-9cbcafe3-5450-4b31-acb5-9512a2c1ffbe.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623749872-b836e53e-3f65-422d-b48c-fd9cc8b9201a.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623750089-30b6c0c0-5403-4c1d-b393-2997fc5a0be3.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623750259-2c97e8f1-c0be-4084-a72b-9f35d680871c.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623750487-54a13ec3-7f72-41ca-b411-90549d4290a1.png)

## 2. Test Method

Enter `evtest` in the terminal window and select 7.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623750676-0a1abc0c-4eb2-4e42-98b2-8922ce3cb873.png)

## V. Modifying the Default GPIO Voltage Domain

The voltage domain of GPIO bank PE (corresponding to the OV5640-DVP camera pins) and GPIO bank PI (corresponding to the Gigabit Ethernet GMAC0 pins) defaults to 2.8 V. The voltage domain is controlled by the power management chip; to change it to 3.3 V, modify the related configuration.

## 1. Modifying the Device Tree File

After disabling the original functions of banks PE and PI, these two banks can be used as general-purpose GPIOs; then change their voltage-domain nodes to 3.3 V.

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623751061-5d65957d-71b2-40db-8bde-2188cecfcbda.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623751397-f36f9c38-0745-4b59-86c8-ad7da3aae790.png)

![](https://cdn.nlark.com/yuque/0/2025/png/45533488/1765331565924-2948908c-2b12-4d27-8e4a-9e9dd8bb4007.png)

vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623751597-0a5f666e-043d-4480-9857-ace2dab5dff5.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623751857-fb5d125c-0348-498e-950e-5dd523aa0df9.png)

Modify `OKT507-linux-sdk/device/config/chips/t507/configs/okt507/sys_config.fex`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719623752261-f6be30c1-81fa-4872-b292-219f098a721b.png)

## 2. Test Method

The test method is the same as in Section 2.2 above.

## VI. GPIO Configuration Notes

In the device tree, you can configure the pull-up/pull-down resistors and drive strength of a pin, as described below:

## 1. Pin Function Configuration

In the T507 device tree, the `allwinner,muxsel` property determines the pin function; see the header of the T507 pin multiplexing table for the mapping between specific values and functions.

There is also an `allwinner,function` property in the T507 pin device tree. This property does not directly participate in pin configuration and needs no special attention, but it must be retained; otherwise an error occurs at system startup and normal operation is affected.

Likewise, it is recommended to retain the `allwinner,pname` property.

## 2. Pin Pull-Up/Pull-Down Configuration

In the T507 device tree, the `allwinner,pull` property determines the pull-up/pull-down configuration: 0 means floating (no pull resistor configured), 1 means pull-up, and 2 means pull-down. Select according to actual requirements.

## 3. Pin Drive Strength Configuration

In the T507 device tree, the `allwinner,drive` property determines pin drive strength. This value determines the maximum drive current in milliamps, calculated as `(val + 1) * 10`.
