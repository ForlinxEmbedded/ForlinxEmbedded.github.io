# OKT507 Audio Interface (Android Application Note)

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
| 26/06/2023 | V1.0 | Initial Version |

## Overview

This document introduces the audio interface on the OKT507-C development board; users can refer to it for operation.

## I. Avoiding Pop Noise via the Power Amplifier Chip

The LINEOUT interface of the built-in codec on T507 produces pop noise during audio playback. With a custom base board, this pop noise can be avoided by adding an external amplifier chip that is disabled (enters low-power mode) when the pop occurs.

The hardware wiring is shown below. PE13 is the amplifier control pin (PE15 in the software modification method refers to this PE13 because a jumper wire was used on PE15 during testing). The specific pin can be modified in the device tree.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-audio-android-application-note/1728457077981_671c41cc_be81_49d2_b1d2_90b3cb0858c8.jpeg)

Methods for both Linux and Android are provided, based on the following user documentation version; see the related patches and source files in the archive for details:

· OKT507-C_Android10_User_Materials_20220822 (Updated 31/10/2022)

### Modification Method

#### 1.1 Modifying the Device Tree

All the following modifications are performed under `OKT507-android-source/longan/kernel`.

Open `linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi`.

Find the codec device tree node and add a line so the driver can reference the GPIO later.

codec-gpio = <&pio PE 15 1 2 2 0>;

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-audio-android-application-note/1728457078244_78775acc_3cc6_4936_a592_d3fe098ebb62.png)

##### 1.2 Modifying the Driver

You can directly replace the relevant driver file with the provided modified version, located in the `Pop Noise Avoidance Modification Method - Android` archive; replace the file of the same name at `linux-4.9/sound/soc/sunxi/sun50iw9-codec.c`.

Open the driver file `linux-4.9/sound/soc/sunxi/sun50iw9-codec.c`.

Add:

```text
static struct gpio_config config;
static struct gpio_config *io_config = &config;
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-audio-android-application-note/1728457078466_c7bc084c_db0f_40cb_801a_3aa6dce2a04e.png)

```text
if (io_config->mul_sel)	
{
	gpio_set_value(io_config->gpio, !io_config->data);
}
```

*Note that these two sections differ; note that the modification location differs for the Linux file system as well.

```text
if (io_config->mul_sel)
{
	gpio_set_value(io_config->gpio, io_config->data);
}
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-audio-android-application-note/1728457078716_37a12d5f_06f9_4263_a4cc_5ae1a3c21b7b.png)

```text
of_get_named_gpio_flags(np, "codec-gpio", 0, (enum of_gpio_flags *)&config);
ret = gpio_request(io_config->gpio, "codec-gpio");
if (ret) 
{
        gpio_free(io_config->gpio);
}
if (io_config->mul_sel)
{
gpio_direction_output(io_config->gpio, io_config->data);
}
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-audio-android-application-note/1728457078992_09317fbe_69b7_4aa0_b261_2ad72e4efffb.png)

### 2. Test Method

After a successful build and flashing the image to the board,

Refer to Section 3.5 Multimedia Testing in the User Manual and play audio with the music player.

You can also test with the `tinyplay` tool:

Copy a WAV audio file to the board's `/data` directory via USB.

```text
cp /mnt/media_rw/0000-006F/test.wav /data/
```

Testing with the `tinyplay` tool

```text
tinyplay /data/test.wav -d codec
```

## Attachments
