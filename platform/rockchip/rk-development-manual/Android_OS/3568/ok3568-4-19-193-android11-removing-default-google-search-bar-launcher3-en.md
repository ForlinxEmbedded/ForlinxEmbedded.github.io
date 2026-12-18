# OK3568 4.19.193 Android 11 Removing the Default Google Search Bar in Launcher3

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/10/2024 | V1.0 | Initial release |

## Overview

This guide describes how to remove the default Google search bar in Launcher3.

Source file location: `packages/apps/Launcher3/src/com/android/launcher3/Workspace.java`.

```diff
diff --git a/apps/Launcher3/src/com/android/launcher3/Workspace.java b/apps/Launcher3/src/com/android/launcher3/Workspace.java
index a6283ff25..23d0f286f 100644
--- a/apps/Launcher3/src/com/android/launcher3/Workspace.java
+++ b/apps/Launcher3/src/com/android/launcher3/Workspace.java
@@ -506,18 +506,18 @@ public class Workspace extends PagedView<WorkspacePageIndicator>
         // Add the first page
         CellLayout firstPage = insertNewWorkspaceScreen(Workspace.FIRST_SCREEN_ID, 0);
         // Always add a QSB on the first screen.
-        if (qsb == null) {
-            // In transposed layout, we add the QSB in the Grid. As workspace does not touch the
-            // edges, we do not need a full width QSB.
-            qsb = LayoutInflater.from(getContext())
-                    .inflate(R.layout.search_container_workspace, firstPage, false);
-        }
-
-        CellLayout.LayoutParams lp = new CellLayout.LayoutParams(0, 0, firstPage.getCountX(), 1);
-        lp.canReorder = false;
-        if (!firstPage.addViewToCellLayout(qsb, 0, R.id.search_container_workspace, lp, true)) {
-            Log.e(TAG, "Failed to add to item at (0, 0) to CellLayout");
-        }
+        // if (qsb == null) {
+        //     // In transposed layout, we add the QSB in the Grid. As workspace does not touch the
+        //     // edges, we do not need a full width QSB.
+        //     qsb = LayoutInflater.from(getContext())
+        //             .inflate(R.layout.search_container_workspace, firstPage, false);
+        // }
+
+        // CellLayout.LayoutParams lp = new CellLayout.LayoutParams(0, 0, firstPage.getCountX(), 1);
+        // lp.canReorder = false;
+        // if (!firstPage.addViewToCellLayout(qsb, 0, R.id.search_container_workspace, lp, true)) {
+        //     Log.e(TAG, "Failed to add to item at (0, 0) to CellLayout");
+        // }
     }
```
