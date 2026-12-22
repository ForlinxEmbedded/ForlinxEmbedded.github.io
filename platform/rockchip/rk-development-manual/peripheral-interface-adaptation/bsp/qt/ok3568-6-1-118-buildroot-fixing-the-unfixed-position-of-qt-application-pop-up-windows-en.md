# OK3568 6.1.118 Buildroot Fixing the Unfixed Position of Qt Application Pop-up Windows

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/09/2026 | V1.0 | Initial release |

## Overview

This document is validated based on R1 information.

# Background of the Requirement
The pop-up window displayed by the client application does not have a fixed position each time. If you want to fix the pop-up window position, it works normally when running on x86, but there is an issue with the Wayland display architecture.

R&esolution
Patch qtwayland with a position patch to restore the move() capability on the application side.

```shell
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

(The header file qwaylandxdgshell_p.h also adds the member QPoint m_position;)

```shell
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

[0008-qwaylandxdgshellv6-Support-setting-window-position.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/58711201/1793252726023-06da4c56-6f98-43f5-b3a2-2d8337d9b160.patch)

Place the patch in the buildroot/package/qt5/qt5wayland/ directory

(There is no need to manually execute the patch command. Buildroot will automatically apply all patches in this directory when performing a full compilation and unpacking.)

Delete the old unpacked directory of qtwayland (only necessary if it has been compiled before; otherwise, the patch will not take effect):

```shell
cd buildroot
rm -rf output/rockchip_ok3568-c/build/qt5wayland-*/
```

Finally, perform a full compilation.
