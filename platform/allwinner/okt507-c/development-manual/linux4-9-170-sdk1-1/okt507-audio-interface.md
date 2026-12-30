# OKT507 Audio Interface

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
| 13/10/2022 | V1.0 | Initial Version |
| 23/11/2022 | V1.1 | Added the method for specifying an external sound card for video playback. |
| 20/06/2023 | V1.2 | Added the method for avoiding pop noise. |

## Overview

This document introduces the audio interface on the OKT507-C development board; users can refer to it for operation.

## I. Switching the External Audio Codec to I2S

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437649550-a6cd91a0-4a13-4fbf-93f6-da439d8b0ef5.png)

Refer to the vendor document *T507_Android_Q Audio Module User Guide.pdf*.

The OKT507-C board uses `audiocodec` for LINEIN and LINEOUT; AudioHub's `Daudio1` (I2S1) is used for HDMI and `Daudio3` (I2S3) for the external codec.

To change the I2S used by an external codec, change the I2S pins and configure the audio channel accordingly.

The following takes changing I2S3 to I2S0 as an example:

## (I) Changing I2S3 to I2S0

### 1. Enabling `ahub_daudio0` and Configuring Its Pins

#### 1.1 Selecting Pins

Follow the actual hardware connections; pin selection can refer to *FETT507-C Pin Multiplexing Reference Table.xlsx* in the user documentation. One pin group is used here as an example.

PI0：H_I2S0_MCLK

PI1：H_I2S0_BCLK

PI2：H_I2S0_LRCK

PI3：H_I2S0_DOUT0

PI4：H_I2S0_DIN0

#### 1.2 Disabling the Default Function of the Selected Pins

The selected pins are used for `gmac` by default on the board (see *FETT507-C Pin Multiplexing Reference Table.xlsx* or the schematic); disable this default function.

Modify `kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi` and change `okay` to `disabled`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437649787-5a0019f7-1bda-48a9-94d3-1ad779f7f805.png)

#### 1.3 Enabling `ahub_daudio0` and Disabling `ahub_daudio3`

Modify `kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi` to enable the `ahub_daudio0` node and disable `ahub_daudio3`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437649990-2ba37fcb-1e74-4c02-8f08-ad2ebd9e2ecb.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437650302-29d378a1-417f-4012-9684-8ad841f8ec3c.png)

#### 1.4 Configuring Pins

Open `kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi` and check the pinctrl references of `ahub_daudio0`: `ahub_daudio0_pins_c` and `ahub_daudio0_pins_d`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437650508-5188c794-66f0-4385-9f5f-ce29d187329e.png)

Modify `kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi` to add the selected pins to `ahub_daudio0_pins_c` and `ahub_daudio0_pins_d`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437650769-f015e2a9-f1dd-452c-b66d-4f3097e2a286.png)

Build following the user compilation manual to generate the image, then test audio.

### 2. Audio Channel Configuration

After flashing the new image to the board, log in and check the current audio device nodes:

```text
root@forlinx:/# cat /proc/asound/cards
0 [audiocodec     ]: audiocodec - audiocodec
                   audiocodec
1 [sndahub       ]: sndahub - sndahub
                   sndahub
2 [sndhdmi       ]: sndhdmi - sndhdmi
                   sndhdmi
3 [sndwm89603001a ]: sndwm8960_3-001 - sndwm8960.3-001a
                   sndwm8960.3-001a
```

Sound card 1 is used to configure AudioHub; run `tinymix -D 1` to inspect its configuration.

- If changing I2S3 to I2S0, disable the I2S3 channel, enable the I2S0 channel, and configure input and output. It can be configured as follows:

```text
tinymix -D 1 1 1					//enable i2s0 input
tinymix -D 1 2 1					//enable i2s0 output
tinymix -D 1 7 0					//disable i2s3 input
tinymix -D 1 8 0					//disable i2s3 output
tinymix -D 1 14 I2S0_TXDIF
tinymix -D 1 16 APBIF_TXDIF1
tinymix -D 1 19 NONE
```

After configuring the audio channels, run `alsactl store` to sync the configuration to `/var/lib/alsa/asound.state`. Replace `OKT507-linux-sdk/platform/framework/auto/rootfs/var/lib/alsa/asound.state` in the SDK with this file, then run `./build.sh` for a full build to package the configuration into the image.

## (II) Changing I2S3 to I2S2

### 1. Enabling `ahub_daudio2` and Configuring Its Pins

#### 1.1 Selecting Pins

Follow the actual hardware connections; pin selection can refer to *FETT507-C Pin Multiplexing Reference Table.xlsx* in the user documentation. One pin group is used here as an example.

PG10：AP-CK32KO

PG11：BT-PCM-CLK

