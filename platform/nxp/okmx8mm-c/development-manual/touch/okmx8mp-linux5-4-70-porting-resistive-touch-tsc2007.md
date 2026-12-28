# OKMX8MP Linux 5.4.70 Porting Resistive Touch (TSC2007)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 14/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to port resistive touch support on the OKMX8MP Linux 5.4.70 system.

## 1. Porting TSC2007 into the Kernel

1. Modify the device tree.

Device tree path:

```plain
forlinx@ubuntu: ~/work/$ vi OK8MP-linux-sdk/OK8MP-linux-kernel/arch/arm64/boot/dts/freescale/OK8MP-C.dts
```

Add the TSC2007 node under the `i2c3` node:

```plain
[…]
&i2c3 {
        clock-frequency = <100000>;
        pinctrl-names = "default";
        pinctrl-0 = <&pinctrl_i2c3>;
        status = "okay";

touchscreen: tsc2007@48 {
compatible = "ti,tsc2007";
reg = <0x48>;
pinctrl-names = "default";
pinctrl-0 = <&pinctrl_i2c4_gt928_io>;
interrupt-parent = <&gpio1>;
interrupts = <0 IRQ_TYPE_EDGE_FALLING>;
gpios = <&gpio1 0 GPIO_ACTIVE_LOW>;
ti,x-plate-ohms = <660>;
linux,wakeup;
status = "okay";
};

fusb302: typec-portc@22 {
                compatible = "fcs,fusb302";
                reg = <0x22>;
                pinctrl-names = "default";
                pinctrl-0 = <&pinctrl_typec>;
[…]
```

+ **Note: The pins used here are the capacitive touch GT928 pins; adapt them to the pins reserved on your carrier board.**

2. Modify `OK8MP-C_defconfig` to enable building the TSC2007 driver.
+ **Note: The Linux 5.4.70 kernel already includes the relevant driver; simply enable it in the configuration file and build it into the kernel.**

Configuration file path:

```plain
forlinx@ubuntu: ~/work/$ vi OK8MP-linux-sdk/OK8MP-linux-kernel/arch/arm64/configs/OK8MP-C_defconfig
```

Add the following configuration:

```plain
CONFIG_TOUCHSCREEN_TSC2007=y
CONFIG_TOUCHSCREEN_TSC2007_IIO=y
```

3. Build the source and flash the new image.

## 2. Touch Calibration

**Note:**

+ **Sections 2.1 and 2.2 describe two calibration methods. Section 2.1 adds calibration on the development board after the driver is added to the source and flashed; Section 2.2 adds calibration to the root filesystem source and flashes it together with the image.**
+ **Choose either method; if one does not take effect, try the other.**

### 2.1 Resistive Touch Calibration

1. Enable Weston calibration support and reboot the board.

Configuration file path:

```plain
root@OK8MP:~# vi /etc/xdg/weston/weston.ini
```

Append the following at the end of the file:

```plain
[…]
[launcher]
icon=/usr/share/weston/terminal.png
path=/usr/bin/weston-terminal

[libinput]
touchscreen_calibrator=true
```

2. Run the calibration command in the terminal.

```plain
root@OK8MP:~# weston-touch-calibrator "DPI-1" --debug -v
```

+ **Note: `DPI-1` is the connected output node shown by `modetest`; for example, for an LVDS panel it is `LVDS-1`.**

The output is as follows:

```plain
could not load cursor 'dnd-move'
could not load cursor 'dnd-copy'
could not load cursor 'dnd-none'
Configure calibrator window to size 800x480
Down[0] (0.156738, 0.210938)
Finish[0]
Conv[0] (0.150000, 0.100000)
Down[1] (0.814209, 0.223633)
Finish[1]
Conv[1] (0.850000, 0.129167)
Down[2] (0.202148, 0.802246)
Finish[2]
Conv[2] (0.200000, 0.800000)
Down[3] (0.661865, 0.752197)
Finish[3]
got all touches
Conv[3] (0.700000, 0.750000)
calibration test error: -0.010711, 0.000734
Calibration values: 1.064632 0.002799 -0.017459 0.021535 1.182161 -0.152738
```

3. Copy the result to the calibration file.

Copied content: `1.064632 0.002799 -0.017459 0.021535 1.182161 -0.152738`

Calibration file path: `/etc/udev/rules.d/ws-calibrate.rules` (create the file if it does not exist).

```plain
root@OK8MP:~# vi /etc/udev/rules.d/ws-calibrate.rule
```

Write the following content into the file:

```plain
SUBSYSTEM=="input", ATTRS{name}=="tsc2007", ENV{LIBINPUT_CALIBRATION_MATRIX}="1.064632 0.002799 -0.017459 0.021535 1.182161 -0.152738", ENV{ID_INPUT_KEY}="1"
```

+ **Note: `ATTRS{name}` must match the touch node name reported by `evtest`; copy that name here.**

4. Save and reboot.

```plain
root@OK8MP:~# sync
root@OK8MP:~# reboot
```

### 2.2 Calibration at Boot After Flashing

1. Create the `cal.sh` script under `/OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/etc`.

```plain
forlinx@ubuntu:~/work/$ cd OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/etc/
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/etc/$ vi cal.sh
```

Script content:

```plain
#!/bin/sh

sleep 1

for sh in /etc/profile.d/*.sh ; do
    [ -r "$sh" ] && . "$sh"
done

CAL_FILE=/etc/udev/rules.d/ws-calibrate.rules
SYS_DIR=`weston-touch-calibrator "LVDS-1" | awk -F "\"" '{print $2}'`
if [ ! -e /dev/input/event1 ] ; then
        exit 0
fi

if [ -f $CAL_FILE ] ; then
        exit
fi
while [ -z "$CAL_VALUES" ]
do
        CAL_VALUES=`weston-touch-calibrator "LVDS-1" -v --debug $SYS_DIR|cut -c21-`
        echo $CAL_VALUES
done
echo 'SUBSYSTEM=="input", ATTRS{name}=="tsc2007", ENV{LIBINPUT_CALIBRATION_MATRIX}="'$CAL_VALUES'", ENV{ID_INPUT_KEY}="1"' > $CAL_FILE
sleep 1
echo sync
sync
```

+ **Note: The highlighted part is the display output node and must match the actual screen node in use.**

2. Create the `cal.service` service under `OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/lib/systemd/system`.

```plain
orlinx@ubuntu:~/work/$ cd OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/lib/systemd/system/
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/lib/systemd/system/$
vi cal.service
```

Service content:

```plain
[Unit]
Description=weston-touch-calibrator
After=weston.service
Requires=weston.service
Before=graphical.target

[Service]
Type=forking
ExecStart=/etc/cal.sh
Restart=no
TimeoutSec=5min
IgnoreSIGPIPE=no
KillMode=process
GuessMainPID=no
RemainAfterExit=yes

[Install]
WantedBy=multi-user.target
```

3. Enable the service and create a symbolic link for autostart in `OK8MP-linux-fs/rootfs/lib/systemd/system/multi-user.target.wants`

```plain
forlinx@ubuntu:~/work/$ cd OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/lib/systemd/system/multi-user.target.wants
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/lib/systemd/system/multi-user.target.wants/$ ln -s ../cal.service ./
```

4. After completing the above steps, perform a full build and flash the newly generated complete image.
