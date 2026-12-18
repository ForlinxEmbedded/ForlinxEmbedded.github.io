# OK3588 5.10.66 Android 12 LiveTV Black Screen When Opened via Icon About 10 Seconds After Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |

## 1. Symptom

A PC inputs a signal to the 3588 RX through an HDMI cable, effectively using the 3588 as a secondary display. If LiveTV is opened shortly after the system screen appears, the screen goes black; if you wait a few tens of seconds before opening LiveTV, the PC image appears.
![Black screen](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-5-10-66-android12-livetv-black-screen-after-boot-en/1744026626228_fe526b55_c2e1_40c6_86ca_bf91ddb8992e.png)

Related logs are as follows:

```verilog
MainActivity: resumeTvIfNeeded()
04-07 19:16:07.851  1885  1885 D MainActivity: startTv Uri=null
04-07 19:16:07.851  1885  1885 D MainActivity: !TvContract.isChannelUriForPassthroughInput(channelUri)=true
04-07 19:16:07.851  1885  1885 D MainActivity: mChannelTuner.isCurrentChannelPassthrough()=false
04-07 19:16:07.851  1885  1885 D MainActivity: stopTv()
04-07 19:16:07.851  1885  1885 D MainActivity: tune()
04-07 19:16:07.852  1885  1885 W SoftPreconditions: Illegal State: null
04-07 19:16:07.852  1885  1885 W SoftPreconditions: java.lang.IllegalStateException: null
04-07 19:16:07.852  1885  1885 W SoftPreconditions:     at com.android.tv.common.SoftPreconditions.checkState(SoftPreconditions.java:141)
04-07 19:16:07.852  1885  1885 W SoftPreconditions:     at com.android.tv.common.SoftPreconditions.checkState(SoftPreconditions.java:155)
04-07 19:16:07.852  1885  1885 W SoftPreconditions:     at com.android.tv.MainActivity.tune(MainActivity.java:1753)
04-07 19:16:07.852  1885  1885 W SoftPreconditions:     at com.android.tv.MainActivity.startTv(MainActivity.java:1142)
04-07 19:16:07.852  1885  1885 W SoftPreconditions:     at com.android.tv.MainActivity.resumeTvIfNeeded(MainActivity.java:1049)
04-07 19:16:07.852  1885  1885 W SoftPreconditions:     at com.android.tv.MainActivity.access$600(MainActivity.java:192)
04-07 19:16:07.852  1885  1885 W SoftPreconditions:     at com.android.tv.MainActivity$3.onLoadFinished(MainActivity.java:444)
```

## 2. Cause

**This Android TV app mainly handles two types of input: (1) passthrough input, and (2) regular channel playback.**

When an HDMI cable is directly connected to the 3588's HDMI RX, this is passthrough input. If the TV app is launched from elsewhere and a channel URI is specified (for example, selecting a channel from the channel list), this is regular channel playback (implemented mainly through the `tune()` function in the source code).

Source path: `packages/apps/TV/src/com/android/tv/MainActivity.java`

```java
private void startTv(Uri channelUri) {
if (DEBUG) Log.d(TAG, "startTv Uri=" + channelUri);
if ((channelUri == null || !TvContract.isChannelUriForPassthroughInput(channelUri))
    && mChannelTuner.isCurrentChannelPassthrough()) {
    // For passthrough TV input, channelUri is always given. If TV app is launched
    // by TV app icon in a launcher, channelUri is null. So if passthrough TV input
    // is playing, we stop the passthrough TV input.
    stopTv();
}
```

**Playback is mainly initiated by the `startTv` function here, with the channel URI as a parameter. According to the comments, what it wants to express is that when we launch the app by clicking an icon in the launcher, `channelUri` (the specified channel) is empty. At this time, if the input is passthrough input, passthrough input should be stopped immediately. For the specific implementation, you can look at this function and other related calls.**

**So the customer's reproduction of this phenomenon is consistent with the logic here. What we need to do is prevent it from stopping passthrough input.**

## 3. Solution

Now that we have a solution, let us implement it. To force HDMI input output, we first need to find the `hdmiInputId` of the current HDMI RX, then create a channel (Uri) based on the stream of this `hdmiInputId`. In this way, we can play this specified channel to receive the HDMI signal.

The method to obtain `hdmiInputId` is as follows:

