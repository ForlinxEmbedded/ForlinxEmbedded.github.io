# OK3576 Ubuntu 24.04 SPI-to-ADC Adaptation for the AD7606

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2026/12/04 | V1.0 | Initial release |

## Overview

This document describes the AD7606 device tree and kernel driver adaptation on the OK3576 Ubuntu 24.04 platform, implementing single-point reads and multi-channel continuous acquisition based on the IIO framework.

## 1. Wiring Schematic
The AD7606 is wired in SPI mode; the power supplies share a common ground to ensure signal stability.

RANGE, OS0/OS1/OS2, and RST are controlled by host GPIOs to configure the input range, oversampling, and reset.

CVA and CVB are shorted together and driven by the host to trigger simultaneous conversion.

BUSY provides conversion status feedback.

CS, SCLK, and DOUT connect to the SPI bus.

DB15 is pulled low to select SPI interface mode.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-adc/ok3576-ubuntu-24-04-spi-to-adc-adaptation-for-the-ad7606-en/d17_img001.png)

Disable `eth1` and multiplex GMAC1 to SPI mode.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-adc/ok3576-ubuntu-24-04-spi-to-adc-adaptation-for-the-ad7606-en/d17_img002.png)

The right-side pin header of the AD7606 adapter board connects to the SoM for SPI and control/status signals; the left-side reserved pads connect to the analog voltages to be measured.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-adc/ok3576-ubuntu-24-04-spi-to-adc-adaptation-for-the-ad7606-en/d17_img003.png)

The wiring diagram is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-adc/ok3576-ubuntu-24-04-spi-to-adc-adaptation-for-the-ad7606-en/d17_img004.png)

The wiring between the OK3576 SoM and the AD7606 module is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-adc/ok3576-ubuntu-24-04-spi-to-adc-adaptation-for-the-ad7606-en/d17_img005.png)

The reserved pads on the left are connected to 5V, 3.3V, and 1.8V for testing.

## 2. Kernel Configuration
Kernel configuration path: `Device Drivers → Industrial I/O support → Analog to digital converters`. Select "Analog Devices AD7606 ADC driver with spi interface support" to enable SPI interface support for the AD7606.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-adc/ok3576-ubuntu-24-04-spi-to-adc-adaptation-for-the-ad7606-en/d17_img006.png)

Save the changes, build the kernel, and flash `boot.img` to the board.

### GPIO-Triggered Acquisition
In the device tree, set the `gmac1` node to `disabled` to disable the `eth1` Ethernet function, release the pins, and multiplex them to `spi1` for AD7606 SPI communication.

The SPI node description is as follows:

```bash
&spi1 {
	status = "okay";
	pinctrl-names = "default";
	pinctrl-0 = <&spi1m1_pins
				&spi1m1_csn0>;

		ad7606@0 {
        compatible = "adi,ad7606-8";
        reg = <0>;                          /* Corresponds to csn0 */
        spi-max-frequency = <20000000>;     /* 20MHz */
        spi-cpol;                           /* AD7606 requires Mode 3 */
        spi-cpha;

        interrupt-parent = <&gpio3>;        /* GPIO bank to which BUSY belongs */
        interrupts = <RK_PD4 IRQ_TYPE_EDGE_FALLING>;  /* BUSY falling edge */

        adi,conversion-start-gpios = <&gpio2 RK_PC0 GPIO_ACTIVE_HIGH>; /* CVA/CVB */
        reset-gpios = <&gpio3 RK_PD5 GPIO_ACTIVE_HIGH>;                /* RST */

        adi,oversampling-ratio-gpios = <&gpio2 RK_PC6 GPIO_ACTIVE_HIGH>, /* OS0 */
                                <&gpio2 RK_PC7 GPIO_ACTIVE_HIGH>, /* OS1 */
                                <&gpio2 RK_PD0 GPIO_ACTIVE_HIGH>; /* OS2 */

		adi,range-gpios = <&gpio2 RK_PD1 GPIO_ACTIVE_HIGH>; /* Analog input range: high level = ±5 V, low level = ±10 V */

        status = "okay";
    };
};
```

### PWM Hardware-Triggered Acquisition
Enable a PWM channel. In this test, the backlight PWM node is commented out and reused; in actual use, you can create a new PWM node as needed.

