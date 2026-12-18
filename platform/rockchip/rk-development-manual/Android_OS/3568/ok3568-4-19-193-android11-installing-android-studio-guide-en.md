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
![Android Studio installer](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744936572-c7a91739-e6da-407d-9aa9-abd326f0edcc.png)

### Select the Standard Type and Click Next
![Selecting the Standard type](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744936704-0f39ad85-1576-4a4b-9f53-0d64807a88fe.png)

### Choose a Theme and Click Next
![Choosing a theme](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744936679-b449c82d-4d3b-480f-8c8f-9467a358e51d.png)

### Click Finish to Start Downloading Components
![Clicking Finish](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744936743-18842c79-6076-404d-93de-8f5aec88409c.png)

### Wait for the Download, Then Click Finish
![Waiting for the download](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744936733-dc8623c6-a9a8-4d7d-868e-684a48d03fbd.png)

### After Downloading, Do Not Create a New Project Yet; Configure the SDK First
![SDK configuration entry](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744937142-5d5b24c8-6c74-4ffe-9ca5-c71397f2d01e.png)

### The Following Is Our configuration: First Configure SDK Platforms
![Configuring SDK Platforms](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744937391-017c9589-7939-4b96-b1d6-65021b242afe.png)

### Then Configure SDK Tools and Click Apply; If a Dialog Appears, Click Accept by Default
![Configuring SDK Tools](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744937403-5b38b04a-1b78-4899-94e2-60985ef59330.png)

### Click Apply and Accept to download. Wait for the Download to Complete; It Takes a while. the SDK Is Now Configured and You Are Ready to Create Your First project.

## 2. Creating the First Project

### Click Start a New Android Studio Project
![Starting a new project](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744937394-0f961054-5e33-4ade-9e87-9e8d91ea2b1b.png)

### Click Empty Activity
![Selecting Empty Activity](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744937477-754e44e2-ed15-4fdb-900a-6cb3f15cf5ef.png)

### Configure the Project and Click Finish to Start Setting Up the Project
![Project configuration](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744937737-40195175-ca0f-4ad7-9314-0b0174dca26b.png)

### Gradle Is Downloaded During Configuration
![Gradle download](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744938592-56c3fff5-010c-4275-97d1-f0bb2e4a38e6.png)

### Wait for the Gradle Download; Once Successful, You Are done. If the Download Fails, Find the Current Gradle Version and Download Link in `Gradle Scripts -> gradle-wrapper.properties`, as follows: https://services.gradle.org/distributions/gradle-6.1.1-all.zip (the Installer Is Provided at the Top of This guide)
![Gradle wrapper configuration](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744937937-f18bef3f-e54f-486a-ba25-0d9e7e4ed33d.png)

### After Downloading, Place the Package in the Following Path Without Extracting It

```plain
C:\Users\用户\.gradle\wrapper\dists\gradle-6.1.1-all\cfmwm155h49vnt3hynmlrsdst
```

![Gradle package path](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744937932-3425c260-e943-4615-9c39-2aa16cde7e06.png)

### Then Click Sync in the Upper Right Corner to Synchronize and Build the Project (this Takes a while)
![Syncing the project](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744937947-d38d231b-0f24-4e11-8037-9e2db1da4cc1.png)

### Normally the Build Succeeds as Shown Below; If Other Problems Occur, See Chapter 3
![Successful build](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744938185-408906ef-da62-4f63-92a6-103856b17a6a.png)

## 3. Problems Encountered

### 3.1 Sync Fails and the Sync Log Reports MALFORMED

Solution: in `File -> Project Structure -> Modules`, set the Gradle version. The following is our configuration:
![Setting the Gradle version](https://cdn.nlark.com/yuque/0/2024/png/45447432/1731744938232-f960bb5b-8bac-45ac-9009-5623c8456467.png)

After configuring, sync again.

### 3.2 MALFORMED Still Occurs After Using the Above Method

Delete the Gradle package in the following path and sync again.

```plain
C:\Users\用户\.gradle\wrapper\dists\gradle-6.1.1-all
```
