# OK3568 4.19.193 Android 11 Installing Android Studio

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/08/2025 | V1.0 | Initial release |

## Overview

This guide provides detailed steps for installing Android Studio and building a project.

- Installation package: [https://pan.baidu.com/s/1KWeYIUsP-euui7m3ktwijA](https://pan.baidu.com/s/1KWeYIUsP-euui7m3ktwijA), extraction code: `eq5s`
- Gradle package: [gradle-6.1.1-all.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45447432/1754037464856-edf5dda0-cb7b-48f7-b734-392de0ec8e10.zip)

## 1. Simple Installation of Android Studio

### Download the Installer Above, Open It, and Click Next
![Android Studio installer](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744936572_c7a91739_e6da_407d_9aa9_abd326f0edcc.png)

### Select the Standard Type and Click Next
![Selecting the Standard type](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744936704_0f39ad85_1576_4a4b_9f53_0d64807a88fe.png)

### Choose a Theme and Click Next
![Choosing a theme](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744936679_b449c82d_4d3b_480f_8c8f_9467a358e51d.png)

### Click Finish to Start Downloading Components
![Clicking Finish](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744936743_18842c79_6076_404d_93de_8f5aec88409c.png)

### Wait for the Download, Then Click Finish
![Waiting for the download](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744936733_dc8623c6_a9a8_4d7d_868e_684a48d03fbd.png)

### After Downloading, Do Not Create a New Project Yet; Configure the SDK First
![SDK configuration entry](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744937142_5d5b24c8_6c74_4ffe_9ca5_c71397f2d01e.png)

### The Following Is Our configuration: First Configure SDK Platforms
![Configuring SDK Platforms](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744937391_017c9589_7939_4b96_b1d6_65021b242afe.png)

### Then Configure SDK Tools and Click Apply; If a Dialog Appears, Click Accept by Default
![Configuring SDK Tools](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744937403_5b38b04a_1b78_4899_94e2_60985ef59330.png)

### Click Apply and Accept to download. Wait for the Download to Complete; It Takes a while. the SDK Is Now Configured and You Are Ready to Create Your First project.

## 2. Creating the First Project

### Click Start a New Android Studio Project
![Starting a new project](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744937394_0f961054_5e33_4ade_9e87_9e8d91ea2b1b.png)

### Click Empty Activity
![Selecting Empty Activity](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744937477_754e44e2_ed15_4fdb_900a_6cb3f15cf5ef.png)

### Configure the Project and Click Finish to Start Setting Up the Project
![Project configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744937737_40195175_ca0f_4ad7_9314_0b0174dca26b.png)

### Gradle Is Downloaded During Configuration
![Gradle download](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744938592_56c3fff5_010c_4275_97d1_f0bb2e4a38e6.png)

### Wait for the Gradle Download; Once Successful, You Are done. If the Download Fails, Find the Current Gradle Version and Download Link in `Gradle Scripts -> gradle-wrapper.properties`, as follows: https://services.gradle.org/distributions/gradle-6.1.1-all.zip (the Installer Is Provided at the Top of This guide)
![Gradle wrapper configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744937937_f18bef3f_e54f_486a_ba25_0d9e7e4ed33d.png)

### After Downloading, Place the Package in the Following Path Without Extracting It

```plain
C:\Users\User\.gradle\wrapper\dists\gradle-6.1.1-all\cfmwm155h49vnt3hynmlrsdst
```

![Gradle package path](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744937932_3425c260_e943_4615_9c39_2aa16cde7e06.png)

### Then Click Sync in the Upper Right Corner to Synchronize and Build the Project (this Takes a while)
![Syncing the project](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744937947_d38d231b_0f24_4e11_8037_9e2db1da4cc1.png)

### Normally the Build Succeeds as Shown Below; If Other Problems Occur, See Chapter 3
![Successful build](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744938185_408906ef_da62_4f63_92a6_103856b17a6a.png)

## 3. Problems Encountered

### 3.1 Sync Fails and the Sync Log Reports MALFORMED

Solution: in `File -> Project Structure -> Modules`, set the Gradle version. The following is our configuration:
![Setting the Gradle version](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-installing-android-studio-guide-en/1731744938232_f960bb5b_8bac_45ac_9009_5623c8456467.png)

After configuring, sync again.

### 3.2 MALFORMED Still Occurs After Using the Above Method

Delete the Gradle package in the following path and sync again.

```plain
C:\Users\User\.gradle\wrapper\dists\gradle-6.1.1-all
```