```bash
diff --git a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
index 42810fc7f..cfe1677df 100644
--- a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
@@ -48,45 +48,45 @@ back-key {
 		};
 	};

-	backlight: backlight {
-		compatible = "pwm-backlight";
-		pwms = <&pwm0_2ch_0 0 25000 0>;
-		brightness-levels = <
-			  0  20  20  21  21  22  22  23
-			 23  24  24  25  25  26  26  27
-			 27  28  28  29  29  30  30  31
-			 31  32  32  33  33  34  34  35
-			 35  36  36  37  37  38  38  39
-			 40  41  42  43  44  45  46  47
-			 48  49  50  51  52  53  54  55
-			 56  57  58  59  60  61  62  63
-			 64  65  66  67  68  69  70  71
-			 72  73  74  75  76  77  78  79
-			 80  81  82  83  84  85  86  87
-			 88  89  90  91  92  93  94  95
-			 96  97  98  99 100 101 102 103
-			104 105 106 107 108 109 110 111
-			112 113 114 115 116 117 118 119
-			120 121 122 123 124 125 126 127
-			128 129 130 131 132 133 134 135
-			136 137 138 139 140 141 142 143
-			144 145 146 147 148 149 150 151
-			152 153 154 155 156 157 158 159
-			160 161 162 163 164 165 166 167
-			168 169 170 171 172 173 174 175
-			176 177 178 179 180 181 182 183
-			184 185 186 187 188 189 190 191
-			192 193 194 195 196 197 198 199
-			200 201 202 203 204 205 206 207
-			208 209 210 211 212 213 214 215
-			216 217 218 219 220 221 222 223
-			224 225 226 227 228 229 230 231
-			232 233 234 235 236 237 238 239
-			240 241 242 243 244 245 246 247
-			248 249 250 251 252 253 254 255
-		>;
-		default-brightness-level = <100>;
-	};
+	// backlight: backlight {
+	// 	compatible = "pwm-backlight";
+	// 	pwms = <&pwm0_2ch_0 0 25000 0>;
+	// 	brightness-levels = <
+	// 		  0  20  20  21  21  22  22  23
+	// 		 23  24  24  25  25  26  26  27
+	// 		 27  28  28  29  29  30  30  31
+	// 		 31  32  32  33  33  34  34  35
+	// 		 35  36  36  37  37  38  38  39
+	// 		 40  41  42  43  44  45  46  47
+	// 		 48  49  50  51  52  53  54  55
+	// 		 56  57  58  59  60  61  62  63
+	// 		 64  65  66  67  68  69  70  71
+	// 		 72  73  74  75  76  77  78  79
+	// 		 80  81  82  83  84  85  86  87
+	// 		 88  89  90  91  92  93  94  95
+	// 		 96  97  98  99 100 101 102 103
+	// 		104 105 106 107 108 109 110 111
+	// 		112 113 114 115 116 117 118 119
+	// 		120 121 122 123 124 125 126 127
+	// 		128 129 130 131 132 133 134 135
+	// 		136 137 138 139 140 141 142 143
+	// 		144 145 146 147 148 149 150 151
+	// 		152 153 154 155 156 157 158 159
+	// 		160 161 162 163 164 165 166 167
+	// 		168 169 170 171 172 173 174 175
+	// 		176 177 178 179 180 181 182 183
+	// 		184 185 186 187 188 189 190 191
+	// 		192 193 194 195 196 197 198 199
+	// 		200 201 202 203 204 205 206 207
+	// 		208 209 210 211 212 213 214 215
+	// 		216 217 218 219 220 221 222 223
+	// 		224 225 226 227 228 229 230 231
+	// 		232 233 234 235 236 237 238 239
+	// 		240 241 242 243 244 245 246 247
+	// 		248 249 250 251 252 253 254 255
+	// 	>;
+	// 	default-brightness-level = <100>;
+	// };

 	dp0_sound: dp0-sound {
 		status = "disabled";
@@ -539,14 +539,14 @@ &mipidcphy0 {
 };

 &dsi {
-	status = "okay";
+	status = "disabled";
 	//rockchip,lane-rate = <1000>;
 	dsi_panel: panel@0 {
 		status = "okay";
 		compatible = "simple-panel-dsi";
 		reg = <0>;
 		power-supply = <&vcc3v3_lcd_n>;
-		backlight = <&backlight>;
+		// backlight = <&backlight>;
 		reset-delay-ms = <10>;
 		enable-delay-ms = <10>;
 		prepare-delay-ms = <10>;
@@ -1275,7 +1275,7 @@ ad7606@0 {
         interrupt-parent = <&gpio3>;        /* GPIO bank to which BUSY belongs */
         interrupts = <RK_PD4 IRQ_TYPE_EDGE_FALLING>;  /* BUSY falling edge */

-        adi,conversion-start-gpios = <&gpio2 RK_PC0 GPIO_ACTIVE_HIGH>; /* CVA/CVB */
+        // adi,conversion-start-gpios = <&gpio2 RK_PC0 GPIO_ACTIVE_HIGH>; /* GPIO:CVA/CVB */

         reset-gpios = <&gpio3 RK_PD5 GPIO_ACTIVE_HIGH>;
 		            /* RST */
```

