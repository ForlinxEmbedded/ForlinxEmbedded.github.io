# OK3576 6.1.75 Android 14 Bluetooth Calling (HFP)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/05/2026 | V1.0 | Initial release |

## Overview

This guide describes how to support Bluetooth calling on OK3576 Android 14.

## Environment

OK3576 Android 14 + Redmi Buds 4 Pro, connected to WiFi, tested with QQ voice calls.
![Test environment](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775787808142_4611525a_e4e1_44c4_aa5d_42bb8eeb12b8.png)

## How to Port

HFP Bluetooth calling essentially mounts the WiFi module as a sound card, so the module used must support audio lines such as SAI and PCM. Here, AW-CM358S is used with SAI2.
![Module](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1776138967147_a9786f2d_8fc4_4f61_83b3_2cdba63c87dc.png)

**Linux Kernel Modification**

1. Modify the device tree, mainly to generate the Bluetooth sound card.

Device tree path:

```bash
forlinx@6934021345d9:~/OK3576-android14-source$ vi kernel-6.1/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
```

Here OK3576 is configured as the master; in this section,

```bash
bt_sco: bt-sco {
                status = "okay";
                compatible = "delta,dfbmcs320";
                #sound-dai-cells = <1>;
        };

        bt_sound: bt-sound {
                status = "okay";
                compatible = "simple-audio-card";
                simple-audio-card,format = "dsp_a";
                simple-audio-card,bitclock-inversion;
                simple-audio-card,mclk-fs = <256>;
                simple-audio-card,name = "rockchip,bt";
                simple-audio-card,cpu {
                        sound-dai = <&sai2>;
                };
                simple-audio-card,codec {
                        sound-dai = <&bt_sco 1>;
                };
        };

```

enable SAI2.

```bash
&sai2 {
        status = "okay";
};
```

**Debugging Approach:**

The Linux kernel provides a virtual codec (dummy-like codec) called `delta,dfbmcs320`, specifically used to bridge Bluetooth SCO and the SoC audio interface. We can use it directly.

Its main function is to disguise the Bluetooth SCO link as a standard ALSA codec.

Below, a generic platform sound card driver is used to register a sound card with `simple-audio-card,bitclock-inversion;`; this is mainly bit-clock inversion.

(1) Enable HFP at the Android layer

File path:

```bash
device/rockchip/common/overlay/packages/apps/Bluetooth/res/values/config.xml
```

You need to enable the HFP configuration at the Android layer first, setting it to `true`.

```diff
diff --git a/device/rockchip/common/overlay/packages/apps/Bluetooth/res/values/config.xml b/device/rockchip/common/overlay/packages/apps/Bluetooth/res/values/config.xml
index 6ce63e9a5f..b054d18fc4 100755
--- a/device/rockchip/common/overlay/packages/apps/Bluetooth/res/values/config.xml
+++ b/device/rockchip/common/overlay/packages/apps/Bluetooth/res/values/config.xml
@@ -20,7 +20,7 @@
     <bool name="profile_supported_a2dp">true</bool>
     <bool name="profile_supported_a2dp_sink">false</bool>
     <bool name="profile_supported_hdp">false</bool>
-    <bool name="profile_supported_hs_hfp">false</bool>
+    <bool name="profile_supported_hs_hfp">true</bool>
     <bool name="profile_supported_hfpclient">false</bool>
     <bool name="profile_supported_hid">true</bool>
     <bool name="profile_supported_opp">true</bool>
```

(2) Modifying the Audio Transfer Format and Other Configurations

**Correct configuration**

File path

```bash
hardware/broadcom/libbt/include/vnd_rksdk.txt
```

![Audio format configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775789347745_3c313983_37aa_4d48_8a62_fab6235d9568.png)

Configure to use hardware PCM, with both the sync mode and clock set to 0.

**Debugging process:**

Initially both were configured as 1. During investigation, we found that `SCO_PCM_IF_CLOCK_MODE` configures the master/slave role of the Bluetooth module. We use slave, but found that the Bluetooth chip was acting as master, which caused a configuration problem.
![Clock mode issue](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1776144432008_c2bef608_31e8_4718_84bd_27297ee777f2.png)

We found that both playback and recording had incorrect audio, with problems on both ends; the mic had the greater impact, and basically no sound could be heard. Here, be sure to keep the configuration consistent with the master/slave configuration elsewhere; generally these two should be configured the same.
![Audio issue](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1776146902585_0747137f_d1fc_411e_b5d7_e17ace92d21c.png)

