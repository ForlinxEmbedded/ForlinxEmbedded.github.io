# OK3588 5.10.66 Android 12 Segmentation Fault When WebView Loops Music

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/11/2025 | V1.0 | Initial release |

## 1. Scenario

WebView looping music for about 26 hours causes a segmentation fault. The error is as follows:

```verilog
10-31 00:13:21.342 31343 31343 F DEBUG   : Revision: '0'
10-31 00:13:21.342 31343 31343 F DEBUG   : ABI: 'arm64'
10-31 00:13:21.342 31343 31343 F DEBUG   : Timestamp: 2025-10-31 00:13:21.129526909+0800
10-31 00:13:21.342 31343 31343 F DEBUG   : Process uptime: 48697s
10-31 00:13:21.342 31343 31343 F DEBUG   : Cmdline: org.chromium.webview_shell
10-31 00:13:21.342 31343 31343 F DEBUG   : pid: 21749, tid: 25350, name: AudioTrack  >>> org.chromium.webview_shell <<<
10-31 00:13:21.342 31343 31343 F DEBUG   : uid: 10057
10-31 00:13:21.342 31343 31343 F DEBUG   : tagged_addr_ctrl: 0000000000000001
10-31 00:13:21.343 31343 31343 F DEBUG   : signal 6 (SIGABRT), code -6 (SI_TKILL), fault addr --------
10-31 00:13:21.343 31343 31343 F DEBUG   :     x0  0000000000000000  x1  0000000000006306  x2  0000000000000006  x3  0000007c9be19600
10-31 00:13:21.343 31343 31343 F DEBUG   :     x4  0000000000000a05  x5  0000000000000a05  x6  0000000000000a05  x7  3e47598fbd50e000
10-31 00:13:21.343 31343 31343 F DEBUG   :     x8  00000000000000f0  x9  f631229fb157d591  x10 0000000000000000  x11 ffffff80fffffbdf
10-31 00:13:21.343 31343 31343 F DEBUG   :     x12 0000000000000001  x13 0000007f4a036140  x14 0000000000400016  x15 0000043aff0e98d5
10-31 00:13:21.343 31343 31343 F DEBUG   :     x16 0000007f4f7de050  x17 0000007f4f7badb0  x18 0000007c99b6c000  x19 00000000000054f5
10-31 00:13:21.343 31343 31343 F DEBUG   :     x20 0000000000006306  x21 00000000ffffffff  x22 0000000000000001  x23 0000007ca7759a58
10-31 00:13:21.343 31343 31343 F DEBUG   :     x24 0000007c9be1a000  x25 0000000000000001  x26 0000000000000049  x27 0000007f69303d20
10-31 00:13:21.343 31343 31343 F DEBUG   :     x28 0000007c9be199e8  x29 0000007c9be19680
10-31 00:13:21.343 31343 31343 F DEBUG   :     lr  0000007f4f76daa0  sp  0000007c9be195e0  pc  0000007f4f76dacc  pst 0000000000001000
10-31 00:13:21.343 31343 31343 F DEBUG   : backtrace:
10-31 00:13:21.343 31343 31343 F DEBUG   :       #00 pc 000000000004facc  /apex/com.android.runtime/lib64/bionic/libc.so (abort+164) (BuildId: cd7952c
                                                                                                                                      b40d1a2deca6420c2da7910be)
10-31 00:13:21.343 31343 31343 F DEBUG   :       #01 pc 0000000000025f64  /system/lib64/libaaudio_internal.so (aaudio::AudioStreamLegacy::getBestTimes
                                                                                                               tamp(int, long*, long*, android::ExtendedTimestamp*)+328) (BuildId: c056e9d5e57ef3810e8f89d8e98e7e42)
10-31 00:13:21.343 31343 31343 F DEBUG   :       #02 pc 000000000002ab10  /system/lib64/libaaudio_internal.so (aaudio::AudioStreamTrack::getTimestamp(
  int, long*, long*)+224) (BuildId: c056e9d5e57ef3810e8f89d8e98e7e42)
10-31 00:13:21.343 31343 31343 F DEBUG   :       #03 pc 000000000191b268  /product/app/webview/webview.apk!libwebviewchromium.so (BuildId: 2f64848710b
                                                                                                                                  207b7989970338bfc45e07c7c5835)
```

## 2. Solution

The `update32` method must not exceed 12 hours between two counter measurements (based on a 48 kHz sampling rate). If it exceeds, it needs to catch up immediately.

```diff
diff --git a/frameworks/av/media/libaaudio/src/legacy/AudioStreamLegacy.cpp b/frameworks/av/media/libaaudio/src/legacy/AudioStreamLegacy.cpp
index e96e13400f..c387717841 100644
--- a/frameworks/av/media/libaaudio/src/legacy/AudioStreamLegacy.cpp
+++ b/frameworks/av/media/libaaudio/src/legacy/AudioStreamLegacy.cpp
@@ -202,7 +202,16 @@ aaudio_result_t AudioStreamLegacy::getBestTimestamp(clockid_t clockId,
                                                           timebase, &location);
     if (status == OK) {
         // use MonotonicCounter to prevent retrograde motion.
-        mTimestampPosition.update32((int32_t) localPosition);
+        if (localPosition > 0x7FFFFFFF) {
+            mTimestampPosition.catchUpTo(localPosition);
+        } else {
+            mTimestampPosition.update32((int32_t) localPosition);
+        }
         *framePosition = mTimestampPosition.get();
     }
```