By default the driver is GPIO-triggered. If `conversion-start` is commented out, the driver will not load, so the driver must be modified as follows:

```bash
diff --git a/drivers/iio/adc/ad7606.c b/drivers/iio/adc/ad7606.c
index ba24f9952..abde8d2a8 100644
--- a/drivers/iio/adc/ad7606.c
+++ b/drivers/iio/adc/ad7606.c
@@ -133,7 +133,9 @@ static irqreturn_t ad7606_trigger_handler(int irq, void *p)

 	iio_trigger_notify_done(indio_dev->trig);
 	/* The rising edge of the CONVST signal starts a new conversion. */
-	gpiod_set_value(st->gpio_convst, 1);
+	// gpiod_set_value(st->gpio_convst, 1);
+	if (st->gpio_convst)
+    gpiod_set_value(st->gpio_convst, 1);

 	mutex_unlock(&st->lock);

@@ -145,7 +147,10 @@ static int ad7606_scan_direct(struct iio_dev *indio_dev, unsigned int ch)
 	struct ad7606_state *st = iio_priv(indio_dev);
 	int ret;

-	gpiod_set_value(st->gpio_convst, 1);
+	// gpiod_set_value(st->gpio_convst, 1);
+	if (st->gpio_convst)
+    gpiod_set_value(st->gpio_convst, 1);
+
 	ret = wait_for_completion_timeout(&st->completion,
 					  msecs_to_jiffies(1000));
 	if (!ret) {
@@ -158,7 +163,9 @@ static int ad7606_scan_direct(struct iio_dev *indio_dev, unsigned int ch)
 		ret = st->data[ch];

 error_ret:
-	gpiod_set_value(st->gpio_convst, 0);
+	// gpiod_set_value(st->gpio_convst, 0);
+	if (st->gpio_convst)
+    gpiod_set_value(st->gpio_convst, 0);

 	return ret;
 }
@@ -431,7 +438,9 @@ static int ad7606_request_gpios(struct ad7606_state *st)
 {
 	struct device *dev = st->dev;

-	st->gpio_convst = devm_gpiod_get(dev, "adi,conversion-start",
+	// st->gpio_convst = devm_gpiod_get(dev, "adi,conversion-start",
+	// 	GPIOD_OUT_LOW);
+	st->gpio_convst = devm_gpiod_get_optional(dev, "adi,conversion-start",
 					 GPIOD_OUT_LOW);
 	if (IS_ERR(st->gpio_convst))
 		return PTR_ERR(st->gpio_convst);
@@ -476,7 +485,9 @@ static irqreturn_t ad7606_interrupt(int irq, void *dev_id)
 	struct ad7606_state *st = iio_priv(indio_dev);

 	if (iio_buffer_enabled(indio_dev)) {
-		gpiod_set_value(st->gpio_convst, 0);
+		// gpiod_set_value(st->gpio_convst, 0);
+		if (st->gpio_convst)
+    	gpiod_set_value(st->gpio_convst, 0);
 		iio_trigger_poll_chained(st->trig);
 	} else {
 		complete(&st->completion);
@@ -500,7 +511,9 @@ static int ad7606_buffer_postenable(struct iio_dev *indio_dev)
 {
 	struct ad7606_state *st = iio_priv(indio_dev);

-	gpiod_set_value(st->gpio_convst, 1);
+	// gpiod_set_value(st->gpio_convst, 1);
+	if (st->gpio_convst)
+    gpiod_set_value(st->gpio_convst, 1);

 	return 0;
 }
@@ -509,7 +522,9 @@ static int ad7606_buffer_predisable(struct iio_dev *indio_dev)
 {
 	struct ad7606_state *st = iio_priv(indio_dev);

-	gpiod_set_value(st->gpio_convst, 0);
+	// gpiod_set_value(st->gpio_convst, 0);
+	if (st->gpio_convst)
+    gpiod_set_value(st->gpio_convst, 0);

 	return 0;
 }

```

