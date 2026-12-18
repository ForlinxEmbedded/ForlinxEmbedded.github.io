# OK3568 4.19.193 Android 11 Presetting C Language Tools

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. i2ctool

### 1.1 Obtaining the i2ctool Source Code

Download the source code from the following link: [https://pan.baidu.com/s/1WYhyq0Kdx8tpa8eu3GoElQ?pwd=xkxm](https://pan.baidu.com/s/1WYhyq0Kdx8tpa8eu3GoElQ?pwd=xkxm), extraction code: `xkxm`

### 1.2 Place the Code Under External and Add Android.mk

```makefile
LOCAL_PATH := $(call my-dir)
 
include $(CLEAR_VARS)
 
LOCAL_MODULE_TAGS := optional
LOCAL_C_INCLUDES += $(LOCAL_PATH) $(LOCAL_PATH)/$(KERNEL_DIR)/include
LOCAL_SRC_FILES := tools/i2cbusses.c tools/util.c
LOCAL_MODULE := i2c-tools
include $(BUILD_STATIC_LIBRARY)
 
include $(CLEAR_VARS)

LOCAL_MODULE_TAGS := optional
LOCAL_SRC_FILES:=tools/i2cdetect.c
LOCAL_MODULE:=i2cdetect
LOCAL_CPPFLAGS += -DANDROID
LOCAL_SHARED_LIBRARIES:=libc
LOCAL_STATIC_LIBRARIES := i2c-tools
LOCAL_C_INCLUDES += $(LOCAL_PATH) $(LOCAL_PATH)/$(KERNEL_DIR)/include
include $(BUILD_EXECUTABLE)
include $(CLEAR_VARS)
 
LOCAL_MODULE_TAGS := optional
LOCAL_SRC_FILES:=tools/i2cget.c
LOCAL_MODULE:=i2cget
LOCAL_CPPFLAGS += -DANDROID
LOCAL_SHARED_LIBRARIES:=libc
LOCAL_STATIC_LIBRARIES := i2c-tools
LOCAL_C_INCLUDES += $(LOCAL_PATH) $(LOCAL_PATH)/$(KERNEL_DIR)/include
include $(BUILD_EXECUTABLE)
 
include $(CLEAR_VARS)
 
LOCAL_MODULE_TAGS := optional
LOCAL_SRC_FILES:=tools/i2cset.c
LOCAL_MODULE:=i2cset
LOCAL_CPPFLAGS += -DANDROID
LOCAL_SHARED_LIBRARIES:=libc
LOCAL_STATIC_LIBRARIES := i2c-tools
LOCAL_C_INCLUDES += $(LOCAL_PATH) $(LOCAL_PATH)/$(KERNEL_DIR)/include
include $(BUILD_EXECUTABLE)
 
include $(CLEAR_VARS)
 
LOCAL_MODULE_TAGS := optional
LOCAL_SRC_FILES:=tools/i2cdump.c
LOCAL_MODULE:=i2cdump
LOCAL_CPPFLAGS += -DANDROID
LOCAL_SHARED_LIBRARIES:=libc
LOCAL_STATIC_LIBRARIES := i2c-tools
LOCAL_C_INCLUDES += $(LOCAL_PATH) $(LOCAL_PATH)/$(KERNEL_DIR)/include
include $(BUILD_EXECUTABLE)
```

## 1.3 Building the Module Individually

```shell
mmm external/i2c-tools-3.0.0/
```

The executables are generated at `out/xxx/system/bin/i2cdetect`, `i2cget`, `i2cdump`, and `i2cset`.

## 1.4 Full Build

Just add the module name to a `.mk` file in the device directory.

Source path: `device/rockchip/rk356x/ok3568_r/ok3568_r.mk`

```makefile
PRODUCT_PACKAGES += \
                                     i2cdetect \
                                     i2cget \
                                     i2cdump \
                                     i2cset
```

Perform a full build and flash it.

## 2. Spidev

### 2.1 Presetting the Source Code

Source path: `OK3568-android11-source/external/spidev/`

[spidev_test.c](https://forlinx-book.yuque.com/attachments/yuque/0/2025/c/45447432/1757294409598-c909138d-be73-4f7f-8608-e430e13b6f61.c)

### 2.2 Writing Android.mk

Source path: `OK3568-android11-source/external/spidev/`

```shell
LOCAL_PATH := $(call my-dir)

include $(CLEAR_VARS)

LOCAL_MODULE_TAGS := optional
LOCAL_SRC_FILES:=spidev_test.c
LOCAL_MODULE:=spidev
LOCAL_CPPFLAGS += -DANDROID
LOCAL_SHARED_LIBRARIES:=libc
LOCAL_C_INCLUDES += $(LOCAL_PATH) $(LOCAL_PATH)/$(KERNEL_DIR)/include
include $(BUILD_EXECUTABLE)
include $(CLEAR_VARS)
```

### 2.3 Building

For the build method, refer to the i2ctool build method in section 1.
