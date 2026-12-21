# OK3568 Linux 6.1.118 Buildroot Fixing Non-Fixed Qt Application Pop-up Windows

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/09/2026 | V1.0 | Initial release |

## 1. Overview
This document was verified against the R1 material version.

## 2. Background
Pop-up windows opened by a customer application appear at a different position each time. The customer wants the pop-up position to be fixed. The behavior is normal on x86 systems, but the Wayland display architecture causes the issue here.

## 3. Solution
Apply a position patch to `qtwayland` to restore the application-side `move()` capability.

```text
+    if (m_window) {
+        QPoint position = m_window->geometry().topLeft();
+        if (m_position == position)
+            return;
+        m_position = position;
+        // HACK: Set window position through .set_window_geometry(x, y, 0, 0)
+        set_window_geometry(position.x() > 0 ? position.x() : 0,
+                            position.y() > 0 ? position.y() : 0, 0, 0);
+    }
```

Add the member `QPoint m_position;` to the header file `qwaylandxdgshell_p.h`:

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

Download the patch:
[0008-qwaylandxdgshellv6-Support-setting-window-position.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/58711201/1793252726023-06da4c56-6f98-43f5-b3a2-2d8337d9b160.patch)

Place the patch in `buildroot/package/qt5/qt5wayland/`. There is no need to run the `patch` command manually; Buildroot automatically applies all patches in that directory during a full build and source extraction.

If `qtwayland` has been unpacked before, delete the old unpacked directory; otherwise, the patch will not take effect:

```text
cd buildroot
rm -rf output/rockchip_ok3568-c/build/qt5wayland-*/
```

Finally, perform a full build.
