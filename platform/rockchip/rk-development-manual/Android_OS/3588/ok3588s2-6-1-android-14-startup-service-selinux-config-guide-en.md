# OK3588S2 6.1 Android 14 Startup Service and SELinux Configuration Guide

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 28/09/2026 | V1.0 | Initial release |

## Overview

Applicable platform: Forlinx OK3588s2_c, Android 14, kernel 6.1.

Using `mydevd` accessing `/dev/ttyS9` as an example, this guide explains how to:

1. Compile a native program and install it to `/vendor/bin/mydevd`.
2. Start the program at boot through an init rc file.
3. Configure a dedicated SELinux domain for the program, allowing only the required device permissions.
4. Verify on both `userdebug` and `user` builds.

This guide only provides the implementation approach and verification steps. Perform the actual verification after completing a full build and flashing.

## Requirement Background

In Android 14, a boot-time startup program that accesses a device node must satisfy all of the following conditions:

| Condition | Artifact | Symptom when not satisfied |
| :--- | :--- | :--- |
| Program installed to the system | `/vendor/bin/mydevd` | The service cannot start |
| init configuration correct | `/vendor/etc/init/mydevd.rc` | `getprop init.svc.mydevd` is empty |
| SELinux domain and permissions correct | `mydevd.te`, `file_contexts` | `avc denied` occurs and access is rejected |
| Device node DAC permissions correct | `ueventd.rockchip.rc` | `open()` returns `EACCES` |

## 1. Source Locations

Use the Forlinx OK3588 and OK3588S2 Android 14 SDK directly:

```latex
OK3588s2-android14-source/
```

This solution mainly modifies the following locations:

| Content | Path |
| :--- | :--- |
| Custom service source | `vendor/forlinx/mydevd/` |
| Forlinx product configuration | `vendor/forlinx/forlinx.mk` |
| Serial port DAC permissions | `device/rockchip/common/rootdir/ueventd.rockchip.rc` |
| Serial port SELinux label | `device/rockchip/common/sepolicy/vendor/file_contexts` |

## 2. Implementation

### 2.1 Directory Structure

Create the following in the SDK:

```latex
vendor/forlinx/mydevd/
|-- Android.bp
|-- mydevd.c
|-- mydevd.rc
`-- sepolicy/
    |-- mydevd.te
    `-- file_contexts
```

### 2.2 Example Test Content

This example mainly verifies the following:

| Test item | Verification purpose |
| :--- | :--- |
| init auto-start | Whether the service automatically enters `running` |
| SELinux domain switch | Whether the process runs in `u:r:mydevd:s0` |
| Device access and data transfer | Whether `/dev/ttyS9` can be opened with permission and the same data is received after sending |
| Serial parameters | Whether `tcgetattr()` and `tcsetattr()` succeed |
| ioctl permissions | Whether `TIOCMGET` is allowed by the SELinux policy |
| Runtime log | Whether the program keeps running after startup with no new `avc denied` |

### 2.3 Writing mydevd.c

`vendor/forlinx/mydevd/mydevd.c`:

```c
#include <errno.h>
#include <fcntl.h>
#include <string.h>
#include <termios.h>
#include <unistd.h>
#include <sys/ioctl.h>

#include <android/log.h>

#define TAG "mydevd"
#define DEV "/dev/ttyS9"

int main(void) {
    int fd = open(DEV, O_RDWR | O_NOCTTY);
    if (fd < 0) {
        __android_log_print(ANDROID_LOG_ERROR, TAG,
                            "open failed: %s", strerror(errno));
        return 1;
    }

    struct termios tio;
    if (tcgetattr(fd, &tio) != 0) {
        __android_log_print(ANDROID_LOG_ERROR, TAG,
                            "tcgetattr failed: %s", strerror(errno));
        close(fd);
        return 1;
    }

    cfsetispeed(&tio, B115200);
    cfsetospeed(&tio, B115200);
    tcsetattr(fd, TCSANOW, &tio);

    int mctrl = 0;
    if (ioctl(fd, TIOCMGET, &mctrl) != 0) {
        __android_log_print(ANDROID_LOG_WARN, TAG,
                            "TIOCMGET failed: %s", strerror(errno));
    }

    __android_log_print(ANDROID_LOG_INFO, TAG,
                        "started, mctrl=0x%x", mctrl);

    for (;;) {
        sleep(1);
    }
}
```

Key points:

- `/dev/ttyS9` is currently `system:system` with permissions `0660`.
- The service runs as the `system` user and group to avoid access failures when a root process lacks `dac_override`.
- The actual ioctl command code should be based on the `ioctlcmd` in the AVC log.

The `vendor/forlinx/mydevd/mydevd.c` already merged in the SDK adds send and receive tests on top of the minimal open example: it sends `MYDEVD-1` to `MYDEVD-3` and prints `comm PASS` after receiving the same data.

### 2.4 Configuring Android.bp

`vendor/forlinx/mydevd/Android.bp`:

```plain
cc_binary {
    name: "mydevd",
    srcs: ["mydevd.c"],
    vendor: true,
    init_rc: ["mydevd.rc"],
    shared_libs: ["liblog"],
    cflags: [
        "-Wall",
        "-Werror",
    ],
}
```

### 2.5 Configuring Init Auto-Start

`vendor/forlinx/mydevd/mydevd.rc`:

```plain
service mydevd /vendor/bin/mydevd
    class main
    user system
    group system
    oneshot
    disabled
    seclabel u:r:mydevd:s0

on property:sys.boot_completed=1
    start mydevd
```

Notes:

