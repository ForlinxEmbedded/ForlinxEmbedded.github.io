# OK3568 Android 11 4DMIC+RK809 Single-channel Differential MIC Loopback (DAI: I2S + PDM)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/01/2025 | V1.0 | Initial release |

## Overview

This article provides a 4DMIC + RK809 single-channel differential MIC loopback capture solution for the OK3568 Android11 platform.

## I. Requirements
Requirement: The customer is building a robot with a voice recognition scenario and needs one loopback channel to distinguish between human and machine.

Basic signal requirements: 4 mics + single-channel loopback, totaling (4+2) 6 channels of data. The gain of each channel must be greater than 2000, and loopback must be placed on channels 5 and 6. For other detailed requirements, consult iFlytek technical staff for verification; an example is shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-4dmic-rk809-single-channel-differential-mic-loopback-dai-i2s-pdm-en/1735528057556_aead43b8_135f_4acc_8cf7_b930eb886546.png)

## II. Schematic
PDM supports capturing two audio channels on the same data pin; based on clk, low level captures left and high level captures right.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-4dmic-rk809-single-channel-differential-mic-loopback-dai-i2s-pdm-en/1735528092629_4e0bbbe9_d502_4bb2_b120_1f0b911d88af.png)

No complex circuit: 4 mics + single-channel loopback.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-4dmic-rk809-single-channel-differential-mic-loopback-dai-i2s-pdm-en/1735528107135_4c70b105_612d_4108_adf3_2ce13905b93f.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-4dmic-rk809-single-channel-differential-mic-loopback-dai-i2s-pdm-en/1735528115510_0c9f984a_8d33_4766_b25a_14f7d61f832f.png)

## III. Device Tree Configuration Reference
```xml
	5g-rst {
    ...
		status = "disabled";
    ...
	};

	5g-pwr {
    ...
    status = "disabled";
    ...
  };
                  
&rk809_sound: rk809-sound {
        status = "disabled";
    }

  rk809_sound_micarray: rk809-sound-micarray {
		status = "okay";
		compatible = "simple-audio-card";
		simple-audio-card,format = "i2s";
		simple-audio-card,name = "rockchip,rk809-codec";
		simple-audio-card,mclk-fs = <256>;

		simple-audio-card,dai-link@0 {
			format = "i2s";
			cpu {
				sound-dai = <&i2s1_8ch>;
			};
			codec {
				sound-dai = <&rk809_codec 0>;
			};
		};
		simple-audio-card,dai-link@1 {
			format = "pdm";
			cpu {
				sound-dai = <&pdm>;
			};
			codec {
				sound-dai = <&rk809_codec 1>;
			};
		};
	};
    
    rk809_codec: codec {
        #sound-dai-cells = <0>;
        compatible = "rockchip,rk809-codec", "rockchip,rk817-codec";
        clocks = <&cru I2S1_MCLKOUT>;
        clock-names = "mclk";
        assigned-clocks = <&cru I2S1_MCLKOUT>, <&cru I2S1_MCLK_TX_IOE>;
        assigned-clock-rates = <12288000>;
        assigned-clock-parents = <&cru I2S1_MCLKOUT_TX>, <&cru I2S1_MCLKOUT_TX>;
        pinctrl-names = "default";
        pinctrl-0 = <&i2s1m0_mclk>;
        hp-volume = <20>;
        spk-volume = <3>;
        // mic-in-differential;
        pdmdata-out-enable;
        adc-for-loopback;
        status = "okay";
};
    
 &i2s1_8ch {
        status = "okay";
        #sound-dai-cells = <0>;
        rockchip,clk-trcm = <1>;
        pinctrl-names = "default";
        pinctrl-0 = <&i2s1m0_sclktx
                     &i2s1m0_lrcktx
                     &i2s1m0_sdo0>;
};

&pdm {
         status = "okay";
         #sound-dai-cells = <0>;
         pinctrl-names = "default";
         rockchip,path-map = <1 2 0 3>;
         pinctrl-0 = <
         &pdmm0_clk
         &pdmm0_clk1
         &pdmm0_sdi0
         &pdmm0_sdi1
         &pdmm0_sdi2
         &pdmm0_sdi3>;
};

           
```

## IV. Test Method
By default there is only one sound card, RK809, so there is no need to specify another sound card device. Android uses the tinyalsa tool; for other systems, use their respective tools.

