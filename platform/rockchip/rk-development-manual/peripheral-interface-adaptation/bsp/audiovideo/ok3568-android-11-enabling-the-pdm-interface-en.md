# OK3568 Android 11 Enabling the PDM Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 02/11/2024 | V1.0 | Initial release |

## Overview

This article describes how to enable the PDM interface on the OK3568 Android11 platform.

# OK3568 Android11 Enabling the PDM Interface
❗   This document enables the PDM interface in order to use a MEMS microphone -- **a pure PDM digital mic**, without any external sound card device.

❗❗ After adapting PDM, the Android system **cannot use the display (LVDS, MIPI, HDMI) (** **Resolved** **)**

✔️ Software System: **Android 11**

# 1. Source Code Modification
Enabling the PDM interface is straightforward; you only need to modify the device tree file, as shown below.

The PDM interface has three pin groups: M0, M1, and M2; this document uses the M2 pins.

```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
index 31ffd6024..4124346d2 100644
--- a/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
@@ -174,13 +174,13 @@
     };
 
     pdmics: dummy-codec {
-		status = "disabled";
+		status = "okay";
         compatible = "rockchip,dummy-codec";
         #sound-dai-cells = <0>;
     };
 
     pdm_mic_array: pdm-mic-array {
-		status = "disabled";
+		status = "okay";
         compatible = "simple-audio-card";
         simple-audio-card,name = "rockchip,pdm-mic-array";
         simple-audio-card,cpu {
@@ -1382,7 +1382,7 @@
 };
 
 &pwm14 {
-	status = "okay";
+	status = "disabled";
 };
 
 &rk_rga {
@@ -1792,7 +1792,7 @@
 };
 
 &uart3 {
-	status = "okay";
+	status = "disabled";
     pinctrl-names = "default";
     pinctrl-0 = <&uart3m1_xfer>;
 };
@@ -1840,3 +1840,14 @@
         spi-max-frequency = <50000000>;
     };
 };
+
+&pdm {
+	status = "okay";
+   pinctrl-names = "default";
+	pinctrl-0 = <
+		&pdmm2_clk1
+		&pdmm2_sdi0
+		&pdmm2_sdi1
+		&pdmm2_sdi2
+		&pdmm2_sdi3>;
+};
\ No newline at end of file

```

# 2. PDM Interface Test
1. After modifying the device tree, rebuild the kernel and replace it on the development board.
2. Run `cat proc/asound/cards` to check whether a pdm sound card has been created ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-enabling-the-pdm-interface-en/1727069553137_c106f819_b775_465b_89c0_ddf68ce5522b.png)

The presence of pdm in the figure above indicates that the sound card configuration is complete.

3. Connect the PDM digital microphone.
4. Record audio using the tinycap command.

```diff
tinycap
Usage: tinycap file.wav [-D card] [-d device] [-c channels] [-r rate] [-b bits] [-p period_size] [-n n_periods] [-T capture time]
# -D Sound card index/name
# -d Device name
# -c Number of channels, usually an even number
# -r Sampling rate
# -b Bit depth
# -p Period
# -n Number of periods to skip
# -T Recording duration in seconds; if omitted, recording continues indefinitely
```

5. Recording command

```bash
tinycap /storage/rec.wav -D 0 -d 0 –c 2 –r 44100 –b 16 –p 1024 –n 3
```

    1. tinycap is followed by the absolute path of the output recording file
    2. The recording file extension is .wav
    3. Based on the sound card query result, select the pdm sound card for the -D parameter
6. Playback command

```bash
tinyplay /storage/rec.wav -D 1 -d 0 -p 1024
```

    1. tinyplay is followed by the absolute path of the recording file
    2. Playback uses the headphone jack on the development board with the rk809 sound card, so -D should be set to the index of rk809 (1)
7. If no sound is heard from the playback command, the sound card may not be enabled
8. Use the `tinymix` tool to configure the sound card; the `-D` parameter specifies which sound card's controls to view

```bash
tinymix -D 1
```

 ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-enabling-the-pdm-interface-en/1727069553234_266695fa_80a6_467a_a836_f789041f7a20.png) 

You can see that both controls are off. `Playback Path` is the audio output channel and `Capture MIC Path` is the audio input channel. We only use the playback command of this sound card, so only `Playback Path` needs to be modified.

9. Based on the control's `ctl` value, modify the corresponding `value`

```bash
tinymix -D 1 0 "HP"
```

The command above changes the `Playback Path` control of the rk809 sound card from `OFF` to `HP`

10. After the modification, run the playback command again to hear the recorded file

‍

# 3. Resolving the Issue Where the Display Stuck at the Logo Animation
Issue:

+ While configuring the PDM interface, because of the microphone array module, the default LVDS backlight PWM14 pin of the RK3568 board must be used. After configuring PWM14 as a PDM function, both MIPI and HDMI displays get stuck at the logo animation stage. The terminal is still operable, but some log messages repeat continuously.
+ While analyzing the above issue, it was found that even without configuring the PDM function, simply disabling PWM14 reproduces the display stuck at the logo animation.
+ Engineers confirmed that the Android HAL layer expects to obtain some data from LVDS; when it cannot, it remains stuck at the logo animation stage.

Preliminary solution:

1. The LVDS backlight defaults to PWM14, and configuring PDM requires the PWM14 pin.
2. Move the LVDS backlight to another PWM channel; here PWM13 is used ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-android-11-enabling-the-pdm-interface-en/1727069553326_685d11ed_23b2_447c_88d3_dc09629ede63.png)
3. After the modification, replace boot.img and the display can enter the system.

**<font style="background-color:#F8B881;">PS: Testing found that the PWM13 used above conflicts with the pdmm2_sdi3 pin of PDM. When testing PDM, PWM13 must be disabled. If an LVDS display is used, please change the PWM channel in the nodes above to a PWM channel with no pin conflict.</font>**
