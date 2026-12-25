# OK3576 Android 14 Enabling Root Access by Default

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/12/2026 | V1.0 | Initial release |

## Overview

This document describes how to enable root access by default on OK3576 Android 14.

## 1. Attachments

[0002-Root-privileges-enabled-by-default.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1797925373629-3fa668a9-f2e0-40c8-8c5a-96efef9e148b.patch) [0002-security-allow-CAP_SETPCAP-prctl-drop-without-capabi.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1797925373646-63002b06-0f7d-4e16-a6c4-117c531c7d78.patch)

## 2. Source Code Modifications

```diff
-BOARD_SELINUX_ENFORCING ?= true
+BOARD_SELINUX_ENFORCING ?= false
```

SELinux is set to permissive mode by default so that it no longer blocks permission operations. This reduces system security and is intended only for debugging or trusted customer-specific devices.

```diff
-  for (int i = 0; prctl(PR_CAPBSET_READ, i, 0, 0, 0) >= 0; i++) {;
-    if (prctl(PR_CAPBSET_DROP, i, 0, 0, 0) == -1) {
-      ...
-    }
-  }
+  // for (int i = 0; prctl(PR_CAPBSET_READ, i, 0, 0, 0) >= 0; i++) {;
+  //   if (prctl(PR_CAPBSET_DROP, i, 0, 0, 0) == -1) {
+  //     ...
+  //   }
+  // }
```

In the `DropCapabilitiesBoundingSet()` function, the original loop iterates over and drops capabilities from the bounding set of zygote child processes. Commenting out the entire loop means application processes no longer drop their capability bounding set; together with `persist.sys.root_access`, this allows applications to obtain higher privileges (for example, running `su`).

```diff
-	if (!ns_capable(current_user_ns(), CAP_SETPCAP))
-		return -EPERM;
-	if (!cap_valid(cap))
-		return -EINVAL;
+	// if (!ns_capable(current_user_ns(), CAP_SETPCAP))
+	// 	return -EPERM;
+	// if (!cap_valid(cap))
+	// 	return -EINVAL;
```

When calling `prctl(PR_CAPBSET_DROP, ...)`, the kernel no longer checks whether the caller has `CAP_SETPCAP`, nor does it validate the capability number.

Impact: any process can drop capabilities freely, which weakens the kernel security model. This is recommended only for trusted custom devices.
