# OK3576 Android 14 Resolving Black Screen and Crash When Connecting to Certain WiFi APs

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/10/2026 | V1.0 | Initial release |

## Overview

Applicable platform: Forlinx OK3576-C, Android 14.

This guide describes the problem of black screen and boot animation looping after connecting to certain WiFi networks, and how to fix it. The customer scenario requires setting the factory time to 1970 and disabling automatic network time synchronization; this configuration should be preserved after the fix.

## Requirement Background

When the system time is near `1970-01-01` and `auto_time=0`, after connecting to certain WiFi networks the device can obtain an IP, but then the screen goes black and the boot animation repeats.

The problem lies in the calculation and validation of the DHCP lease expiry time: when a long lease is multiplied by `1000`, integer overflow can occur, resulting in a non-positive expiry time. The network stack then throws an exception, causing system services to restart. The corresponding exception is:

```latex
java.lang.IllegalArgumentException: lease expiry can't be negative or zero
java.lang.IllegalStateException: Lost network stack.
```

The repeated restarts occur because the device reconnects to that WiFi on every boot, so the problem recurs after each boot.

Handling method: correct the lease calculation and add tolerance for invalid values to accommodate the factory time setting.

## 1. Source Code Source

Use the OK3576 Android 14 SDK provided with the board and modify the following two files:

```latex
packages/modules/NetworkStack/src/android/net/dhcp/DhcpClient.java
packages/modules/NetworkStack/common/networkstackclient/src/android/net/ipmemorystore/NetworkAttributes.java
```

## 2. Build Procedure

### 2.1 Modifying the Source Code

(1) Modify `DhcpClient.java`

In `maybeSaveLeaseToIpMemoryStore()`, modify the lease expiry time setting code as follows:

```java
na.setAssignedV4AddressExpiry((mDhcpLease.leaseDuration == INFINITE_LEASE
        || mDhcpLease.leaseDuration < 0)
        ? Long.MAX_VALUE
        : mDhcpLease.leaseDuration * 1000L + System.currentTimeMillis());
```

`1000L` is used to avoid integer overflow; infinite leases and leases represented by negative numbers are treated as infinite when saving lease properties.

(2) Modify `NetworkAttributes.java`

Add a log import and add a log tag in the `NetworkAttributes` class; if it already exists, no need to add it again:

```java
import android.util.Log;
```

```java
private static final String TAG = "NetworkAttributes";
```

Modify `setAssignedV4AddressExpiry()` in `Builder` as follows:

```java
public Builder setAssignedV4AddressExpiry(
        @Nullable final Long assignedV4AddressExpiry) {
    if (null != assignedV4AddressExpiry && assignedV4AddressExpiry <= 0) {
        Log.w(TAG, "Invalid lease expiry " + assignedV4AddressExpiry
                + ", clamping to infinite lease (Long.MAX_VALUE)");
        mAssignedAddressExpiry = Long.MAX_VALUE;
        return this;
    }
    mAssignedAddressExpiry = assignedV4AddressExpiry;
    return this;
}
```

Invalid expiry times are saved as infinite to avoid throwing exceptions that crash the network stack.

### 2.2 Building and Flashing

In the SDK root directory, run:

```bash
source build/envsetup.sh
lunch ok3576_c-userdebug
./build.sh -A -u
```

The above commands apply to an environment that already has matching U-Boot and kernel build artifacts. For a first full build, you can use:

```bash
./build.sh -U -K -A -u
```

Generate the firmware:

```latex
rockdev/Image-ok3576_c/update.img
```

Flash the firmware according to the platform user manual and reboot.

## 3. Test Method

On a test board with root debug privileges, set the time conditions required by the customer:

```bash
adb root
adb shell settings put global auto_time 0      //Disable automatic time synchronization
adb shell date -u 010100001970.00    //Set the system clock to1970/01/01
```

Connect to the original problem hotspot, or a test hotspot with a DHCP lease of `157680000` seconds, and check:

- An IP can be obtained, with no black screen or service restarts.
- After multiple disconnects, reconnects, and reboots, connections are normal; ordinary hotspot connections and lease renewals are normal.
- The logs no longer show the lease expiry time exception and the resulting network stack loss exception.

This solution does not require changing to the current actual date, nor enabling network time synchronization.