PG12：BT_HOST_WAKE_B

PG13：BT_WAKE_B

PG14：WIFI_HOST_WAKE_B

#### 1.2 Disabling the Default Function of the Selected Pins

Modify `kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi` and change `okay` to `disabled`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437651060-3ceefdfb-2c86-4f40-a993-0d33464192bf.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437651387-6b2bd241-dacb-49a3-85f1-4dd0b9f244d2.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437651653-d07f2ef1-7250-46ac-a551-a365eb6fb81d.png)

#### 1.3 Enabling `ahub_daudio2` and Disabling `ahub_daudio3`

Modify `kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi` to enable `ahub_daudio2` and disable `ahub_daudio3`, and modify `snddaudio2` and `snddaudio3`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437651905-08d1c1f1-c6f7-4ba0-9796-920ed45b0904.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437652112-5839a81d-37aa-4fe0-91b8-1eb3b97ec202.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437652300-e81e4212-0a82-4b81-96e9-2da3fb79b218.png)

#### 1.4 Configuring Pins

Open `kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi` and check the pinctrl references of `ahub_daudio2`: `ahub_daudio2_pins_a` and `ahub_daudio2_pins_b`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437652529-c6b86080-6540-4ccd-9d98-9b997d8698b9.png)

Modify `kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi` to add the selected pins to `ahub_daudio2_pins_a` and `ahub_daudio2_pins_b` ![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437652735-bed4e369-f66f-42d3-a496-a073200fc828.png)

Build following the user compilation manual to generate the image, then test audio.

### 2. Audio Channel Configuration

After flashing the new image to the board, log in and check the current audio device nodes:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437653022-1b636dd2-138b-4158-b455-ad8073c72616.png)

Sound card 1 is used to configure AudioHub; run `tinymix -D 1` to inspect its configuration.

- When changing I2S3 to I2S2, configure as follows:

```text
tinymix -D 1 5 1					//enable i2s2 input
tinymix -D 1 6 1					//enable i2s2 output
tinymix -D 1 7 0					//disable i2s3 input
tinymix -D 1 8 0					//disable i2s3 output
tinymix -D 1 14 I2S2_TXDIF
tinymix -D 1 18 APBIF_TXDIF1
tinymix -D 1 19 NONE
```

After configuring the audio channels, run `alsactl store` to sync the configuration to `/var/lib/alsa/asound.state`. Replace `OKT507-linux-sdk/platform/framework/auto/rootfs/var/lib/alsa/asound.state` in the SDK with this file, then run `./build.sh` for a full build to package the configuration into the image.

## (III) Common Issues When Changing I2S

### 1. Changing the Power Control GPIO Pin

The audio interface on the Forlinx OKT507-C board has a power enable pin, which is on the IO expander chip, as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437653287-15404974-d036-4bb8-af47-3bcdfe4ffa95.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437653581-a614e73a-9e46-4a98-9f9a-04762ef7cbfc.png)

1) If your hardware design uses the same solution as the development board, just follow the method above;

2) If your hardware design does not use a pin to control power enable, just follow the method above;

3) If your hardware design uses a different power enable pin, such as another regular pin on the core board, make the following change:

Taking replacing the default `CODEC_PWREN` pin with PG0 as an example,

a. First disable the default function of PG0; this is not described in detail here;

b. Modify the device tree `kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi`:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437653830-683f076e-42cc-4638-b41e-9708b53f40b3.png)

### 2. MCLK Has a Waveform but BCLK Does Not

T507 features a dedicated AudioHub chip. After changing the I2S interface, the corresponding audio channel must be configured; otherwise MCLK will have a waveform while BCLK does not.

## II. Specifying an External Sound Card for Video Playback

When playing video with `xplayerdemo` on OKT507, audio is output from LINEOUT by default (using the internal codec). To play audio through an external codec, modify the application and replace the related library files.

The modified and replacement test files are stored in the archive *Specifying a Sound Card for xplayerdemo Video Playback*.

## 1. Direct File Replacement

### Replacing Files on the Board

Flash the factory Linux image to the board, copy the replaceable test files from the archive via USB flash drive or TF card, and replace the corresponding library and executable files in the board's file system. The replacement paths are as follows:

```text
/usr/bin/xplayerdemo
/usr/lib/libsdk_player.so
```

After replacement, run `xplayerdemo` directly for testing.

#### Replacing Files in the Source Tree

Replace the source files from the replaceable files directory into the source tree; the paths under `OKT507-linux-sdk/` are as follows:

```text
platform/framework/auto/cmd_demo/xplayerdemo/xplayerdemo.cpp
platform/framework/auto/sdk_lib/include/soundControl_tinyalsa.h
platform/framework/auto/sdk_lib/lib64/libsdk_player.so
```