In the device tree we configured `dsp_a`.
![Device tree dsp_a](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1776146598138_e801f834_fc12_49b2_8726_a2122b23fb0c.png)

Note which data mode you are using. Here we followed RK's configuration and used `dsp_a`, but the manufacturer recommended `i2s` for better compatibility. However, our test with `dsp_a` produced sound already, so we did not use `i2s`.
![Data mode](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1776240155159_ffa38c28_4497_4562_87b7_0bc187a878e3.png)

Note to configure short frame mode.
![Short frame mode](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1776232575380_cf39811b_18b4_4b4c_8bf7_1bab6cb4b064.png)

This is the sclk output; no modification was made here and the default value of 2 is used. You can measure it on the hardware with an oscilloscope as 1.024 MHz.
![sclk output](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1776232629952_d7451b00_29ff_4b5b_9477_6cf7cc9b23c1.png)

(3) Set PCM RK3576 as master

File path:

```bash
packages/modules/Bluetooth/system/device/include/esco_parameters.h
```

![PCM master setting](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775797774339_69b3f99d_5189_492c_8065_6aeef47b2a1e.png)

(4) Set Wideband Speech Transmission

File path

```bash
packages/modules/Bluetooth/system/internal_include/bt_target.h
```

![Wideband speech setting](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775797716897_486503f5_22fc_4c9f_8811_a785ee5fbd8a.png)

Configure this as `FALSE` to enable wideband speech; whether this is supported is information obtained from the manufacturer.
![Wideband speech config](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775797846718_4920772f_7d19_4ed2_95fe_36ae709a78e0.png)

(5) Add the OK3576 master configuration to the Bluetooth config file

```diff
diff --git a/device/rockchip/rk3576/bluetooth/bdroid_buildcfg.h b/device/rockchip/rk3576/bluetooth/bdroid_buildcfg.h
index bfa9a03c16..63e27ed28a 100755
--- a/device/rockchip/rk3576/bluetooth/bdroid_buildcfg.h
+++ b/device/rockchip/rk3576/bluetooth/bdroid_buildcfg.h
@@ -21,5 +21,8 @@
 #define BTA_DM_COD {0x1A, 0x01, 0x10}
 #define BLE_PRIVACY_SPT FALSE
 
+//#define DISABLE_WBS TRUE
+#define ESCO_DATA_PATH_PCM 1
+
 #endif
 
diff --git a/hardware/nxp/libbt/bt_vendor_nxp.h b/hardware/nxp/libbt/bt_vendor_nxp.h
index f65a1079ac..8dbc750413 100755
--- a/hardware/nxp/libbt/bt_vendor_nxp.h
+++ b/hardware/nxp/libbt/bt_vendor_nxp.h
@@ -52,6 +52,7 @@
 #define TRUE 1
 #define FALSE 0
 
+#define ESCO_DATA_PATH_PCM 1
 #define DOWNLOAD_SUCCESS 0x0
 #define OPEN_SERIAL_PORT_OR_FI
```

(6) Configure the mic capture priority, with the Bluetooth mic having the highest priority

```diff
diff --git a/device/rockchip/common/audio_policy_configuration.xml b/device/rockchip/common/audio_policy_configuration.xml
index d42d538e63..fc9789dd3c 100644
--- a/device/rockchip/common/audio_policy_configuration.xml
+++ b/device/rockchip/common/audio_policy_configuration.xml
@@ -84,11 +84,11 @@
                 <devicePort tagName="SPDIF Out" type="AUDIO_DEVICE_OUT_SPDIF" role="sink">
                 </devicePort>

-                <devicePort tagName="Built-In Mic" type="AUDIO_DEVICE_IN_BUILTIN_MIC" role="source">
+                <devicePort tagName="BT SCO Headset Mic" type="AUDIO_DEVICE_IN_BLUETOOTH_SCO_HEADSET" role="source">
                 </devicePort>
                 <devicePort tagName="Wired Headset Mic" type="AUDIO_DEVICE_IN_WIRED_HEADSET" role="source">
                 </devicePort>
-                <devicePort tagName="BT SCO Headset Mic" type="AUDIO_DEVICE_IN_BLUETOOTH_SCO_HEADSET" role="source">
+                <devicePort tagName="Built-In Mic" type="AUDIO_DEVICE_IN_BUILTIN_MIC" role="source">
                 </devicePort>
                 <devicePort tagName="HDMIIn" type="AUDIO_DEVICE_IN_HDMI" role="source">
                 </devicePort>
@@ -111,7 +111,11 @@
                 <route type="mix" sink="SPDIF Out"
                        sources="primary output,spdif_passthrough"/>
                 <route type="mix" sink="primary input"
-                       sources="Built-In Mic,Wired Headset Mic,BT SCO Headset Mic,HDMIIn"/>
+                       sources="BT SCO Headset Mic,Wired Headset Mic,Built-In Mic,HDMIIn"/>
+               <route type="mix" sink="voice_rx"
+                        sources="BT SCO Headset Mic,Wired Headset Mic,Built-In Mic"/>
+               <route type="mix" sink="record_tx"
+                        sources="Built-In Mic,Wired Headset Mic,BT SCO Headset Mic"/>
             </routes>
         </module>
```

