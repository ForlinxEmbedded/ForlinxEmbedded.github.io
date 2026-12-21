# OK3576 6.1.118 Buildroot Fixing the Position of Pop-up Windows in Qt Applications

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/10/2026 | V1.0 | Initial release |

## Overview
The pop-up window opened from the main window of a customer application appears at a different position each time. The position must be fixed.

You can merge the corresponding patch into the source code, perform a full build, and then flash the complete image. Alternatively, you can directly replace the original library on the board with the compiled `libxdg-shell.so`.

Note: this has also been verified on the 3588 Buildroot 6.1.118.

## Solution

### Method 1
Place `0008-qwaylandxdgshellv6-Support-setting-window-position.patch` in the path shown below.

[0008-qwaylandxdgshellv6-Support-setting-window-position.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1793326987863-03c2d695-202c-4aed-88af-2f121b53759d.patch)

![Patch path](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-118-buildroot-fixing-the-position-of-pop-up-windows-in-qt-applications-en/1793323187702_5e1a9412_92df_4053_ab20_c976d3949a96.png)

If the project was built before (determined by whether the `qt5wayland-*` folder exists), delete the previously generated build files before rebuilding:

```text
rm -rf buildroot/output/rockchip_ok3576-c/build/qt5wayland-*/
```

Run a full build with `./build.sh`; the patch is applied automatically during the build. Flash the generated `update.img` to the board and verify the position of the Qt pop-up window. Test executable: [untitled_2.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/60826624/1793327098815-b414d08f-f7ed-4ca5-b742-fab6eb381ebe.zip).

### Method 2
If you do not want to flash an image, you can update by replacing the library file in the corresponding directory on the board. Replace the original `libxdg-shell.so` in `/usr/lib/qt/plugins/wayland-shell-integration` on the board with the newly compiled Wayland graphics protocol library, then add the required permissions to the replacement file.

The compiled `libxdg-shell.so` is located in `buildroot/output/rockchip_ok3576-c/build/qt5wayland-*/plugins/wayland-shell-integration`.

![Compiled library path](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-118-buildroot-fixing-the-position-of-pop-up-windows-in-qt-applications-en/1793325677350_526a6eb8_9661_4c82_b108_301bb3e84d8c.png)

Test executable: [untitled_2.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/60826624/1793327110844-262f6f02-602b-4f96-8ebb-a30fa939c713.zip).

## Patch Description
The patch reads the top-left coordinates of the window geometry and compares them with the cached `m_position`. When the position changes, it calls `set_window_geometry` to synchronize the xdg-shell window position. It also applies a lower bound to the x and y coordinates to avoid illegal arguments caused by negative values.

```text
diff --git a/src/plugins/shellintegration/xdg-shell/qwaylandxdgshell.cpp b/src/plugins/shellintegration/xdg-shell/qwaylandxdgshell.cpp
index dc3cfdbfa..5167ba7b2 100644
--- a/src/plugins/shellintegration/xdg-shell/qwaylandxdgshell.cpp
+++ b/src/plugins/shellintegration/xdg-shell/qwaylandxdgshell.cpp
@@ -318,6 +318,20 @@ void QWaylandXdgSurface::propagateSizeHints()
 void QWaylandXdgSurface::setWindowGeometry(const QRect &rect)
 {
     set_window_geometry(rect.x(), rect.y(), rect.width(), rect.height());
+
+    if (m_window) {
+        QPoint position = m_window->geometry().topLeft();
+
+        // Also avoid initial position (0,0).
+        // What if we do want to be at (0,0)?
+        if (m_position == position)
+            return;
+        m_position = position;
+
+        // HACK: Set window position through .set_window_geometry(x, y, 0, 0)
+        set_window_geometry(position.x() > 0 ? position.x() : 0,
+                            position.y() > 0 ? position.y() : 0, 0, 0);
+    }
 }
```

A new member variable `m_position` caches the top-left coordinates of the window and records its position state.

```text
diff --git a/src/plugins/shellintegration/xdg-shell/qwaylandxdgshell_p.h b/src/plugins/shellintegration/xdg-shell/qwaylandxdgshell_p.h
index f77a4d4ba..babe8a944 100644
--- a/src/plugins/shellintegration/xdg-shell/qwaylandxdgshell_p.h
+++ b/src/plugins/shellintegration/xdg-shell/qwaylandxdgshell_p.h
@@ -147,6 +147,8 @@ private:
     QRegion m_exposeRegion;
     uint m_pendingConfigureSerial = 0;

+    QPoint m_position;
+
     friend class QWaylandXdgShell;
 };
```
