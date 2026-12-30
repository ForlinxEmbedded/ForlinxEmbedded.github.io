# OKT507 GPIO Interface (Linux Application Note)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Forlinx Desktop 18.04. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/03/2021 | V1.0 | Initial Version |
| 18/05/2022 | V1.1 | 1. Added the implementation method for removing the IO expander while retaining expanded pin functions; 2. Corrected the erroneous test description in "GPIO Configuration in the Kernel Stage". |
| 27/06/2023 | V1.2 | Added the method for changing the default voltage domain. |
| 29/06/2024 | V1.3 | Corrected the method for changing the default voltage domain. |

## Overview

This document introduces how to use GPIO on the OKT507-C development board; users can refer to it for operation.

## I. Configuring GPIO in U-Boot

If you need to set a GPIO output high or low during the U-Boot stage, you can configure it in the device tree; refer to the LVDS power pins from Forlinx.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625697629-96ff611a-4659-4320-93a1-39682440c8ea.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625697813-22d863ca-9bcf-4a27-8f7c-3cfe566c55dd.png)

Currently, GPIO0–GPIO31 (32 pins in total) can be configured. For the meaning of pinctrl, refer to `T507_pinctrl Interface Usage Guide.pdf` in the original manufacturer materials folder on the network drive.

## II. Configuring GPIO in the Kernel Stage

The PH2 pin used for UART5_TX is taken as an example to introduce GPIO configuration.

## 1. Disabling the Default Function of the Selected Pin:

Modify the device tree to disable the original function of PH2; the pin can then be used as a general-purpose GPIO.

Note: The voltage domain of GPIO bank PE (corresponding to the OV5640-DVP camera pins) and GPIO bank PI (corresponding to the Gigabit Ethernet GMAC0 pins) defaults to 2.8 V. To change the voltage domain to 3.3 V, refer to the method in Section V.

vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625698008-c9cc0944-6a67-4118-8ad8-cfe7d9b5fe28.png)

vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625698209-f2ae044e-a105-4bfb-ada4-0a854ceb01cc.png)

## 2. Test Method

GPIO number = `(n - 1) * 32 + x`

(Let A = 1, B = 2, and so on; in PH2, H corresponds to 8 and x is 2.)

The value corresponding to PH2 is: (8 - 1) x 32 + 2 = 226.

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

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625698423-83bc4e03-2439-4da4-8785-5d12fb518e0f.png)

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

vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

### 2.1 Disabling the IO Expander Chip Function

Because the expander chip has been removed, disable its device tree node.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625698648-07c052d4-840a-45b8-996d-eb6cb99ef4b4.png)

### 2.2 Disabling the Functions of Pins to Be Multiplexed

Disable the LCD function. This document selects LCD pins for function multiplexing; users should disable the function of the pins they actually use.

Change `lcd_used` to `0`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625698801-0f01b620-38ca-4951-bd72-6ffbd6db846e.png)

Add `status = "disabled";` to the `lcd0` node.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625699134-c586ae55-f724-4e2d-a284-712e93c31d4d.png)

## 3. Changing the GPIOs Referenced in Device Nodes

### 3.1 MIPI-5640 Pin Configuration

vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625699334-8494ab36-e254-49c4-a779-7f2e879be63e.png)

### 3.2 TP2854 Pin Configuration

vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common-TP2854M.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625699619-a5d7d149-f7e1-4b4c-84d2-62975d2f1ba9.png)

**Note: MIPI5640 and TP2854 share one MIPI interface, and both functions use the MIPI_PWRDN pin. Only one function can be used at a time, so this document selects the same pin when testing both functions.**

### 3.3 DVP-5640 Pin Configuration

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625699881-d2a1d350-5c65-4a25-bfc8-55df7fd292c2.png)

### 3.4 Wi-Fi Pin Configuration

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625700126-dfd9c185-df49-4c9a-9526-7cbbec34da76.png)

### 3.5 Bluetooth Pin Configuration

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625700335-ff1ee667-1e13-42cc-8e12-09f7ff89964d.png)

### 3.6 Audio Pins

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625700501-95752485-532b-4ecc-8cbf-c2f1a925a8f8.png)

## 4. Test Method

Refer to the `OKT507-C_Linux User Manual` for the test method.

## IV. Adding GPIO Keys on OKT507

This document adds two GPIO keys, using PE5 and PE6 as examples. For pin selection, refer to `FETT507-C Pin Multiplexing Reference.xlsx` in the user materials.

## 1. How to Add GPIO Keys

### 1.1 Adding Kernel Configuration

- Note:

Before configuring, back up the file `kernel/linux-4.9/arch/arm64/configs/sun50iw9p1smp_longan_defconfig` in advance.

vi kernel/linux-4.9/.config

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625700657-21bd5143-3b48-4641-b110-e92980d8bfd4.png)

### 1.2 Adding the `key` Node

vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625700848-8d0f03b8-4fdc-429b-bb40-9e65bda36c14.png)

The key codes are set as follows.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625701023-ca2694a0-706c-4730-bf42-946dced5c047.png)

The relevant key codes can be determined by inspecting `input-event-codes.h`.

vi kernel/linux-4.9/include/uapi/linux/input-event-codes.h

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625701278-fde8086e-9a45-4ce5-950b-71bac905733f.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625701435-cfc813bb-90db-473a-a130-6fbd19ad429c.png)

### 1.3 Adding Pin Definitions

vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625701644-fa0dc1c6-70de-4e53-b197-6173962b52b4.png)

### 1.4 Disabling Conflicting Functions

vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625701885-932c9896-1bca-4ed2-8c4c-35f108fa4ac2.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625702072-efd078eb-cd13-453b-852f-c6dda89ec3ba.png)

vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625702266-463dbc9c-3f6d-4502-991a-3d2c6a670c36.png)

### 1.5 Driver Modifications

vi kernel/linux-4.9/drivers/input/keyboard/gpio_keys.c

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625702467-5964c403-90a3-4ef3-a2c4-1fa6e6ebb3cc.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625702674-58ec9397-2bfa-4eaf-9956-12db7d27058c.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625702876-e025a735-d3a5-4ecd-980e-68f59e899c9e.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625703050-552035d0-60c3-46bb-a5e1-e2a2df6e27d6.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625703270-9b05fc2a-30d6-47f3-8cad-4a124d07672c.png)

## 2. Test Method

Enter `evtest` in the terminal window and select 7.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625703564-3bd21084-a0f4-404c-a04e-dc76eca17894.png)

## V. Modifying the Default GPIO Voltage Domain

The voltage domain of GPIO bank PE (corresponding to the OV5640-DVP camera pins) and GPIO bank PI (corresponding to the Gigabit Ethernet GMAC0 pins) defaults to 2.8 V. The voltage domain is controlled by the power management chip; to change it to 3.3 V, modify the related configuration.

## 1. Modifying the Device Tree File

After disabling the original functions of banks PE and PI, these two banks can be used as general-purpose GPIOs; then change their voltage-domain nodes to 3.3 V.

vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625703903-84324a87-3969-4c68-87a0-82c30bbd4988.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625704210-cc538622-c96b-479c-9401-2f037b405545.png)

vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625704425-35788606-9614-4bba-a1a1-a5ca38e8d41c.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625704631-eb543ca2-dfd0-46bc-8e28-37ef79acbc58.png)

Modify `OKT507-linux-sdk/device/config/chips/t507/configs/okt507/sys_config.fex`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719625704825-13522d0d-94e2-4693-b8e4-6e216f6d6d6a.png)

## 2. Test Method

The test method is the same as in Section 2.2 above.
