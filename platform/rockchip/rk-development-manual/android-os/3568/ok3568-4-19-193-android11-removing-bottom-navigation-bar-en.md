# OK3568 4.19.193 Android 11 Removing the Bottom Navigation Bar

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Scope

This guide applies mainly to the OKT3568-C platform running Android 11. Other platforms can also use it as a reference, but differences exist between platforms, so customers need to adapt the steps to their own use.

## Removing the Bottom Navigation Bar

### 1. Disabling Navigation Bar Loading

Open `frameworks/base/services/core/java/com/android/server/wm/DisplayPolicy.java` (this class manages some display content on the Android platform):

```java
public boolean hasNavigationBar() {
    return false; // Make the current function return a failure result
    //return mHasNavigationBar; // Comment out this line
}
```

The `hasNavigationBar()` function determines whether to display a navigation bar based on the screen width and height. Returning `false` means the function is not returned and that part of the code is not executed.

Open `frameworks/base/packages/SystemUI/src/com/android/systemui/statusbar/phone/StatusBar.java`:
![StatusBar.java](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-removing-bottom-navigation-bar-en/1719474007597_92efec61_ebb2_4d73_b2ec_d6da4c537570.png)

Comment out this section (it loads the navigation bar).

### 2. Disabling Navigation Bar Display

Open `frameworks/base/core/res/res/values/dimens.xml` and set `navigation_bar_height` and `navigation_bar_height_landscape` to `0dp`.

- `View.SYSTEM_UI_FLAG_VISIBLE` (default mode: shows the status bar and navigation bar)
- `View.SYSTEM_UI_FLAG_LOW_PROFILE` (low-profile mode: hides unimportant status bar icons; the corresponding icons in the navigation bar become small dots. Tap the status bar or navigation bar to restore the normal state)
- `SYSTEM_UI_FLAG_HIDE_NAVIGATION` (hides the navigation bar; tap anywhere on the screen and the navigation bar reappears and does not auto-hide)
- `SYSTEM_UI_FLAG_FULLSCREEN` (hides the status bar; tapping the screen area will not show it; you must pull down from the status bar area)
- `SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION` (used to hide the navigation bar when specifying the layout)
