# OK3568 4.19.193 Android 11 Bluetooth Connects to a Speaker but Disconnects Immediately When Connected to a Phone

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/05/2026 | V1.0 | Initial release |

## Overview

This guide describes how to resolve the issue where Bluetooth connects to a speaker but disconnects when paired with a phone.

## 1. Symptom

AM358 can connect to a Bluetooth speaker, but after pairing with a phone and connecting again, it disconnects immediately.

## 2. Solution

```diff
diff --git a/device/rockchip/common/overlay/packages/apps/Bluetooth/res/values/config.xml b/device/rockchip/common/overlay/packages/apps/Bluetooth/res/values/config.xml
index 6ce63e9..fb284a2 100755
--- a/device/rockchip/common/overlay/packages/apps/Bluetooth/res/values/config.xml
+++ b/device/rockchip/common/overlay/packages/apps/Bluetooth/res/values/config.xml
@@ -17,8 +17,8 @@
  */
 -->
 <resources>
-    <bool name="profile_supported_a2dp">true</bool>

-    <bool name="profile_supported_a2dp_sink">false</bool>

+    <bool name="profile_supported_a2dp">false</bool>

+    <bool name="profile_supported_a2dp_sink">true</bool>

     <bool name="profile_supported_hdp">false</bool>

     <bool name="profile_supported_hs_hfp">false</bool>

     <bool name="profile_supported_hfpclient">false</bool>

@@ -30,7 +30,7 @@
     <bool name="pbap_include_photos_in_vcard">false</bool>

     <bool name="pbap_use_profile_for_owner_vcard">false</bool>

     <bool name="profile_supported_map">false</bool>

-    <bool name="profile_supported_avrcp_controller">false</bool>

+    <bool name="profile_supported_avrcp_controller">true</bool>

     <bool name="profile_supported_sap">false</bool>

     <bool name="profile_supported_pbapclient">false</bool>

     <bool name="profile_supported_mapmce">false</bool>

```

Simply set the current Bluetooth to slave mode. The SoC in the source code defaults to master mode, but our phone also defaults to master mode, so they cannot connect. `profile_supported_a2dp` and `profile_supported_a2dp_sink` are complementary properties: one is `true` and the other must be `false`.

## 3. Purposes of Different Profiles

