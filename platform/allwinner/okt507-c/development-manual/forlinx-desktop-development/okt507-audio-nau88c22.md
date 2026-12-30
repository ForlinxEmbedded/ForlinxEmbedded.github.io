# OKT507 Audio Interface: Adapting the NAU88C22 Audio Chip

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
| 26/10/2026 | V1.0 | Initial Version |

## Overview

This document introduces the file system interface on the OKT507-C development board; users can refer to it for operation.

## I. Modifying the Source Code

### 1. Modifying the Device Tree

```text
diff --git a/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi b/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
index 58050f38d..61834292c 100644
--- a/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
+++ b/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
@@ -297,9 +297,15 @@
 			wm8960@1a {
 				compatible = "wlf,wm8960";
 				reg = <0x1a>;
+				status = "disabled";
+			};
+
+			nau8822@1a {
+				compatible = "nuvoton,nau8822";
+				reg = <0x1a>;
 				status = "okay";
 			};
-			
+
 			gpio_ext: gpio_ext@22 {
 				compatible = "ti,tca6424";
 				reg = <0x22>;
@@ -548,7 +554,7 @@
 		ahub_daudio3: ahub_daudio3@0x05097000{
 			pinconfig 		= <0x01>;
 			frametype 		= <0x00>;
-			pcm_lrck_period 	= <0>;
+			pcm_lrck_period 	= <0x0>;
 			slot_width_select 	= <0x20>;
 			daudio_master 		= <0x04>;
 			audio_format 		= <0x01>;
@@ -574,8 +580,8 @@
 		};

snddaudio3: sound@3{
-			sunxi,snddaudio-codec = "wm8960.3-001a";
-			sunxi,snddaudio-codec-dai = "wm8960-hifi";
+			sunxi,snddaudio-codec = "nau8822.3-001a";
+			sunxi,snddaudio-codec-dai = "nau8822-hifi";
status = "okay";
};
```

### 2. Modifying the Audio Configuration File

```text
diff --git a/linux-4.9/arch/arm64/configs/sun50iw9p1smp_longan_defconfig b/linux-4.9/arch/arm64/configs/sun50iw9p1smp_longan_defconfig
index b8b630e63..f11ce2127 100755
--- a/linux-4.9/arch/arm64/configs/sun50iw9p1smp_longan_defconfig
+++ b/linux-4.9/arch/arm64/configs/sun50iw9p1smp_longan_defconfig
@@ -3041,6 +3041,7 @@ CONFIG_SND_SOC_WM8960=y
 # CONFIG_SND_SOC_WM8978 is not set
 # CONFIG_SND_SOC_WM8985 is not set
 # CONFIG_SND_SOC_NAU8810 is not set
+CONFIG_SND_SOC_NAU8822=y
 # CONFIG_SND_SOC_TPA6130A2 is not set
 CONFIG_SND_SOC_AC107=y
 # CONFIG_SND_SIMPLE_CARD is not set.
 diff --git a/linux-4.9/sound/soc/codecs/Kconfig b/linux-4.9/sound/soc/codecs/Kconfig
index eb3ce44f3..60fb65dc7 100644
--- a/linux-4.9/sound/soc/codecs/Kconfig
+++ b/linux-4.9/sound/soc/codecs/Kconfig
@@ -94,6 +94,7 @@ config SND_SOC_ALL_CODECS
 	select SND_SOC_ML26124 if I2C
 	select SND_SOC_NAU8810 if I2C
 	select SND_SOC_NAU8825 if I2C
+	select SND_SOC_NAU8822 if I2C
 	select SND_SOC_HDMI_CODEC
 	select SND_SOC_PCM1681 if I2C
 	select SND_SOC_PCM179X_I2C if I2C
@@ -1082,6 +1083,10 @@ config SND_SOC_NAU8810
 	tristate "Nuvoton Technology Corporation NAU88C10 CODEC"
 	depends on I2C

+config SND_SOC_NAU8822
+	tristate "Nuvoton Technology Corporation NAU88C22 CODEC"
+	depends on I2C
+
config SND_SOC_NAU8825
tristate

diff --git a/linux-4.9/sound/soc/codecs/Makefile b/linux-4.9/sound/soc/codecs/Makefile
index 8eb8046dd..e883657af 100644
--- a/linux-4.9/sound/soc/codecs/Makefile
+++ b/linux-4.9/sound/soc/codecs/Makefile
@@ -87,6 +87,7 @@ snd-soc-max9860-objs := max9860.o
snd-soc-mc13783-objs := mc13783.o
snd-soc-ml26124-objs := ml26124.o
snd-soc-nau8810-objs := nau8810.o
+snd-soc-nau8822-objs := nau8822.o
snd-soc-nau8825-objs := nau8825.o
snd-soc-hdmi-codec-objs := hdmi-codec.o
snd-soc-pcm1681-objs := pcm1681.o
@@ -318,6 +319,7 @@ obj-$(CONFIG_SND_SOC_MAX9860)	+= snd-soc-max9860.o
obj-$(CONFIG_SND_SOC_MC13783)	+= snd-soc-mc13783.o
obj-$(CONFIG_SND_SOC_ML26124)	+= snd-soc-ml26124.o
obj-$(CONFIG_SND_SOC_NAU8810)   += snd-soc-nau8810.o
+obj-$(CONFIG_SND_SOC_NAU8822)   += snd-soc-nau8822.o
obj-$(CONFIG_SND_SOC_NAU8825)   += snd-soc-nau8825.o
obj-$(CONFIG_SND_SOC_HDMI_CODEC)	+= snd-soc-hdmi-codec.o
obj-$(CONFIG_SND_SOC_PCM1681)	+= snd-soc-pcm1681.o
```

