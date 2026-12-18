# OK3568 4.19.193 Android 11 Network Coexistence and Network Priority Settings

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/08/2025 | V1.0 | Initial release |

## 1. Solution

The routing table in Android 11 has a `main` table, so automatic updating can be achieved by raising the priority of the `main` table to just below `local`.

## 2. Applying the Patch

```diff
0001_system_netd.patch Modifymain priorityto9999， use：eth1 wlan0 internal network
diff --git a/server/RouteController.cpp b/server/RouteController.cpp
old mode 100644
new mode 100755
index 3ea5766..01be629
--- a/server/RouteController.cpp
+++ b/server/RouteController.cpp
@@ -69,7 +69,7 @@ const uint32_t RULE_PRIORITY_IMPLICIT_NETWORK    = 19000;
 const uint32_t RULE_PRIORITY_BYPASSABLE_VPN      = 20000;
 const uint32_t RULE_PRIORITY_VPN_FALLTHROUGH     = 21000;
 const uint32_t RULE_PRIORITY_DEFAULT_NETWORK     = 22000;
-const uint32_t RULE_PRIORITY_DIRECTLY_CONNECTED  = 23000;
+const uint32_t RULE_PRIORITY_DIRECTLY_CONNECTED  = 9999;
 const uint32_t RULE_PRIORITY_UNREACHABLE         = 32000;

 const uint32_t ROUTE_TABLE_LOCAL_NETWORK  = 97;
@@ -746,7 +746,7 @@ int RouteController::configureDummyNetwork() {
     mask.netId = FWMARK_NET_ID_MASK;

     return modifyIpRule(RTM_NEWRULE, RULE_PRIORITY_DIRECTLY_CONNECTED, RT_TABLE_MAIN,
-                        fwmark.intValue, mask.intValue, IIF_NONE, OIF_NONE, UID_ROOT, UID_ROOT);
+                        0, 0, IIF_NONE, OIF_NONE, INVALID_UID, INVALID_UID);
 }

0002_frameworks_base_services.patch CS notteardown scorelownetwork
diff --git a/services/core/java/com/android/server/ConnectivityService.java b/services/core/java/com/android/server/ConnectivityService.java
index eb925c3..5bf6d08 100644
--- a/services/core/java/com/android/server/ConnectivityService.java
+++ b/services/core/java/com/android/server/ConnectivityService.java
@@ -265,8 +265,8 @@ public class ConnectivityService extends IConnectivityManager.Stub
     private static final String REQUEST_ARG = "requests";
 
     private static final boolean DBG = true;
-    private static final boolean DDBG = Log.isLoggable(TAG, Log.DEBUG);
-    private static final boolean VDBG = Log.isLoggable(TAG, Log.VERBOSE);
+    private static final boolean DDBG = true;//Log.isLoggable(TAG, Log.DEBUG);
+    private static final boolean VDBG = true;//Log.isLoggable(TAG, Log.VERBOSE);
 
     private static final boolean LOGD_BLOCKED_NETWORKINFO = true;
 
@@ -1233,7 +1233,7 @@ public class ConnectivityService extends IConnectivityManager.Stub
         handleAlwaysOnNetworkRequest(
                 mDefaultMobileDataRequest,Settings.Global.MOBILE_DATA_ALWAYS_ON, true);
         handleAlwaysOnNetworkRequest(mDefaultWifiRequest, Settings.Global.WIFI_ALWAYS_REQUESTED,
-                false);
+                true);
     }
 
     private void registerSettingsCallbacks() {
@@ -3243,11 +3243,11 @@ public class ConnectivityService extends IConnectivityManager.Stub
      * @return whether the network was lingered as a result of this update
      */
     private boolean updateLingerState(@NonNull final NetworkAgentInfo nai, final long now) {
-        // 1. Update the linger timer. If it's changed, reschedule or cancel the alarm.
+	// 1. Update the linger timer. If it's changed, reschedule or cancel the alarm.
         // 2. If the network was lingering and there are now requests, unlinger it.
         // 3. If this network is unneeded (which implies it is not lingering), and there is at least
         //    one lingered request, start lingering.
-        nai.updateLingerTimer();
+        /*nai.updateLingerTimer();
         if (nai.isLingering() && nai.numForegroundNetworkRequests() > 0) {
             if (DBG) log("Unlingering " + nai.toShortString());
             nai.unlinger();
@@ -3260,7 +3260,7 @@ public class ConnectivityService extends IConnectivityManager.Stub
             nai.linger();
             logNetworkEvent(nai, NetworkEvent.NETWORK_LINGER);
             return true;
-        }
+        }*/
         return false;
     }
 
@@ -6671,7 +6671,7 @@ public class ConnectivityService extends IConnectivityManager.Stub
     }
 
     private void teardownUnneededNetwork(NetworkAgentInfo nai) {
-        if (nai.numRequestNetworkRequests() != 0) {
+       /* if (nai.numRequestNetworkRequests() != 0) {
             for (int i = 0; i < nai.numNetworkRequests(); i++) {
                 NetworkRequest nr = nai.requestAt(i);
                 // Ignore listening requests.
@@ -6681,6 +6681,8 @@ public class ConnectivityService extends IConnectivityManager.Stub
             }
         }
         nai.asyncChannel.disconnect();
+	*/
+	loge("hcq skip teardownUnneededNetwork: " + nai.network());
     }
 
     private void handleLingerComplete(NetworkAgentInfo oldNetwork) {
	 
	 
	 

If the network is still disconnected, try the patch below
--- a/services/core/java/com/android/server/ConnectivityService.java
+++ b/services/core/java/com/android/server/ConnectivityService.java
@@ -2929,7 +2928,7 @@ public class ConnectivityService extends IConnectivityManager.Stub
                 nai.everValidated |= valid;
                 updateCapabilities(oldScore, nai, nai.networkCapabilities);
                 // If score has changed, rebroadcast to NetworkProviders. b/17726566
-                if (oldScore != nai.getCurrentScore()) sendUpdatedScoreToFactories(nai);
+                //if (oldScore != nai.getCurrentScore()) sendUpdatedScoreToFactories(nai);
                 if (valid) {
                     handleFreshlyValidatedNetwork(nai);
                     // Clear NO_INTERNET, PRIVATE_DNS_BROKEN, PARTIAL_CONNECTIVITY and

@@ -6953,7 +6967,7 @@ public class ConnectivityService extends IConnectivityManager.Stub
             // trying to connect if they know they cannot match it.
             // TODO - this could get expensive if there are a lot of outstanding requests for this
             // network. Think of a way to reduce this. Push netid->request mapping to each factory?
-            sendUpdatedScoreToFactories(event.mRequest.request, event.mNewNetwork);
+            //sendUpdatedScoreToFactories(event.mRequest.request, event.mNewNetwork);

             if (null != event.mNewNetwork) {
                 notifyNetworkAvailable(event.mNewNetwork, event.mRequest);
                 
 0003_frameworks_base_packages.patch  Fix the Wi-Fi icon incorrectly showing no network
 diff --git a/packages/SettingsLib/src/com/android/settingslib/wifi/WifiStatusTracker.java b/packages/SettingsLib/src/com/android/settingslib/wifi/WifiStatusTracker.java
index 44c920c..38007a8 100644
--- a/packages/SettingsLib/src/com/android/settingslib/wifi/WifiStatusTracker.java
+++ b/packages/SettingsLib/src/com/android/settingslib/wifi/WifiStatusTracker.java
@@ -218,7 +218,7 @@ public class WifiStatusTracker {
 
     private void updateStatusLabel() {
         NetworkCapabilities networkCapabilities;
-        isDefaultNetwork = false;
+        isDefaultNetwork = true;
         if (mDefaultNetworkCapabilities != null) {
             isDefaultNetwork = mDefaultNetworkCapabilities.hasTransport(
                     NetworkCapabilities.TRANSPORT_WIFI);
diff --git a/packages/SystemUI/src/com/android/systemui/statusbar/policy/NetworkControllerImpl.java b/packages/SystemUI/src/com/android/systemui/statusbar/policy/NetworkControllerImpl.java
index 5b3c3a3..f140657 100644
--- a/packages/SystemUI/src/com/android/systemui/statusbar/policy/NetworkControllerImpl.java
+++ b/packages/SystemUI/src/com/android/systemui/statusbar/policy/NetworkControllerImpl.java
@@ -83,7 +83,7 @@ public class NetworkControllerImpl extends BroadcastReceiver
         implements NetworkController, DemoMode, DataUsageController.NetworkNameProvider, Dumpable {
     // debug
     static final String TAG = "NetworkController";
-    static final boolean DEBUG = Log.isLoggable(TAG, Log.DEBUG);
+    static final boolean DEBUG = true;//Log.isLoggable(TAG, Log.DEBUG);
     // additional diagnostics, but not logspew
     static final boolean CHATTY =  Log.isLoggable(TAG + "Chat", Log.DEBUG);
 
diff --git a/packages/SystemUI/src/com/android/systemui/statusbar/policy/SignalController.java b/packages/SystemUI/src/com/android/systemui/statusbar/policy/SignalController.java
index 3a45691..33ecdae 100644
--- a/packages/SystemUI/src/com/android/systemui/statusbar/policy/SignalController.java
+++ b/packages/SystemUI/src/com/android/systemui/statusbar/policy/SignalController.java
@@ -80,7 +80,7 @@ public abstract class SignalController<T extends SignalController.State,
     }
 
     public void updateConnectivity(BitSet connectedTransports, BitSet validatedTransports) {
-        mCurrentState.inetCondition = validatedTransports.get(mTransportType) ? 1 : 0;
+        mCurrentState.inetCondition = validatedTransports.get(mTransportType) ? 1 : 1;
         notifyListenersIfNecessary();
     }
 
0004_frameworks_opt_Network_Score_Preferences_setup 4G> WIFI > ETH， withscore，scorehighasexternal network，scorelowasinternal network
cd 11/frameworks/opt/telephony$ git diff .
diff --git a/src/java/com/android/internal/telephony/dataconnection/TelephonyNetworkFactory.java b/src/java/com/android/internal/telephony/dataconnection/TelephonyNetworkFactory.java
index eff4340..282dd75 100644
--- a/src/java/com/android/internal/telephony/dataconnection/TelephonyNetworkFactory.java
+++ b/src/java/com/android/internal/telephony/dataconnection/TelephonyNetworkFactory.java
@@ -58,7 +58,7 @@ public class TelephonyNetworkFactory extends NetworkFactory {
     private static final int ACTION_REQUEST = 1;
     private static final int ACTION_RELEASE = 2;

-    private static final int TELEPHONY_NETWORK_SCORE = 50;
+    private static final int TELEPHONY_NETWORK_SCORE = 70;

sdk_project@ubuntu108:~/poco/11/frameworks/opt/net/ethernet$ git diff .
diff --git a/java/com/android/server/ethernet/EthernetNetworkFactory.java b/java/com/android/server/ethernet/EthernetNetworkFactory.java
index 1b0eb38..952d90c 100644
--- a/java/com/android/server/ethernet/EthernetNetworkFactory.java
+++ b/java/com/android/server/ethernet/EthernetNetworkFactory.java
@@ -77,7 +77,7 @@ public class EthernetNetworkFactory extends NetworkFactory {
     private final static String TAG = EthernetNetworkFactory.class.getSimpleName();
     final static boolean DBG = true;

-    private final static int NETWORK_SCORE = 70;
+    private final static int NETWORK_SCORE = 50;
     private static final String NETWORK_TYPE = "Ethernet";

     private final ConcurrentHashMap<String, NetworkInterfaceState> mTrackingInterfaces 
@@ -396,7 +396,7 @@ public class EthernetNetworkFactory extends NetworkFactory {
                     new TransportInfo(ConnectivityManager.TYPE_NONE, 1));
             // EthernetNetworkFactory.NETWORK_SCORE
             sTransports.put(NetworkCapabilities.TRANSPORT_ETHERNET,
-                    new TransportInfo(ConnectivityManager.TYPE_ETHERNET, 70));
+                    new TransportInfo(ConnectivityManager.TYPE_ETHERNET, 50));
             // BluetoothTetheringNetworkFactory.NETWORK_SCORE
             sTransports.put(NetworkCapabilities.TRANSPORT_BLUETOOTH,
                     new TransportInfo(ConnectivityManager.TYPE_BLUETOOTH, 69));
@@ -405,7 +405,7 @@ public class EthernetNetworkFactory extends NetworkFactory {
                     new TransportInfo(ConnectivityManager.TYPE_WIFI, 60));
             // TelephonyNetworkFactory.TELEPHONY_NETWORK_SCORE
             sTransports.put(NetworkCapabilities.TRANSPORT_CELLULAR,
-                    new TransportInfo(ConnectivityManager.TYPE_MOBILE, 50));
+                    new TransportInfo(ConnectivityManager.TYPE_MOBILE, 70));
         }

diff --git a/service/java/com/android/server/wifi/WifiNetworkFactory.java b/service/java/com/android/server/wifi/WifiNetworkFactory.java
index f6e46a9..18608ec 100644
--- a/service/java/com/android/server/wifi/WifiNetworkFactory.java
+++ b/service/java/com/android/server/wifi/WifiNetworkFactory.java
@@ -92,7 +92,7 @@ import java.util.stream.Collectors;
 public class WifiNetworkFactory extends NetworkFactory {
     private static final String TAG = "WifiNetworkFactory";
     @VisibleForTestin
-    private static final int SCORE_FILTER = 60;
+    private static final int SCORE_FILTER = 70;
     @VisibleForTesting
     public static final int CACHED_SCAN_RESULTS_MAX_AGE_IN_MILLIS = 30 * 1000;
     @VisibleForTesting
```
