# OK3568 4.19.193 Android 11 Removing the Prompt for Actively Connecting to Wi-Fi

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/11/2024 | V1.0 | Initial release |

## Overview

This guide describes how to remove the prompt for actively connecting to Wi-Fi.

## 1. The User's App Needs to Connect to a Specified Wi-Fi Network, but a Dialog Appears

The dialog asks: "Allow the system to connect to the suggested WLAN network?"

![Suggested WLAN network dialog](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-removing-wifi-active-connection-prompt-en/1731747360035_00dd18d3_e206_4b45_af44_bd421630df06.png)

### Application Code

```java
private void autoSystemDefaultConnectWifi(Context context, String
                                          ssid, String pwd) {
    if (Build.VERSION.SDK_INT = Build.VERSION_CODES.Q) {
        WifiNetworkSuggestion suggestion = new WifiNetworkSuggestion.Builder().setSsid(ssid).setWpa2Passphrase(pwd).setIsAppInteractionRequired(true).build();
        List<WifiNetworkSuggestion> list = new ArrayList<>();
        list.add(suggestion);
        WifiManager wifiManager = (WifiManager)
                                   context.getSystemService(Context.WIFI_SERVICE);
        wifiManager.addNetworkSuggestions(list);
        class broadcastReceiver extends BroadcastReceiver {
            @Override
            public void onReceive(Context context, Intent intent) {
                Toast.makeText(context, "⽹络连接成功",
                               Toast.LENGTH_SHORT).show();
            }
        }
        IntentFilter intentFilter = new
        IntentFilter(WifiManager.ACTION_WIFI_NETWORK_SUGGESTION_POST_CONNECTION);
        context.registerReceiver(new broadcastReceiver(),
                                 intentFilter);
    }
}
```

### Source Code Modification

Source location: `frameworks\opt\net\wifi\service\java\com\android\server\wifi\WifiNetworkSuggestionsManager.java`

```java
private void sendUserApprovalDialog(@NonNull String packageName, int uid) {
//CharSequence appName = getAppName(packageName, uid);
//AlertDialog dialog = mFrameworkFacade.makeAlertDialogBuilder(mContext)
//        .setTitle(mResources.getString(R.string.wifi_suggestion_title))
//        .setMessage(mResources.getString(R.string.wifi_suggestion_content, appName))
//        .setPositiveButton(
//                mResources.getText(R.string.wifi_suggestion_action_allow_app),
//                (d, which) -> mHandler.post(
//                        () -> handleUserAllowAction(uid, packageName)))
//        .setNegativeButton(
//                mResources.getText(R.string.wifi_suggestion_action_disallow_app),
//                (d, which) -> mHandler.post(
//                        () -> handleUserDisallowAction(uid, packageName)))
//        .setOnDismissListener(
//                (d) -> mHandler.post(() -> handleUserDismissAction()))
//        .setOnCancelListener(
//                (d) -> mHandler.post(() -> handleUserDismissAction()))
//        .create();
//dialog.setCanceledOnTouchOutside(false);
//dialog.getWindow().setType(WindowManager.LayoutParams.TYPE_SYSTEM_ALERT);
//dialog.getWindow().addSystemFlags(
//        WindowManager.LayoutParams.SYSTEM_FLAG_SHOW_FOR_ALL_USERS);
//dialog.show();

//add by me 
handleUserAllowAction(uid, packageName);
//add end

mUserApprovalUiActive = true;
mIsLastUserApprovalUiDialog = true;
}
```

After adding, you can test with the application code in Android Studio.

## 2. Removing the Auto-Connect Pop-Up

In addition, after the customer connects to a specified Wi-Fi network, clicking to connect again prompts whether to connect; this needs to be changed to automatic connection. The dialog is shown below.

![Auto-connect confirmation dialog](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-removing-wifi-active-connection-prompt-en/1731747360403_a07e7d92_24cc_488f_abf7_9081895db6d2.png)

### Application Code

```java
public static void autoConnectWifi(Context context, String ssid,
                                   String pwd) {
    if (android.os.Build.VERSION.SDK_INT = android.os.Build.VERSION_CODES.Q) {
        WifiNetworkSpecifier specifier = new
        WifiNetworkSpecifier.Builder().setSsid(ssid).setWpa2Passphrase(pwd).build();
        NetworkRequest request = new NetworkRequest.Builder().addTransportType(NetworkCapabilities.TRANSPORT_WIFI).setNetworkSpecifier(specifier).build();
        ConnectivityManager connectivityManager = (ConnectivityManager) context.getSystemService(Context.CONNECTIVITY_SERVICE);
        ConnectivityManager.NetworkCallback networkCallback = new
        ConnectivityManager.NetworkCallback() {
            @Override
            public void onAvailable(@NonNull Network network) {
                // ⽹络可⽤时的处理逻辑
                Toast.makeText(context, "⽹络可⽤",
                               Toast.LENGTH_SHORT).show();
            }
            @Override
            public void onUnavailable() {
                // ⽹络不可⽤时的处理逻辑
                Toast.makeText(context, "⽹络不可⽤",
                               Toast.LENGTH_SHORT).show();
            }
        };
        connectivityManager.requestNetwork(request, networkCallback);
    }
}
```

### Source Code Modification

