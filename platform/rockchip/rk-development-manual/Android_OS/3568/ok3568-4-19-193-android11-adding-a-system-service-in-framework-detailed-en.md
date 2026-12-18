# OK3568 4.19.193 Android 11 Adding a System Service in the Framework

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/08/2025 | V1.0 | Initial release |

## Overview

This guide describes how to add a system service in the framework.

Requirement: add a new service in the frameworks, encapsulate it, and provide a JAR package for application development.

## 1. Defining the Service Name

Source path: `/frameworks/base/core/java/android/content/Context.java`

```diff
@@ -3382,6 +3382,7 @@ public abstract class Context {
     /** @hide */
     @StringDef(suffix = { "_SERVICE" }, value = {
             POWER_SERVICE,
+            FORLINX_TEST_SERVICE,
             WINDOW_SERVICE,
             LAYOUT_INFLATER_SERVICE,
             ACCOUNT_SERVICE,
@@ -3721,6 +3722,16 @@ public abstract class Context {
      */
     public static final String POWER_SERVICE = "power";

+         /**
+     * Use with {@link #getSystemService(String)} to retrieve a
+     * {@link com.forlinx.test.TestManager} for forlinx_testcontrol.
+     *
+     * @hide
+     * @see #getSystemService(String)
+     * @see com.forlinx.test.TestManager
+     */
+    public static final String FORLINX_TEST_SERVICE = "forlinx_test";
+
```

## 2. Adding the AIDL and the Corresponding Service Interface Implementation Class

Source path: `framework/base/core/java/android/os/ITestManager.aidl`

```java
package android.os;

/**
* @hide
*/
interface ITestManager {
    boolean test();
}
```

Source path: `framework/base/core/java/android/app/TestManager.java`

```java
package android.app;

import android.content.Context;
import android.util.Log;
import android.os.RemoteException;
import android.os.ITestManager;
import android.annotation.SystemService;

/**
 * @hide
 */
@SystemService(Context.FORLINX_TEST_SERVICE)
public class TestManager{
    private final Context mContext;
    private final ITestManager mService;
    public TestManager(Context context, ITestManager manager) {
        this.mContext = context;
        this.mService = manager;
    }

    public boolean test() {
        try {
        Log.d("TestManager", "Forlinx:::::::::test()");
            return mService.test();
        } catch (RemoteException e) {
            e.printStackTrace();
        }
        return false;
    }
}
```

## 3. Adding the Service

In the `onStart()` method of `TestManagerService.Lifecycle`, register the `TestManagerService` instance as a system service and expose it with the `publishBinderService()` method. Specify the service name as `Context.FORLINX_TEST_SERVICE`, a custom service name.

Therefore, when `getSystemService("forlinx_test")` is called, the system tries to find a service named `"forlinx_test"` and returns the corresponding service object. In this case, `TestManagerService` is the registered service, and its instance can be obtained in this way.

Source path: `framework/base/services/core/java/com/android/server/forlinx/TestManagerService.java`

```java
package com.android.server.forlinx;

import android.annotation.NonNull;
import android.annotation.SuppressLint;
import android.content.Context;
import android.content.Intent;
import android.net.StaticIpConfiguration;
import android.os.Message;
import android.os.RemoteException;
import android.util.Log;
import com.android.server.SystemService;
import android.app.TestManager;
import android.os.ITestManager;

public class TestManagerService extends ITestManager.Stub {
    private static final String TAG = "TestManagerService";
    private final Context mContext;

    public TestManagerService(Context context) {
        mContext = context;
    }

    @Override
    public boolean test() throws RemoteException {
        return true;
    }

    public void onStart() {
    }

    public void systemReady() {
        Log.d(TAG, "systemReady--->" + Thread.currentThread().getName());
    }

    public static final class Lifecycle extends SystemService {
        private TestManagerService mServer;

        public Lifecycle(Context context) {
            super(context);
        }

        @Override
        public void onStart() {
            mServer = new TestManagerService(getContext());
            publishBinderService(Context.FORLINX_TEST_SERVICE, mServer);
            mServer.onStart();
        }

        @Override
        public void onBootPhase(int phase) {
            if (phase == SystemService.PHASE_ACTIVITY_MANAGER_READY) {
                mServer.systemReady();
            }
        }
    }
}
```

## 4. Adding the Service to ServiceManager

Start the service lifecycle.

Source path: `framework/base/services/java/com/android/server/SystemServer.java`