| Configuration | Purpose |
| :--- | :--- |
| `user system` / `group system` | Matches the DAC owner and permissions of `/dev/ttyS9` |
| `oneshot` | Does not automatically restart after the program exits |
| `disabled` | Does not start directly with the `main` class; can only be started with `start mydevd` |
| `seclabel` | Switches the process to the `mydevd` domain |
| `sys.boot_completed=1` | Starts after boot is complete |

### 2.6 Configuring SELinux

`vendor/forlinx/mydevd/sepolicy/mydevd.te`:

```plain
type mydevd, domain;
type mydevd_exec, exec_type, vendor_file_type, file_type;

init_daemon_domain(mydevd)

allow mydevd serial_device:chr_file {
    open
    read
    write
    ioctl
    getattr
};

allowxperm mydevd serial_device:chr_file ioctl {
    0x5401
    0x5402
    0x5403
    0x5404
    0x5415
    0x5416
    0x5417
    0x5418
};
```

Common serial ioctls:

| Command code | Macro | Purpose |
| :--- | :--- | :--- |
| `0x5401` | `TCGETS` | Get serial parameters |
| `0x5402` | `TCSETS` | Set serial parameters |
| `0x540b` | `TCFLSH` | Flush the transmit or receive buffer |
| `0x5415` | `TIOCMGET` | Get modem control lines |
| `0x5416` | `TIOCMBIS` | Set modem control lines |
| `0x5417` | `TIOCMBIC` | Clear modem control lines |
| `0x5418` | `TIOCMSET` | Set modem control lines |

`vendor/forlinx/mydevd/sepolicy/file_contexts`:

```latex
/vendor/bin/mydevd    u:object_r:mydevd_exec:s0
```

### 2.7 Adding to the SDK

Modify `vendor/forlinx/forlinx.mk`:

```makefile
VENDOR_MYDEVD_ENABLE ?= true

ifeq ($(VENDOR_MYDEVD_ENABLE), true)
PRODUCT_PACKAGES += \
    mydevd

BOARD_SEPOLICY_DIRS += $(LOCAL_PATH)/mydevd/sepolicy
endif
```

### 2.8 Compiling

Perform a full build to generate the image.

```bash
source build/envsetup.sh
lunch     //Select the corresponding platform
./build.sh -Aup
```

## 3. Verification After Reboot

### 3.1 Confirming Installation and Startup

```bash
adb shell ls -lZ /vendor/bin/mydevd
adb shell ls -l /vendor/etc/init/mydevd.rc
adb shell getprop init.svc.mydevd
adb shell ps -A -Z | grep mydevd
```

Expected results:

| Check item | Expected |
| :--- | :--- |
| Program | `/vendor/bin/mydevd` exists with label `mydevd_exec` |
| rc file | `/vendor/etc/init/mydevd.rc` exists |
| Service status | `running` |
| Process domain | `u:r:mydevd:s0` |

### 3.2 Confirming Device and SELinux

```bash
adb shell getenforce
adb shell ls -lZ /dev/ttyS9
```

Expected results:

```latex
getenforce: Enforcing
/dev/ttyS9: crw-rw---- system system
SELinux type: u:object_r:serial_device:s0
```

### 3.3 Checking the Log

```bash
adb shell logcat -s mydevd
adb shell dmesg | grep -iE "avc|mydevd" | tail -40
```

Under normal conditions:

- The program log shows `uart ready` and `comm PASS`.
- No new `avc denied` appears.
- If `ioctlcmd=0x....` appears, add that command code to `allowxperm`.

The `comm PASS` test method is:

1. Short the TX and RX of `/dev/ttyS9` for a loopback.
2. Or have the peer device echo back the received data unchanged.
3. The program sends `MYDEVD-1`, `MYDEVD-2`, and `MYDEVD-3`; receiving exactly the same data means the test passes.

An example log when ioctl is denied:

```latex
avc: denied { ioctl } for comm="mydevd" path="/dev/ttyS9"
    ioctlcmd=0x540c scontext=u:r:mydevd:s0
    tcontext=u:object_r:serial_device:s0
    tclass=chr_file permissive=0
```

An SELinux ioctl denial may return `EACCES` or `EPERM`; use the actual `errno` as the reference.

### 3.4 Verification After Reboot

```bash
adb reboot
sleep 30
adb shell getprop init.svc.mydevd
adb shell ps -A -Z | grep mydevd
adb shell getenforce
adb shell dmesg | grep -iE "avc|mydevd"
```

Pass only when all of the following conditions are met:

- The service automatically enters `running`.
- The process domain is `u:r:mydevd:s0`.
- `/dev/ttyS9` can be opened and read and written normally, and the log shows `comm PASS`.
- All ioctls used by the program succeed.
- No new `avc denied` appears.
- `getenforce` is `Enforcing`.
- `ok3588s2_c-user` builds successfully.

## 4. Attachments

| File | Description |
| :--- | :--- |
| `vendor/forlinx/auto_test/auto_test.rc` | Current SDK debug example using the `su` domain |
| `vendor/forlinx/forlinx.mk` | Product package and SELinux policy directory configuration |
| `device/rockchip/common/rootdir/ueventd.rockchip.rc` | `/dev/ttyS9` DAC permission configuration |
| `device/rockchip/common/sepolicy/vendor/file_contexts` | `/dev/ttyS9` label configuration |
| `device/rockchip/common/BoardConfig.mk` | `BOARD_SELINUX_ENFORCING ?= true` |

Test attachments:

![Test attachment 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588s2-6-1-android-14-startup-service-selinux-config-guide-en/20260928164928078.png)

![Test attachment 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588s2-6-1-android-14-startup-service-selinux-config-guide-en/20260928165457964.png)

![Test attachment 3](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588s2-6-1-android-14-startup-service-selinux-config-guide-en/20260928165605981.png)
