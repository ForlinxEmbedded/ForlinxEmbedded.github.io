# OK3568 4.19.193 Android 11 Camera Preview Rotation Angle

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/12/2024 | V1.0 | Initial release |

## Overview

This guide describes how to configure the camera preview rotation angle.

## 1. Adding the Patch

Find the current camera and modify the corresponding `sensor.orientation` value to the desired rotation angle.

Source path: `OK3568-android11-source/hardware/rockchip/camera/etc/camera/camera3_profiles_rk356x.xml`

```xml
<scaler.croppingType value="CENTER_ONLY"/>
<!-- Sensor Info -->
<sensor.info.activeArraySize value="0,0,2112,1568"/>
<sensor.info.sensitivityRange value="32,2400"/>
<sensor.info.colorFilterArrangement value="BGGR"/> <!-- HAL may override this value from CMC for RAW sensors -->
<sensor.info.exposureTimeRange value="100000,333333330"/>
<sensor.info.maxFrameDuration value="66666666"/>
<sensor.info.physicalSize value="5.5,4.5"/> <!-- 4224x1.12um 3136x1.12um -->
<sensor.info.pixelArraySize value="2112x1568"/>
<sensor.info.whiteLevel value="0"/> <!-- HAL may override this value from CMC for RAW sensors -->
<sensor.info.timestampSource value="UNKNOWN"/>
<!-- Sensor -->
<sensor.baseGainFactor value="0,1"/> <!-- HAL may override this value from CMC for RAW sensors -->
<sensor.blackLevelPattern value="0,0,0,0"/>
<sensor.maxAnalogSensitivity value="2400"/> <!-- HAL may override this value from CMC for RAW sensors -->
<!-- !!!!!Modify the value below -->
<sensor.orientation value="180"/>
```

## 2. Testing Method

After compilation, `camera3_profiles_rk356x.xml` becomes `/vendor/etc/camera/camera3_profiles.xml` in the board's file system.

For testing, simply use ADB to modify the `sensor.orientation` value in that file and reboot the system to verify.

After confirming the result is correct, add the patch to modify the source code and rebuild.