```shell
# Enable speaker playback
tinymix 0 "HP"
# Enable mic and loopback recording
tinymix 1 "Main Mic"
# Record via DMIC
tinycap /sdcard/rec_touch_test.wav -D 0 -d 1 -c 8 -r 16000 -b 16 -p 1024 -n 3
# Play back via speaker
tinyplay /sdcard/rec_touch_test.wav -D 0 -d 0 -p 1024 -n 3
```

Test results are as follows: there is still a minor issue with the 5th channel reference, which can be resolved by adding hardware noise reduction. Basic audio pickup has been achieved.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-4dmic-rk809-single-channel-differential-mic-loopback-dai-i2s-pdm-en/1735894841271_660ac4fd_91c0_4609_8b9b_9d6a3a0cbfa7.png)

## V. Issues Encountered
### 5.1 Insufficient Gain (Software)
Source location: kernel/sound/soc/codecs/rk817_codec.c

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-4dmic-rk809-single-channel-differential-mic-loopback-dai-i2s-pdm-en/1735528329268_14712734_9fca_4e38_980d_f65c6e0f9f52.png)

If the loopback signal is captured through RK817/RK809, you can fine-tune it using the registers above. If the amplitude difference is large, it is recommended to adjust the voltage divider resistors of the hardware loopback signal to increase the input loopback amplitude.

### 5.2 Why Two Channels Have Identical Signals (Hardware)
The behavior of an earlier hardware revision was as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-4dmic-rk809-single-channel-differential-mic-loopback-dai-i2s-pdm-en/1735528360850_04e42e4d_bed1_4174_af4e_e89b2b6c9a60.png)

Cause: **The left and right channel data of the same PDM line are identical; this occurs because one channel has no data and the driver duplicates it.**

During testing, the issue was **caused by a defective mic**. After replacing the defective mic, left and right channel capture returned to normal. If you encounter this phenomenon, first touch the mic to see whether its temperature is unusually high; otherwise, isolate the faulty mic by elimination. The specific data copy location in the driver source has not been identified yet.

### 5.3 No Loopback Signal (Hardware)
The reason for no loopback signal is that RK809 loops back data from its own MIC, so the speaker must be connected to the pins of these two mic inputs.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-4dmic-rk809-single-channel-differential-mic-loopback-dai-i2s-pdm-en/1735528409616_95077598_9a6b_473f_ab83_e8d697672381.png)

### 5.4 Why Two Clocks Are Configured for PDM in the Device Tree: &pdmm0_clk and &pdmm0_clk1 (Software)
Issue: To sample DMIC signals simultaneously, the mic and loopback should normally use the same clk. Why are two clks configured in the device tree source?

```xml
&pdm {
status = "okay";
#sound-dai-cells = <0>;
  pinctrl-names = "default";
  rockchip,path-map = <1 2 0 3>;
    pinctrl-0 = <
                  &pdmm0_clk
                  &pdmm0_clk1
                  &pdmm0_sdi0
                  &pdmm0_sdi1
                  &pdmm0_sdi2
                  &pdmm0_sdi3>;
      };
```


Cause: pdmm0_clk is the clock dedicated to sampling the DPMDATA line of rk809, while pdmm0_clk1 is the clock used by RK3568 to sample the pdmm0 data; therefore both clocks must be enabled.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-4dmic-rk809-single-channel-differential-mic-loopback-dai-i2s-pdm-en/1735528422237_5c138193_e9d7_4f21_96e7_6213d5d9dc5a.png)

The sampling times of the two clock sources cannot be identical. According to TRM section 19.5, pdmm0_clk and pdmm0_clk1 share the same source, so they do not affect the synchronization of loopback and mic sampling.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-4dmic-rk809-single-channel-differential-mic-loopback-dai-i2s-pdm-en/1735528444019_5eb46a7c_0c98_4184_aa70_e6e6ec73f3ec.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-4dmic-rk809-single-channel-differential-mic-loopback-dai-i2s-pdm-en/1735528450963_a9195510_a2d5_412d_9720_1c9c29e5fed4.png)

### 5.5 Audio Track Order Is Not as Expected
The recorded audio track order is not as expected; for example, mic1's signal should be on channel 1 but appears on channel 3. In this case, adjust the value of rockchip,path-map in the DTS.

```plain
&pdm {
...
 // Default rockchip,path-map = <0 1 2 3>;
 rockchip,path-map = <1 2 0 3>;
...
};
```
