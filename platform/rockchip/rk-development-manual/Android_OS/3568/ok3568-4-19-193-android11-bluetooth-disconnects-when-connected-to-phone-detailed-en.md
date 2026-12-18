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
A2DP (Advanced Audio Distribution Profile): 用于高质量音频流传输，如立体声音乐。
profile_supported_a2dp: 表示媒体音频输出端，也叫source端。（案例：MP3播放器）
profile_supported_a2dp_sink: 表示媒体音频输入端，也叫sink端。 （案例：音箱）

HFP (Hands-Free Profile): 用于车载免提电话系统。
profile_supported_hs_hfp: 支持HFP作为免提设备。
profile_supported_hfpclient: 支持作为HFP客户端。
profile_supported_hfp_incallservice: 支持HFP的通话服务。

HID (Human Interface Device Profile): 用于无线键盘、鼠标等输入设备。
profile_supported_hid_host: 支持作为HID的主机。
profile_supported_hid_device: 支持作为HID的设备。

OPP (Object Push Profile): 用于在蓝牙设备之间传输文件。
profile_supported_opp: 支持OPP配置文件。

PAN (Personal Area Networking Profile): 用于建立蓝牙个人区域网络。
profile_supported_pan: 支持PAN配置文件。

PBAP (Phone Book Access Profile): 用于访问和交换电话簿信息。
profile_supported_pbap: 支持PBAP配置文件。
profile_supported_pbapclient: 支持作为PBAP客户端。
pbap_include_photos_in_vcard: 在vCard中包含照片。
pbap_use_profile_for_owner_vcard: 使用PBAP配置文件为所有者vCard。

GATT (Generic Attribute Profile): 是低功耗蓝牙（BLE）的核心配置文件，用于在设备之间传输少量数据。
profile_supported_gatt: 支持GATT配置文件。

MAP (Message Access Profile): 用于访问和交换短信（SMS）和其他消息。
profile_supported_map: 支持MAP配置文件。
profile_supported_mapmce: 支持MAP消息中心实体（MCE）。

AVRCP (Audio/Video Remote Control Profile): 表示音乐视频控制协议。（案例：遥控端 ） 使用场景：Android平板做为一个音响的功能使用（已经移植 BT 的 a2dp sink 的功能），现在需要加上平板控制手机的声音播放，暂停，音量大小等功能，这时平板就需要用到profile_supported_avrcp_controller协议，并且配置为true.
    profile_supported_avrcp_target: 支持作为AVRCP的目标。
profile_supported_avrcp_controller: 支持作为AVRCP的控制器。

SAP (Sim Access Profile): 用于远程访问SIM卡上的信息。
profile_supported_sap: 支持SAP配置文件。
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