After replacement, run `./build.sh` to build and package the file system, then package the image and flash it for testing.

## 2. Manually Modifying the Source Code

You can also refer to the relevant patch files in the archive *Specifying a Sound Card for xplayerdemo Video Playback*.

Note: all modifications below are performed under the `OKT507-linux-sdk/` folder.

1. File: `platform/framework/auto/cmd_demo/xplayerdemo/xplayerdemo.cpp`

```text
#define SOUND_AHUB_CARD      1
#define SOUND_AHUB_DEVICE    1
#define SOUND_CARD      3
#define SOUND_DEVICE    0
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437654078-7387d79f-e508-445c-818a-639bacbb3074.png)

```text
SoundCtrl* sound = SoundDeviceCreate(SOUND_AHUB_CARD, SOUND_AHUB_DEVICE, SOUND_CARD, SOUND_DEVICE);
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437654435-35eba01d-5fdf-4583-99f5-e751fe1d211e.png)

2. File: `platform/framework/auto/sdk_lib/include/soundControl_tinyalsa.h`

```text
SoundCtrl* SoundDeviceCreate(int aHubCard, int aHubDevice, int card, int device);
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437654687-beba11a9-13b5-4e19-a628-88ee4e7c7986.png)

3. Replace the library file

Replace `patch/libsdk_player.so` from the source-code modification method in the archive with `platform/framework/auto/sdk_lib/lib64/libsdk_player.so` in the source tree.

Finally, perform a full SDK build following the user compilation manual (`./build.sh` copies the library into the final packaged file system). The resulting image plays video audio through the specified external sound card.

Note: the Qt video playback application also uses codec audio; replacing the library affects that Qt application.

## III. Avoiding Pop Noise with an Amplifier Chip

The LINEOUT interface of the built-in codec on T507 produces pop noise during audio playback. With a custom base board, this pop noise can be avoided by adding an external amplifier chip that is disabled (enters low-power mode) when the pop occurs.

The hardware wiring is shown below. PE13 is the amplifier control pin (PE15 in the software modification method refers to this PE13 because a jumper wire was used on PE15 during testing). The specific pin can be modified in the device tree.

![](https://cdn.nlark.com/yuque/0/2024/jpeg/22851183/1728437654952-ebc98a0b-135c-4867-821e-9aabc0c02048.jpeg)

Methods for both Linux and Android are provided, based on the following user documentation version; see the related patches and source files in the archive for details:

- `OKT507-C_Linux4.9+QT5.12` User Documentation 20220729 (updated 20221219)

## 1. Modification Method

### Modifying the Device Tree

All modifications below are performed under `OKT507-linux-sdk/kernel`.

Open `linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi`.

Find the codec device tree node and add a line so the driver can reference the GPIO later.

```text
codec-gpio = <&pio PE 15 1 2 2 0>;
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437655186-0424541f-22e9-4220-917e-716220d9d3fb.png)

#### Modifying the Driver

You can directly replace the relevant driver file with the prepared one in the archive *Pop Noise Avoidance Method - Linux*, replacing the file of the same name at `linux-4.9/sound/soc/sunxi/sun50iw9-codec.c`.

Open the driver file `linux-4.9/sound/soc/sunxi/sun50iw9-codec.c`.

Add:

```text
static struct gpio_config config;
static struct gpio_config *io_config = &config;
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437655411-e4ebaf05-8fc4-46f5-90bc-0e485a7da3ef.png)

```text
if (io_config->mul_sel)	
{
	gpio_set_value(io_config->gpio, !io_config->data);
}
```

* Note that these two sections differ; also note that the modification location differs in the Android file system.

```text
if (io_config->mul_sel)
{
	gpio_set_value(io_config->gpio, io_config->data);
}
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437655639-47619606-bed0-424d-a12b-f0d70a933047.png)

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

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728437655882-6b6a69b0-fb19-47ba-8020-610be0500f0f.png)

## 2. Test Method

After a successful build and flashing the image to the board,

refer to section [4.21.2 LINEOUT Playback](https://forlinx-book.yuque.com/pxh4d1/ngtapw/ys0y7mgqwgg2z4ec#6pg46) of the User Manual.

```text
root@forlinx:/# fltest_audioplayer /forlinx/media/test.mp3 -d codec //play the audio file test.mp3
======================================
|Space key | start or pause |
|Down key | stop |
|Left key | seek backend |
|Right key | seek forward |
|Up key | audio sink |
======================================
/forlinx/media/test.mp3 total ms:300016
[mp3 @ 0x294e9690] Could not update timestamps for skipped samples
```

Plug headphones into the LINEOUT interface to hear the sound.

## Attachments
