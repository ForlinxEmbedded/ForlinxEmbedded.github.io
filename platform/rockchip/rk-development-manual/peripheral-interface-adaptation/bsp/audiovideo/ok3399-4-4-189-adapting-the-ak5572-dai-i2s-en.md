# OK3399 4.4.189 Adapting the AK5572 (DAI: I2S)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/12/2024 | V1.0 | Initial release |

## Overview

This article describes how to adapt the ak5572 codec on the OK3399 4.4.189 platform.

# I. Related Source Code and Materials
The default SDK does not include a driver for ak5572, so we write one based on the datasheet.

[ak5572.c](https://forlinx-book.yuque.com/attachments/yuque/0/2024/c/45447432/1735529486198-1a8a0796-f258-4e47-ba2d-ef94b36ec2d5.c)

[ak5572.h](https://forlinx-book.yuque.com/attachments/yuque/0/2024/h/45447432/1735529490274-54bd0a56-be21-4dd0-9cd8-057a5895c720.h)

[ak5572_dts.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2024/patch/45447432/1735529494958-c1a3e217-08c7-4fb1-beb8-e1faa3571d04.patch)

[ak5572en-en-datasheet.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2024/pdf/45447432/1735529501775-8a3694de-1a57-4799-b9c9-c44999cd0ff6.pdf)

## II. Device Tree Configuration
```json
// machine section
wm8960_sound: wm8960-sound {
  status = "okay";
  compatible = "simple-audio-card";
  simple-audio-card,format = "i2s";
  simple-audio-card,name = "RKWM8960";
  simple-audio-card,mclk-fs = <256>;
  simple-audio-card,widgets =
  "Microphone", "Mic Jack",
  "Line", "Line In",
  "Line", "Line Out",
  "Speaker", "Speaker",
  "Headphone", "Headphone Jack";
  simple-audio-card,routing =
  "Headphone Jack", "HP_L",
  "Headphone Jack", "HP_R",
  "Speaker", "SPK_LP",
  "Speaker", "SPK_LN",
  "Speaker", "SPK_RP",
  "Speaker", "SPK_RN",
  "LINPUT1", "Mic Jack",
  "LINPUT3", "Mic Jack",
  "RINPUT1", "Mic Jack",
  "RINPUT2", "Mic Jack";
  simple-audio-card,cpu {
  sound-dai = <&i2s0>;
};
simple-audio-card,codec {
  sound-dai = <&wm8960>;
};
};
// Configure ak5572
ak5572_sound: ak5572-sound {
  status = "okay";
  compatible = "simple-audio-card";
  simple-audio-card,format = "i2s";
  simple-audio-card,name = "RKAK5572";
  //mclk = 256fs = 256 * 48000hz
  simple-audio-card,mclk-fs = <256>;
  simple-audio-card,widgets =
  "Line", "Line In",
  "Line", "Line Out";
  simple-audio-card,routing =
  "ADC Ch1", "AIN1",
  "SDTO", "ADC Ch1",
  "ADC Ch2", "AIN2",
  "SDTO", "ADC Ch2";
  simple-audio-card,cpu {
  sound-dai = <&i2s1>;
};
simple-audio-card,codec {
  sound-dai = <&ak5572>;
};
};

// Enable i2s0 and i2s1
&i2s1 {
  status = "okay";
  // Sample width 24-bit, normal output
  //fs=48000hz，bclk=128fs
  rockchip,bclk-fs = <128>;
  rockchip,xfer-mode = <1>; 
  rockchip,i2s-broken-burst-len;
  rockchip,capture-channels = <2>;
  #sound-dai-cells = <0>;
};

&i2s0 {
  status = "okay";
  #sound-dai-cells = <0>;
  rockchip,i2s-broken-burst-len;
  rockchip,playback-channels = <2>;
  rockchip,capture-channels = <2>;
};

&i2c2 {
  status = "okay";
  i2c-scl-rising-time-ns = <300>;
  i2c-scl-falling-time-ns = <15>;

  wm8960: wm8960@1a {
  #sound-dai-cells = <0>;
  compatible = "wlf,wm8960";
  reg = <0x1a>;
  wlf,shared-lrclk;
  hp-volume = <20>;
  spk-volume = <3>;
  status = "okay";
};

ak5572: ak5572@10 {
  #sound-dai-cells = <0>;
  compatible = "forlinx,ak5572";
  // compatible = "asahi-kasei,ak5558";
  reg = <0x10>;
  wlf,shared-lrclk;
  clocks = <&cru SCLK_I2S_8CH_OUT>;
  assigned-clocks = <&cru SCLK_I2SOUT_SRC>;
  assigned-clock-parents = <&cru  SCLK_I2S1_8CH>;
  clock-names = "mclk";
  pinctrl-names = "default";
  pinctrl-0 = <&i2s_8ch_mclk>, <&ak5572_reset>;
  reset-gpios = <&gpio4 24 GPIO_ACTIVE_LOW>;

  hp-volume = <20>;
  spk-volume = <3>;
  status = "okay";
};
...
};
```

## III. Driver Source Code
Reference source code is provided at the beginning of this article.

Codec code flow: I2C (SPI) Probe -> obtain I2S clock -> generate regmap pointer ->

initialize registers via regmap -> register the sound card -> implement other sound card callbacks.

### 3.1 Key Structures
```c
/* AK5572 Codec Private Data */
struct ak5572_priv {
    // mclk clock
    struct clk *mclk;
    struct snd_soc_codec codec;
    struct regmap *regmap;
    struct i2c_client *i2c;
    struct gpio_desc *reset_gpiod; /* Reset & Power down GPIO */
    int slots;
    int slot_width;
};

// Default register configuration
static const struct reg_default ak5572_reg[] = {
    { 0x0, 0xFF },	/*	0x00	AK5572_00_POWER_MANAGEMENT1	*/
    { 0x1, 0x01 },	/*	0x01	AK5572_01_POWER_MANAGEMENT2	*/
    { 0x2, 0x01 },	/*	0x02	AK5572_02_CONTROL1		*/
    { 0x3, 0x00 },	/*	0x03	AK5572_03_CONTROL2		*/
    { 0x4, 0x00 },	/*	0x04	AK5572_04_CONTROL3		*/
    { 0x5, 0x00 }	/*	0x05	AK5572_05_DSD			*/
};

static const struct snd_soc_dapm_widget ak5572_dapm_widgets[] = {
    /* Analog Input */
    SND_SOC_DAPM_INPUT("AIN1"),
    SND_SOC_DAPM_INPUT("AIN2"),

    SND_SOC_DAPM_ADC("ADC Ch1", NULL, AK5572_00_POWER_MANAGEMENT1, 0, 0),
    SND_SOC_DAPM_ADC("ADC Ch2", NULL, AK5572_00_POWER_MANAGEMENT1, 1, 0),

    SND_SOC_DAPM_AIF_OUT("SDTO", "Capture", 0, SND_SOC_NOPM, 0, 0),
};

// Routing configuration
static const struct snd_soc_dapm_route ak5572_intercon[] = {
    {"ADC Ch1", NULL, "AIN1"},
    {"SDTO", NULL, "ADC Ch1"},

    {"ADC Ch2", NULL, "AIN2"},
    {"SDTO", NULL, "ADC Ch2"},
};

// Sound card operations
static const struct snd_soc_dai_ops ak5572_dai_ops = {
    .startup        = ak5572_startup,
    .hw_params	= ak5572_hw_params,
    .set_fmt	= ak5572_set_dai_fmt,
    .set_tdm_slot   = ak5572_set_tdm_slot,
};

// codec_dai description
static struct snd_soc_dai_driver ak5572_dai = {
    .name = "ak5572-aif",
    .capture = {
        .stream_name = "Capture",
        .channels_min = 1,
        .channels_max = 2,
        .rates = AK5572_RATES,
        .formats = AK5572_FORMATS,
    },
    .ops = &ak5572_dai_ops,
};
```

### 3.2 Components
The components added here are controlled via alsamix commands to modify registers.

```c
// Add mclk widget
static const char * const mclk_texts[] = {
	"128fs, 24M","192fs, 24M","256fs, 12M","256fs, 24M",
	"384fs, 36M","384fs, 18M","512fs, 24M","768fs, 36M",
	"64fs, 24M","32fs, 24M","96fs, 36M","48fs, 36M",
	"64fs, 49.1M","1024fs, 32M","NA","Auto",
};

/* Associate widgets with registers:
 * Parameter 1: reg_addr; parameter 2: start associating from bit 3 of reg_addr,
 * parameter 3: number of widgets corresponding to register values (16 widgets here, so bits 3:6 of reg are used); parameter 4: widget array
*/
static const struct soc_enum ak5572_mclk_enum[] = {
	SOC_ENUM_SINGLE(AK5572_02_CONTROL1, 3,
			ARRAY_SIZE(mclk_texts), mclk_texts),
};

// Add a new component
static const struct snd_kcontrol_new ak5572_snd_controls[] = {
    ....
	SOC_ENUM("AK5572 Audio Data Interface Modes Select", ak5572_dif_enum[0]),

	SOC_ENUM("AK5572 Mclk Select", ak5572_mclk_enum[0]),
    ....
};
```

## IV. Test Method Using ALSA Tools
The use of ALSA tools is not described here. Note the sampling rate of ak5572; <font style="color:rgb(51, 51, 51);">remember to set the correct sampling rate when using arecord.</font>

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3399-4-4-189-adapting-the-ak5572-dai-i2s-en/1735530217763_e8a21b62_5542_491b_bb99_beb79e5e6fba.png)

Test results: recording at 32/48/96/192k sampling rates meets the customer's requirements. (The customer initially required only the first four sample rates; the last two also work once the correct mclk and fs are configured.)

## V. Issues Encountered
### 5.1 The 4.4 kernel machine does not support the components API; the kernel build fails
The 4.4 kernel only supports the older snd_soc_codec API; components support was added in kernel 5.1 and later.

Solution: use the older snd_soc_codec API.

```c
static int ak5572_probe(struct snd_soc_codec *codec)
{
    struct ak5572_priv *ak5572 = snd_soc_codec_get_drvdata(codec);
    printk(KERN_DEBUG "%s %s %d Forlinx:::::::::::::::start%d\n", __FILE__, __FUNCTION__,__LINE__, forlinx++);
    ak5572_power_on(ak5572);
    return ak5572_set_mcki(codec);
}
```

### 5.2 snd_soc_update_bits API series has no effect
Temporary workaround: this issue is unresolved; use regmap_update_bits instead.

```c
snd_soc_update_bits(codec, AK5572_02_CONTROL1, AK5572_BITS, bits);

regmap_update_bits(ak5572->regmap, AK5572_02_CONTROL1, 0x01, 0x01);
```

### 5.3 I2S clock retrieval issue
Generally, a codec driver only takes effect after the codec is successfully registered. If dmesg reports a clock error, first check whether the codec has been registered.

```c
    ak5572->mclk = devm_clk_get(&i2c->dev, "mclk");
	if (IS_ERR(ak5572->mclk)) {
		if (PTR_ERR(ak5572->mclk) == -EPROBE_DEFER)
			return -EPROBE_DEFER;
	}

     ret = clk_prepare_enable(ak5572->mclk);
     if (ret){
         printk(KERN_DEBUG "%s clk_prepare_enable failed!",__func__);
         return ret;        
     }
```

Command to check the current clock:

```c
#enable_cnt indicates the clock enable status: 0 = disabled, 1 = enabled
root@forlinx:/# cat /sys/kernel/debug/clk/clk_summary |grep i2s1
  clock                         enable_cnt  prepare_cnt        rate   accuracy   phase
----------------------------------------------------------------------------------------
          clk_i2s1_div                    0            1   800000000          0 0
             clk_i2s1_frac                0            1    12288000          0 0
                clk_i2s1_mux              0            1    12288000          0 0
                   clk_i2s1               0            1    12288000          0 0
                hclk_i2s1                 1            2   100000000          0 0
```

### 5.4 Dynamically changing mclk according to the sampling rate
As shown below, the customer requires 48k, 96k, and 192k to all work, while 256fs has no intersection with 192 kHz (N/A). In this case, we only need to add a bit of logic to dynamically change the MCLK/fs value according to fs.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3399-4-4-189-adapting-the-ak5572-dai-i2s-en/1735530517807_2288c721_00a6_4271_9fcd_87ca660ca442.png)

