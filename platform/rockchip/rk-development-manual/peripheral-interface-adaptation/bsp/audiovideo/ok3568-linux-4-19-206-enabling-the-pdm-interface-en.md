# OK3568 Linux 4.19.206 Enabling the PDM Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/09/2024 | V1.0 | Initial release |

## Overview

This article describes the PDM interface configuration steps on the OK3568 Linux 4.19.206 platform.

❗❗❗	This document enables the PDM interface in order to use a MEMS microphone -- a pure PDM digital mic, without any external sound card device.

✔️ Software System: Linux 4.19.206

# 1. Source Code Modification
Enabling the PDM interface is straightforward; you only need to modify the device tree file, as shown below.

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

The PDM interface has three pin groups: M0, M1, and M2; this document uses the M2 pins.

# 2. PDM Interface Test
1. After modifying the device tree, rebuild the kernel and replace it on the development board.
2. Run `cat proc/asound/cards` to check whether a pdm sound card has been created

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-linux-4-19-206-enabling-the-pdm-interface-en/1726275930174_95d5fb41_0efc_4564_bab1_63c025dd94fa.png)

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
tinycap /sdcard/rec.wav -D 0 -d 0 –c 2 –r 44100 –b 16 –p 1024 –n 3
```

    1. tinycap is followed by the absolute path of the output recording file
    2. The recording file extension is .wav
    3. Based on the sound card query result, select the pdm sound card for the -D parameter
6. Playback command

```bash
tinyplay /sdcard/rec.wav -D 1 -d 0 -p 1024
```

    1. tinyplay is followed by the absolute path of the recording file
    2. Playback uses the headphone jack on the development board with the rk809 sound card, so -D should be set to the index of rk809 (1)
7. If no sound is heard from the playback command, the sound card may not be enabled
8. Use alsamixer to configure the sound card

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-linux-4-19-206-enabling-the-pdm-interface-en/1726275979509_20198129_d473_4671_89d0_6af4f28caaa8.png)

9. Select the rk809 sound card, set Playback Path to HP and Capture MIC Path to Main Mic, press ESC to exit after selection, then run the playback command to listen to the recording

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok3568-linux-4-19-206-enabling-the-pdm-interface-en/1726275987393_9841ae22_6312_4a7a_9fe7_44bb49c4f58d.png)