By searching the string, this is located in `NetworkRequestDialogActivity` in system Settings; this activity is opened externally through an Intent named `com.android.settings.wifi.action.NETWORK_REQUEST`. A search shows the code is located in `frameworks\opt\net\wifi\service\java\com\android\server\wifi\WifiNetworkFactory.java`.

```java
public static final String UI_START_INTENT_ACTION =
"com.android.settings.wifi.action.NETWORK_REQUEST";
```

This name is called in the function `startUi()`.

```java
private void startUi() {
    Intent intent = new Intent();
    intent.setAction(UI_START_INTENT_ACTION);
    intent.addCategory(UI_START_INTENT_CATEGORY);
    intent.setFlags(Intent.FLAG_ACTIVITY_BROUGHT_TO_FRONT | Intent.FLAG_ACTIVITY_NEW_TASK);
    intent.putExtra(UI_START_INTENT_EXTRA_APP_NAME,
                    getAppName(mActiveSpecificNetworkRequest.getRequestorPackageName(),
                               mActiveSpecificNetworkRequest.getRequestorUid()));
    intent.putExtra(UI_START_INTENT_EXTRA_REQUEST_IS_FOR_SINGLE_NETWORK,
                    isActiveRequestForSingleNetwork());
    mContext.startActivityAsUser(intent, UserHandle.getUserHandleForUid(
        mActiveSpecificNetworkRequest.getRequestorUid()));
}
```

And the `startUi` function is called in the following code.

```java
if (!triggerConnectIfUserApprovedMatchFound()) {
    // Start UI to let the user grant/disallow this request from the app.
    startUi();
    // Didn't find an approved match, send the matching results to UI and trigger
    // periodic scans for finding a network in the request.
    // Fetch the latest cached scan results to speed up network matching.
    ScanResult[] cachedScanResults = getFilteredCachedScanResults();
    if (mVerboseLoggingEnabled) {
        Log.v(TAG, "Using cached " + cachedScanResults.length + " scan results");
    }
    handleScanResults(cachedScanResults);          
    if (mActiveMatchedScanResults != null) {
        sendNetworkRequestMatchCallbacksForActiveRequest(
            mActiveMatchedScanResults.values());
    }
    startPeriodicScans();
}
```

From the code above, we can see that if `triggerConnectIfUserApprovedMatchFound()` returns `false`, the `startUi()` function is called, so let us look at the `triggerConnectIfUserApprovedMatchFound` function. Finally, we found that blocking `if (!isAccessPointApprovedForActiveRequest(ssid, bssid, networkType) || mWifiConfigManager.isNetworkTemporarilyDisabledByUser(ScanResultUtil.createQuotedSSID(ssid)))` is sufficient.

```java
private boolean triggerConnectIfUserApprovedMatchFound() {
    if (mActiveSpecificNetworkRequestSpecifier == null) return false;
    if (!isActiveRequestForSingleAccessPoint()) return false;
    String ssid = mActiveSpecificNetworkRequestSpecifier.ssidPatternMatcher.getPath();
    MacAddress bssid = mActiveSpecificNetworkRequestSpecifier.bssidPatternMatcher.first;
    int networkType =
    ScanResultMatchInfo.fromWifiConfiguration(
        mActiveSpecificNetworkRequestSpecifier.wifiConfiguration).networkType;
    //if (!isAccessPointApprovedForActiveRequest(ssid, bssid, networkType)
    //        || mWifiConfigManager.isNetworkTemporarilyDisabledByUser(
    //        ScanResultUtil.createQuotedSSID(ssid))) {
    //    if (mVerboseLoggingEnabled) {
    //        Log.v(TAG, "No approved access point found");
    //    }
    //    return false;
    //}
    Log.v(TAG, "Approved access point found in matching scan results. "
          + "Triggering connect " + ssid + "/" + bssid);
    WifiConfiguration config = mActiveSpecificNetworkRequestSpecifier.wifiConfiguration;
    config.SSID = "\"" + ssid + "\"";
    config.BSSID = bssid.toString();
    handleConnectToNetworkUserSelectionInternal(config);
    mWifiMetrics.incrementNetworkRequestApiNumUserApprovalBypass();
    return true;
}
```

After adding this, it did not take effect. The reason is that the `isActiveRequestForSingleAccessPoint()` method also checks whether the MAC is valid; if the application does not need this check, remove it.

```diff
@@ -1237,17 +1245,20 @@ public class WifiNetworkFactory extends NetworkFactory {
     // Helper method to determine if the specifier does not contain any patterns and matches
     // a single access point.
     private boolean isActiveRequestForSingleAccessPoint() {
         if (mActiveSpecificNetworkRequestSpecifier == null) return false;
         if (mActiveSpecificNetworkRequestSpecifier.ssidPatternMatcher.getType()
                 != PatternMatcher.PATTERN_LITERAL) {
             return false;
         }
-        if (!Objects.equals(
-                mActiveSpecificNetworkRequestSpecifier.bssidPatternMatcher.second,
-                MacAddress.BROADCAST_ADDRESS)) {
-            return false;
-        }
+        // if (!Objects.equals(
+        //         mActiveSpecificNetworkRequestSpecifier.bssidPatternMatcher.second,
+        //         MacAddress.BROADCAST_ADDRESS)) {
+        //     return false;
+        // }
         return true;
     }
```

## 3. Reference

[Android 11 Modifying Auto-Allow Connection to Suggested WLAN Networks - Android System Differentiation Development - CSDN Column](https://download.csdn.net/blog/column/12149970/133933794)