```objectivec
A2DP (Advanced Audio Distribution Profile): <span data-diff-start="0"></span>used for<span data-diff-end="0"></span> high-quality audio streaming, such as stereo music.
profile_supported_a2dp: <span data-diff-start="1"></span>indicates a media-audio output <span data-diff-end="1"></span>source. (Example: MP3<span data-diff-start="2"></span> player<span data-diff-end="2"></span>)
profile_supported_a2dp_sink: <span data-diff-start="3"></span> indicates <span data-diff-end="3"></span>media-audio <span data-diff-start="4"></span>input<span data-diff-end="4"></span>, also called the sink. (Example: speaker)

HFP (Hands-Free Profile): <span data-diff-start="5"></span>used for<span data-diff-end="5"></span> hands-free car phone systems.
profile_supported_hs_hfp: <span data-diff-start="6"></span>supports HFP<span data-diff-end="6"></span> as a hands-free <span data-diff-start="7"></span>device<span data-diff-end="7"></span>.
profile_supported_hfpclient: <span data-diff-start="8"></span>Supports use as<span data-diff-end="8"></span> an HFP client.
profile_supported_hfp_incallservice: <span data-diff-start="9"></span>supports HFP<span data-diff-end="9"></span> call services.

HID (Human Interface Device Profile): <span data-diff-start="10"></span>used for<span data-diff-end="10"></span> wireless keyboards, mice, and other <span data-diff-start="11"></span>input devices<span data-diff-end="11"></span>.
profile_supported_hid_host: <span data-diff-start="12"></span>Supports use as<span data-diff-end="12"></span> a HID host.
profile_supported_hid_device: <span data-diff-start="13"></span>Supports use as<span data-diff-end="13"></span> a HID <span data-diff-start="14"></span>device<span data-diff-end="14"></span>.

OPP (Object Push Profile): <span data-diff-start="15"></span>used for<span data-diff-end="15"></span> transferring <span data-diff-start="17"></span>files<span data-diff-end="17"></span> between Bluetooth <span data-diff-start="16"></span>devices<span data-diff-end="16"></span>.
profile_supported_opp: <span data-diff-start="18"></span>supports the OPP configuration file<span data-diff-end="18"></span>.

PAN (Personal Area Networking Profile): <span data-diff-start="19"></span>used for<span data-diff-end="19"></span> establishing a Bluetooth personal area <span data-diff-start="20"></span>network<span data-diff-end="20"></span>.
profile_supported_pan: <span data-diff-start="21"></span>supports the PAN configuration file<span data-diff-end="21"></span>.

PBAP (Phone Book Access Profile): <span data-diff-start="22"></span>used for<span data-diff-end="22"></span> accessing and exchanging phone book information.
profile_supported_pbap: <span data-diff-start="23"></span>supports the PBAP configuration file<span data-diff-end="23"></span>.
profile_supported_pbapclient: <span data-diff-start="24"></span>Supports use as<span data-diff-end="24"></span> a PBAP client.
pbap_include_photos_in_vcard: includes photos in the vCard.
pbap_use_profile_for_owner_vcard: uses the PBAP configuration <span data-diff-start="25"></span>file<span data-diff-end="25"></span> for the owner's vCard.

GATT (Generic Attribute Profile): is the core configuration <span data-diff-start="26"></span>file of Bluetooth Low Energy (BLE), used for transferring<span data-diff-end="26"></span> small amounts of <span data-diff-start="27"></span>data<span data-diff-end="27"></span> between devices.
profile_supported_gatt: <span data-diff-start="28"></span>supports the GATT configuration file<span data-diff-end="28"></span>.

MAP (Message Access Profile): <span data-diff-start="29"></span>used for<span data-diff-end="29"></span> accessing and exchanging short messages (SMS) and other messages.
profile_supported_map: <span data-diff-start="30"></span>Supports the <span data-diff-end="30"></span>MAP<span data-diff-start="31"></span> profile<span data-diff-end="31"></span>.
profile_supported_mapmce: <span data-diff-start="32"></span>supports the MAP<span data-diff-end="32"></span> Message Center Entity (MCE).

AVRCP (Audio/Video Remote Control Profile): <span data-diff-start="33"></span> indicates <span data-diff-end="33"></span>the audio/video remote control protocol. (Example: <span data-diff-start="34"></span>remote controller<span data-diff-end="34"></span>) <span data-diff-start="35"></span>Use case<span data-diff-end="35"></span>: An Android tablet is used as a speaker (the BT A2DP sink function has already been ported). Now the tablet needs to control the phone's audio playback, pause, volume, and other functions. In this case, the tablet needs to use the profile_supported_avrcp_controller protocol and set it to true.
    profile_supported_avrcp_target: <span data-diff-start="36"></span>Supports use as<span data-diff-end="36"></span> AVRCP <span data-diff-start="37"></span>the target<span data-diff-end="37"></span>.
profile_supported_avrcp_controller: <span data-diff-start="38"></span>Supports use as<span data-diff-end="38"></span> AVRCP <span data-diff-start="39"></span>the controller<span data-diff-end="39"></span>.

SAP (Sim Access Profile): <span data-diff-start="40"></span>used to access information on a remote <span data-diff-end="40"></span>SIM<span data-diff-start="41"></span> card<span data-diff-end="41"></span>.
profile_supported_sap: <span data-diff-start="42"></span>supports the SAP configuration file<span data-diff-end="42"></span>.
profile.```

## 4. Dynamically Switching Between Master and Slave

Back in the Nokia days, you could set Bluetooth to slave mode to receive; now phones seem to default to master mode (my OPPO running Android 14 does). Each time Bluetooth is turned on, the master/slave role of a device is determined; you cannot connect to a speaker and a phone at the same time. If you really need to switch roles, you can do so through a system property with the following patch.

Source path: `packages/Bluetooth/src/com/android/bluetooth/btservice/Config.java`

```java
... 
ArrayList<Class> profiles = new ArrayList<>(PROFILE_SERVICES_AND_FLAGS.length);
for (ProfileConfig config : PROFILE_SERVICES_AND_FLAGS) {
    boolean supported = resources.getBoolean(config.mSupported);
    //added start
    boolean isA2dpSink = SystemProperties.get("persist.sys.a2dpsink","off").equals("on");
    if(R.bool.profile_supported_a2dp == config.mSupported ){
        if(isA2dpSink){
            supported = false;
        }else{
            supported = true;
        }
        Log.v(TAG, "is A2dp link " + supported );
    }

    if(R.bool.profile_supported_a2dp_sink == config.mSupported ){
        if(isA2dpSink){
            supported = true;
        }else{
            supported = false;
        }
        Log.v(TAG, "is A2dp sink link " + supported );
    }
    //added end
    if (supported && !isProfileDisabled(ctx, config.mMask)) {
        Log.v(TAG, "Adding " + config.mClass.getSimpleName());
        profiles.add(config.mClass);
    }
        ...
```

Then use `persist.sys.a2dpsink` in `init.rc` to disable and re-enable Bluetooth to switch between master and slave roles.

```plain
svc bluetooth disable
svc bluetooth enable
```
