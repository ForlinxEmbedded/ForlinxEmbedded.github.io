# OK3568 5.10.160 Buildroot Changing Key Functions and Controlling GPIO

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/02/2025 | V1.0 | Initial release |

## 1. Overview
This document describes how to change key functions and the related configuration, using the OK3568 as an example.

## 2. Changing Key Functions
Key values are defined in `/3568/OK3568-Linux-sdk5.10/kernel/include/uapi/Linux/Input-event-codes.h`.

As shown below, the key function definitions are listed in this file. For example, `KEY_VOLUMEUP` (volume up) has the value `115`.

![Key code definitions](https://cdn.nlark.com/yuque/0/2026/png/58711201/1776911162170-4654f498-870e-4d47-89bb-3a7fd8adcf7a.png)

Device tree modification location:

![Device tree key configuration](https://cdn.nlark.com/yuque/0/2026/png/58711201/1776911296280-c60666c5-25bb-4e68-8508-abf36e74e1de.png)

The `linux,code` property defines the key function and can be changed to the desired function.

`press-threshold-microvolt` provides nominal voltage values. The driver automatically divides the voltage range into judgment intervals. When the ADC reading falls within an interval, the corresponding key is considered pressed.

The values of `press-threshold-microvolt` are voltage values determined by the hardware circuit design.

For the key driver, see:

```text
/home/forlinx/3568/OK3568-linux-sdk5.10/kernel/drivers/input/keyboard/adc-keys.c
```

The core voltage matching logic is in the `adc_keys_poll` function:

![adc_keys_poll](https://cdn.nlark.com/yuque/0/2026/png/58711201/1776911383723-09d58568-9961-46ff-9c6a-292f66d51d01.png)

This function runs periodically (the polling interval is determined by `poll-interval`), reads the ADC voltage, and decides which key event to report.

Important function definitions:

- `iio_read_channel_processed()` — read the voltage.
- `for (i = 0; i < st->num_keys; i++)` — find the closest key.
- `if (abs(st->keyup_voltage - value) < closest)` — determine that no key is pressed.
- `input_report_key()` and `input_sync()` — report the event.

## 3. Controlling GPIO with a Key
The following example shows how to control a GPIO with a key:

![Key GPIO example 1](https://cdn.nlark.com/yuque/0/2026/png/58711201/1776911495019-eeb064d0-52d4-40b5-8a24-158aa8dbf97b.png)
![Key GPIO example 2](https://cdn.nlark.com/yuque/0/2026/png/58711201/1776911500998-01b48f30-5fbe-40f5-907e-df8587ef4ed9.png)

```text
	gpio_keys: gpio-keys {
		compatible = "gpio-keys";
		autorepeat;
		pinctrl-names = "default";
		pinctrl-0 = <&func_key_gpio>;
		func_key {
			label = "Function Key";
			linux,code = <148>;
			gpios = <&gpio0 RK_PB3 GPIO_ACTIVE_LOW>;
			debounce-interval = <20>;
		};
	};
```

Add the following under the `pinctrl` node:

```text
	gpio_keys_pins {
		func_key_gpio: func-key-gpio {
			rockchip,pins = <0 RK_PB3 RK_FUNC_GPIO &pcfg_pull_up>;
		};
	};
```
