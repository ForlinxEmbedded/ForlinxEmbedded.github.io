# OK3568 4.19.193 Android 11 NTP Automatic Time Synchronization Fails

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/03/2025 | V1.0 | Initial release |

## Overview

This guide resolves the issue where NTP automatic time synchronization fails when a customer's application runs on the development board.

Android 11 sometimes cannot synchronize time automatically using network time. The cause is that the NTP server configured in the Android source code is located abroad, so sometimes it cannot be pinged. This guide describes how to configure the default NTP address and add an address pool, so that the NTP address automatically switches when the default address is unreachable.

`frameworks/base/core/res/res/values/config.xml`:

```plain
--- a/frameworks/base/core/res/res/values/config.xml
+++ b/frameworks/base/core/res/res/values/config.xml
@@ -2037,14 +2037,14 @@
     <bool name="config_actionMenuItemAllCaps">true</bool>

     <!-- Remote server that can provide NTP responses. -->
-    <string translatable="false" name="config_ntpServer">2.android.pool.ntp.org</string>
+    <string translatable="false" name="config_ntpServer">ntp1.aliyun.com</string>
     <!-- Normal polling frequency in milliseconds -->
     <integer name="config_ntpPollingInterval">86400000</integer>
     <!-- Try-again polling interval in milliseconds, in case the network request failed -->
-    <integer name="config_ntpPollingIntervalShorter">60000</integer>
+    <integer name="config_ntpPollingIntervalShorter">30000</integer>
     <!-- Number of times to try again with the shorter interval, before backing
          off until the normal polling interval. A value < 0 indicates infinite. -->
-    <integer name="config_ntpRetry">3</integer>
+    <integer name="config_ntpRetry">5</integer>
     <!-- Timeout to wait for NTP server response in milliseconds. -->
     <integer name="config_ntpTimeout">5000</integer>
```

`frameworks/base/core/java/android/util/NtpTrustedTime.java`

```plain
--- a/frameworks/base/core/java/android/util/NtpTrustedTime.java
+++ b/frameworks/base/core/java/android/util/NtpTrustedTime.java
@@ -97,7 +97,15 @@ public class NtpTrustedTime implements TrustedTime {
     private static final boolean LOGD = false;

     private static NtpTrustedTime sSingleton;
-
+
+    String[] backupNtpServers = new String[]{
+        "ntp2.aliyun.com",
+        "ntp3.aliyun.com",
+        "ntp4.aliyun.com",
+        "ntp5.aliyun.com",
+        "ntp6.aliyun.com",
+    };
+    int index = -1;
     @NonNull
     private final Context mContext;

@@ -162,12 +170,17 @@ public class NtpTrustedTime implements TrustedTime {

             if (LOGD) Log.d(TAG, "forceRefresh() from cache miss");
             final SntpClient client = new SntpClient();
-            final String serverName = connectionInfo.getServer();
+            boolean result = false;
+            String serverName = connectionInfo.getServer();
             final int timeoutMillis = connectionInfo.getTimeoutMillis();
-            if (client.requestTime(serverName, timeoutMillis, network)) {
+            while (!(result = client.requestTime(serverName, timeoutMillis, network)) && index < (backupNtpServers.length -1) ) {
+            index++;
+            serverName = backupNtpServers[index];
+            if (LOGD) Log.d(TAG, "-----------add--serverName--------"+serverName);
+            }
+            if(result){
                 long ntpCertainty = client.getRoundTripTime() / 2;
-                mTimeResult = new TimeResult(
-                        client.getNtpTime(), client.getNtpTimeReference(), ntpCertainty);
+               mTimeResult = new TimeResult(client.getNtpTime(), client.getNtpTimeReference(), ntpCertainty);
                 return true;
             } else {
                 return false;
```
