# OK3568 4.19.193 Android 11 Three Ways to Preinstall Apps

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 28/09/2025 | V1.0 | Initial release |

## Requirement Background

There are three ways to preinstall apps in Android:

1. Preinstall an app that cannot be uninstalled
2. Preinstall an app that can be permanently uninstalled
3. Preinstall an app that is automatically restored after a factory reset

## 1. Source Code Modification Method

Create a new folder under `OK3568-android11-source/device/rockchip/rk356x/ok3568_r` to place the `.apk`:

- To install a non-uninstallable app, create the folder `preinstall`
- To install a permanently uninstallable app, create the folder `preinstall_del_forever`
- To install an app that is restored after a factory reset, create the folder `preinstall_del`

Place the APK file in the corresponding folder (use an English name for the APK file and avoid spaces in the name). Perform a full build and flash the `update.img` image.

Refer to the build manual for the full build:
[https://forlinx-book.yuque.com/rh74yu/ok3568/gtrckbvp7goesgrl#JqGnJ](https://forlinx-book.yuque.com/rh74yu/ok3568/gtrckbvp7goesgrl#JqGnJ)

Flash the `update.img` image file for verification.

## 2. Verification Results

### Non-Uninstallable App
![Non-uninstallable app](https://cdn.nlark.com/yuque/0/2025/png/45534390/1759047575177-2caa7dcf-8d37-4d61-b7dc-50a8dfd28272.png)

### Permanently Uninstallable App
![Permanently uninstallable app](https://cdn.nlark.com/yuque/0/2025/png/45534390/1759047673069-0fb0e1d1-4f6a-40d2-a1a6-34534db3ca81.png)

### App Restored After Factory Reset

For an app that is restored after a factory reset, after uninstalling the app, go to Settings > System > Advanced > Reset options > Erase all data (factory reset); the app is automatically restored to its preinstalled state.
![App restored after factory reset](https://cdn.nlark.com/yuque/0/2025/png/45534390/1759048073123-af077bf4-9ebf-4d2f-90e0-137cf1fa1231.png)

## 3. Appendix

Reference link: [https://blog.csdn.net/weixin_71092993/article/details/132454235](https://blog.csdn.net/weixin_71092993/article/details/132454235)