Make the AD7606 `convst` pin an optional GPIO and add a NULL-pointer check to support external PWM triggering.

## 3. Testing
```bash
cat /sys/bus/iio/devices/iio:device0/name
ls /sys/bus/spi/devices/
zcat /proc/config.gz | grep AD7606
ls /sys/bus/iio/devices/iio:device0/ | grep in_voltage
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-adc/ok3576-ubuntu-24-04-spi-to-adc-adaptation-for-the-ad7606-en/d17_img007.png)

### GPIO-Triggered Test
**1. Single-Point Read**

Connect different voltages (5V, 3.3V, and 1.8V) to pin V1 of the adapter board in turn.

```bash
root@ok3576-ubuntu24:~# cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw
32767
root@ok3576-ubuntu24:~# cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw
21830
root@ok3576-ubuntu24:~# cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw
11676
```

Read the ADC scaling factor:

```bash
root@ok3576-ubuntu24:~# cat /sys/bus/iio/devices/iio:device0/in_voltage_scale
0.152588
```

For example, with the range set to ±5 V, the voltage for `in_voltage0_raw` is: 32767 × 0.152588 mV ≈ 4999.85 mV ≈ 5.00 V.

**2. Continuous Data Acquisition**

In IIO, a single-point read of a channel raw value directly triggers a single conversion by the driver without going through the scan queue or buffer; no scan channel enable is required.

Continuous buffered acquisition packs data into a stream based on the scan mechanism. Enabling channels in `scan_elements` specifies which channels are included in the scan queue; only then does the kernel send the corresponding channel samples to the buffer for continuous reading via `/dev/iio:deviceX`.

```bash
# Enable all 8 channels
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage0_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage1_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage2_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage3_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage4_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage5_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage6_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage7_en

# Confirm that enabling succeeded
cat /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage1_en

# Enable the buffer to capture 1 second of data
echo 128 > /sys/bus/iio/devices/iio:device0/buffer/length
echo 1 > /sys/bus/iio/devices/iio:device0/buffer/enable
timeout 1 cat /dev/iio:device0 > test_8ch.bin
ls -l test_8ch.bin

