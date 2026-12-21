# OK3568 4.19.193 Android 11 Configuring a GPIO Pin to Output a High Level via an Auto-Start Script

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/04/2025 | V1.0 | Initial release |

## 1. Introduction

Using a standard OK3568-C development board, an auto-start script is created to configure GPIO4_C6 as a high-level output at boot.

## 2. Modification Method

### 2.1 Creating gpio.sh

Create the auto-start script file:

```markdown
vi /home/forlinx/3568/OK3568-android11-source/device/rockchip/rk356x/ok3568_r/gpio.sh
```

The script content is as follows:

```markdown
#!/vendor/bin/sh
echo 150 > /sys/class/gpio/export
echo out > /sys/class/gpio/gpio150/direction
echo 1 > /sys/class/gpio/gpio150/value
```

The method for calculating the corresponding GPIO pin number is:

```text
GPIOn_xy = n * 32 + (x - 1) * 8 + y
```

Based on this method, GPIO4_C6 corresponds to number 150. You can change the script content to use other pins.

### 2.2 Configuring the Android Auto-Start Script

#### 2.2.1 Modifying ok3568_r.mk

To copy the auto-start script to `/vendor/bin/` in the file system, modify it with the following command:

```markdown
vi /home/forlinx/3568/OK3568-android11-source/device/rockchip/rk356x/ok3568_r/ok3568_r.mk
```

Add the following at the end:

```markdown
PRODUCT_COPY_FILES += $(LOCAL_PATH)/gpio.sh:$(TARGET_COPY_OUT_VENDOR)/bin/gpio.sh
```

#### 2.2.2 Adding gpio.te

To allow the auto-start script to execute under SELinux, add permissions. Create it with the following command:

```markdown
vi /home/forlinx/3568/OK3568-android11-source/device/rockchip/common/sepolicy/vendor/gpio.te
```

The content is as follows:

```markdown
type gpio, domain;
type gpio_exec, exec_type, vendor_file_type, file_type;
init_daemon_domain(gpio)
allow gpio sysfs:file { write open };
```

The above permissions only apply to configuring pin output. If you add other functions to the auto-start script, commands may be blocked by SELinux. You can refer to the figure below and add the permissions in the `gpio.te` file above.
![Adding SELinux permissions](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-configuring-gpio-high-via-autostart-script-en/1745473015035_bdebc5d7_2990_4ecd_963d_8b379de91a20.png)

Some permissions may not be allowed by SELinux and require further research. This section only briefly describes the auto-start script configuration process.

#### 2.2.3 Modifying file_contexts

Modify with the following command:

```markdown
vi /home/forlinx/3568/OK3568-android11-source/device/rockchip/common/sepolicy/vendor/file_contexts
```

Add the following at the end of the file:

```markdown
/vendor/bin/gpio.sh    u:object_r:gpio_exec:s0
```

#### 2.2.4 Modifying init.rc

Add the auto-start configuration with the following command:

```markdown
vi /home/forlinx/3568/OK3568-android11-source/system/core/rootdir/init.rc
```

Find the area near `on property:sys.boot_completed=1` (around line 986).

The final modified `init.rc` (partial) is shown below; the blue text is the newly added part.

```markdown
on property:vold.decrypt=trigger_shutdown_framework
class_res
et late_start
    class_reset main
    class_reset_post_data core
    class_reset_post_data hal

service gpio /vendor/bin/gpio.sh
    class main
    user root
    group root
    disabled
    oneshot

on property:sys.boot_completed=1
    bootchart stop
    # Setup per_boot directory so other .rc could start to use it on boot_completed
    exec - system system -- /bin/rm -rf /data/per_boot
    mkdir /data/per_boot 0700 system system encryption=Require key=per_boot_ref
    start gpio

# system server cannot write to /proc/sys files,
# and chown/chmod does not work for /proc/sys/ entries.
# So proxy writes through init.
on property:sys.sysctl.extra_free_kbytes=*
    write /proc/sys/vm/extra_free_kbytes ${sys.sysctl.extra_free_kbytes}
```

### 2.3 Building and Flashing

Return to the source root directory and rebuild the entire image:

```markdown
forlinx@ubuntu: ~/3568/OK3568-android11-source $ source build/envsetup.sh
forlinx@ubuntu: ~/3568/OK3568-android11-source $ lunch ok3568_r-userdebug
forlinx@ubuntu: ~/3568/OK3568-android11-source $ ./build.sh -UKAup
```

After the build completes, flash the image to the OK3568 to implement configuring GPIO as a high-level output via the auto-start script.

## 3. Verification Method

After flashing the new full-build image, in the OK3568 Android system you can use the following command to verify that GPIO4_C6, corresponding to pin number 150, has been configured.

```markdown
console:/ # cat /sys/kernel/debug/gpio
```

![Verification result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-configuring-gpio-high-via-autostart-script-en/1745473820374_f2b99912_ae5b_425a_b019_9e93f884ca8b.png)
