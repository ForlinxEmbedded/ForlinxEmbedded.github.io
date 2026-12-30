# OKA40i Camera Troubleshooting Application Note (Android)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Android 7.1. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/11/2023 | V1.0 | Initial Version |

## Overview

This document introduces camera troubleshooting on the OKA40i-C development board; users can refer to it for operation.

## Photo and Video Capture App

There are currently some issues with camera testing on the Android platform: recording with analog and USB cameras is abnormal, and taking photos with the analog camera is abnormal.

Investigation shows this is an application issue requiring adjustment of the data format and resolution. We have prepared a separate camera app source package that allows selecting the relevant parameters.

### 1. Building the App

The application source is in the attachment and can be built with Android Studio.

Extract the source to your PC, open Android Studio and select Open an Existing Project, then choose the extracted project folder. After opening, click File -- Setting to enter Settings, select Appearance & Behavior -- System Settings -- Android SDK on the left, choose Android 7.1.1 (Nougat) on the right, and click OK.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-camera-issues/1719475214860_61eb9459_db09_4b6a_9bd2_7a8839cd43ec.png)

Then create and add the signature file according to the Build Manual.

Select Build -- Make Project to compile. The `app-debug.apk` installer is generated in `Camera2-master\app\build\outputs\apk\debug`.

### 2. Testing the App

Copy the APK to a USB drive and install it on the development board: go to Settings -- Storage -- USB Drive and select the installer. You may need to allow installation of apps from unknown sources; follow the prompts. Open the app after installation and grant permissions to use it.

The preview and settings screens are shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-camera-issues/1719475215106_29d4e48e_e879_4e64_bcd5_2ce65236250e.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-camera-issues/1719475215376_5bdd4340_a706_40f0_8fec_36bd68a366b1.png)

In Settings you can choose which camera, resolution, and format to use for photos and video respectively, then take a photo or record video.

When taking photos with a USB camera, select JPEG format; with an analog camera, select YUV_420_888 format. Choose an image size and preview size less than or equal to the camera resolution to avoid display anomalies. For recording, also choose a video size less than or equal to the camera resolution.

In addition, this app uses portrait display and stretches the image; the default supported resolutions do not include 720*576. If needed, modify the application source code to change the resolution and use landscape display.
