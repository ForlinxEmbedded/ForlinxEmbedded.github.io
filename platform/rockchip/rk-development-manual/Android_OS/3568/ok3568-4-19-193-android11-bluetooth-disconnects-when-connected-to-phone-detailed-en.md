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
A2DP (Advanced Audio Distribution Profile): Provides support for this Bluetooth profile.
profile_supported_a2dp: Enables support for this Bluetooth profile.profile_supported_a2dp_sink: Enables support for this Bluetooth profile.
HFP (Hands-Free Profile): Provides support for this Bluetooth profile.
profile_supported_hs_hfp: Enables support for this Bluetooth profile.profile_supported_hfpclient: Enables support for this Bluetooth profile.profile_supported_hfp_incallservice: Enables support for this Bluetooth profile.
HID (Human Interface Device Profile): Provides support for this Bluetooth profile.
profile_supported_hid_host: Enables support for this Bluetooth profile.profile_supported_hid_device: Enables support for this Bluetooth profile.
OPP (Object Push Profile): Provides support for this Bluetooth profile.
profile_supported_opp: Enables support for this Bluetooth profile.
PAN (Personal Area Networking Profile): Provides support for this Bluetooth profile.
profile_supported_pan: Enables support for this Bluetooth profile.
PBAP (Phone Book Access Profile): Provides support for this Bluetooth profile.
profile_supported_pbap: Enables support for this Bluetooth profile.profile_supported_pbapclient: Enables support for this Bluetooth profile.pbap_include_photos_in_vcard: vCardin。
pbap_use_profile_for_owner_vcard: UsePBAPconfigurefileashavevCard。

GATT (Generic Attribute Profile): Provides support for this Bluetooth profile.
profile_supported_gatt: Enables support for this Bluetooth profile.
MAP (Message Access Profile): Provides support for this Bluetooth profile.
profile_supported_map: Supports the MAP profile。
profile_supported_mapmce: Enables support for this Bluetooth profile.
profile_supported_avrcp_controller: Enables support for this Bluetooth profile.    profile_supported_avrcp_target: Supports use asAVRCP the target。
profile_supported_avrcp_controller: Supports use asAVRCP the controller。

SAP (Sim Access Profile): used to access information on a remote SIM card。
profile_supported_sap: Enables support for this Bluetooth profile.```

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