```shell
console:/ # dumpsys tv_input
User Ids (Current user: 0):
0
UserState (0):
inputMap: inputId -> TvInputState
com.example.partnersupportsampletvinput/.SampleTvInputService/HW3: info: TvInputInfo{id=com.example.partnersupportsampletvinput/.SampleTvInputService/HW3, pkg=com.example.partnersupportsampletvinput, service=com.example.partnersupportsampletvinput.SampleTvInputService}; state: 0
com.example.partnersupportsampletvinput/.SampleTvInputService/HW0: info: TvInputInfo{id=com.example.partnersupportsampletvinput/.SampleTvInputService/HW0, pkg=com.example.partnersupportsampletvinput, service=com.example.partnersupportsampletvinput.SampleTvInputService}; state: 0
#abovewe can seethere are twoID，iscom.example.partnersupportsampletvinput/.SampleTvInputService/HW0andcom.example.partnersupportsampletvinput/.SampleTvInputService/HW3
......
0: Connection{ mHardwareInfo: TvInputHardwareInfo {id=0, type=9, audio_type=0, audio_addr=null, hdmi_port=1, cable_connection_status=0}, mInfo: TvInputInfo{id=com.example.partnersupportsampletvinput/.SampleTvInputService/HW0, pkg=com.example.partnersupportsampletvinput, service=com.example.partnersupportsampletvinput.SampleTvInputService}, mCallback: android.media.tv.ITvInputHardwareCallbackStubProxy@990caac, mConfigs: [TvStreamConfig {mStreamId=1;mType=1;mGeneration=2}, TvStreamConfig {mStreamId=2;mType=1;mGeneration=2}], mCallingUid: 1000, mResolvedUserId: 0, mResourceClientProfile: android.media.tv.tunerresourcemanager.ResourceClientProfile@d6ee375 }
3: Connection{ mHardwareInfo: TvInputHardwareInfo {id=3, type=2, audio_type=0, audio_addr=null, cable_connection_status=0}, mInfo: TvInputInfo{id=com.example.partnersupportsampletvinput/.SampleTvInputService/HW3, pkg=com.example.partnersupportsampletvinput, service=com.example.partnersupportsampletvinput.SampleTvInputService}, mCallback: android.media.tv.ITvInputHardwareCallbackStubProxy@302af0a, mConfigs: [TvStreamConfig 
#Herewe can seeHW0sourcetype=9，hdmi_port=1；HW3type=2
```

So we query the source code at: `frameworks/base/media/java/android/media/tv/TvInputInfo.java`

```java
/**
 * This class is used to specify meta information of a TV input.
 */
public final class TvInputInfo implements Parcelable {
    private static final boolean DEBUG = false;
    private static final String TAG = "TvInputInfo";

    /** @hide */
    @Retention(RetentionPolicy.SOURCE)
    @IntDef({TYPE_TUNER, TYPE_OTHER, TYPE_COMPOSITE, TYPE_SVIDEO, TYPE_SCART, TYPE_COMPONENT,
             TYPE_VGA, TYPE_DVI, TYPE_HDMI, TYPE_DISPLAY_PORT})
    public @interface Type {}

    // Should be in sync with frameworks/base/core/res/res/values/attrs.xml
    /**
     * TV input type: the TV input service is a tuner which provides channels.
     */
    public static final int TYPE_TUNER = 0;
    ...
```

Here we can see that `TYPE_HDMI` happens to be the 9th in the SOURCE type enumeration, so we can guess that HW0 with `type=9` is the HDMI input source we want. Therefore, we use the `TvContract.buildChannelUriForPassthroughInput()` method to generate a channel URI for HW0 and play the channel; playback works. So our guess is reasonable. The specific patch is as follows.

## 4. Integrating the Patch

```diff
diff --git a/packages/apps/TV/src/com/android/tv/MainActivity.java b/packages/apps/TV/src/com/android/tv/MainActivity.java
index 74d450c26c..efcf326340 100755
--- a/packages/apps/TV/src/com/android/tv/MainActivity.java
+++ b/packages/apps/TV/src/com/android/tv/MainActivity.java
@@ -1090,6 +1092,30 @@ public class MainActivity extends Activity
             }
         }
 
+    // Check if channel data is available
+        if (channelUri == null) {
+            Log.i(TAG, "No channel data available, switching to HDMI input.");
+            String hdmiInputId = "com.example.partnersupportsampletvinput/.SampleTvInputService/HW0"; 
+
+            // Build a pass-through channel URI
+            Uri hdmiUri = TvContract.buildChannelUriForPassthroughInput(hdmiInputId);
+
+            ChannelImpl channel_forlinx = ChannelImpl.createPassthroughChannel(hdmiUri);
+            mChannelTuner.moveToChannel(channel_forlinx);
+            mTvView.start();
+            tune(false);
+            return; 
+        }
+
         if (channelUri == null) {
             mChannelTuner.moveToChannel(mChannelTuner.findNearestBrowsableChannel(0));
         } else {
```
