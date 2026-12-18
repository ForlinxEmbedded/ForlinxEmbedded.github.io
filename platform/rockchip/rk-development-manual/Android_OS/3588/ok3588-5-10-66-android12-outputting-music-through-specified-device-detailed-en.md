# OK3588 5.10.66 Android 12 Outputting Music Through a Specified Device

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/02/2025 | V1.0 | Initial release |

## File to Modify

`OK3588-android-source/frameworks/av/services/audiopolicy/enginedefault/src/Engine.cpp`

## Function Location

```cpp
DeviceVector Engine::getDevicesForStrategyInt(legacy_strategy strategy,
                                              DeviceVector availableOutputDevices,
                                              const SwAudioOutputCollection &outputs) const
```

## Requirement 1: OK3588 5.10.66 Android 12 Force Speaker Output When Playing Music

## Solution:

```c
case STRATEGY_MEDIA: {    // In the audio-output selection section, always prefer the speaker 
        // First get the available speaker device  
        DeviceVector speakerDevices = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_SPEAKER);  

        // If the speaker is available, use it as the default output  
        /*Check whether speakerDevices is empty；
          If it is not empty, clear the current device list（devices.clear();），
          and add the speaker device to the devices list（devices.add(speakerDevices);）。
        */
        ///Force output to headphones
        if (!speakerDevices.isEmpty()) {  
            devices.clear();  // Clear the currently selected device  
            devices.add(speakerDevices);  // Add the speaker device to the output-device list  
        }  


    
//         DeviceVector devices2;
//         if (strategy != STRATEGY_SONIFICATION) {
//             // no sonification on remote submix (e.g. WFD)
//             sp<DeviceDescriptor> remoteSubmix;
//             if ((remoteSubmix = availableOutputDevices.getDevice(
//                     AUDIO_DEVICE_OUT_REMOTE_SUBMIX, String8("0"),
//                     AUDIO_FORMAT_DEFAULT)) != nullptr) {
//                 devices2.add(remoteSubmix);
//             }
//         }

//         if ((devices2.isEmpty()) &&
//             (getForceUse(AUDIO_POLICY_FORCE_FOR_MEDIA) == AUDIO_POLICY_FORCE_SPEAKER)) {
//             devices2 = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_SPEAKER);
//         }
//         if (devices2.isEmpty() && (getLastRemovableMediaDevices().size() > 0)) {
//             if ((getForceUse(AUDIO_POLICY_FORCE_FOR_MEDIA) != AUDIO_POLICY_FORCE_NO_BT_A2DP)) {
//                 // Get the last connected device of wired and bluetooth a2dp
//                 devices2 = availableOutputDevices.getFirstDevicesFromTypes(
//                         getLastRemovableMediaDevices());
//             } else {
//                 // Get the last connected device of wired except bluetooth a2dp
//                 devices2 = availableOutputDevices.getFirstDevicesFromTypes(
//                         getLastRemovableMediaDevices(GROUP_WIRED));
//             }
//         }

//         DeviceVector devices3;
//         if ( (devices2.isEmpty()) && (strategy != STRATEGY_SONIFICATION )){
//             devices3 = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_SPDIF);
//         }
//         if ((devices2.isEmpty()) && (strategy != STRATEGY_SONIFICATION)) {
//             // no sonification on aux digital (e.g. HDMI)
//             devices2 = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_AUX_DIGITAL);
//         }
//         if ((devices2.isEmpty()) &&
//                 (getForceUse(AUDIO_POLICY_FORCE_FOR_DOCK) == AUDIO_POLICY_FORCE_ANALOG_DOCK)) {
//             devices2 = availableOutputDevices.getDevicesFromType(
//                     AUDIO_DEVICE_OUT_ANLG_DOCK_HEADSET);
//         }
//         if (devices2.isEmpty() && devices3.isEmpty()) {
//             devices2 = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_SPEAKER);
//         }
// //        DeviceVector devices3;
// //        if (strategy == STRATEGY_MEDIA) {
// //            // ARC, SPDIF and AUX_LINE can co-exist with others.
// //            devices3 = availableOutputDevices.getDevicesFromTypes({
// //                    AUDIO_DEVICE_OUT_HDMI_ARC, AUDIO_DEVICE_OUT_HDMI_EARC,
// //                    AUDIO_DEVICE_OUT_SPDIF, AUDIO_DEVICE_OUT_AUX_LINE,
// //                    });
// //        }
// //
//         devices2.add(devices3);
//         // device is DEVICE_OUT_SPEAKER if we come from case STRATEGY_SONIFICATION or
//         // STRATEGY_ENFORCED_AUDIBLE, AUDIO_DEVICE_NONE otherwise
//         devices.add(devices2);

            //Handle HDMI system-audio mode:
            //If HDMI system-audio mode is active, remove the speaker device from the device list.
//         // If hdmi system audio mode is on, remove speaker out of output list.
//         if ((strategy == STRATEGY_MEDIA) &&
//             (getForceUse(AUDIO_POLICY_FORCE_FOR_HDMI_SYSTEM_AUDIO) ==
//                 AUDIO_POLICY_FORCE_HDMI_SYSTEM_AUDIO_ENFORCED)) {
//             devices.remove(devices.getDevicesFromType(AUDIO_DEVICE_OUT_SPEAKER));
//         }



        bool mediaActiveLocally =
                outputs.isActiveLocally(toVolumeSource(AUDIO_STREAM_MUSIC),
                                        SONIFICATION_RESPECTFUL_AFTER_MUSIC_DELAY)
                || outputs.isActiveLocally(
                    toVolumeSource(AUDIO_STREAM_ACCESSIBILITY),
                    SONIFICATION_RESPECTFUL_AFTER_MUSIC_DELAY);

        bool ringActiveLocally = outputs.isActiveLocally(toVolumeSource(AUDIO_STREAM_RING), 0);
        // - for STRATEGY_SONIFICATION and ringtone active:
        // if SPEAKER was selected, and SPEAKER_SAFE is available, use SPEAKER_SAFE instead
        // - for STRATEGY_SONIFICATION_RESPECTFUL:
        // if no media is playing on the device, check for mandatory use of "safe" speaker
        // when media would have played on speaker, and the safe speaker path is available
        if (strategy == STRATEGY_SONIFICATION || ringActiveLocally
            || (strategy == STRATEGY_SONIFICATION_RESPECTFUL && !mediaActiveLocally)) {
            devices.replaceDevicesByType(
                    AUDIO_DEVICE_OUT_SPEAKER,
                    availableOutputDevices.getDevicesFromType(
                            AUDIO_DEVICE_OUT_SPEAKER_SAFE));
        }
} break;
```

