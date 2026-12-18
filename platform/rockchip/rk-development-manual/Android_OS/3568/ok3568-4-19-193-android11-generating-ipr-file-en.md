# OK3568 4.19.193 Android 11 Generating an IPR File

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/01/2026 | V1.0 | Initial release |

## Overview

This guide provides a solution for installing AS in a virtual machine and importing an IPR file to enable Java-layer code navigation.

## 1. Scenario

The customer wants to enable Java-layer code navigation when editing code (C++ navigation does not work). This can be achieved by installing AS in a virtual machine and importing an IPR file.

## 2. Method

Run the following command in the SDK root directory:

```shell
source build/envsetup.sh;lunch 17;make idegen -j16;development/tools/idegen/idegen.sh
```

The error is as follows:

```verilog
find: ‘out/target/product/ok3568_r/symbols/apex/com.android.art/com.android.art.debug’: Too many levels of symbolic links
find: ‘out/target/product/ok3568_r/symbols/apex/com.android.art.debug/com.android.art.debug’: Too many levels of symbolic links
Read excludes: 4ms
Traversed tree: 10797ms
Exception in thread "main" java.io.FileNotFoundException: development/tools/idegen/templates/android.iml (No such file or directory)
at java.base/java.io.FileInputStream.open0(Native Method)
at java.base/java.io.FileInputStream.open(FileInputStream.java:219)
at java.base/java.io.FileInputStream.<init>(FileInputStream.java:157)
at java.base/java.io.FileReader.<init>(FileReader.java:75)
at Files.toString(Files.java:31)
  at IntelliJ.generateFrom(IntelliJ.java:37)
  at Main.main(Main.java:38)
```

It reports that `development/tools/idegen/templates/android.iml` is missing.

So add one. Source path: `development/tools/idegen/templates/android.iml`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<module type="JAVA_MODULE" version="4">
  <component name="FacetManager">
    <facet type="android" name="Android">
      <configuration />
    </facet>
  </component>
  <component name="NewModuleRootManager" inherit-compiler-output="true">
    <exclude-output />
    <content url="file://$MODULE_DIR$">
      SOURCE_FOLDERS
    </content>
    <orderEntry type="inheritedJdk" />
    <orderEntry type="sourceFolder" forTests="false" />
    JAR_ENTRIES
  </component>
</module>

```

After adding it, run `idegen.sh` again in the SDK root directory.

```shell
forlinx@forlinx:~/work/sdk/rockchip/ok3568/OK3568-android11-source$ sudo ./development/tools/idegen/idegen.sh
find: ‘out/target/product/ok3568_r/symbols/apex/com.android.art/com.android.art.debug’: Too many levels of symbolic links
find: ‘out/target/product/ok3568_r/symbols/apex/com.android.art.debug/com.android.art.debug’: Too many levels of symbolic links
Read excludes: 4ms
Traversed tree: 11140ms
forlinx@forlinx:~/work/sdk/rockchip/ok3568/OK3568-android11-source$ ls -ll |grep android
-rw-rw-r--   1 forlinx forlinx   818861 10月 22 10:15 android.iml
-rw-rw-r--   1 forlinx forlinx    16569 10月 22 10:15 android.ipr
-rw-rw-r--   1 forlinx forlinx     2067 10月 22 09:49 android.iws
```

## 3. Importing into Android Studio

File -> Open the newly generated IPR file. The import time varies depending on PC performance.

![Importing the IPR file in Android Studio](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-generating-ipr-file-en/1761102564702_ed11f419_786b_44e0_903c_24ac9a11fcd5.png)
