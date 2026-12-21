# OK3588 5.10.66 Android 12 Camera App Failure After USB Camera Hotplug

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/02/2025 | V1.0 | Initial release |

## Overview

Solution for the issue where the camera fails to open when the app is reopened after hotplugging a USB camera on OK3588 5.10.66 Android 12 (camera app issue).

## rk3588 Solution (HAL3)

With rk3588, after starting the camera app, repeatedly hotplugging the UVC camera has a probability of failing to release resources, causing subsequent opens to fail. There is no relevant reference online, and the fundamental resource-release error interface has not been found. As shown below:

```shell
#After reproducing the issue, lsof shows which process is using a node; if the resource cannot be released, it appears as deleted
130|ok3588_c:/ # lsof |grep /dev/video59
provider@2.4-ex   449 cameraserv    9u      CHR              81,59       0t0        480 /dev/video59 (deleted)
provider@2.4-ex   449 cameraserv   36u      CHR              81,60       0t0        654 /dev/video59 (deleted)
provider@2.4-ex   449 cameraserv   63u      CHR              81,73       0t0        659 /dev/video59 (deleted)
ok3588_c:/ # kill 449
#Normal output:
ok3588_c:/ # lsof |grep /dev/video59（application closed）
1|ok3588_c:/ # lsof |grep /dev/video59（application open）
provider@2.4-ex  8453 cameraserv    9u      CHR              81,74       0t0        664 /dev/video59
```

Current solution: run a script in the background from `init.rc` that loops to check the camera status and immediately kills the current process if a problem occurs.

```shell
#!/bin/bash

while true; do
    deleted_nodes=$(lsof | grep deleted | grep "/dev/video" | awk '{print $2}')
    if [ -n "$deleted_nodes" ]; then
        for pid in $deleted_nodes; do
            echo "Forlinx::::::::::::Killing process $pid"
            kill $pid
        done
    fi
    sleep 1
done
```

## rk3399 Solution (HAL1)

The native Google code loads the camera configuration only once at boot. If a USB camera is plugged in after boot, although the USB module can enumerate the camera successfully, Camera HAL and Camera Service cannot learn of this event.

Therefore, the logic is to reload and reinitialize the camera each time the app initializes and obtains camera information.

```diff
diff --git a/av/services/camera/libcameraservice/CameraService.cpp b/av/services/camera/libcameraservice/CameraService.cpp
old mode 100755
new mode 100644
index 32ed2b5f8..cfb74e0fb
--- a/av/services/camera/libcameraservice/CameraService.cpp
+++ b/av/services/camera/libcameraservice/CameraService.cpp
@@ -663,6 +663,12 @@ Status CameraService::getNumberOfCameras(int32_t type, int32_t* numCameras) {
             } else {
                 *numCameras = static_cast<int>(mNormalDeviceIdsWithoutSystemCamera.size());
             }
+            if(*numCameras == 0) {
+                //added by forlinx
+                ALOGE("Forlinx:::::::::::version:1.0");
+                onFirstRef();
+            }
+
             break;
         case CAMERA_TYPE_ALL:
             if (hasSystemCameraPermissions) {
```
