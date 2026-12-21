# OK3568 4.19.193 Android 11 Adding Navigation Bar and Status Bar Toggle UI in Settings

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/02/2025 | V1.0 | Initial release |

## Overview

This guide describes how to add a navigation bar and status bar toggle UI in Settings.

## Note

If you only need to remove the navigation bar/status bar by default, refer to the following article: [OK3568 4.19.193 Android 11 Hiding the Navigation Bar/Status Bar by Default](https://forlinx-book.yuque.com/rh74yu/rkword/gt7t4evvbsdg6deo)

## 1. Adding String Entries

Source path: `packages/apps/Settings/res/values/strings.xml`

```diff
<SwitchPreference
  android:key="auto_rotate"
  android:title="@string/accelerometer_title"
  settings:keywords="@string/keywords_auto_rotate"
  settings:controller="com.android.settings.display.AutoRotatePreferenceController" />

+    <SwitchPreference
+        android:key="hide_navigation"
+        android:title="@string/hide_navigation" />
```

Source path: `packages/apps/Settings/res/values-zh-rCN/strings.xml`

```xml
<string name="hide_navigation">Hide navigation bar</string>
```

Source path: `packages/apps/Settings/res/values/strings.xml`

```xml
<string name="hide_navigation">Hide Navigation</string>
```

## 2. Registering the Option Class in Settings

Source path: `packages/apps/Settings/src/com/android/settings/DisplaySettings.java`

```diff
+import com.android.settings.display.HideNavigationPreferenceControl
 
 
    private static List<AbstractPreferenceController> buildPreferenceControllers(
            Context context, Lifecycle lifecycle) {
        final List<AbstractPreferenceController> controllers = new ArrayList<>();
        controllers.add(new ThemePreferenceController(context));
        controllers.add(new BrightnessLevelPreferenceController(context, lifecycle));
        controllers.add(new HdmiSettingsPreferenceController(context, KET_HDMI_SETTINGS));
+	    controllers.add(new HideNavigationPreferenceController(context));
        return controllers;
    }
```

## 3. Adding the Toggle Logic

Pressing the toggle changes the value of `Settings.Global.SYSTEM_HIDE_NAVIGATION` to save the toggle state, and sends a broadcast to use methods in the **NavigationBarController** class to show/hide the navigation bar.

Source path: `packages/apps/Settings/src/com/android/settings/display/HideNavigationPreferenceController.java`

```java
package com.android.settings.display;

import android.content.Context;
import android.provider.Settings;
import androidx.preference.SwitchPreference;
import androidx.preference.Preference;

import com.android.settings.core.PreferenceControllerMixin;
import com.android.settingslib.core.AbstractPreferenceController;
import android.content.Intent;
import android.util.Log;

public class HideNavigationPreferenceController extends AbstractPreferenceController implements
PreferenceControllerMixin, Preference.OnPreferenceChangeListener {

    private static final String TAG = "HideNavigationPreferenceController";

    private static final boolean DEBUG = true;

    private static final String KEY_HIDE_NAVIGATION = "hide_navigation"; //Button key

    public static final String ACTION_HIDE_NAVIGATION = "action.ACTION_HIDE_NAVIGATION"; //broadcast used to hide or show the navigation bar;


    public HideNavigationPreferenceController(Context context) {
        super(context);
    }

    @Override
    public String getPreferenceKey() {
        return KEY_HIDE_NAVIGATION;
    }

    @Override
    public boolean isAvailable() {
        return true;
    }

    @Override
    public void updateState(Preference preference) {  //When entering Settings > Display, get the navigation-bar state and update the button
        int value = Settings.Global.getInt(
            mContext.getContentResolver(), Settings.Global.SYSTEM_HIDE_NAVIGATION, 0);
        ((SwitchPreference) preference).setChecked(value != 0);
        Log.d(TAG, "updateState value is " + value);
    }

    @Override
    public boolean onPreferenceChange(Preference preference, Object newValue) { //Response function when the button is clicked
        boolean value = (Boolean) newValue;

        if(DEBUG) {
            Log.d(TAG, "key value " + value);
        }
        Log.d(TAG, "onPreferenceChange, value is " + value);
        Settings.Global.putInt(
            mContext.getContentResolver(), Settings.Global.SYSTEM_HIDE_NAVIGATION, value ? 1 : 0); //Save the navigation-bar state.


        Intent intent = new Intent(ACTION_HIDE_NAVIGATION); //Send a broadcast to hide or show the navigation bar
        mContext.sendBroadcast(intent);
        return true;
    }
}
```

## 4. Creating a Global Variable in the Database (a System Property Can Also Be Used If convenient)

Source path: `frameworks/base/core/java/android/provider/Settings.java`

```diff
            // these are moving directly from system to global
            MOVED_TO_GLOBAL.add(Settings.Global.AIRPLANE_MODE_ON);
            MOVED_TO_GLOBAL.add(Settings.Global.AIRPLANE_MODE_RADIOS);
+	        MOVED_TO_GLOBAL.add(Settings.Global.SYSTEM_HIDE_NAVIGATION);
            MOVED_TO_GLOBAL.add(Settings.Global.AIRPLANE_MODE_TOGGLEABLE_RADIOS);
            MOVED_TO_GLOBAL.add(Settings.Global.AUTO_TIME);
 
 
        /**
         * @deprecated Use {@link android.provider.Settings.Global#AIRPLANE_MODE_RADIOS} instead
         */
        @Deprecated
        public static final String AIRPLANE_MODE_RADIOS = Global.AIRPLANE_MODE_RADIOS;
 
+        /**
+         * @deprecated Use {@link android.provider.Settings.Global#SYSTEM_HIDE_NAVIGATION} instead
+         */
+        @Deprecated
+        public static final String SYSTEM_HIDE_NAVIGATION = Global.SYSTEM_HIDE_NAVIGATION;
 
        /**
         * @deprecated Use {@link android.provider.Settings.Global#AIRPLANE_MODE_TOGGLEABLE_RADIOS} instead
         *
         * {@hide}
         */
        @Deprecated
        @UnsupportedAppUsage
        public static final String AIRPLANE_MODE_TOGGLEABLE_RADIOS =
                Global.AIRPLANE_MODE_TOGGLEABLE_RADIOS;
 
 
        /**
         * A comma separated list of radios that need to be disabled when airplane mode
         * is on. This overrides WIFI_ON and BLUETOOTH_ON, if Wi-Fi and bluetooth are
         * included in the comma separated list.
         */
        public static final String AIRPLANE_MODE_RADIOS = "airplane_mode_radios";
 
+    	/**
+    	* Hide Navigation
+	* @hide
+   	**/
+    	public static final String SYSTEM_HIDE_NAVIGATION = "hide_navigation";
```

Source path: `frameworks/base/packages/SettingsProvider/src/com/android/providers/settings/DatabaseHelper.java`

```diff
   private void loadGlobalSettings(SQLiteDatabase db) {
        SQLiteStatement stmt = null;
        final Resources res = mContext.getResources();
        try {
            stmt = db.compileStatement("INSERT OR IGNORE INTO global(name,value)"
                    + " VALUES(?,?);");
 
            // --- Previously in 'system'
            loadBooleanSetting(stmt, Settings.Global.AIRPLANE_MODE_ON,
                    R.bool.def_airplane_mode_on);
 
+	    loadBooleanSetting(stmt, Settings.Global.SYSTEM_HIDE_NAVIGATION,R.bool.def_hide_navigation);
 
            loadBooleanSetting(stmt, Settings.Global.THEATER_MODE_ON,
                    R.bool.def_theater_mode_on);
```

Source path: `frameworks/base/packages/SettingsProvider/res/values/defaults.xml`

```diff
    <!-- Default for setting for Settings.Global.HDMI_CONTROL_AUTO_DEVICE_OFF_ENABLED -->
    <bool name="def_hdmiControlAutoDeviceOff">false</bool>
 
+   <bool name="def_hide_navigation">true</bool>
 
    <!-- should show the screenshot button default -->
    <integer name="def_screenshot_button_show">0</integer>
```

Source path: `frameworks/base/packages/SettingsProvider/src/com/android/providers/settings/SettingsProtoDumpUtil.java`

```diff
    private static void dumpProtoGlobalSettingsLocked(
            @NonNull ProtoOutputStream p, long fieldId, @NonNull SettingsState s) {
        final long token = p.start(fieldId);
        s.dumpHistoricalOperations(p, GlobalSettingsProto.HISTORICAL_OPERATIONS);
 
        // This uses the same order as in GlobalSettingsProto.
        dumpSetting(s, p,
                Settings.Global.ACTIVITY_MANAGER_CONSTANTS,
                GlobalSettingsProto.ACTIVITY_MANAGER_CONSTANTS);
        dumpSetting(s, p,
                Settings.Global.ADB_ENABLED,
                GlobalSettingsProto.ADB_ENABLED);
        dumpSetting(s, p,
                Settings.Global.ADD_USERS_WHEN_LOCKED,
                GlobalSettingsProto.ADD_USERS_WHEN_LOCKED);
 
        final long airplaneModeToken = p.start(GlobalSettingsProto.AIRPLANE_MODE);
        dumpSetting(s, p,
                Settings.Global.AIRPLANE_MODE_ON,
                GlobalSettingsProto.AirplaneMode.ON);
        // RADIO_BLUETOOTH is just a constant and not an actual setting.
        // RADIO_WIFI is just a constant and not an actual setting.
        // RADIO_WIMAX is just a constant and not an actual setting.
        // RADIO_CELL is just a constant and not an actual setting.
        // RADIO_NFC is just a constant and not an actual setting.
        dumpSetting(s, p,
                Settings.Global.AIRPLANE_MODE_RADIOS,
                GlobalSettingsProto.AirplaneMode.RADIOS);
 
+       dumpSetting(s, p,
+               Settings.Global.SYSTEM_HIDE_NAVIGATION,
+               GlobalSettingsProto.StatusBar.ON);
 
        dumpSetting(s, p,
                Settings.Global.AIRPLANE_MODE_TOGGLEABLE_RADIOS,
                GlobalSettingsProto.AirplaneMode.TOGGLEABLE_RADIOS);
        p.end(airplaneModeToken);
```

Source path: `frameworks/base/core/proto/android/providers/settings/global.proto`

```diff
message GlobalSettingsProto {
    option (android.msg_privacy).dest = DEST_EXPLICIT;
 
    message AirplaneMode {
        option (android.msg_privacy).dest = DEST_EXPLICIT;
 
        // "airplane_mode_on" in code.
        optional SettingProto on = 1 [ (android.privacy).dest = DEST_AUTOMATIC ];
        // A comma-separated list of radios that need to be disabled when airplane
        // mode is on. This overrides wifi_on and bluetooth_on if wifi and bluetooth
        // are included in the comma-separated list.
        optional SettingProto radios = 2 [ (android.privacy).dest = DEST_AUTOMATIC ];
        optional SettingProto toggleable_radios = 3 [ (android.privacy).dest = DEST_AUTOMATIC ];
    }
 
+   message StatusBar {
+       option (android.msg_privacy).dest = DEST_EXPLICIT;
+
+       optional SettingProto on = 1 [ (android.privacy).dest = DEST_AUTOMATIC ];
+   }
    optional AirplaneMode airplane_mode = 5;
```

Update the variable just created:

```shell
#Run from the SDK root directory
make update-api
```

## 5. Showing and Hiding the Navigation Bar

Read and write the global variable, send and receive broadcasts; when a broadcast is received, send the message `MSG_HIDE_NAVIGATION_STATUS` to control the navigation bar.

Source path: `frameworks/base/packages/SystemUI/src/com/android/systemui/statusbar/phone/StatusBar.java`

```diff
+import android.view.Window;
+import android.view.WindowInsets.Type;
+import android.view.WindowManager.LayoutParams;
 
+    private static final String ACTION_HIDE_NAVIGATION = "action.ACTION_HIDE_NAVIGATION";
 
//Register broadcast
    @VisibleForTesting
    protected void registerBroadcastReceiver() {
        IntentFilter filter = new IntentFilter();
        filter.addAction(Intent.ACTION_CLOSE_SYSTEM_DIALOGS);
        filter.addAction(Intent.ACTION_SCREEN_OFF);
                        filter.addAction(DevicePolicyManager.ACTION_SHOW_DEVICE_MONITORING_DIALOG);
+	    filter.addAction(ACTION_HIDE_NAVIGATION);
        mBroadcastDispatcher.registerReceiver(mBroadcastReceiver, filter, null, UserHandle.ALL);
    }
 
//Receive broadcast
@@ -2805,6 +2871,10 @@ public class StatusBar extends SystemUI implements DemoMode,
    private final BroadcastReceiver mBroadcastReceiver = new BroadcastReceiver() {
 
             else if (DevicePolicyManager.ACTION_SHOW_DEVICE_MONITORING_DIALOG.equals(action)) {
                 mQSPanel.showDeviceMonitoringDialog();
             }
+           else if(ACTION_HIDE_NAVIGATION.equals(action)) {    //Receive broadcast
+                mHandler.removeMessages(MSG_HIDE_NAVIGATION_STATUS);
+                mHandler.sendEmptyMessageDelayed(MSG_HIDE_NAVIGATION_STATUS, 350); //Use Handler to delay hiding and showing the navigation bar，prevent errors caused by repeatedly tapping the navigation-bar button；
+            }
         }
```

After receiving `MSG_HIDE_NAVIGATION_STATUS`, execute the **setNavigationStatus** function.

```diff
//Receive MSG_HIDE_NAVIGATION_STATUS
@@ -1974,6 +2037,9 @@ public class StatusBar extends SystemUI implements DemoMode,
    protected class H extends Handler {
        @Override
        public void handleMessage(Message m) 
 
                 case MSG_LAUNCH_TRANSITION_TIMEOUT:
                     onLaunchTransitionTimeout();
                     break;
+               case MSG_HIDE_NAVIGATION_STATUS: 
+                   setNavigationStatus();
+                   break;
             }
         }
```

The `setNavigationStatus` function is defined below. It reads the value of the global variable `Settings.Global.SYSTEM_HIDE_NAVIGATION` to hide or show the navigation bar and status bar. The advantage of a global variable is that the value is saved to the database, so the setting persists after reboot.

```java
//add by cgl 
	private boolean mHideNavStatus = true;
	private static final int MSG_HIDE_NAVIGATION_STATUS = 1060;
	
    public void setNavigationStatus() {
        boolean hideNavStatus = Settings.Global.getInt(mContext.getContentResolver(),Settings.Global.SYSTEM_HIDE_NAVIGATION,0) != 0;
        if(hideNavStatus){
            hideNavigation();
        }else{
            showNavigation();
        }
    }
 
    private void showNavigation() {
        boolean hideNavStatus = Settings.Global.getInt(mContext.getContentResolver(),Settings.Global.SYSTEM_HIDE_NAVIGATION,0) != 0;
        if (!mHideNavStatus && !hideNavStatus){
            Log.d(TAG,"====== show Navigation ======");
	    mPhoneStatusBarWindow.setVisibility(View.VISIBLE);//Show status bar
            NavigationBarView mNavigationBarView = mNavigationBarController.getDefaultNavigationBarView();
 
            if (mNavigationBarView == null)
                mNavigationBarController.createNavigationBars(true,null);//Show navigation bar
			
            mHideNavStatus = true;
        }
    }
 
    private void hideNavigation() {
        if (mHideNavStatus){
            Log.d(TAG,"====== hide Navigation ======");
	    mPhoneStatusBarWindow.setVisibility(View.GONE);//Hide status bar
            NavigationBarView mNavigationBarView = mNavigationBarController.getDefaultNavigationBarView();
 
            if (mNavigationBarView != null)
                mNavigationBarController.hideNavigationBar();//Hide navigation bar
 
            mHideNavStatus = false;
        }
    }
//add end
```

Finally, a check is also needed during initialization.

```diff
 protected void makeStatusBarView(@Nullable RegisterStatusBarResult result) {
       
        mHeadsUpManager.setup(mVisualStabilityManager);
        mStatusBarTouchableRegionManager.setup(this, mNotificationShadeWindowView);
        mHeadsUpManager.addListener(this);
        mHeadsUpManager.addListener(mNotificationPanelViewController.getOnHeadsUpChangedListener());
        mHeadsUpManager.addListener(mVisualStabilityManager);
        mNotificationPanelViewController.setHeadsUpManager(mHeadsUpManager);
        mNotificationLogger.setHeadsUpManager(mHeadsUpManager);
 
+        //createNavigationBar(result);
+	try {
+            boolean hideNavStatus = Settings.Global.getInt(mContext.getContentResolver(),Settings.Global.SYSTEM_HIDE_NAVIGATION,0) != 0;
+
+            Log.d(TAG, "====== Navigation ====== " + hideNavStatus);
+            if (!hideNavStatus) {
+                 createNavigationBar(result);
+            }else{
+		        mPhoneStatusBarWindow.setVisibility(View.GONE);
+	          }
+        } catch (Exception e) {
+            Log.d(TAG, "====== Navigation ====== " + e);
+        }
+
+	    setNavigationStatus();  Set navigation-bar state at boot
 
        if (ENABLE_LOCKSCREEN_WALLPAPER && mWallpaperSupported) {
            mLockscreenWallpaper = mLockscreenWallpaperLazy.get();
        }
```

Source path: `frameworks/base/packages/SystemUI/src/com/android/systemui/statusbar/NavigationBarController.java`

```java
    public void hideNavigationBar() { 
        Display[] displays = mDisplayManager.getDisplays();
        for (Display display : displays) {
            removeNavigationBar(display.getDisplayId());
        }
    }
```

## 6. Building the Full Package and Flashing
