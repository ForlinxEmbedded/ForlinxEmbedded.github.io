# OK3568 Linux 5.10 Precise Timing Control of a Single GPIO

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/01/2026 | V1.0 | Initial release |

## Overview

This article introduces the implementation solution for independently controlling a GPIO (pulling high/low and holding for a specified duration) on the OK3568-C platform under the Linux 5.10 system. Other platforms can also refer to this, but there may be differences between different platforms and versions, requiring customers to modify it themselves to suit their own use. Intended Use Individually control a specific GPIO, allowing it to be pulled high or low and held for a specified duration (in seconds or microseconds), without affecting other GPIOs in the system.

Instructions for Use
The general GPIO driver (gpiolib framework, pinctrl-rockchip.c) is the common code path shared by all GPIOs. The requests and level settings for hundreds of pins in the system all pass through it. If the general driver is modified to meet the timing requirements of a particular pin:

1. The modified logic is on the common path, and the behavior of other pins will also change, or a special judgment of "only effective for this pin" must be added to the framework, making the common code increasingly convoluted.

2. Subsequent kernel upgrades and troubleshooting of other GPIO issues will be affected by this change.

3. If the duration of the high and low levels is implemented through a script, it cannot achieve microsecond precision. The sleep command in the command line is generally (1~10 ms).


Risk-free approach:

Add a separate small platform driver that binds only this pin through the device tree. The driver's probe only requests and operates the single GPIO referenced in the DTS node, with zero coupling to the system's other pins. Any additions or removals only concern this single pin. This is the purpose of adding a separate driver for a single GPIO.

# Implementation Method
1. Create a new file: kernel/drivers/misc/gpio_pulse.c. Driver behavior: Immediately output a high level (default state) during probe, then lower the reset-pulse-us for microseconds after a delay of reset-delay-ms milliseconds, and then raise it again and maintain it:

```shell
#include <linux/delay.h>
#include <linux/gpio/consumer.h>
#include <linux/module.h>
#include <linux/of.h>
#include <linux/platform_device.h>
#include <linux/workqueue.h>

struct reset_pulse {
	struct device *dev;
	struct gpio_desc *gpio;
	struct delayed_work work;
	unsigned int delay_ms;
	unsigned int pulse_us;
};

static void reset_pulse_work(struct work_struct *work)
{
	struct delayed_work *dwork = to_delayed_work(work);
	struct reset_pulse *rp = container_of(dwork, struct reset_pulse, work);

	gpiod_set_value_cansleep(rp->gpio, 0);
	udelay(rp->pulse_us);
	gpiod_set_value_cansleep(rp->gpio, 1);

	dev_info(rp->dev, "reset pulse done: low %uus\n", rp->pulse_us);
}

static int reset_pulse_probe(struct platform_device *pdev)
{
	struct device *dev = &pdev->dev;
	struct reset_pulse *rp;

	rp = devm_kzalloc(dev, sizeof(*rp), GFP_KERNEL);
	if (!rp)
		return -ENOMEM;

	rp->dev = dev;
	rp->gpio = devm_gpiod_get(dev, "reset", GPIOD_OUT_HIGH);
	if (IS_ERR(rp->gpio)) {
		dev_err(dev, "failed to get reset gpio\n");
		return PTR_ERR(rp->gpio);
	}

	rp->delay_ms = 20000;
	rp->pulse_us = 300;
	of_property_read_u32(dev->of_node, "reset-delay-ms", &rp->delay_ms);
	of_property_read_u32(dev->of_node, "reset-pulse-us", &rp->pulse_us);

	INIT_DELAYED_WORK(&rp->work, reset_pulse_work);
	schedule_delayed_work(&rp->work, msecs_to_jiffies(rp->delay_ms));

	platform_set_drvdata(pdev, rp);
	dev_info(dev, "reset pulse scheduled: delay %ums, low %uus\n",
		 rp->delay_ms, rp->pulse_us);

	return 0;
}

static int reset_pulse_remove(struct platform_device *pdev)
{
	struct reset_pulse *rp = platform_get_drvdata(pdev);

	cancel_delayed_work_sync(&rp->work);

	return 0;
}

static const struct of_device_id reset_pulse_of_match[] = {
	{ .compatible = "forlinx,gpio3a3-reset" },
	{ }
};
MODULE_DEVICE_TABLE(of, reset_pulse_of_match);

static struct platform_driver reset_pulse_driver = {
	.probe	= reset_pulse_probe,
	.remove	= reset_pulse_remove,
	.driver	= {
		.name		= "gpio-reset-pulse",
		.of_match_table	= reset_pulse_of_match,
	},
};
module_platform_driver(reset_pulse_driver);

MODULE_AUTHOR("Forlinx");
MODULE_DESCRIPTION("GPIO reset pulse: default high, delayed low pulse");
MODULE_LICENSE("GPL");
```

Note: The driver described above is an example that implements startup confirmation and controls the high-low time (time accurate to microseconds). If there are other requirements, you can directly have the AI modify it according to your needs.

2. Add a line at the end of kernel/drivers/misc/Makefile

```shell
obj-y += gpio_pulse.o
```

The name must match the prefix of the driver file name

3. Add the following node at the end of the board-level device tree file kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi:

```shell
	gpio3a3-reset {
		compatible = "forlinx,gpio3a3-reset";
		reset-gpios = <&gpio3 3 GPIO_ACTIVE_HIGH>;
		reset-delay-ms = <20000>;
		reset-pulse-us = <300>;
		status = "okay";
	};
```

Then perform the compilation and flashing test.