```

Read the ADC value of each channel before testing for verification.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-adc/ok3576-ubuntu-24-04-spi-to-adc-adaptation-for-the-ad7606-en/d17_img008.png)

Channel 1 reads `0x0ad4`, i.e. 2772 in decimal; ... and channel 8 reads `0x2eeb`, i.e. 12011 in decimal. The data is correct.

Run 1 s and 600 s acquisitions respectively and save the data to binary files.

```bash
root@ok3576-ubuntu24:~# echo128 > /sys/bus/iio/devices/iio:device0/buffer/length
root@ok3576-ubuntu24:~# echo 1 > /sys/bus/iio/devices/iio:device0/buffer/enable
root@ok3576-ubuntu24:~# timeout 1 cat /dev/iio:device0 > test_8ch.bin
root@ok3576-ubuntu24:~# ls -l test 8ch.bin
rW-r---- 1 root root 543536 Feb 22 03:35 test 8ch.bin
```

The 1-second file size is **543,536 bytes**.

Calculation:

One frame of 8 channels = 16 bytes. In 1 second, 543,536 ÷ 16 = 33,971 frames were acquired, i.e. an actual continuous sampling rate of approximately 34 kHz.

```bash
root@ok3576-ubuntu24:~# timeout 300 cat /dev/iio:device0 > 8ch_test_5min.bin
root@ok3576-ubuntu24:~# ls -l 8ch_test_5min.bin
-rw-r--r-- 1 root root 154528016 Feb 22 04:34 8ch_test_5min.bin
```

One frame of 8 channels = 16 bytes. In 300 seconds, 154,528,016 ÷ 16 ÷ 300 ≈ 32,193 frames per second, i.e. an actual continuous sampling rate of approximately 33 kHz.

### PWM-Triggered Test
This test uses PWM as the external trigger source for the AD7606, configured at 25.6 kHz, together with the IIO buffer for 8-channel simultaneous continuous sampling.

First, check the onboard PWM controller node, export the `pwm0` channel, set the period to 39062 ns, duty cycle to 19531 ns, and polarity to normal, then enable the PWM output to generate fixed-frequency trigger pulses.

```bash
root@ok3576-ubuntu24:~# ls /sys/class/pwm/
pwmchip0
root@ok3576-ubuntu24:~# cd /sys/class/pwm/pwmchip0/
root@ok3576-ubuntu24:/sys/class/pwm/pwmchip0#
root@ok3576-ubuntu24:/sys/class/pwm/pwmchip0# cat /sys/kernel/debug/pwm
platform/27330000.pwm, 1 PWM device
 pwm-0   ((null)              ): period: 0 ns duty: 0 ns polarity: normal
root@ok3576-ubuntu24:/sys/class/pwm/pwmchip0#
root@ok3576-ubuntu24:/sys/class/pwm/pwmchip0# echo 0 > export
root@ok3576-ubuntu24:/sys/class/pwm/pwmchip0# cd pwm0/
root@ok3576-ubuntu24:/sys/class/pwm/pwmchip0/pwm0# echo 39062 > period
root@ok3576-ubuntu24:/sys/class/pwm/pwmchip0/pwm0# echo 19531 > duty_cycle
root@ok3576-ubuntu24:/sys/class/pwm/pwmchip0/pwm0# echo normal > polarity
root@ok3576-ubuntu24:/sys/class/pwm/pwmchip0/pwm0# echo 1 > enable
root@ok3576-ubuntu24:/sys/class/pwm/pwmchip0/pwm0#
```

On the IIO device side, enable the 8 voltage sampling channels in turn, set the IIO ring buffer length to 4096, and enable buffer acquisition.

```bash
root@ok3576-ubuntu24:~# echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage0_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage1_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage2_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage3_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage4_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage5_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage6_en
echo 1 > /sys/bus/iio/devices/iio:device0/scan_elements/in_voltage7_en
root@ok3576-ubuntu24:~#
root@ok3576-ubuntu24:~# echo 4096 > /sys/bus/iio/devices/iio:device0/buffer/length
root@ok3576-ubuntu24:~# echo 1 > /sys/bus/iio/devices/iio:device0/buffer/enable
```

Read raw sample data from `/dev/iio:device0` and run 60 s and 120 s acquisitions, saving to binary files for subsequent sampling-rate verification.

```bash
root@ok3576-ubuntu24:~# timeout 60 cat /dev/iio:device0 > test_8ch_60s.bin
root@ok3576-ubuntu24:~# ls -l test_8ch_60s.bin
-rw-r--r-- 1 root root 24645984 Feb 22 11:02 test_8ch_60s.bin
root@ok3576-ubuntu24:~# timeout 120 cat /dev/iio:device0 > test_8ch_120s.bin
root@ok3576-ubuntu24:~# ls -l test_8ch_120s.bin
-rw-r--r-- 1 root root 49188448 Feb 22 11:09 test_8ch_120s.bin
```

Calculation:

60-second acquisition: 24,645,984 ÷ 16 ÷ 60 ≈ 25.6 kHz.

120-second acquisition: 49,188,448 ÷ 16 ÷ 120 ≈ 25.6 kHz.

Stable continuous data acquisition at 25.6 kHz is achieved.

**Note: `cat` is only for short verification tests; it can prove that the PWM output frequency data can be read normally without packet loss. For long-term stable acquisition, use another acquisition method.**
