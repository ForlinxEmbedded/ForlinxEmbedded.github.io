# OK3568 4.19.193 Android 11 Calling GPIO from an App

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Scope

This guide applies mainly to the OKT3568-C platform running Android 11. Other platforms can also use it as a reference, but differences exist between platforms, so customers need to adapt the steps to their own use.

## Calling GPIO from an App

### Controlling GPIO from the Command Line

```shell
echo 104 > /sys/class/gpio/export
echo out > /sys/class/gpio/gpio104/direction
echo 0 > /sys/class/gpio/gpio104/value
echo 1 > /sys/class/gpio/gpio104/value
```

### Controlling GPIO from an Android App
![App GPIO control](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719391228530-4b55dd0d-66b7-48ce-89eb-f57e3de18a73.png)![App GPIO control](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719391228742-705df0cb-6fdc-4d54-a2d5-e92fa6469774.png)![App GPIO control](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719391228980-361f8713-f771-4788-9e39-44adeea76bb7.png)

### App Layer

`untrusted_app`, `platform_app`, and `system_app`:

- `untrusted_app`: a third-party app with no Android platform signature and no system permissions.
- `platform_app`: has the Android platform signature but no system permissions.
- `system_app`: has both the Android platform signature and system permissions.

By adding the Android platform signature, an app becomes a `platform_app`. By adding `android:sharedUserId="android.uid.system"` to a `platform_app`, it becomes a `system_app`.
![sharedUserId setting](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719391229195-73a25c15-61a9-4432-af0e-ad345b730944.png)

### Android Source Layer

Add the corresponding permissions based on the SELinux permission errors in the log.

Log format:

```text
avc: denied  { permission }  for pid=7201  comm="process name"  scontext=u:r:source_type:s0  tcontext=u:r:target_type:s0  tclass=access_type permissive=0
```

Rule format:

```text
allow  source_type  target_type:access_type { permission };
```

![SELinux log](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719391229386-9841cc4d-b987-41c3-b0e7-623cf0de2b41.png)

Where should the rule file be added?

- `/OK3568-android11-source/device/rockchip/common/sepolicy/vendor/untrusted_app.te` corresponds to `untrusted_app`
- `/OK3568-android11-source/device/rockchip/common/sepolicy/vendor/platform_app.te` corresponds to `platform_app`
- `/OK3568-android11-source/device/rockchip/common/sepolicy/vendor/system_app.te` corresponds to `system_app`

After adding the rule files, a full build may report errors indicating that some files are `neverallow`; add `-system_app` to the list.
![neverallow error](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719391229571-a1369a5e-f631-429b-aca9-9bea72730dcd.png)

Some files report that two files have inconsistent content; perform a copy/overwrite:

```shell
cp system/sepolicy/public/app.te system/sepolicy/prebuilts/api/30.0/public/app.te
```

Next, flash the system, install the app, and test app control of GPIO. The following errors may occur:

Error:

```text
Open GPIO 104
No such file or directory
write GPIO 104
Write GPIO error Bad file descriptor
```

Temporary solution: `echo 104 > /sys/class/gpio/export`

Error:

```text
Open GPIO 104
Permission denied
write GPIO 104
Write GPIO error Bad file descriptor
```

Temporary solution: `chmod 777 /sys/class/gpio/gpio104/value`

Error:

```text
Open GPIO 104
write GPIO 104
Write GPIO error Operation not permitted
```

Temporary solution: `echo out > /sys/class/gpio/gpio104/direction`

The final solution is to modify `/OK3568-android11-source/device/rockchip/common/init.rockchip.rc` and add:

```text
on init
    write /sys/class/gpio/export 104
    write /sys/class/gpio/gpio104/direction out
    chown system system /sys/class/gpio/gpio104/value
    chmod 0666 /sys/class/gpio/gpio104/value
```