### 3. Modifying Audio-Related Drivers

```text
diff --git a/linux-4.9/sound/soc/sunxi/sunxi-snddaudio.c b/linux-4.9/sound/soc/sunxi/sunxi-snddaudio.c
index 4e0d2140b..5ea827db1 100644
--- a/linux-4.9/sound/soc/sunxi/sunxi-snddaudio.c
+++ b/linux-4.9/sound/soc/sunxi/sunxi-snddaudio.c
@@ -64,7 +64,7 @@ static int sunxi_snddaudio_hw_params(struct snd_pcm_substream *substream,
 #ifdef CONFIG_AHUB_FREQ_REQ
 	freq = 90316800;
 #else
-		freq = 22579200;
+	freq = 22579200;
 #endif
 		break;
 	default:
@@ -84,7 +84,8 @@ static int sunxi_snddaudio_hw_params(struct snd_pcm_substream *substream,
 		dev_warn(card->dev, "codec dai set fmt failed
");

/* set system clk div */
-	if (strcmp(codec_dai->name, "wm8960-hifi") == 0) {
+	if (strcmp(codec_dai->name, "nau8822-hifi") == 0 ||
+			strcmp(codec_dai->name, "wm8960-hifi") == 0) {
if (params_format(params) == SNDRV_PCM_FORMAT_S16_LE)
clk_div = freq / params_rate(params) / 16 / params_channels(params);
else if (params_format(params) == SNDRV_PCM_FORMAT_S24_LE)
@@ -98,7 +99,8 @@ static int sunxi_snddaudio_hw_params(struct snd_pcm_substream *substream,
if (ret < 0)
return ret;

-	if (strcmp(codec_dai->name, "wm8960-hifi") == 0) {
+	if (strcmp(codec_dai->name, "nau8822-hifi") == 0 ||
+			strcmp(codec_dai->name, "wm8960-hifi") == 0) {
ret = snd_soc_dai_set_pll(codec_dai, WM8960_SYSCLK_MCLK, 0, freq / 8, freq / 8);
if (ret)
return ret;
```

After modification, rebuild and package a new image file.

## II. Testing

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-audio-nau88c22/1793785000305_375c7728_91ce_4615_814c_4c4072155274.png)