## Requirement 2: When Using an EDP Display, the Speaker Has No sound. the Customer Wants to Switch Between Headphone and Speaker Output When Playing Music with EDP display.

## Solution:

Add the attached patch under the `OK3588-andorid-source` directory, apply it into the source code, and rebuild the system.

[ok3588_andorid_force_earphoneAndSpeaker_input.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2025/patch/40395721/1739955223198-f2ab3db1-afb8-4022-8f30-b0119a1a9caf.patch)

Drawback: switching from speaker to headphone plays audio normally. Switching from headphone to speaker pauses the audio and requires clicking the play button again.

```java
diff --git a/frameworks/av/services/audiopolicy/enginedefault/src/Engine.cpp b/frameworks/av/services/audiopolicy/enginedefault/src/Engine.cpp
index da114b3974..401982f0bf 100644
--- a/frameworks/av/services/audiopolicy/enginedefault/src/Engine.cpp
+++ b/frameworks/av/services/audiopolicy/enginedefault/src/Engine.cpp
@@ -329,62 +329,81 @@ DeviceVector Engine::getDevicesForStrategyInt(legacy_strategy strategy,
                                                                    case STRATEGY_SONIFICATION_RESPECTFUL:
                                                                    case STRATEGY_REROUTING:
                                                                    case STRATEGY_MEDIA: {
    -        DeviceVector devices2;
    -        if (strategy != STRATEGY_SONIFICATION) {
        -            // no sonification on remote submix (e.g. WFD)
        -            sp<DeviceDescriptor> remoteSubmix;
        -            if ((remoteSubmix = availableOutputDevices.getDevice(
            -                    AUDIO_DEVICE_OUT_REMOTE_SUBMIX, String8("0"),
            -                    AUDIO_FORMAT_DEFAULT)) != nullptr) {
            -                devices2.add(remoteSubmix);
            -            }
            -        }
            -
            -        if ((devices2.isEmpty()) &&
                         -            (getForceUse(AUDIO_POLICY_FORCE_FOR_MEDIA) == AUDIO_POLICY_FORCE_SPEAKER)) {
                -            devices2 = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_SPEAKER);
                -        }
                -        if (devices2.isEmpty() && (getLastRemovableMediaDevices().size() > 0)) {
                    -            if ((getForceUse(AUDIO_POLICY_FORCE_FOR_MEDIA) != AUDIO_POLICY_FORCE_NO_BT_A2DP)) {
                        -                // Get the last connected device of wired and bluetooth a2dp
                        -                devices2 = availableOutputDevices.getFirstDevicesFromTypes(
                            -                        getLastRemovableMediaDevices());
                        -            } else {
                        -                // Get the last connected device of wired except bluetooth a2dp
                        -                devices2 = availableOutputDevices.getFirstDevicesFromTypes(
                            -                        getLastRemovableMediaDevices(GROUP_WIRED));
                        -            }
                        -        }
                        -
                        -		DeviceVector devices3;
                        -		if ( (devices2.isEmpty()) && (strategy != STRATEGY_SONIFICATION )){
                            -			devices3 = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_SPDIF);
                            -		}
                            -        if ((devices2.isEmpty()) && (strategy != STRATEGY_SONIFICATION)) {
                                -            // no sonification on aux digital (e.g. HDMI)
                                -            devices2 = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_AUX_DIGITAL);
                                -        }
                                -        if ((devices2.isEmpty()) &&
                                             -                (getForceUse(AUDIO_POLICY_FORCE_FOR_DOCK) == AUDIO_POLICY_FORCE_ANALOG_DOCK)) {
                                    -            devices2 = availableOutputDevices.getDevicesFromType(
                                        -                    AUDIO_DEVICE_OUT_ANLG_DOCK_HEADSET);
                                    -        }
                                    -        if (devices2.isEmpty() && devices3.isEmpty()) {
                                        -            devices2 = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_SPEAKER);
                                        -        }
                                        -//        DeviceVector devices3;
                                        -//        if (strategy == STRATEGY_MEDIA) {
                                        -//            // ARC, SPDIF and AUX_LINE can co-exist with others.
                                        -//            devices3 = availableOutputDevices.getDevicesFromTypes({
                                        -//                    AUDIO_DEVICE_OUT_HDMI_ARC, AUDIO_DEVICE_OUT_HDMI_EARC,
-//                    AUDIO_DEVICE_OUT_SPDIF, AUDIO_DEVICE_OUT_AUX_LINE,
-//                    });
-//        }
-//
-        devices2.add(devices3);
-        // device is DEVICE_OUT_SPEAKER if we come from case STRATEGY_SONIFICATION or
-        // STRATEGY_ENFORCED_AUDIBLE, AUDIO_DEVICE_NONE otherwise
-        devices.add(devices2);
+         // Force audio output to both headphones and speakers 
+        DeviceVector headsetDevices = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_WIRED_HEADSET);  
+        DeviceVector speakerDevices = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_SPEAKER);  
+       //Prefer the headset device; use the headset if available, otherwise use the speaker 
+       if (!headsetDevices.isEmpty()) {  
+            // Use headphones if they are available 
+            devices.clear();  // Clear the currently selected device  
+            devices.add(headsetDevices);  // Headset device added to the output-device list
+            
+        } 
+        else {  
+            //otherwise use the speaker 
+            devices.clear();  // Clear the currently selected device  
+            devices.add(speakerDevices);  // Headset device added to the output-device list
+        }
+       
+       
+
+
+//         DeviceVector devices2;
+//         if (strategy != STRATEGY_SONIFICATION) {
+//             // no sonification on remote submix (e.g. WFD)
+//             sp<DeviceDescriptor> remoteSubmix;
+//             if ((remoteSubmix = availableOutputDevices.getDevice(
+//                     AUDIO_DEVICE_OUT_REMOTE_SUBMIX, String8("0"),
+//                     AUDIO_FORMAT_DEFAULT)) != nullptr) {
+//                 devices2.add(remoteSubmix);
+//             }
+//         }
+
+//         if ((devices2.isEmpty()) &&
+//             (getForceUse(AUDIO_POLICY_FORCE_FOR_MEDIA) == AUDIO_POLICY_FORCE_SPEAKER)) {
+//             devices2 = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_SPEAKER);
+//         }
+//         if (devices2.isEmpty() && (getLastRemovableMediaDevices().size() > 0)) {
+//             if ((getForceUse(AUDIO_POLICY_FORCE_FOR_MEDIA) != AUDIO_POLICY_FORCE_NO_BT_A2DP)) {
+//                 // Get the last connected device of wired and bluetooth a2dp
+//                 devices2 = availableOutputDevices.getFirstDevicesFromTypes(
+//                         getLastRemovableMediaDevices());
+//             } else {
+//                 // Get the last connected device of wired except bluetooth a2dp
+//                 devices2 = availableOutputDevices.getFirstDevicesFromTypes(
+//                         getLastRemovableMediaDevices(GROUP_WIRED));
+//             }
+//         }
+
+// 		DeviceVector devices3;
+// 		if ( (devices2.isEmpty()) && (strategy != STRATEGY_SONIFICATION )){
+// 			devices3 = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_SPDIF);
+// 		}
+//         if ((devices2.isEmpty()) && (strategy != STRATEGY_SONIFICATION)) {
+//             // no sonification on aux digital (e.g. HDMI)
+//             devices2 = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_AUX_DIGITAL);
+//         }
+//         if ((devices2.isEmpty()) &&
+//                 (getForceUse(AUDIO_POLICY_FORCE_FOR_DOCK) == AUDIO_POLICY_FORCE_ANALOG_DOCK)) {
+//             devices2 = availableOutputDevices.getDevicesFromType(
+//                     AUDIO_DEVICE_OUT_ANLG_DOCK_HEADSET);
+//         }
+//         if (devices2.isEmpty() && devices3.isEmpty()) {
+//             devices2 = availableOutputDevices.getDevicesFromType(AUDIO_DEVICE_OUT_SPEAKER);
+//         }
+// //        DeviceVector devices3;
+// //        if (strategy == STRATEGY_MEDIA) {
+// //            // ARC, SPDIF and AUX_LINE can co-exist with others.
+// //            devices3 = availableOutputDevices.getDevicesFromTypes({
+// //                    AUDIO_DEVICE_OUT_HDMI_ARC, AUDIO_DEVICE_OUT_HDMI_EARC,
+// //                    AUDIO_DEVICE_OUT_SPDIF, AUDIO_DEVICE_OUT_AUX_LINE,
+// //                    });
+// //        }
+// //
+//         devices2.add(devices3);
+//         // device is DEVICE_OUT_SPEAKER if we come from case STRATEGY_SONIFICATION or
+//         // STRATEGY_ENFORCED_AUDIBLE, AUDIO_DEVICE_NONE otherwise
+//         devices.add(devices2);
 
         // If hdmi system audio mode is on, remove speaker out of output list.
         if ((strategy == STRATEGY_MEDIA) &&
diff --git a/hardware/rockchip/libhwjpeg/src/version.h b/hardware/rockchip/libhwjpeg/src/version.h
index bac7924137..8a0db78fe6 100644
--- a/hardware/rockchip/libhwjpeg/src/version.h
+++ b/hardware/rockchip/libhwjpeg/src/version.h
@@ -18,7 +18,7 @@
 #ifndef __VERSION_H__
 #define __VERSION_H__
 
-#define HWJPEG_VERSION_INFO     "git-2c9928c author: Chen Jinsen 2021-10-10 [project]: Update to support output version info"
-#define HWJPEG_BUILD_INFO       "built-Che 2021-10-10 12:09:56"
+#define HWJPEG_VERSION_INFO     "git-477ca01638 author: zyh 2024-09-13 OK3588 Android12 source (Android12  R5 release)"
+#define HWJPEG_BUILD_INFO       "built-Pan 2024-10-29 14:20:44"
 
 #endif  // __VERSION_H__
\ No newline at end of file

```

## Reference

[Android Audio Policy (Audio Priority, Audio Input/Output, Sound Priority) - CSDN blog](https://blog.csdn.net/u010823818/article/details/131241993)
