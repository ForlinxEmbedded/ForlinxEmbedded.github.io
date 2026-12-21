# OK3568 4.19.193 Android 11 5G Module Disconnects After Successful Boot Dial-Up

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/10/2024 | V1.0 | Initial release |

## Overview

This guide provides a solution to the problem that the 5G module disconnects after a successful boot dial-up.

Module: RM500x

Issue: The 5G module has been commissioned successfully (the `8.8.8.8` address can be pinged). After the system starts, `usb0`/`wwan0` is present but disappears after a while.

Cause: In Android 12, after the 5G module dials up successfully, it runs a speed test for a while; if the test passes, it automatically closes and releases network resources. To enable the 5G module to start automatically at boot, the system must be prevented from releasing network resources.

Solution: Remove the following patch that releases network resources.

```diff
diff --git a/opt/telephony/src/java/com/android/internal/telephony/dataconnection/TelephonyNetworkFactory.java b/opt/telephony/src/java/com/android/internal/telephony/dataconnection/TelephonyNetworkFactory.java
index 279da92b6..653ae228c 100644
--- a/opt/telephony/src/java/com/android/internal/telephony/dataconnection/TelephonyNetworkFactory.java
+++ b/opt/telephony/src/java/com/android/internal/telephony/dataconnection/TelephonyNetworkFactory.java
@@ -344,10 +344,10 @@ public class TelephonyNetworkFactory extends NetworkFactory {
             // to remove network requests from both DcTrackers.
             // Note that this part will be refactored in T, where we won't even have DcTracker at
             // all.
-            releaseNetworkInternal(networkRequest, DcTracker.RELEASE_TYPE_NORMAL,
-                    AccessNetworkConstants.TRANSPORT_TYPE_WWAN);
-            releaseNetworkInternal(networkRequest, DcTracker.RELEASE_TYPE_NORMAL,
-                    AccessNetworkConstants.TRANSPORT_TYPE_WLAN);
+//            releaseNetworkInternal(networkRequest, DcTracker.RELEASE_TYPE_NORMAL,
+//                    AccessNetworkConstants.TRANSPORT_TYPE_WWAN);
+//            releaseNetworkInternal(networkRequest, DcTracker.RELEASE_TYPE_NORMAL,
+//                    AccessNetworkConstants.TRANSPORT_TYPE_WLAN);
         }
     }
```
