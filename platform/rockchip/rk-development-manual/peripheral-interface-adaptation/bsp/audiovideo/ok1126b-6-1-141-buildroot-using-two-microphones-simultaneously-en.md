# OK1126B 6.1.141 Buildroot Using Two Microphones Simultaneously

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 15/04/2026 | V1.0 | Initial release |

## Overview

This article provides a method for using two microphones simultaneously on RV1126 and generating stereo audio.

## 1. Introduction

### 1.1 Objectives

The current RV1126B development board exposes only one microphone. Some users need two microphones for left/right channel capture, so this article provides a method to multiplex two microphones and capture left and right channels separately for reference.

### 1.2 Hardware Environment
Default microphone circuit on the RV1126 development board:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok1126b-6-1-141-buildroot-using-two-microphones-simultaneously-en/1776214171978_c7d211d9_d49c_4a59_8e85_c1e2d43779d3.png)

Route the two microphones according to the circuit above.


## 2. Modification Method

Supporting two microphones simultaneously only requires modifying the device tree:

```diff
diff --git a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK1126B-S-common.dtsi b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK1126B-S-common.dtsi
index d6b47352c..85184dfe7 100644
--- a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK1126B-S-common.dtsi
+++ b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK1126B-S-common.dtsi
@@ -99,7 +99,7 @@ acodec_sound: acodec-sound {
                rockchip,format = "i2s";
                rockchip,mclk-fs-mapping = <256 1024>;
                rockchip,cpu = <&sai2>;
-               rockchip,codec = <&audio_codec_pmu>, <&acdcdig_dsm>;
+               rockchip,codec = <&audio_codec_pmu>, <&audio_codec>, <&acdcdig_dsm>;
        };

        pdm_codec: dummy-codec {
@@ -278,6 +278,10 @@ &audio_codec_pmu {
        status = "okay";
 };

+&audio_codec {
+       status = "okay";
+};
+
 &sai2 {
        status = "okay";
        /delete-property/ pinctrl-names;
```

## 3. Verification Method

After power-on, record four-channel audio directly with the following command:

```shell
root@OK1126B-buildroot:~# arecord -D hw:0,0 -c 4 -r 44100 -f S16_LE -d 10 mic-4ch.wav
```

Recorded audio waveform:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok1126b-6-1-141-buildroot-using-two-microphones-simultaneously-en/1776214612206_5a6ae00a_ebe2_49c6_b6bf_ef50c66a22b4.png)

Because ADC0 and ADC1 of RV1126B each occupy a separate I2S data line, namely SDI0 and SDI1, by default each SDI receives 2 channels of identical data. For example, the left and right channels on SDI0 both carry MIC0 data connected to ADC0, while the left and right channels on SDI1 both carry MIC1 data connected to ADC1.

As shown above, channels 1 and 2 both come from mic0, and channels 3 and 4 both come from mic1. To combine mic0 and mic1 into stereo audio, use the following command to combine channels 1 and 3:

```shell
root@OK1126B-buildroot:~# sox mic-4ch.wav ch13.wav remix 1 3
```

Assembled audio:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok1126b-6-1-141-buildroot-using-two-microphones-simultaneously-en/1776214664279_0d03d5a0_cda0_4a9c_8aef_6b7a5fcdc20c.png)

In testing, mic0 corresponds to the right ear channel and mic1 to the left ear channel.

To swap left and right channels, swap the channel order in the command:

```shell
root@OK1126B-buildroot:~# sox mic-4ch.wav ch31.wav remix 3 1
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok1126b-6-1-141-buildroot-using-two-microphones-simultaneously-en/1776214733774_634af078_334a_4e5f_953a_b141824c625a.png)

To enable loopback capture on SDI0 and SDI1, configure with the following command:

```shell
root@OK1126B-buildroot:~# amixer -c 0 cset numid=14 1
root@OK1126B-buildroot:~# amixer -c 0 cset numid=15 1
root@OK1126B-buildroot:~# amixer -c 0 cset numid=22 1
root@OK1126B-buildroot:~# amixer -c 0 cset numid=23 1
root@OK1126B-buildroot:~# arecord -D hw:0,0 -c 4 -r 44100 -f S16_LE -d 10 mic-4ch-huicai.wav
```

```text
Recording WAVE 'mic-4ch-huicai.wav' : Signed 16 bit Little Endian, Rate 44100 Hz, Channels 4
```

The recorded audio waveform is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok1126b-6-1-141-buildroot-using-two-microphones-simultaneously-en/1776215215254_447017e2_169c_4906_8c97_283e67d8d9ef.png)