```diff
diff --git a/base/services/java/com/android/server/SystemServer.java b/base/services/java/com/android/server/SystemServer.java
index 72ebc9067..5e76392c6 100755
--- a/base/services/java/com/android/server/SystemServer.java
+++ b/base/services/java/com/android/server/SystemServer.java
@@ -192,6 +192,7 @@ import java.util.Locale;
 import java.util.Timer;
 import java.util.concurrent.CountDownLatch;
 import java.util.concurrent.Future;
+import com.android.server.forlinx.TestManagerService;

 public final class SystemServer {

@@ -1744,6 +1745,10 @@ public final class SystemServer {
             }
             t.traceEnd();

+            t.traceBegin("StartTestManagerService ");
+            mSystemServiceManager.startService(TestManagerService.Lifecycle.class);
+            t.traceEnd();
```

## 5. Registering the Service

Source path: `framework/base/core/java/android/app/SystemServiceRegistry.java`

```diff
@@ -213,6 +213,9 @@ import com.android.internal.util.Preconditions;
 import java.util.Map;
 import java.util.Objects;

+import android.app.TestManager;
+import android.os.ITestManager;
+
 /**
  * Manages all of the system services that can be returned by {@link Context#getSystemService}.
  * Used by {@link ContextImpl}.
@@ -1326,6 +1329,15 @@ public final class SystemServiceRegistry {
                         IBinder b = ServiceManager.getServiceOrThrow(Context.APP_INTEGRITY_SERVICE);
                         return new AppIntegrityManager(IAppIntegrityManager.Stub.asInterface(b));
                     }});
+        //added by forlinx
+        registerService(Context.FORLINX_TEST_SERVICE, TestManager.class,
+        new CachedServiceFetcher<TestManager>() {
+            @Override
+            public TestManager createService(ContextImpl ctx)
+                    throws ServiceNotFoundException {
+                IBinder b = ServiceManager.getServiceOrThrow(Context.FORLINX_TEST_SERVICE);
+                        return new TestManager(ctx, ITestManager.Stub.asInterface(b));
+            }});
         registerService(Context.DREAM_SERVICE, DreamManager.class,
                 new CachedServiceFetcher<DreamManager>() {
                     @Override
```

## 6. Adding SELinux Permissions

Source paths:

- `system/sepolicy/private/service_contexts`
- `system/sepolicy/prebuilts/api/30.0/private/service_contexts`

```plain
forlinx_test                              u:object_r:forlinx_test_service:s0
```

Source paths:

- `/system/sepolicy/public/service.te`
- `/system/sepolicy/prebuilts/api/30.0/public/service.te`

```shell
type forlinx_test_service,         system_api_service, system_server_service, service_manager_type;
```

Source paths:

```text
system/sepolicy/private/compat/29.0/29.0.ignore.cil
system/sepolicy/private/compat/27.0/27.0.ignore.cil
system/sepolicy/private/compat/28.0/28.0.ignore.cil
system/sepolicy/private/compat/26.0/26.0.ignore.cil
system/sepolicy/prebuilts/api/30.0/private/compat/29.0/29.0.ignore.cil
system/sepolicy/prebuilts/api/30.0/private/compat/27.0/27.0.ignore.cil
system/sepolicy/prebuilts/api/30.0/private/compat/28.0/28.0.ignore.cil
system/sepolicy/prebuilts/api/30.0/private/compat/26.0/26.0.ignore.cil
```

```json
(typeattributeset new_objects
  ( new_objects
    hypervisor_prop
    forlinx_test_service
  ))
```

## 7. Ignoring Lint Checks

After adding Java and AIDL files under the `framework/base/core` directory, you need to run `make update-api` to update the `current.txt` file before you can fully build Android. From Android 11 onward, Google enforces lint checks; if a lint check fails, the build reports an error. You can make lint ignore your own module by adding code-check exclusions in `Android.bp` under `framework/base`, or add `@hide` to avoid the error.

Source path: `framework/base/Android.bp`

```diff
@ -1219,6 +1219,7 @@ metalava_framework_docs_args = "--manifest $(location core/res/AndroidManifest.x
     "--api-lint-ignore-prefix android.icu. " +
     "--api-lint-ignore-prefix java. " +
     "--api-lint-ignore-prefix junit. " +
+    "--api-lint-ignore-prefix android.app. " +
     "--api-lint-ignore-prefix org. "
```

## 8. Building

```shell
#Update current.txt
make update-api
#Build and package the Android image（depending on the platform command）
./build.sh -Aup
```

### Problems Encountered

#### 8.1 SELinux Policy Compatibility File Verification Failed

Error log:

