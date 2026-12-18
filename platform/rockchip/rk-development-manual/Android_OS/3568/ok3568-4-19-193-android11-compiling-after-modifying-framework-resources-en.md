# OK3568 4.19.193 Android 11 How to Compile After Modifying Resource Files Under Framework

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/01/2026 | V1.0 | Initial release |

## Overview

This guide describes how to compile after modifying resource files under `framework`.

## 1. Requirement

The customer wants to add an image before the text of a button control in a WebView shell.

## 2. Solution

The logic is simple: preset the image under `frameworks/base/core/res/res/drawable`, and then specify the XML to load the image's SVG XML. Of course, if there is no XML, you can reference a PNG image directly in the same way. Here we also briefly describe how to generate the SVG XML.

### 2.1 Generating an SVG Vector Graphic from a PNG Image

First prepare a PNG image and click the link below to convert PNG to an SVG vector graphic; the converted image is in the related materials above.

Link: [Convertio - File Converter](https://convertio.co/zh/)

After generating `ic_add_printer.svg` here, you need to open Android Studio and generate the corresponding `ic_add_printer.xml` from the SVG.

![Generating SVG in Android Studio](https://cdn.nlark.com/yuque/0/2025/png/45447432/1750492967030-014451b3-c3c3-4ad0-a4f7-cbf42c2fa165.png)

![SVG import result](https://cdn.nlark.com/yuque/0/2025/png/45447432/1750492974992-20b10d35-4e04-45e8-bf95-2b867129579f.png)

![Generated XML file](https://cdn.nlark.com/yuque/0/2025/png/45447432/1750492983270-971be7a6-e79e-46b0-8683-7ff276431060.png)

![XML preview](https://cdn.nlark.com/yuque/0/2025/png/45447432/1750492987881-99571a7a-f2c9-4f65-bfe4-623c4dbb5901.png)

After generation, preset this XML under `frameworks/base/core/res/res/drawable`, and then reference it in the layout where it is needed.

Source path: `frameworks/base/packages/PrintSpooler/res/layout/select_printer_activity.xml`

```diff
            <Button
                android:id="@+id/button"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                style="?android:attr/borderlessButtonStyle"
                android:textColor="?android:attr/textColorSecondary"
-                android:text="@string/print_add_printer" />
+                android:text="@string/print_add_printer"
+                android:drawableLeft="@*android:drawable/ic_add_printer"
+                android:drawablePadding="8dp" />
```

### 2.2 Compiling

After adding a resource file under `framework/base/core/res/res`, you need to compile the resources first and then compile `framework` before it can be referenced normally. Enter the project root directory, `cd frameworks/base/core/res/`, and run the `mm` command.

**Compile `framework-res.apk`; after compilation, references to the resource are generated in `com.android.internal.R`.**

Only after `framework-res.apk` is generated can `select_printer_activity.xml` reference it successfully. Otherwise, the following error occurs:

```plain
android11 error: failed linking file resources.
```

If there are modifications under `frameworks/base/services`, you also need to compile `services` and verify manually.