```diff
diff --git a/sound/soc/generic/simple-card.c b/sound/soc/generic/simple-card.c
index 974bfaa3..226ce668 100644
--- a/sound/soc/generic/simple-card.c
+++ b/sound/soc/generic/simple-card.c
@@ -20,6 +20,7 @@
 #include <sound/simple_card.h>
 #include <sound/soc-dai.h>
 #include <sound/soc.h>

 #define simple_priv_to_dev(priv) ((priv)->snd_card.dev)
 #define simple_priv_to_link(priv, i) ((priv)->snd_card.dai_link + i)
 #define simple_priv_to_props(priv, i) ((priv)->dai_props + i)
@@ -84,13 +86,23 @@ static int asoc_simple_card_hw_params(struct snd_pcm_substream *substream,
        unsigned int mclk, mclk_fs = 0;
        int ret = 0;

-       if (priv->mclk_fs)
-               mclk_fs = priv->mclk_fs;
+       if (priv->mclk_fs){
+               if(params_rate(params) == 192000){
+                       mclk_fs = 128;
+               } else if(params_rate(params) == 48000 || params_rate(params) == 96000){
+                       mclk_fs = 256;
+               } else {
+                       mclk_fs = priv->mclk_fs;
+               }
+       }
        else if (dai_props->mclk_fs)
                mclk_fs = dai_props->mclk_fs;
```
