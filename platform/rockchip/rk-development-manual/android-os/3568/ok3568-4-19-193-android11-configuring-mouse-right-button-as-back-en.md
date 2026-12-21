# OK3568 4.19.193 Android 11 Configuring the Mouse Right Button as the Back Function

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/03/2026 | V1.0 | Initial release |

## Overview

In the OK3568 Android 11 system, the right mouse button is configured as follows:

- For device types "box" or "atv": the right button performs a Back operation (`AMOTION_EVENT_BUTTON_BACK`).
- For other device types: the right button performs a Secondary operation (`AMOTION_EVENT_BUTTON_SECONDARY`).

If connected to a monitor via HDMI or another interface, such devices are neither box nor atv, so the right-button Back function cannot be implemented. Modify as follows.

## Modification Method

- `frameworks/native/services/inputflinger/reader/mapper/accumulator/CursorButtonAccumulator.cpp`

```diff
uint32_t CursorButtonAccumulator::getButtonState() const {
    uint32_t result = 0;
    if (mBtnLeft) {
        result |= AMOTION_EVENT_BUTTON_PRIMARY;
    }
    if (mBtnOk) {
       char mKeyMouseState[PROPERTY_VALUE_MAX] = {0};
        property_get("sys.KeyMouse.mKeyMouseState", mKeyMouseState, "off");
        if (strcmp(mKeyMouseState, "on") == 0) {
         result |= AMOTION_EVENT_BUTTON_PRIMARY;
        }
    }
    if (mBtnRight) {
-        char targetProduct[PROPERTY_VALUE_MAX] = {0};
-        property_get("ro.target.product", targetProduct, "");
-        if (strcmp(targetProduct, "box") == 0 || strcmp(targetProduct, "atv") == 0) {
-            result |= AMOTION_EVENT_BUTTON_BACK;
-        } else {
-            result |= AMOTION_EVENT_BUTTON_SECONDARY;
-        }
+      result |= AMOTION_EVENT_BUTTON_BACK;
    }
    if (mBtnMiddle) {
        result |= AMOTION_EVENT_BUTTON_TERTIARY;
    }
    if (mBtnBack || mBtnSide) {
        result |= AMOTION_EVENT_BUTTON_BACK;
    }
    if (mBtnForward || mBtnExtra) {
        result |= AMOTION_EVENT_BUTTON_FORWARD;
    }
    return result;
}

```

After modifying, rebuild to generate the image and verify that it works.