```verilog
FAILED:out/target/product/ok3568_r/obj/FAKE/treble_sepolicy_tests_29.0_intermediates/treble_sepolicy_tests_29.0
/bin/bash -c "(out/host/linux-x86/bin/treble_sepolicy_tests -l          out/host/linux-x86/lib64/libsepolwrap.so  -f out/target/product/ok3568_r/s                                                ystem/etc/selinux/plat_file_contexts  -f out/target/product/ok3568_r/vendor/etc/selinux/vendor_file_contexts  -f out/target/product/ok3568_r/syste                                                m_ext/etc/selinux/system_ext_file_contexts              -b out/target/product/ok3568_r/obj/ETC/built_plat_sepolicy_intermediates/built_plat_sepoli                                                cy -m out/target/product/ok3568_r/obj/FAKE/treble_sepolicy_tests_29.0_intermediates/29.0_mapping.combined.cil           -o out/target/product/ok35                                                68_r/obj/FAKE/treble_sepolicy_tests_29.0_intermediates/built_29.0_plat_sepolicy -p out/target/product/ok3568_r/obj/ETC/sepolicy_intermediates/sepo                                                licy            -u out/target/product/ok3568_r/obj/ETC/built_plat_sepolicy_intermediates/base_plat_pub_policy.cil               --fake-treble ) &&                                                 (touch out/target/product/ok3568_r/obj/FAKE/treble_sepolicy_tests_29.0_intermediates/treble_sepolicy_tests_29.0 )"
SELinux: The following public types were found added to the policy without an entry into the compatibility mapping file(s) found in private/compat                                                /V.v/V.v[.ignore].cil, where V.v is the latest API level.
forlinx_test_service

See examples of how to fix this:
https://android-review.googlesource.com/c/platform/system/sepolicy/+/781036
https://android-review.googlesource.com/c/platform/system/sepolicy/+/852612
```

Solution:

Check whether the API 29.0 compatibility file has added the `hypervisor_prop` attribute to the service.

#### 8.2 Inconsistent Content in Added Compatibility Files

Error log:

```verilog
FAILED: out/target/product/ok3568_r/obj/FAKE/sepolicy_freeze_test_intermediates/sepolicy_freeze_test
/bin/bash -c "(diff -rq -x bug_map system/sepolicy/prebuilts/api/30.0/public system/sepolicy/public ) && (diff -rq -x bug_map system/sepolicy/preb                                                uilts/api/30.0/private system/sepolicy/private ) && (touch out/target/product/ok3568_r/obj/FAKE/sepolicy_freeze_test_intermediates/sepolicy_freeze                                                _test )"
Files system/sepolicy/prebuilts/api/30.0/public/service.te and system/sepolicy/public/service.te differ
10:10:05 ninja failed with: exit status 1

#### failed to build some targets (46 seconds) ####

Build android failed!
```

Solution:

Each API version has two compatibility files, and their content must be identical, including symbols. Simply copy the content of one file to the other.

## 9. Flashing the Image for Verification

Problem encountered:

1. The build succeeds, but after importing the JAR into the app and calling the method, the following error appears

```verilog
    Process: com.example.myapplication, PID: 4064
    java.lang.NoSuchMethodError: No virtual method setNavigationBars(Z)Z in class Landroid/app/TestManager; or its super classes (declaration of 'android.app.TestManager' appears in /system/framework/framework.jar)
        at com.example.myapplication.NewAlarmHelper.setNavigationBars(NewAlarmHelper.java:65)
        at com.example.myapplication.MainActivity$1.onClick(MainActivity.java:46)
        at android.view.View.performClick(View.java:7448)
        at com.google.android.material.button.MaterialButton.performClick(MaterialButton.java:967)
        at android.view.View.performClickInternal(View.java:7425)
        at android.view.View.access$3600(View.java:810)
        at android.view.View$PerformClick.run(View.java:28305)
        at android.os.Handler.handleCallback(Handler.java:938)
        at android.os.Handler.dispatchMessage(Handler.java:99)
        at android.os.Looper.loop(Looper.java:223)
        at android.app.ActivityThread.main(ActivityThread.java:7664)
        at java.lang.reflect.Method.invoke(Native Method)
        at com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:592)
        at com.android.internal.os.ZygoteInit.main(ZygoteInit.java:947)
2038-04-10 20:30:51.841 4064-4064/com.example.myapplication I/Process: Sending signal. PID: 4064 SIG: 9
```

Cause: only `framework.jar` was pushed, so the app call failed and the `setNavigationBars` method could not be found in the system.

Solution: build Android or perform a full build and flash.

```shell
#Build Android
./build.sh -Aup
#Command-line verification
console:/ # service list |grep forlinx
59      forlinx_test: [android.os.ITestManager]
```

## 10. Importing the JAR into an App for Verification

See [OK3568 4.19.206 Android 11 Importing a Self-Compiled framework.jar into AS](https://forlinx-book.yuque.com/org-wiki-forlinx-book-vclsg5/rock/c482eb15d1f17b920b0bea1ee89273a2).