## 4. How to Use

1. Connect WiFi and Bluetooth
![Connecting WiFi and Bluetooth](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775798482068_68262b21_27e9_4fb7_8fd7_f2b5ddf1bb79.png)

2. Install QQ, log in to the QQ interface, and make a call
![QQ call](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775798753138_a76ca6d9_ff06_45cf_abac_5e030384589f.png)

3. Make a call with a phone to check the test result

4. Bluetooth Recording

You need to install `Recorder.apk`, then, with a Bluetooth headset connected, enter Settings.
![Recorder settings](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775799098274_c02e313a_ab56_43fc_9c6a_cbdfc66b13be.png)

Recording configuration
![Recording configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775799116604_be28fb16_837d_4bcb_9d17_7547697aab55.png)

Select the Bluetooth mic
![Bluetooth mic](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775799132209_e9cfe7b5_de5d_4904_86b2_d5010ffcf794.png)

Configure the recording format and sample rate; there is no need to copy to one channel. Allow Bluetooth mic recording.
![Recording format](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775799694646_86054c38_8baf_431c_a0d1_18c4249e200b.png)

Return to the main interface to record
![Recording](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775799154909_1419f1da_3169_4dc9_8a88_76a7bec111d0.png)

View the recording result
![Recording result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775799812177_c986d71f_4618_48fd_8639_730bad0bafd8.png)

Select Play Recording
![Play recording](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775799719382_3399c35a_b131_4260_b749_346e1f4ddfb2.png)

Configure the playback format
![Playback format](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775799856707_457e79e3_0643_4a2c_bddd_a1b5393f310e.png)

## 5. Attachments

Patches: [bluetooth-call-linux.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/45205328/1779272513066-a2b08761-a393-4653-81ad-29489f08f786.patch), [bluetooth-call-android.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/45205328/1779272513254-9287e63a-5ae6-465f-b82c-3a4ccedb2291.patch)

Recorder APK: [record.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/45205328/1779272513385-9395283b-e730-4a46-809c-415bb2a910d1.rar)

## 6. Some Information Found

(1) `SCO_PCM_ROUTING = 0`
![SCO_PCM_ROUTING](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775791730718_4ba1969c_4bce_426b_a558_8f7f3b583497.png)

- `0` PCM Routing: BT chip <-> PCM interface <-> Codec/DSP
- `1` HCI Routing: BT chip -> HCI -> Bluetooth stack -> Audio HAL -> ALSA -> Codec
- `2` Codec Routing: BT internal DSP/Codec handles it directly

(2) `SCO_PCM_IF_SYNC_MODE = 0`

The PCM sync mode.
![SCO_PCM_IF_SYNC_MODE](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775792637882_e7b2d508_b994_435f_95d4_5ab4be124e51.png)

(3) `SCO_PCM_IF_CLOCK_MODE = 0`
![SCO_PCM_IF_CLOCK_MODE](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775792693088_5c6a3f20_0d1f_46e4_867e_8c6cacfd2c54.png)

Select slave mode here, because OK3576 provides the clock: SoC -> provides BCLK + FS.

## 7. Reference Articles and Materials

Supporting 16K calls: [Rockchip Android 11.0 16k wbs msbc HFP PCM Voice Call Support - CSDN blog](https://blog.csdn.net/elimio/article/details/122419893)

Bluetooth calling: [Bluetooth Calling Based on RK3568 - CSDN blog](https://blog.csdn.net/weixin_48629355/article/details/140335485)

An important point here: music goes through UART, while calls go through PCM.
![Music and call paths](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3576/ok3576-6-1-75-android14-bluetooth-calling-hfp-en/1775805372937_33468038_eeae_4559_b0e6_9f2b3a104579.png)

RK materials: [Android11 Bluetooth Calling.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/45205328/1779272513519-640febe1-8551-48bb-9902-a82405f63c96.zip)
