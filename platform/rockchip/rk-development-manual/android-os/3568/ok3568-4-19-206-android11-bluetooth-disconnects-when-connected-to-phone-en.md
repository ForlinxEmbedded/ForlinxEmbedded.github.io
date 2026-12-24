# OK3568 4.19.206 Android 11 Bluetooth Connects to a Speaker but Disconnects Immediately When Connected to a Phone

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Symptom

AM358 can connect to a Bluetooth speaker, but after pairing with a phone and connecting again, it disconnects immediately.

## 2. Solution

```diff
diff --git a/rockchip/common/overlay/packages/apps/Bluetooth/res/values/config.xml b/rockchip/common/overlay/packages/apps/Bluetooth/res/values/config.xml
index 6ce63e9..fb284a2 100755
--- a/rockchip/common/overlay/packages/apps/Bluetooth/res/values/config.xml
+++ b/rockchip/common/overlay/packages/apps/Bluetooth/res/values/config.xml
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

```text
A2DP (Advanced Audio Distribution Profile): Used for high-quality audio streaming, such as stereo music.
profile_supported_a2dp: Indicates the media audio output (source) role. (Example: MP3 player)
profile_supported_a2dp_sink: Indicates the media audio input (sink) role. (Example: speaker)

HFP (Hands-Free Profile): Used for hands-free car phone systems.
profile_supported_hs_hfp: Supports HFP as a hands-free device.
profile_supported_hfpclient: Supports acting as an HFP client.
profile_supported_hfp_incallservice: Supports HFP in-call service.

HID (Human Interface Device Profile): Used for wireless keyboards, mice, and other input devices.
profile_supported_hid_host: Supports acting as a HID host.
profile_supported_hid_device: Supports acting as a HID device.

OPP (Object Push Profile): Used to transfer files between Bluetooth devices.
profile_supported_opp: Supports the OPP profile.

PAN (Personal Area Networking Profile): Used to establish a Bluetooth personal area network.
profile_supported_pan: Supports the PAN profile.

PBAP (Phone Book Access Profile): Used to access and exchange phonebook information.
profile_supported_pbap: Supports the PBAP profile.
profile_supported_pbapclient: Supports acting as a PBAP client.
pbap_include_photos_in_vcard: Include photos in vCard.
pbap_use_profile_for_owner_vcard: Use the PBAP profile for the owner vCard.

GATT (Generic Attribute Profile): The core profile of Bluetooth Low Energy (BLE), used to transfer small amounts of data between devices.
profile_supported_gatt: Supports the GATT profile.

MAP (Message Access Profile): Used to access and exchange SMS and other messages.
profile_supported_map: Supports the MAP profile.
profile_supported_mapmce: Supports the MAP Message Center Entity (MCE).

AVRCP (Audio/Video Remote Control Profile): Audio/video remote control protocol. (Example: remote control) Use case: an Android tablet acts as a speaker (with the BT A2DP sink feature already ported) and now needs to control playback, pause, and volume on a connected phone; in this case the tablet needs profile_supported_avrcp_controller set to true.
    profile_supported_avrcp_target: Supports acting as an AVRCP target.
profile_supported_avrcp_controller: Supports acting as an AVRCP controller.

SAP (Sim Access Profile): Used for remote access to information on a SIM card.
profile_supported_sap: Supports the SAP profile.
```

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
